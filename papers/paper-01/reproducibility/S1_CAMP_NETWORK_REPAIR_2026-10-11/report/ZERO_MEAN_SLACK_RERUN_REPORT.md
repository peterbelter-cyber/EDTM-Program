# Corrected S1 camp-scale results after neighbor-cache repair

The repair removes `near[i]=0` from camp removal so that surviving neighboring camps continue to contribute to a vacant cell. The three executable variants differ only by this correction and its explanatory comment from their archived originals. Parameters, original replicate IDs, RNG seeds and numerical integration settings are unchanged. H-like denotes the lower-cost population; N-like denotes the higher-cost population. The independent graph-state regression and corrected deterministic replay are recorded in `verification/` and `audit/`.

## Executed evidence

The corrected scientific set contains 780 paired histories: 620 in the principal treatments/controls/time-step checks and 160 in the offset sweep. The 30 stochastic and 20 static trajectory pairs repeat subsets of their respective main ensembles. Stage classification is unchanged: support/invention have recorded generation>=0; endpoint retention means fishing operational coverage>0. Summary and bootstrap definitions retain the original settings.

## Central 150-pair comparison

| quantity | original | corrected | change |
| --- | --- | --- | --- |
| H_support | 145 | 145 | 0 |
| N_support | 0 | 0 | 0 |
| H_invention | 78 | 78 | 0 |
| N_invention | 0 | 0 | 0 |
| H_retention | 67 | 68 | 1 |
| N_retention | 0 | 0 | 0 |
| H_mean | 143,002.131 | 144,549.326 | 1,547.195 |
| N_mean | 10,663.084 | 10,663.084 | 0 |
| H_median | 71,041.164 | 71,611.553 | 570.389 |
| N_median | 10,632.403 | 10,632.403 | 0 |
| geometric_ratio | 9.671 | 9.762 | 0.090 |
| N_below_start | 150 | 150 | 0 |

All 150 higher-cost histories remain below the initial census of 19,988. The repaired central comparison retains a lower-cost advantage in all three stage counts; this is a result of the repaired synthetic implementation, not an empirical estimate.

The central paired population geometric-mean ratio is 9.762, with a 95% bootstrap interval of 8.672–10.981. The realized common dynamic N-like slack averages 0.00533% and is negative for 50.020% of modeled time. These are measured environmental diagnostics; zero ecological slack is not equated with zero net demographic growth.

## All original scientific scenarios, before and after

| Scenario | Pairs | H support/invention/retention (old → corrected) | H mean (old → corrected) | N mean (old → corrected) |
| --- | --- | --- | --- | --- |
| STATIC_ZERO | 100 | 93/50/44 → 93/51/43 | 136,493 → 135,475 | 10,584 → 10,584 |
| STOCH_1000 | 150 | 145/78/67 → 145/78/68 | 143,002 → 144,549 | 10,663 → 10,663 |
| STOCH_NOSW | 100 | 97/52/48 → 97/52/47 | 139,048 → 141,106 | 10,550 → 10,550 |
| STOCH_500 | 40 | 38/18/15 → 38/18/15 | 114,796 → 115,899 | 10,683 → 10,683 |
| STOCH_2500 | 40 | 36/16/14 → 36/16/15 | 128,494 → 129,192 | 10,633 → 10,633 |
| STOCH_NORESOURCE | 60 | 57/31/20 → 57/31/19 | 56,960 → 56,960 | 10,538 → 10,538 |
| STOCH_NODISCONT | 60 | 60/54/52 → 60/54/52 | 401,871 → 401,871 | 19,652 → 19,652 |
| STOCH_NOP | 20 | 19/10/7 → 19/10/8 | 122,152 → 122,857 | 122,152 → 122,857 |
| STOCH_DT10 | 30 | 30/10/9 → 30/10/9 | 105,066 → 104,691 | 9,990 → 9,990 |
| STOCH_DT4 | 20 | 19/7/5 → 19/7/5 | 128,462 → 109,510 | 10,918 → 10,918 |
| OFF005 | 30 | 30/19/19 → 30/19/19 | 181,510 → 183,243 | 11,143 → 11,143 |
| OFF010 | 30 | 30/19/19 → 30/20/20 | 252,724 → 256,327 | 12,206 → 12,206 |
| OFF015 | 30 | 30/29/28 → 30/29/28 | 334,249 → 338,758 | 14,167 → 14,167 |
| OFF020 | 30 | 30/29/28 → 30/29/28 | 374,581 → 382,034 | 16,983 → 16,983 |
| OFF025 | 20 | 20/20/20 → 20/19/19 | 401,529 → 389,299 | 20,337 → 20,337 |
| OFF030 | 20 | 20/20/20 → 20/20/20 | 430,192 → 426,156 | 24,860 → 24,861 |

Full per-field deltas, including reach, carriers, apprentices and structural losses, are in `REPAIR_FIELD_DELTAS.csv`. The central H-like mean changes by about 1.1%, whereas the 100-year macro-step diagnostic changes from 128,462 to 109,510 (about −14.8%); the correction does not leave every scenario quantitatively unchanged. Matched IDs support a direct implementation comparison; each downstream trajectory can change through feedback, so a local correction is not assumed to increase every endpoint.

## Branch distribution and matched switching comparison

