# Independent S1 graph-state regression verification

**Verdict: PASS for all three corrected source variants.** The archived source fails the negative control as expected. No model source was modified by these tests.

## What is tested

The test reconstructs the graph directly from occupied cells and the source's distance-weighted contact offsets after each operation. It does **not** derive expected values from the cached `near`, `totaldeg`, or graph getter methods.

It verifies every cell's neighbor sum, including empty cells; total weighted degree; average occupied degree; g; N_c; census; and the occupied-site list/inverse-position bookkeeping. It exercises:

1. Two-camp removal and reoccupation.
2. Adding people to an occupied camp, removing an absent camp, low census, and a bridging camp.
3. Corners, edges, diagonal links, full clearing, and reverse-order reoccupation.
4. Adjacent-cluster removal and mixed-order reoccupation.
5. Repeated single-cell/low-population cycles.
6. Three deterministic random seeds, each with 5,000 add/remove operations plus periodic full clearing.

Each corrected source passes **8 cases, 17,403 mutations and 4,127,877 assertions**. Largest observed neighbor-sum error: **4.44×10⁻¹⁵**. Largest total-degree error: **1.05×10⁻¹²**. Tolerance is 2×10⁻⁹ absolute plus 2×10⁻¹¹ relative; the archived defect exceeds it by many orders of magnitude.

The archived default source fails **7 of 8** cases. Its single-cell case passes because no surviving neighbor contribution can be erased. The tested archived source hash matches `baseline/source/zero_mean_slack_integrated_model.cpp` exactly.

An additional exact-text comparison confirms that all three corrected sources differ from their corresponding originals only by removing the erroneous `near[i]=0` and adding the explanatory comment. Source hashes before and after compilation/execution match.

## Reproduce

From the repair root, run:

```bash
python3 verification/run_graph_invariants.py source/zero_mean_slack_integrated_model.cpp --output-dir verification/recheck_default
python3 verification/run_graph_invariants.py source/zero_mean_slack_integrated_model_dt10.cpp --output-dir verification/recheck_dt10
python3 verification/run_graph_invariants.py source/zero_mean_slack_integrated_model_dt4.cpp --output-dir verification/recheck_dt4
```

The same command against `baseline/source/zero_mean_slack_integrated_model.cpp` should return exit code **1**, showing the expected failure. Corrected tests return **0**. A compiler failure has its own nonzero exit code and is recorded separately.

`run_graph_invariants.py` compiles `graph_invariants.cpp` against the supplied source path by renaming the source's `main`; the original source file is included unchanged. Compilation and execution receipts record the exact hashes, command, output, exit code, and source-preservation result. The harness initializes small deterministic landscapes; it does not run the model's stochastic ensembles.

## Files and scope

- `GRAPH_INVARIANT_VERIFICATION.json`: consolidated result and all three source hashes.
- `original/`: failing archived-source negative-control receipt and output.
- `corrected_zero_mean_slack_integrated_model*/`: corrected variant receipts and outputs.
- `graph_invariants.cpp`, `run_graph_invariants.py`: portable test sources.

This verifies the repaired graph-state invariants. The completed corrected runs and their effects on the 150-pair outcomes and plotted trajectories are reported separately in `../report/ZERO_MEAN_SLACK_RERUN_REPORT.md`. The invariant tests alone do not determine the direction or size of those scientific changes.
