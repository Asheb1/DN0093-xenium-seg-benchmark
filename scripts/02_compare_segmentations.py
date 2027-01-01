import os
import pandas as pd
import matplotlib.pyplot as plt

DATA_DIR = r"C:\Users\ikramm1\Box\Asheb\Data"
OUT_FIG = r"figures\02_segmentation_benchmark_summary.png"
OUT_CSV = r"results_summary.csv"

# Core benchmarks anchored to Price lab paper (704,685 cells / 8 samples; 16,568 neurons / 8 samples)
rows = [
    {"method": "Price Lab Paper Avg (per sample)", "total_cells": 88085, "pct_tx_assigned": None, "median_tx_per_cell": None, "notes": "Gabriel et al., SPARC 520 (~2,071 neurons/sample avg)"},
    {"method": "Xenium Default (qv >= 20)", "total_cells": 90817, "pct_tx_assigned": 72.5, "median_tx_per_cell": 330, "notes": "Matches paper ~88k/sample baseline"},
    {"method": "Old Baysor (prior=0.25, scale=-1.0, Wang QC)", "total_cells": 524, "pct_tx_assigned": None, "median_tx_per_cell": None, "notes": "Severe over-splitting on dense DAPI"},
]

# Auto-append a future Baysor prior=0.5 summary CSV if you drop it into Data/
baysor_05_path = os.path.join(DATA_DIR, "DN0093_baysor_p05_cell_qc.csv")
if os.path.exists(baysor_05_path):
    df05 = pd.read_csv(baysor_05_path)
    tx_col = next((c for c in df05.columns if "tx" in c.lower() or "transcript" in c.lower() or "count" in c.lower()), None)
    med_tx = float(df05[tx_col].median()) if tx_col else None
    rows.append({
        "method": "Baysor (prior=0.5, fixed scale)",
        "total_cells": int(len(df05)),
        "pct_tx_assigned": None,
        "median_tx_per_cell": med_tx,
        "notes": "Auto-loaded from DN0093_baysor_p05_cell_qc.csv",
    })

summary = pd.DataFrame(rows)
summary.to_csv(OUT_CSV, index=False)
print(f"Saved: {OUT_CSV}")

# Simple side-by-side bar chart
fig, ax = plt.subplots(figsize=(9, 4.5))
colors = ["#4c78a8", "#54a24b", "#e45756", "#f58518"][:len(summary)]
bars = ax.bar(summary["method"], summary["total_cells"], color=colors)
ax.set_ylabel("Total Cell Count")
ax.set_title("DN0093 Segmentation Benchmark vs. Price Lab Per-Sample Average")
ax.set_ylim(0, max(summary["total_cells"]) * 1.18)
plt.xticks(rotation=15, ha="right")

for b, c in zip(bars, summary["total_cells"]):
    ax.text(b.get_x() + b.get_width() / 2, c + 1800, f"{int(c):,}", ha="center", fontweight="bold")

plt.tight_layout()
plt.savefig(OUT_FIG, dpi=200)
print(f"Saved: {OUT_FIG}")
