"""Klasterisasi wilayah dengan KMeans berdasarkan indikator pendidikan."""
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from theil_index import load_data

FEATURES = ["ratio", "dropout_rate", "literacy_rate", "gross_enrollment"]


def cluster_regions(n_clusters=3, seed=42):
    df = load_data()
    X = StandardScaler().fit_transform(df[FEATURES])
    model = KMeans(n_clusters=n_clusters, n_init=10, random_state=seed).fit(X)
    df["cluster"] = model.labels_
    profile = df.groupby("cluster")[FEATURES + ["students"]].mean().round(2)
    profile["jumlah_distrik"] = df.groupby("cluster").size()
    profile["label"] = profile["ratio"].apply(lambda r: "Perlu Perhatian" if r > np.percentile(df["ratio"], 66) else ("Menengah" if r > np.percentile(df["ratio"], 33) else "Baik"))
    return {"data": df.assign(label=df["cluster"].map(profile["label"])), "profile": profile.reset_index(),
            "inertia": float(model.inertia_)}


if __name__ == "__main__":
    res = cluster_regions()
    print(res["profile"].to_string(index=False))
