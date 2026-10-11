#!/usr/bin/env python3
"""Build corrected S1 manuscript Figure 13 from executed raw records only.

Usage from any directory:
  python build_figure13_corrected.py --root /path/to/s1_repair --out /path/to/assets

Required inputs under --root:
  raw/STOCH_1000.csv: exactly 150 paired histories, reps 0..149
  analysis/trajectory_stochastic_0.csv .. trajectory_stochastic_29.csv

Panel A uses first support/invention time >= 0 and endpoint fishing coverage > 0.
Panel B uses arithmetic population means and linear 10th/90th percentiles over
the first 30 paired histories, not the full 150-pair endpoint ensemble. The
six-significant-figure trajectory records are checked against raw endpoints at
their stated serialization precision. No simulator or source code is executed.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FuncFormatter, NullFormatter
import numpy as np
import pandas as pd
from PIL import Image

INK = "#172f52"
BLUE = "#2f6fb2"
ORANGE = "#dd7b1f"
GRID = "#dfe5ee"
INITIAL = 19988


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_text_atomic(path: Path, text: str) -> None:
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(text)
    temp.replace(path)


def checked_inputs(root: Path):
    raw_path = root / "raw/STOCH_1000.csv"
    data = pd.read_csv(raw_path).sort_values("rep").reset_index(drop=True)
    if len(data) != 150 or data.rep.tolist() != list(range(150)):
        raise ValueError("Stage-rate input must contain exactly reps 0..149")
    if set(data.scenario) != {"stochastic_zero_mean"}:
        raise ValueError("Unexpected scenario in main stochastic ensemble")
    paths = [root / f"analysis/trajectory_stochastic_{rep}.csv" for rep in range(30)]
    trajectories = []
    expected_years = np.arange(0, 300001, 500)
    for rep, path in enumerate(paths):
        frame = pd.read_csv(path)
        if not np.array_equal(frame.years, expected_years):
            raise ValueError(f"Incomplete or incorrect trajectory time grid: {path}")
        for arm in ("H", "N"):
            values = frame[f"{arm}_population"].to_numpy(dtype=float)
            if not np.isfinite(values).all() or (values <= 0).any():
                raise ValueError(f"Invalid population series: {path}, {arm}")
            if values[0] != INITIAL:
                raise ValueError(f"Unexpected initial census: {path}, {arm}")
            # Trajectory CSV defaults to six significant figures; raw endpoint
            # CSV retains additional precision. Half a last digit is allowed.
            target = float(data.loc[rep, f"{arm}_final"])
            half_last_digit = 0.5 * 10.0 ** (np.floor(np.log10(abs(target))) - 5)
            if abs(values[-1] - target) > half_last_digit * 1.001:
                raise ValueError(f"Trajectory/raw endpoint mismatch: {path}, {arm}")
        frame["rep"] = rep
        trajectories.append(frame)
    return data, trajectories, [raw_path] + paths


def style_axis(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#78899c")
    ax.tick_params(length=3, width=0.65, color="#78899c", labelcolor=INK)
    ax.set_axisbelow(True)
    ax.yaxis.grid(True, color=GRID, linewidth=0.65)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    root, out = args.root.resolve(), args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    data, trajectories, inputs = checked_inputs(root)
    years = trajectories[0].years.to_numpy()
    counts, summaries = {}, {"years": years}
    for arm in ("H", "N"):
        counts[arm] = [int((data[f"{arm}_support0"] >= 0).sum()),
                       int((data[f"{arm}_invent0"] >= 0).sum()),
                       int((data[f"{arm}_cov0"] > 0).sum())]
        population = np.stack([frame[f"{arm}_population"].to_numpy() for frame in trajectories])
        summaries[f"{arm}_mean"] = population.mean(axis=0)
        summaries[f"{arm}_q10"] = np.quantile(population, 0.1, axis=0, method="linear")
        summaries[f"{arm}_q90"] = np.quantile(population, 0.9, axis=0, method="linear")
    summary = pd.DataFrame(summaries)
    tmp_summary = out / "FIGURE13_TRAJECTORY_SUMMARY.csv.tmp"
    summary.to_csv(tmp_summary, index=False, float_format="%.12g")
    tmp_summary.replace(out / "FIGURE13_TRAJECTORY_SUMMARY.csv")

    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9,
                         "axes.labelsize": 9, "axes.linewidth": 0.65,
                         "xtick.labelsize": 8.5, "ytick.labelsize": 8.5,
                         "pdf.fonttype": 42, "ps.fonttype": 42,
                         "savefig.facecolor": "white"})
    fig, axes = plt.subplots(1, 2, figsize=(6.37, 4.05), dpi=300)
    fig.subplots_adjust(left=0.09, right=0.976, bottom=0.155, top=0.73, wspace=0.35)
    if counts["N"] == [0, 0, 0] and bool((data.N_final < INITIAL).all()):
        headline = "Camp-scale mean-zero-slack model: no N-like history crosses support;\nall end below start"
    else:
        headline = "Camp-scale mean-zero-slack model:\nsupport, invention, and endpoint retention"
    fig.text(0.057, 0.975, headline, color=INK, fontsize=10.1, weight="bold", va="top")
    fig.text(0.057, 0.838, "Explicit camps, masters, and apprentices - separate synthetic model",
             color="#62778f", fontsize=8.8, va="top")

    ax = axes[0]
    x = np.arange(3)
    width = 0.34
    for arm, color, shift, hatch in [("H", BLUE, -width/2, None), ("N", ORANGE, width/2, "///")]:
        percentages = np.asarray(counts[arm]) / len(data) * 100
        ax.bar(x + shift, percentages, width=width, color=color, edgecolor=INK if arm == "N" else color,
               linewidth=0.7, hatch=hatch, label=f"{arm}-like")
        for xx, pct in zip(x + shift, percentages):
            label = f"{pct:.1f}%" if not np.isclose(pct, round(pct)) else f"{pct:.0f}%"
            ax.text(xx, pct + 1.8, label, ha="center", va="bottom", fontsize=8.8,
                    color=color, weight="bold")
    ax.set_title("A  Stage rates (150 pairs)", loc="left", color=INK, fontsize=9.2, weight="bold", pad=8)
    ax.set_xticks(x, ["Support\ncrossing", "First resource-\nopening\ninvention", "Endpoint\nretention"])
    ax.set_ylim(0, 110)
    ax.set_yticks(np.arange(0, 101, 20))
    ax.set_ylabel("Share of 150 paired histories (%)", color=INK)
    ax.legend(frameon=False, loc="upper right", fontsize=8.5, handlelength=1.8)
    style_axis(ax)

    ax = axes[1]
    for arm, color, line_style in [("H", BLUE, "-"), ("N", ORANGE, (0, (4, 2.4)))]:
        ax.fill_between(years/1000, summary[f"{arm}_q10"], summary[f"{arm}_q90"],
                        color=color, alpha=0.17, linewidth=0)
        ax.plot(years/1000, summary[f"{arm}_mean"], color=color, lw=1.8,
                ls=line_style, label=f"{arm}-like mean")
    ax.set_title("B  Trajectories (first 30 pairs)", loc="left", color=INK, fontsize=9.2, weight="bold", pad=8)
    ax.set_yscale("log")
    highest = max(summary.H_q90.max(), summary.N_q90.max())
    lowest = min(summary.H_q10.min(), summary.N_q10.min())
    ax.set_ylim(min(6000, lowest/1.15), max(400000, highest*1.12))
    ax.set_xlim(0, 315)
    ax.set_xticks(np.arange(0, 301, 50))
    ax.yaxis.set_major_locator(FixedLocator([10000, 30000, 100000, 300000]))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda value, _: f"{value/1000:g}k"))
    ax.yaxis.set_minor_formatter(NullFormatter())
    ax.set_xlabel("Years elapsed (thousands)", color=INK)
    ax.set_ylabel("Population (log scale)", color=INK)
    style_axis(ax)
    ax.text(0.99, 0.07, "N-like mean", transform=ax.transAxes, ha="right", va="bottom",
            color=ORANGE, weight="bold", fontsize=8.5,
            bbox={"facecolor":"white", "edgecolor":"none", "pad":0.4, "alpha":0.9})
    ax.text(0.97, 0.85, "H-like mean", transform=ax.transAxes, ha="right", va="bottom",
            color=BLUE, weight="bold", fontsize=8.5,
            bbox={"facecolor":"white", "edgecolor":"none", "pad":0.4, "alpha":0.9})
    fig.text(0.775, 0.026, "Shading: 10th-90th percentiles", ha="center", color=INK, fontsize=8.5)

    stem = "FIGURE_13_S1_CORRECTED_2026-10-11"
    for ext in ("png", "pdf"):
        target = out / f"{stem}.{ext}"
        temporary = out / f"{stem}.building.{ext}"
        fig.savefig(temporary, dpi=300, metadata={"Creator": "build_figure13_corrected.py"} if ext == "pdf" else None)
        temporary.replace(target)
    plt.close(fig)
    with Image.open(out/f"{stem}.png") as im:
        im.load()
        gray = im.convert("L")
        gray.save(out/f"{stem}_greyscale.png")
        for image, suffix in [(im, "reading_size"), (gray, "reading_size_greyscale")]:
            # 100 pixels/inch at the manuscript's 0.88*6.37-inch display width.
            preview = image.copy()
            preview.thumbnail((561, 1000), Image.Resampling.LANCZOS)
            preview.save(out/f"{stem}_{suffix}.png")

    manifest = {"source": "Corrected executed S1 records; no simulator run by figure builder",
                "stage_denominator":len(data), "stage_counts":counts,
                "stage_percentages":{arm:(np.asarray(k)/len(data)*100).tolist() for arm,k in counts.items()},
                "trajectory_replicates":list(range(30)), "trajectory_time_points":len(years),
                "trajectory_statistic":"Arithmetic mean; linear 10th/90th population percentiles",
                "trajectory_serialization":"Input trajectory populations have six significant figures",
                "trajectory_endpoint_matches_raw_within_serialization_precision":True,
                "endpoint_population_full_150":{arm:{"mean":float(data[f"{arm}_final"].mean()),
                                                        "median":float(data[f"{arm}_final"].median())} for arm in ("H","N")},
                "endpoint_population_first_30":{arm:float(summary[f"{arm}_mean"].iloc[-1]) for arm in ("H","N")},
                "N_below_initial_count":int((data.N_final < INITIAL).sum()),
                "headline":headline,
                "inputs":[{"path":str(p.relative_to(root)),"sha256":sha(p)} for p in inputs],
                "outputs":[{"path":p.name,"sha256":sha(p)} for p in sorted(out.glob("FIGURE*")) if p.is_file() and p.suffix in (".png", ".pdf", ".csv")],
                "builder_sha256":sha(Path(__file__)),
                "dimensions_inches":[6.37,4.05], "png_dpi":300}
    write_text_atomic(out/"FIGURE13_NUMERICAL_AUDIT.json", json.dumps(manifest,indent=2)+"\n")
    print(json.dumps({key:manifest[key] for key in ("stage_counts", "endpoint_population_full_150", "endpoint_population_first_30")},indent=2))


if __name__ == "__main__":
    main()
