# Analysis portability and regeneration notes

- Root is now derived from the script or explicit `--root`; no `/mnt/data` dependency remains.
- The source-backed current assumptions registry is rebuilt locally. The inherited old registry is preserved read-only under `baseline/analysis`, rather than duplicated or misrepresented as current configuration.
- Original numerical classifiers and bootstrap definitions/seeds are retained; empty selected subsets return undefined estimates instead of crashing or fabricating values.
- All 780 scientific pairs are summarized before/after using identical replicate IDs. Corrected trajectory means/bands and endpoint summaries are cross-checked; source trajectory printing has six significant digits.
- Offset and scenario-ratio builders, absent from the original archived script, are now explicit. Plots have neutral titles, labels and line/marker cues; manuscript means are distinguished from generic archive medians.
- The old hard-coded backward-compatibility PASS is replaced by measured static repair deltas. Graph-regression identity, deterministic replay, matched symmetry and complete output checks are measured. Scientific outcome patterns are reported rather than turned into required PASS gates.
- This script does not edit model sources, rerun simulations, mutate the frozen baseline or update a remote deposit.
