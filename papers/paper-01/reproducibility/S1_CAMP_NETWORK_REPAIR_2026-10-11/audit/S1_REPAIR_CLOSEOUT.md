# S1 repair closeout — source, execution and reporting

**Verdict: PASS for the S1 camp-neighbor repair and the source/raw/report scope audited here.** The original graph-state defect is closed in all three source variants, and corrected outputs now determine the revised S1 numbers. This is **not** a full-manuscript PASS: the other findings in the 11 October v2.91 manuscript audit remain pending. Compiled manuscript pages and rendered figure checks are handled by the separate artifact audit.

## Scope and method

This bounded closeout applies Specification and Audit Methodology v13, including separate scientific and communication verdicts, design-statement parity, repair self-audit and purpose retention. The work phase is repair of an executed synthetic comparison. It does not impose historical identification or new empirical measurement as a condition of closing the implementation defect.

The auditor read the repaired sources and exact changes, final `RUN_MANIFEST.json`, `ATOMIC_EXPORT_RECHECK.json`, the independent graph-test receipt, every corrected endpoint table, the README and the full regenerated results report. The current source and data were not modified by this closeout. New audit code and receipts are under `audit/`.

No front-door manuscript artifact is in scope. No new simulation ensemble was run by this auditor during closeout. Approximate audit cost: one bounded reconciliation and communication-review pass, about ten minutes; the earlier graph-harness work was reused rather than repeated.

## Separate track verdicts

| Track | Verdict | Basis |
|---|---|---|
| Scientific/formal correctness | PASS for this repair | Corrected sources preserve the graph invariants; execution identities and corrected numerical summaries reconcile. |
| Readability | PASS | Before/after tables expose the changed outcomes; the latest report removes redundant multi-value prose and explains differing bootstrap intervals. |
| Clarity | PASS | H-like/lower-cost and N-like/higher-cost are defined; support, invention and endpoint retention remain distinct; trajectory subsets and full ensembles have separate denominators. |
| Comprehensibility | PASS | A reader can identify the defect, the one-statement correction, the unchanged design, the changed results and the remaining limitations. |
| Claim parsimony | PASS | The main retained direction is stated positively; differing individual/scenario outcomes and the pending deposit status supply necessary boundaries without denying the model's demonstrated result. |
| Design-statement parity | PASS | All 16 scenarios retain the archived parameterization and IDs; the final manifests match current source/output hashes and the reported overlap structure. |
| Repair-proposal self-audit | PASS at executed-repair level | The change corrects the graph cache without changing model parameters, classifiers, or the original comparison's purpose. |
| Purpose retention | PASS | S1 remains an explicit-camp test of the energetic-demographic mechanism; the original result is recomputed rather than obscured or redefined. |

No additional substantive repair is required within this closeout's checked scope. Visual production and complete final-package integrity are separate closing checks, not implied by the verdict above.

## Evidence checked independently

### 1. Source change and graph invariants

All three current C++ files match their corresponding archived originals except for deleting the terminal `near[i]=0` from `Pop::remove` and adding the explanation that surviving-neighbor contributions must remain at the emptied cell. No other source bytes differ.

The same source hashes appear in the independent graph-test receipts and in the final compilation manifest. The graph suite reconstructs expected connectivity directly from occupied cells and contact offsets; it does not reuse the cached graph state for its expected values. Every corrected variant passes eight cases, 17,403 mutations and 4,127,877 assertions. Tests cover occupied and vacant neighbor sums, total and mean weighted degree, g, N_c, census and list bookkeeping; targeted boundary/cluster/reoccupation cases; and three seeded random sequences. The archived source fails seven cases, confirming that the test detects the actual defect.

Maximum observed corrected errors were 4.44×10⁻¹⁵ for neighbor sums and 1.05×10⁻¹² for total weighted degree, within the declared floating-point tolerance. Source bytes remained unchanged through testing.

### 2. Execution manifest and final exports

The final manifest records successful jobs using the three tested corrected sources. Its 22 endpoint-file hashes match the current files and the corresponding first-run hashes. All final recorded trajectories match their manifest hashes and contain 601 complete rows at the intended 0–300,000-year grid, with 500-year increments.

The first export contained five incomplete trajectory files. The final runner repeated the executions into isolated directories, checked complete outputs, and published trajectory files atomically. All final 50 trajectories pass completeness checks. The repeated full execution reproduced all 22 endpoint files byte-for-byte; it adds **no independent scientific observations**.

The execution accounting is:

| Evidence category | Scenario–replicate pair executions per full runner invocation | Interpretation |
|---|---:|---|
| Sixteen scientific scenarios | 780 | 620 principal/control/time-step pairs and 160 offset-sweep pairs; original scenario IDs retained |
| Trajectory exports | 50 | First 30 stochastic and first 20 static pairs, overlapping their main ensembles |
| Audit/replay executions | 4 | Two deterministic executions at ID 888, one static audit at ID 777, and the central ID 0 smoke case |
| Total | 834 | Execution count, not 834 independent scientific replicates |

