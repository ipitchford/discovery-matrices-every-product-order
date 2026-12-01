"""Recreate the publication figure from recorded benchmark observations."""

from pathlib import Path
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import ScalarFormatter

ROOT = Path(__file__).resolve().parent.parent

def read(name):
    with (ROOT / "results" / name).open(newline="") as stream:
        return list(csv.DictReader(stream))

original = read("benchmark.csv")
cardinality = read("benchmark_cardinality.csv")
degree_original = read("benchmark_degree_original.csv")
degree_cardinality = read("benchmark_degree_cardinality.csv")

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9,
    "axes.labelcolor": "#35304D", "text.color": "#35304D",
    "xtick.color": "#5A5664", "ytick.color": "#5A5664",
    "axes.edgecolor": "#C7C2C9", "axes.spines.top": False,
    "axes.spines.right": False, "pdf.fonttype": 42, "ps.fonttype": 42,
})
fig, axes = plt.subplots(2, 1, figsize=(6.8, 5.8), layout="constrained")
colours = ("#5B3A68", "#B66B3B")
labels = ("Rectangular method", "Total-length method")
markers = ("o", "D")

ax = axes[0]
base_rows = [r for r in original if r["scope"] == "full_matrix" and int(r["n"]) == 2]
ks = [int(r["K"]) for r in base_rows]
ax.plot(ks, [int(r["exhaustive_candidates"]) for r in base_rows],
        color="#77727D", linestyle=(0, (4, 3)), linewidth=1.4,
        marker="s", markersize=3.5, label="Exhaustive candidate grid")
for data, colour, label, marker in zip((original, cardinality), colours, labels, markers):
    rows = [r for r in data if r["scope"] == "full_matrix" and int(r["n"]) == 2]
    ax.plot([int(r["K"]) for r in rows], [int(r["oracle_evaluations"]) for r in rows],
            color=colour, marker=marker, markersize=4, linewidth=1.6, label=label)
ax.set_xscale("log", base=2)
ax.set_yscale("log", base=10)
ax.set_xticks(ks)
ax.xaxis.set_major_formatter(ScalarFormatter())
ax.set_xlabel("Number of input e-values, K")
ax.set_ylabel("Candidate values evaluated")
ax.set_title("A. Complete matrix at product order 2", loc="left", fontweight="bold", fontsize=10)
ax.legend(loc="upper left", frameon=False, fontsize=8)

ax = axes[1]
for low, high, colour, label, marker in zip((original, cardinality),
        (degree_original, degree_cardinality), colours, labels, markers):
    rows = [r for r in low + high if r["scope"] == "one_row" and int(r["K"]) == 1024]
    rows.sort(key=lambda r: int(r["n"]))
    ax.plot([int(r["n"]) for r in rows], [int(r["oracle_evaluations"]) for r in rows],
            color=colour, marker=marker, markersize=4, linewidth=1.6, label=label)
ax.set_xscale("log", base=2)
ax.set_yscale("log", base=2)
ax.set_xticks([2, 4, 8, 16, 32, 64])
ax.xaxis.set_major_formatter(ScalarFormatter())
ax.set_yticks([2048, 4096, 8192, 16384, 32768])
ax.yaxis.set_major_formatter(ScalarFormatter())
ax.set_xlabel("Product order, n")
ax.set_ylabel("Candidate values evaluated")
ax.set_title("B. One row at K = 1,024 and r = 512", loc="left", fontweight="bold", fontsize=10)
ax.legend(loc="upper left", frameon=False, fontsize=8)
ax.text(.98, .08, "n = 64: 34,187 versus 4,986 evaluations", transform=ax.transAxes,
        ha="right", va="bottom", fontsize=8, color="#5A5664")
for ax in axes:
    ax.grid(axis="y", color="#E9E5EB", linewidth=.6)
    ax.set_axisbelow(True)
out = ROOT / "figures"
out.mkdir(exist_ok=True)
fig.savefig(out / "oracle_evaluations.pdf")
fig.savefig(out / "oracle_evaluations.png", dpi=220)
plt.close(fig)
print(out / "oracle_evaluations.pdf")
