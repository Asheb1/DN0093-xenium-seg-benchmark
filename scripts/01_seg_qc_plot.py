import os
import pandas as pd
import matplotlib.pyplot as plt

qc_path = r"C:\Users\ikramm1\Box\Asheb\Data\DN0093_xenium_default_cell_qc.csv"
out_path = r"figures\01_dn0093_segmentation_benchmark.png"

fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))

# Panel 1: Total cell count vs Price lab per-sample average
labels = ["Price Lab Avg\n(704,685 / 8)", "Xenium Default\n(DN0093)", "Old Baysor\n(m=30, Wang QC)"]
counts = [88085, 90817, 524]
colors = ["#4c78a8", "#54a24b", "#e45756"]
bars = axes[0].bar(labels, counts, color=colors)
axes[0].set_title("Total Cells vs. Paper Benchmark")
axes[0].set_ylabel("Cell Count")
axes[0].set_ylim(0, 108000)
for b, c in zip(bars, counts):
    axes[0].text(b.get_x() + b.get_width()/2, c + 2000, f"{c:,}", ha="center", fontweight="bold")

# Panel 2 & 3: Transcript & nuclear fraction distributions if CSV exists
if os.path.exists(qc_path):
    df = pd.read_csv(qc_path)
    # Auto-detect common column names
    tx_col = next((c for c in df.columns if "tx" in c.lower() or "transcript" in c.lower() or "count" in c.lower()), None)
    nuc_col = next((c for c in df.columns if "nuc" in c.lower() or "frac" in c.lower()), None)

    if tx_col:
        vals = df[tx_col].dropna()
        axes[1].hist(vals.clip(upper=vals.quantile(0.99)), bins=50, color="#54a24b", alpha=0.8)
        axes[1].axvline(vals.median(), color="black", linestyle="--", label=f"Median: {vals.median():.0f}")
        axes[1].set_title(f"Xenium Default: {tx_col}")
        axes[1].set_xlabel("Transcripts per cell (clipped at 99th pct)")
        axes[1].legend()
    else:
        axes[1].text(0.5, 0.5, f"Columns found:\n{list(df.columns)[:8]}", ha="center", va="center")
        axes[1].set_title("Check tx column name")

    if nuc_col:
        vals = df[nuc_col].dropna()
        axes[2].hist(vals, bins=40, color="#4c78a8", alpha=0.8)
        axes[2].axvline(vals.median(), color="black", linestyle="--", label=f"Median: {vals.median():.3f}")
        axes[2].set_title(f"Xenium Default: {nuc_col}")
        axes[2].set_xlabel("Nuclear Fraction")
        axes[2].legend()
    else:
        axes[2].text(0.5, 0.5, "No nuclear fraction col found", ha="center", va="center")
        axes[2].set_title("Nuclear Fraction")
else:
    axes[1].text(0.5, 0.5, f"File not found:\n{qc_path}", ha="center", va="center")
    axes[2].text(0.5, 0.5, "Update qc_path to match Box file", ha="center", va="center")

plt.tight_layout()
plt.savefig(out_path, dpi=200)
print(f"Saved: {out_path}")
