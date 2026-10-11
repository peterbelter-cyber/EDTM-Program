# Corrected S1 analysis closeout

Scientific/formal: **PASS** for regeneration and archived-output reconciliation. All 16 scientific scenarios were independently rechecked from raw endpoints against the generated before/after stage counts and arithmetic means. Complete trajectory grids and fixed 20/30 observation denominators pass. The 56 measured checks all pass; the unrelated historical backward-equality claim is not reused.

Communication: **PASS**. The report defines H-like/lower-cost and N-like/higher-cost, puts central values in one comparison table, retains the measured lower-cost advantage and higher-cost below-start result, and preserves the larger dt4 change. It distinguishes the selected retained-in-both switching subset from causal decomposition. It explains the different bootstrap seeds behind the two central confidence-interval presentations, and states the corrected offset-grid finding directly.

Visual inspection: inspected the regenerated eight-panel contact sheet (seven archive charts plus optional manuscript figure). Axes, categories, percentages and legends are present; no plotted data are obscured or labels clipped. The optional manuscript chart uses 150-pair stage counts and first 30-pair arithmetic means with 10th–90th percentile bands. Generic archive population charts continue to show medians. Population arms have distinct line styles; stage bars have hatching as well as color. No new scientific drawing was substituted for data.

Final input freeze: the builder ran only after the parent verified atomic exports; it contains no simulator invocation and never writes the source trajectories. Initial partial-export inputs were rejected by the endpoint checks; final outputs were rebuilt from complete 601-row files. The final builder adds fail-fast complete-grid/finite checks before summary creation. The provisional first-generation outputs were replaced.

Portable builder: `analysis/build_analysis.py`; output definitions and changes: `report/ANALYSIS_PORTABILITY_AND_CHANGELOG.md`; all dependent interpretation: `report/ZERO_MEAN_SLACK_RERUN_REPORT.md`.

Final script SHA-256: `1b135858a2f3e1913cc2db88167db47f7dc8a6540da966aa9d7279b01a363da9`.

Final report SHA-256: `9cd8c7c615099c8aa3e3dda8909d9c23f0bfc9292345b9f1778a8fb92c0dc3b5`.
