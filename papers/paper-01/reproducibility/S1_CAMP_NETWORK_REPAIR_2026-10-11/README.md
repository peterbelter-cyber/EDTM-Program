# S1 camp-network repair — 11 October 2026

The camp-neighbor bookkeeping defect is repaired in all three C++ time-step variants. All 16 affected scientific scenarios have been rerun with their original parameters and replicate IDs. This is the corrected camp-scale component and its manuscript update; the other S1 Python components and central EDTM are unchanged.

## Main result

| Main 150-pair outcome | Original lower-cost | Corrected lower-cost | Corrected higher-cost |
|---|---:|---:|---:|
| Fishing support threshold crossed | 145 | 145 | 0 |
| Fishing invented | 78 | 78 | 0 |
| Fishing retained at endpoint | 67 | 68 | 0 |
| Mean endpoint population | 143,002 | 144,549 | 10,663 |
| Median endpoint population | 71,041 | 71,612 | 10,632 |

The main contrast remains. Higher-cost central endpoints are unchanged. Three lower-cost histories change retention status: two gain endpoint retention and one loses it. The net change is one history, not a uniformly beneficial effect on every history.

The correction also changes some control and sensitivity results. In particular, the 100-year-step sensitivity's lower-cost mean population falls from 128,462 to 109,510, about 14.8%, while its stage counts remain 19/7/5. The equal-cost control remains exactly symmetric. See the complete before/after comparison in `analysis/REPAIR_BEFORE_AFTER.csv` and `report/ZERO_MEAN_SLACK_RERUN_REPORT.md`.

## Contents

- `source/`: corrected C++ source for 500-, 250- and 100-year demographic steps. The only simulation change removes the erroneous clearing of surviving-neighbor contributions when a camp is removed.
- `raw/`: corrected outputs for 780 scenario–replicate pairs across 16 scientific scenarios, plus trajectory endpoint summaries and audit replays.
- `analysis/`: all 50 complete recorded trajectories, regenerated summaries and portable analysis builder. The 30 stochastic and 20 static trajectories overlap their respective main ensembles.
- `figures/`: regenerated diagnostic figures.
- `manuscript_assets/`: corrected Figure 13, its portable builder and numerical/visual checks.
- `manuscript/`: the S1-corrected working derivative of manuscript v2.91, in TeX and PDF, with figure dependencies. Table 24, Figure 13 and source-availability statements are updated.
- `response_letters/`: Reviewer 1's Markdown source with the dependent endpoint count updated from 67 to 68.
- `verification/`: independent graph-invariant tests and results, including the archived failing-source control.
- `audit/`: source diffs/hashes, execution manifests, original-output reconciliation, final export checks and repair audit.
- `baseline/`: archived pre-repair sources and data, explicitly preserved for comparison. These are historical inputs, not corrected outputs.

This package is not a new Zenodo deposit and is not the complete journal review package. It closes the S1 issue from the 11 October manuscript audit. The other audit findings remain pending. Formatted response-letter PDF/DOCX files and the submission-comparison DOCX have not been regenerated in this S1-only package; the corrected Reviewer 1 source is included for the next full review-package build.

## Reproduce

Requirements: a C++17 compiler; Python 3 with NumPy, pandas and Matplotlib; LaTeX for the manuscript. Exact execution and dependency versions are recorded in the audit files.

From this directory:

```bash
python3 verification/run_graph_invariants.py source/zero_mean_slack_integrated_model.cpp --output-dir verification/recheck_default
python3 verification/run_graph_invariants.py source/zero_mean_slack_integrated_model_dt10.cpp --output-dir verification/recheck_dt10
python3 verification/run_graph_invariants.py source/zero_mean_slack_integrated_model_dt4.cpp --output-dir verification/recheck_dt4
python3 run_corrected.py --workers 6
python3 analysis/build_analysis.py
python3 manuscript_assets/build_figure13_corrected.py --root . --out manuscript_assets
```

The runner builds the corrected sources, retains the original seed rule, validates complete outputs and publishes trajectory files atomically. It executes 834 pairs: 780 scientific scenario–replicate pairs, 50 overlapping trajectory exports and four audit/replay executions. This is not 834 independent scientific replicates. No model parameters or outcome classifiers were retuned.

`SHA256SUMS.txt` covers the distributed files. Binaries, temporary chunks, intermediate PDF renders and download helpers are omitted; the source and build commands are included.
