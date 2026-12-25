"""Dashboard ketimpangan pendidikan: dekomposisi Theil, klaster wilayah, dan tabel prioritas."""
from pathlib import Path
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from theil_index import decompose_theil, load_data
from cluster_regions import cluster_regions

ROOT = Path(__file__).resolve().parents[1]


def build_dashboard(out=ROOT / "dashboard_pendidikan.html"):
    df = load_data()
    dec = decompose_theil(df)
    cl = cluster_regions()
    fig = make_subplots(rows=1, cols=2, subplot_titles=("Dekomposisi Theil rasio siswa-guru",
                                                        "Klaster wilayah (rasio vs putus sekolah)"))
    fig.add_trace(go.Bar(x=["Total", "Antar-provinsi", "Dalam-provinsi"], y=[dec["total"], dec["between"], dec["within"]],
                         marker_color=["#455a64", "#1565c0", "#66bb6a"], text=[dec["total"], dec["between"], dec["within"]],
                         textposition="outside", showlegend=False), row=1, col=1)
    for label, sub in cl["data"].groupby("label"):
        fig.add_trace(go.Scatter(x=sub["ratio"], y=sub["dropout_rate"], mode="markers", name=label,
                                 text=sub["district"], marker=dict(size=sub["students"] / 800, opacity=0.75)), row=1, col=2)
    fig.update_xaxes(title_text="Rasio siswa per guru", row=1, col=2)
    fig.update_yaxes(title_text="Putus sekolah (%)", row=1, col=2)
    fig.update_layout(title=f"Ketimpangan Pendidikan - porsi antar-provinsi {dec['share_between_pct']}% dari Theil total",
                      height=560, template="plotly_white")
    fig.write_html(out, include_plotlyjs="cdn")
    return out


if __name__ == "__main__":
    print("dashboard:", build_dashboard())
