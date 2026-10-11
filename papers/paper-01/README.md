# Paper 1

**Title:** Energetic-Demographic Thresholds for Collective Intelligence: Cumulative Culture, Durable Specialization, and a Neanderthal Application
**Author:** Peter Belter
**Current manuscript:** v2.91, with S1-corrected working derivative (2026-10-11)
**Central model:** EDTM v1.5.3 (archive on Drive, not yet in repo, see below)
**Status:** submitted (in journal review; Reviewer 1 response in preparation)

## Components

| Component | Location | Notes |
| --------- | -------- | ----- |
| Central EDTM (Energetic-Demographic Threshold Model) | `EDTM_V1_5_3.zip` on Google Drive | 268 MB; unchanged by the S1 repair |
| S1 camp-network repair (2026-10-11) | [`reproducibility/S1_CAMP_NETWORK_REPAIR_2026-10-11/`](reproducibility/S1_CAMP_NETWORK_REPAIR_2026-10-11/README.md) | Corrected C++ camp-scale model, reruns, analysis, S1-corrected v2.91 TeX/PDF, Reviewer 1 response source, audits |

The S1 package is committed unchanged. Verify it with
`cd reproducibility/S1_CAMP_NETWORK_REPAIR_2026-10-11 && sha256sum -c SHA256SUMS.txt`.
It is not a Zenodo deposit and not the complete journal review package.

## S1 repair summary (2026-10-11)

The fix removes an erroneous `near[i]=0` in `Pop::remove`, which cleared surviving-neighbor contributions when a camp was removed. It is applied to all three time-step variants (500/250/100 yr), and all 16 affected scenarios were rerun with their original parameters and IDs. The main 150-pair contrast holds: lower-cost endpoint retention changes from 67 to 68, and higher-cost endpoints are unchanged. The 100-year-step sensitivity lower-cost mean population falls from 128,462 to 109,510. See the package's `audit/S1_REPAIR_CLOSEOUT.md` and `report/ZERO_MEAN_SLACK_RERUN_REPORT.md`.

## Open items from the 11 October v2.91 manuscript audit

S1 is closed. The following remain **pending** and must not be relabeled as repaired on the strength of S1:

- [ ] Hospital-threshold finding
- [ ] Citation / method-attribution findings
- [ ] Notation findings
- [ ] Chart-marker findings
- [ ] Prose findings
- [ ] Regenerate formatted response-letter PDF/DOCX and the submission-comparison DOCX
- [ ] Full review-package build and final-package integrity check

## Earlier materials (Google Drive)

- Simulation reproducibility archives v1.2 (Zenodo-ready) and v1.4, 2026-08-18
- Reviewer candidate pool sheets (2026-08-23 / 2026-08-29)

## Version history

| Version | Date | Status | Notes |
| ------- | ---- | ------ | ----- |
| v2.91 S1-corrected | 2026-10-11 | draft | Table 24, Figure 13 and source-availability statements updated; text changes on PDF pages 85, 86, 92 |

## Parked for next reopen

_None recorded._

## Depends on

None (first paper in the program).