| scenario | branch | runs | probability | H mean final | N mean final | geometric ratio |
| --- | --- | --- | --- | --- | --- | --- |
| Static zero slack | H-only takeoff | 51 | 0.510 | 217,053.384 | 11,262.654 | 15.188 |
| Static zero slack | Both take off | 0 | 0 | — | — | — |
| Static zero slack | Neither takes off | 49 | 0.490 | 50,567.114 | 9,878.647 | 5.094 |
| Static zero slack | N-only takeoff | 0 | 0 | — | — | — |
| Stochastic mean-zero slack, 1,000-year regimes | H-only takeoff | 78 | 0.520 | 228,369.877 | 11,299.903 | 16.969 |
| Stochastic mean-zero slack, 1,000-year regimes | Both take off | 0 | 0 | — | — | — |
| Stochastic mean-zero slack, 1,000-year regimes | Neither takes off | 72 | 0.480 | 53,743.729 | 9,973.197 | 5.362 |
| Stochastic mean-zero slack, 1,000-year regimes | N-only takeoff | 0 | 0 | — | — | — |

| comparison subset | runs | H population gain from switching mean | H gain ci low | H gain ci high | ratio of HN ratios |
| --- | --- | --- | --- | --- | --- |
| All matched runs | 100 | 1,175.561 | -6,914.842 | 8,075.040 | 1.009 |
| H invented in full model | 52 | 2,260.694 | -13,265.750 | 15,286.650 | 1.017 |
| H retained in both models | 45 | 3,343.823 | 243.459 | 6,904.285 | 1.009 |

The all-matched switching comparison uses 100 IDs. The retained-in-both subset is selected on post-treatment outcomes; its descriptive difference is not a within-branch causal decomposition. The direct full-portfolio capacity arithmetic is unchanged because it does not depend on camp-neighbor state; its separate CSV records the calculation.

## Regime and time-step sensitivity

| scenario | runs | H invention rate | N invention rate | geometric H N ratio |
| --- | --- | --- | --- | --- |
| Stochastic mean-zero slack, 1,000-year regimes | 150 | 0.520 | 0 | 9.762 |
| Stochastic mean-zero slack, 500-year regimes | 40 | 0.450 | 0 | 8.058 |
| Stochastic mean-zero slack, 2,500-year regimes | 40 | 0.400 | 0 | 8.619 |

| label | runs | H invention rate | N invention rate | geometric ratio | ratio ci low | ratio ci high |
| --- | --- | --- | --- | --- | --- | --- |
| 500-year macro step | 150 | 0.520 | 0 | 9.762 | 8.695 | 10.963 |
| 250-year macro step | 30 | 0.333 | 0 | 7.827 | 6.304 | 9.979 |
| 100-year macro step | 20 | 0.350 | 0 | 6.586 | 5.214 | 8.836 |

The central-result interval uses bootstrap seed 123 and the time-step intervals seed 882, both with 12,000 resamples; their small difference for the same central data is Monte Carlo variation. The integration-step comparisons preserve the original unequal sample sizes 150/30/20. The different sample sizes give these frequency and population estimates unequal precision; the observed time-step sensitivity does not establish numerical convergence. The supported interpretation is limited to the values printed here.

## Baseline-offset sensitivity

| mean baseline slack N | runs | N median final | N below start | H mean final | H invention |
| --- | --- | --- | --- | --- | --- |
| 0 | 150 | 10,632.403 | 1 | 144,549.326 | 0.520 |
| 0.005 | 30 | 11,072.561 | 1 | 183,243.346 | 0.633 |
| 0.010 | 30 | 12,069.183 | 1 | 256,327.316 | 0.667 |
| 0.015 | 30 | 14,078.183 | 1 | 338,757.564 | 0.967 |
| 0.020 | 30 | 17,146.775 | 0.800 | 382,033.501 | 0.967 |
| 0.025 | 20 | 20,589.423 | 0.400 | 389,299.088 | 0.950 |
| 0.030 | 20 | 25,087.286 | 0.200 | 426,156.092 | 1 |

The 0-offset row uses 150 pairs; positive settings use 20 or 30 as in the original archive. The corrected N-like median crosses the initial 19,988 between 2.0% and 2.5% baseline offset in this grid; this is a model-internal balance point.

## Trajectory subset

Figure summaries use the first 30 stochastic pairs. The last recorded H/N means are 141,839.207/10,840.159; these need not equal the full 150-pair means. Generic archive trajectories show medians; the manuscript replacement chart shows means with the same 10th–90th percentile bands, labeled explicitly. Representative replicate 17 is selected by the original rule (inventor closest to the within-subset median endpoint); it is an illustration, not another estimate.

## Validation and provenance

56/56 measured checks passed. Tests include all 16 complete replicate-ID sets, finite output, stage nesting, no-penalty symmetry, current-source graph-regression identity, deterministic replay, smoke equality and trajectory/endpoint agreement. The historical static comparison at ID 777 is recorded as before/after deltas, not falsely asserted to remain backward-compatible. Original outputs are frozen under `baseline/` and are not labeled as corrected results.

This correction does not change C10, its central 374/10 result, its climate ensembles or the other Python-based S1 diagnostic branches. The corrected camp-scale numbers are an unpublished correction candidate until a separate deposit is made; the existing v1.7 DOI identifies the original archive.
