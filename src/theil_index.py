"""Indeks Theil (entropy) dan dekomposisi ketimpangan antar/dalam provinsi."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def load_data(path=ROOT / "data/dapodik_summary.csv"):
    df = pd.read_csv(path)
    df["ratio"] = df["students"] / df["teachers"].clip(lower=1)
    df["dropout_rate"] = (df["dropout_rate"] * 100).round(2)
    return df


def theil_t(values, weights):
    """Theil T: dibobot dengan jumlah siswa (weights)."""
    y = np.asarray(values, dtype=float); w = np.asarray(weights, dtype=float)
    mu = np.sum(w * y) / np.sum(w)
    share = w / np.sum(w)
    return float(np.sum(share * (y / mu) * np.log(y / mu))) if mu > 0 else 0.0


def decompose_theil(df=None, value_col="ratio", group_col="province", weight_col="students"):
    if df is None:
        df = load_data()
    total = theil_t(df[value_col], df[weight_col])
    within = 0.0
    between_items = []
    grand_mean = np.sum(df[weight_col] * df[value_col]) / df[weight_col].sum()
    for g, sub in df.groupby(group_col):
        within += (sub[weight_col].sum() / df[weight_col].sum()) * theil_t(sub[value_col], sub[weight_col])
        mu_g = np.sum(sub[weight_col] * sub[value_col]) / sub[weight_col].sum()
        between_items.append((g, sub[weight_col].sum() / df[weight_col].sum(), mu_g, grand_mean))
    between = sum(s * (m / grand_mean) * np.log(m / grand_mean) for _, s, m, grand_mean in between_items)
    return {"total": round(total, 4), "within": round(within, 4), "between": round(between, 4),
            "share_between_pct": round(100 * between / total, 1) if total > 0 else 0.0}


if __name__ == "__main__":
    dec = decompose_theil()
    print("Theil total:", dec["total"], "| within:", dec["within"], "| between:", dec["between"],
          "| porsi antar-provinsi:", dec["share_between_pct"], "%")
