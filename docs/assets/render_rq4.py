"""Render the README RQ4 plot from recorded estimates; do not calculate statistics."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "empirical_study/results/stage4_paired_statistics.csv"
DESTINATION = Path(__file__).with_name("rq4_matching.png")


def main():
    with SOURCE.open(encoding="utf-8", newline="") as stream:
        rows = [r for r in csv.DictReader(stream)
                if r["cohort"] == "new" and r["metric"] == "psnr"
                and r["contrast"] in ("no_gap_matched_legacy", "with_gap_matched_legacy")]
    by_contrast = {r["contrast"]: r for r in rows}
    if len(rows) != 2 or len(by_contrast) != 2 or any(int(r["n"]) != 24 for r in rows):
        raise ValueError("Expected exactly the two 24-participant RQ4 validation contrasts")
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11,
                         "axes.labelcolor": "#34465a", "text.color": "#26394a"})
    fig, ax = plt.subplots(figsize=(10.5, 3.9))
    fig.subplots_adjust(left=0.16, right=0.96, bottom=0.24, top=0.73)
    fig.text(0.055, 0.92, "Acquisition matching improves reconstruction", fontsize=17, weight="bold")
    fig.text(0.055, 0.84, "Independent IXI-T1 validation  ·  n = 24  ·  Known Gaussian acquisition",
             fontsize=10.5, color="#52677a")
    for y, (contrast, color) in zip((1, 0), (
        ("no_gap_matched_legacy", "#376b91"),
        ("with_gap_matched_legacy", "#008477"),
    )):
        row = by_contrast[contrast]
        mean, low, high = (float(row[k]) for k in ("mean", "mean_ci_low", "mean_ci_high"))
        ax.hlines(y, low, high, color=color, lw=3)
        ax.plot(mean, y, "D", color=color, ms=8)
        ax.text(mean, y + 0.20, f"{mean:+.3f} [{low:+.3f}, {high:+.3f}] dB",
                ha="center", va="bottom", fontsize=11, color=color)
    ax.axvline(0, color="#8999a5", lw=1, ls="--")
    ax.set(xlim=(-0.03, 0.65), ylim=(-0.45, 1.65), yticks=(1, 0),
           yticklabels=("No Gap", "With Gap"),
           xlabel="PSNR improvement: Matched − Legacy (dB)")
    ax.set_xticks([0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6])
    ax.grid(axis="x", color="#e1e7eb", lw=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color("#bcc7cf")
    ax.tick_params(axis="y", length=0, pad=12)
    legend = Line2D([0], [0], color="#52677a", marker="D", markersize=5, lw=2,
                    label="Mean paired difference and 95% participant-bootstrap CI")
    fig.legend(handles=[legend], loc="lower left", bbox_to_anchor=(0.05, 0.015), frameon=False, fontsize=9)
    fig.savefig(DESTINATION, dpi=240, facecolor="white", metadata={
        "Title": "RQ4: acquisition matching in independent IXI-T1 validation",
        "Description": "Two published new-cohort PSNR contrasts; estimates and confidence intervals copied directly from stage4_paired_statistics.csv.",
    })
    plt.close(fig)
    print(f"Rendered {DESTINATION.name} from {SOURCE.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
