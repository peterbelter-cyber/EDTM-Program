# Final package portability and dependency check

**PASS. No required file input is missing from the staged distribution.** This is a dependency/portability check, not a new scientific audit or simulation run.

Target: `delivery/S1_CAMP_NETWORK_REPAIR_2026-10-11`.

## Checks

- All **14 unique figure assets** referenced by the packaged manuscript exist under `manuscript/figures/`. The corrected Figure 13 PDF is byte-identical to its master under `manuscript_assets/`.
- The manuscript has no external `input`, `include` or bibliography database dependency. Required external LaTeX installation/packages are documented in `manuscript/BUILD.md`.
- The figure builder's actual input-checking function succeeds against the staged package: one complete 150-pair endpoint file and all 30 required trajectory files, with the expected grids and endpoint agreement.
- The analysis builder's required scientific raw files, frozen comparison inputs, static ID-777 original, corrected audit/replay rows, graph-verification receipt and 50 trajectory records are present. The simulation runner's three corrected sources are included; it creates its runtime output directories when invoked.
- Every distributed Python file passes syntax parsing. Portable runtime scripts resolve inputs relative to the extracted package root or their explicit root argument.
- The two benchmark CSVs are present under `audit/`, as documented in `audit/DISTRIBUTION_NOTES.md`; they are not required scientific inputs for regeneration.
- The relocated package passes the independent closeout checker using the existing output files. The separate `PORTABLE_CLOSEOUT_RECHECK.json` receipt preserves the original `INDEPENDENT_CLOSEOUT_CHECKS.json`.

## Portability repairs completed

1. README and manuscript build instructions now supply the figure builder's required arguments:

   `python3 manuscript_assets/build_figure13_corrected.py --root . --out manuscript_assets`

2. `audit/independent_closeout_checks.py` now resolves historical compilation provenance by **source basename and verified content hash**, rather than requiring the current extracted path to equal the original machine's absolute path. It retains original manifest paths as provenance. A `--report` option allows a fresh receipt without overwriting the historical one.

The checker was executed successfully against the staged directory with:

```bash
python3 audit/independent_closeout_checks.py --report audit/PORTABLE_CLOSEOUT_RECHECK.json
```

No model source, scientific raw output or original closeout receipt was changed in this check. No simulation, figure rendering or model fitting was performed.

## Referenced figure inventory

- `FIGURE_1_BRANCH_MEMBERSHIP_600_V2_44.png`
- `population_trajectories.png`
- `FIGURE_3_FIXED_SUPPORT_BURDEN_RESPONSE_V2_91.pdf`
- `FIGURE_4_LOCAL_BURDEN_STEPS_V2_91.pdf`
- `threshold_crossing_persistence.png`
- `figure4_threshold_ladder_gn.png`
- `shared_mu_sweep_600_v2_69.png`
- `FIGURE_BURDEN_SUPPORT_SHIFT_SURFACE_V2_91.pdf`
- `FIGURE_EMULATOR_DRIVERS.pdf`
- `figure3_pathway_tournament_v2_12.png`
- `FIGURE_G01_CATALOGUE_DIAGNOSTIC_V2_91.pdf`
- `FIGURE_BIOME4_DRIVER_COMPARISON_V2_91.pdf`
- `FIGURE_13_S1_CORRECTED_2026-10-11.pdf`
- `fig7_hcai_support_pyramid_v2_63.png`

## Checked script identity

SHA-256: `b3ab2313be64c664b185d51878af90b3edc5fac81bbce0b09f0fade7cf2a11aa`.