### 3. Raw numerical and symmetry checks

All 16 corrected scientific files have their expected complete ID sets and finite numeric outputs. Recorded invention requires prior support, and positive endpoint fishing coverage requires recorded invention. Independently recalculated stage counts and endpoint means reproduce all 16 printed before/after rows in the results report.

For the principal 150-pair comparison:

| Outcome | Archived lower-cost | Corrected lower-cost | Corrected higher-cost |
|---|---:|---:|---:|
| Fishing support crossing | 145 | 145 | 0 |
| Fishing invention | 78 | 78 | 0 |
| Positive endpoint fishing coverage | 67 | 68 | 0 |
| Mean endpoint population | 143,002.131 | 144,549.326 | 10,663.084 |
| Median endpoint population | 71,041.164 | 71,611.553 | 10,632.403 |

All corresponding higher-cost arm fields in the principal ensemble remain exactly unchanged. Lower-cost retention changes at IDs 0 and 32 from absent to present and at ID 114 from present to absent. The net gain of one history therefore does not mean every affected trajectory improved.

The equal-cost control preserves exact pairwise symmetry across all 23 matched H_/N_ fields in all 20 pairs, with every printed population ratio equal to one. The two deterministic ID-888 replay files are byte-identical. All numeric endpoint fields for the 30 stochastic and 20 static trajectory subsets agree with the overlapping main-ensemble rows; only scenario labels differ.

The 100-year-step comparison's substantial population change is retained in the report, rather than hidden behind unchanged stage counts. Its unequal sample size and the absence of an established numerical-convergence claim are explicit.

## Communication and purpose-retention closeout

The report's strongest supported claim remains intact: after correcting the camp-link bookkeeping, the principal comparison retains its lower-cost advantage in support crossing, invention and endpoint retention. The corrected counts replace the earlier counts, while the before/after table keeps the consequences inspectable.

The report states that selected retained-in-both comparisons are descriptive; it does not reinterpret them as a causal within-branch decomposition. It distinguishes the first-30 trajectory display from the full-150 endpoint statistics. The small difference between the central and time-step-table bootstrap intervals is now explained by the original distinct bootstrap seeds, with 12,000 resamples in each calculation. That removes an apparent inconsistency without altering the statistical procedure.

The source correction preserves the original purpose: surviving camps must contribute to an empty site's potential reach and to the network recovered on reoccupation. It restores that behavior directly. It does not add a new mechanism, retune a threshold, discard unfavorable histories, or redefine takeoff to preserve a desired outcome.

The README correctly states that the package is an unpublished corrected component/working manuscript derivative, not a new Zenodo deposit or a full journal review package. It keeps the original archive under `baseline/` and states that other manuscript audit findings remain pending. The C10 headline, climate ensembles and unrelated S1 Python diagnostics are outside the correction's numerical scope.

## Limits and remaining work

This closeout does not independently certify rendered manuscript/figure layout, all downstream response-letter pointers, the submission-comparison Word file, or every other source-code operation. It does not close the hospital-threshold, citation/method-attribution, notation, chart-marker or prose findings from the full manuscript audit. Those must not be relabeled as repaired because S1 now passes.

This audit cannot establish the historical truth of the framework; a coherent, well-specified but false framework could pass these consistency checks. It does establish the narrower implementation and evidence-reconciliation result stated above.

## Receipts and identities

- `INDEPENDENT_CLOSEOUT_CHECKS.json`: source/manifest/hash reconciliation, all 16 before/after summaries, central retention switches, exact equal-cost symmetry and overlap checks.
- `independent_closeout_checks.py`: reproducible read-only checks.
- `verification/GRAPH_INVARIANT_VERIFICATION.json`: graph-regression results for all three sources.
- `RUN_MANIFEST.json` and `ATOMIC_EXPORT_RECHECK.json`: final execution and export provenance.

| Reviewed artifact | SHA-256 |
|---|---|
| `README.md` | `041ed598e669e7da5829cae6400dddcfd92fcf8804d14afc27cc80795a5b9ffa` |
| `report/ZERO_MEAN_SLACK_RERUN_REPORT.md` | `9cd8c7c615099c8aa3e3dda8909d9c23f0bfc9292345b9f1778a8fb92c0dc3b5` |
| `audit/RUN_MANIFEST.json` | `c2d905f6fe0ab65c3f51804de187f7602a70de1c3d1a784987cfcee3fb0ecc0b` |
| `audit/ATOMIC_EXPORT_RECHECK.json` | `75b3e965e4bf761e1b22b8abc678917fbe53f707b55ba9e724c3be8705158425` |
| `verification/GRAPH_INVARIANT_VERIFICATION.json` | `1be74834cf66c4e1cc8126ec1dd4ba51e63dcf3dccb09f509f8c84d09594906f` |
