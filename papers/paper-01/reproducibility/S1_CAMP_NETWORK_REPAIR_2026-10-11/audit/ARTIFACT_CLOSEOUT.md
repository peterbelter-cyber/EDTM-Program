# S1 manuscript and figure artifact closeout — 11 October 2026

**PASS for the targeted S1 artifacts.** This complements the separate scientific and communication verdicts in `S1_REPAIR_CLOSEOUT.md`; it is not a full-manuscript audit verdict.

## Checks completed

- The corrected manuscript compiles successfully to 100 pages. The final LaTeX log contains no warnings, overfull boxes, missing characters or unresolved references.
- Table 24 uses the corrected 150-pair results: lower-cost endpoint retention is 68/150 (45.3%), mean endpoint population is 144,549 and median is 71,612. The higher-cost values remain unchanged.
- Figure 13's stage counts agree with the raw data. Its trajectory panel uses the first 30 stochastic pairs, as the caption states; those trajectories agree with their overlapping endpoint rows in the full ensemble.
- The vector PDF used by the manuscript is byte-identical to the audited Figure 13 asset. Its numerical and visual receipts are in `manuscript_assets/`.
- The changed PDF pages, 85, 86 and 92, were rendered and visually inspected. The table, figure, labels, captions, source-availability statements and page flow are legible and free of clipping or overlap. Figure 13 also passed a separate color and greyscale reading-size inspection.
- Whitespace-normalized text comparison identifies changes on only those three pages; the other 97 pages retain the original manuscript text.
- The accompanying Reviewer 1 Markdown source changes the dependent endpoint count from 67 to 68. The exact source diff is included. Formatted letters and the submission-comparison DOCX were not rebuilt in this component repair.
- Availability wording distinguishes the published S1 archive from this accompanying corrected supplement. No claim is made that the correction has already been deposited.

`MANUSCRIPT_PDF_CHECKS.json` binds the reviewed TeX and PDF by SHA-256. `MANUSCRIPT_S1_REPAIR.diff` identifies all manuscript source edits. The package manifest covers the delivered files.

The S1 implementation defect and its affected quantitative results are now repaired and re-audited within this scope. Other findings from the full manuscript audit remain pending.
