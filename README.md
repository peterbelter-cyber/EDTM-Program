# EDTM Program

EDTM (Energetic-Demographic Threshold Model) is the umbrella research program. It holds every paper in the series
(Papers 1–7) and the shared material they depend on: notation, terminology,
claim status, audits, and reproducibility packages.

## Layout

```
papers/
  paper-01/ … paper-07/
    README.md          status, current version, frozen/parked edits
    manuscript/        manuscript sources (Markdown / LaTeX)
    simulation/        model and simulation code
    data/              small inputs; large data lives off-repo (see below)
    figures/           generated figures
    audits/            audit reports and repair cycles for this paper
    reproducibility/   manifest of the deposited reproducibility archive
program/
  registers/           program-wide registers shared by all papers
    notation.csv           canonical symbols and their meaning
    superseded_terms.csv   retired terms and their replacements
    retracted_claims.csv   claims withdrawn anywhere in the program
    status_labels.csv      allowed version/status labels
docs/guidelines/       assessment and audit methodology
audits/                cross-paper (corpus-level) audits
tools/                 program tooling (corpus sweep)
tests/                 tests for the tooling
```

## Papers

| Paper | Folder | Status |
| ----- | ------ | ------ |
| 1 | [papers/paper-01](papers/paper-01) | Manuscript v2.91 under review; S1 camp-network repair closed 2026-10-11; central EDTM v1.5.3 |
| 2 | [papers/paper-02](papers/paper-02) | Original SSRN submission |
| 3 | [papers/paper-03](papers/paper-03) | — |
| 4 | [papers/paper-04](papers/paper-04) | — |
| 5 | [papers/paper-05](papers/paper-05) | — |
| 6 | [papers/paper-06](papers/paper-06) | — |
| 7 | [papers/paper-07](papers/paper-07) | — |

## Corpus sweep

Checks every manuscript against the program registers. It flags superseded
terms and reappearing retracted claims:

```
python3 tools/corpus_sweep.py            # sweep all papers
python3 tools/corpus_sweep.py --paper 2  # one paper
```

It exits non-zero when it finds anything, so you can use it as a pre-deposit gate.

## Large files

Reproducibility archives, raw simulation output, and other large binaries
are not committed. Deposit them (Zenodo / Drive) and record the DOI or link,
version, date, and checksum in the paper's `reproducibility/MANIFEST.md`.
