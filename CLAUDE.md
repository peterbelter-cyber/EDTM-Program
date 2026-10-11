# EDTM Program: working conventions

EDTM is the umbrella program for Papers 1–7. Treat the papers as one corpus.
A change in one paper can require sweeping the others.

## Rules

- **Registers are the source of truth.** Notation, terminology, retracted
  claims and status labels live in `program/registers/`. When a repair changes
  any of them, update the register first, then run
  `python3 tools/corpus_sweep.py` and fix every hit across all papers.
- **Frozen versions stay frozen.** Each paper README records its frozen
  version and any parked edits. Never edit a frozen manuscript in place. Park
  the change in the paper README under "Parked for next reopen" with its
  placement, provenance and repairs.
- **No backward leakage.** An earlier paper must not depend on concepts first
  introduced in a later paper.
- **Status labels must be verified.** Use only labels listed in
  `program/registers/status_labels.csv`. Don't mark something final, deposited
  or frozen unless the artifact exists.
- **Large binaries stay off-repo.** Record them in `reproducibility/MANIFEST.md`.

## Reviews and audits

- Manuscript assessments follow `docs/guidelines/scientific_assessment.md`,
  including the anti-drift rule: record an issue, classify it, and finish the
  full evaluation before returning to it.
- Save audit outputs to `papers/paper-NN/audits/` (single paper) or `audits/`
  (cross-paper), named `YYYY-MM-DD_<scope>_<type>.md`.
