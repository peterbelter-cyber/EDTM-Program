# Corrected S1 Figure 13 — numerical and visual review

Status: PASS, 11 October 2026. No manuscript source edited by this figure task.

The chart was rebuilt from corrected, executed `raw/STOCH_1000.csv` and exactly `analysis/trajectory_stochastic_0.csv` through `trajectory_stochastic_29.csv`. The portable builder refuses an incomplete main ensemble, incorrect replicate identities, missing time points, nonfinite populations, or trajectory endpoints that disagree with the main records beyond the trajectory CSV's six-significant-figure precision. It initially caught three truncated trajectory files; the parent task regenerated those before this final build.

Panel A uses all 150 pairs. Support crossing is `support0 >= 0`; first invention is `invent0 >= 0`; endpoint retention is `cov0 > 0`. The final plotted H-like counts are **145, 78, 68**, giving **96.7%, 52%, 45.3%**; all three N-like counts remain zero. The old 44.7% retention label is absent from the PDF.

Panel B uses the first 30 paired histories, each with 601 recorded time points from 0 to 300,000 years. Lines are arithmetic means, and shading is the linear-interpolated 10th–90th percentile band at each time. All six plotted summary arrays agree with the separately generated `analysis/STOCHASTIC_ZERO_MEAN_TRAJECTORY_SUMMARY.csv`, allowing only CSV rounding. Endpoint mean populations for this plotted subset are 141,839.21 H-like and 10,840.16 N-like. They must not be substituted for the full-150 table means (144,549.33 and 10,663.08).

The original two-panel chart meaning and headline are retained; the headline is also checked from the raw results (all 150 N-like endpoints remain below the starting population, and none crossed support). Panel B now names the subset explicitly as “first 30 pairs.” Its N-like mean is dashed, and the N-like stage legend is hatched, so identity does not depend on colour. The full 10th–90th-band description is printed beneath panel B. The middle stage label is wrapped onto three lines to prevent it joining the neighboring labels.

Visual inspection covered the 300-dpi PNG, the actual single-page vector PDF rendered at reading size, and greyscale at the manuscript display width (0.88 × 6.37 inches). Final labels, legend, percentage annotations, axis units, logarithmic ticks, uncertainty bands, and panel distinctions are legible. No clipping, overlap hiding a plotted line or marker, or stale stage label remains. Direct mean labels occupy clear space. All generated PNGs decoded successfully.

Deliverables:

- `FIGURE_13_S1_CORRECTED_2026-10-11.pdf` — vector publication figure
- `FIGURE_13_S1_CORRECTED_2026-10-11.png` — 300-dpi Word/raster companion
- `build_figure13_corrected.py` — portable builder
- `FIGURE13_TRAJECTORY_SUMMARY.csv` — all plotted mean/band values
- `FIGURE13_NUMERICAL_AUDIT.json` — input hashes, definitions, denominators, counts, and statistics
- `FIGURE13_QA.json` — separate-analysis agreement and final figure hashes

PDF SHA-256: `aa6327f8406c813fbfe4ed20e37beee076c06a1df4fda99bcf77608d1bca2ca1`

PNG SHA-256: `fa1707bb6c15ad30d540aff6bdfe415d7b0a53f4bada9c0aa01b6a6081b055bc`

The parent task must additionally inspect the figure inside the newly compiled manuscript PDF, where the layout may differ from the standalone asset. This report does not claim the corrected manuscript or public S1 deposit has already been released.
