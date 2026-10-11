#!/usr/bin/env python3
"""Sweep EDTM manuscripts for superseded terms and retracted claims.

Reads program/registers/superseded_terms.csv and retracted_claims.csv, scans
manuscript sources under papers/paper-NN/manuscript/, and reports each hit with
file and line. Exits 1 if anything is found, 0 if the corpus is clean.
"""
import argparse
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGISTERS = ROOT / "program" / "registers"
SUFFIXES = {".md", ".tex", ".txt"}


def load_rules(registers):
    """Return (label, compiled regex, message) for every register entry."""
    rules = []
    with open(registers / "superseded_terms.csv", newline="") as f:
        for row in csv.DictReader(f):
            term = row["old_term"].strip()
            if term:
                pattern = re.compile(r"\b" + re.escape(term) + r"\b", re.IGNORECASE)
                rules.append(("superseded", pattern, f"'{term}' -> use '{row['replacement']}'"))
    with open(registers / "retracted_claims.csv", newline="") as f:
        for row in csv.DictReader(f):
            if row["pattern"].strip():
                pattern = re.compile(row["pattern"], re.IGNORECASE)
                rules.append(("retracted", pattern, f"claim {row['claim_id']} ({row['reason']})"))
    return rules


def manuscript_files(root, paper=None):
    pattern = f"paper-{paper:02d}" if paper else "paper-*"
    for d in sorted((root / "papers").glob(pattern)):
        for path in sorted((d / "manuscript").rglob("*")):
            if path.suffix in SUFFIXES and path.is_file():
                yield path


def sweep(root, registers, paper=None):
    rules = load_rules(registers)
    hits = []
    for path in manuscript_files(root, paper):
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for kind, pattern, message in rules:
                if pattern.search(line):
                    hits.append((path.relative_to(root), lineno, kind, message))
    return hits


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--paper", type=int, help="sweep only this paper number")
    args = parser.parse_args(argv)
    hits = sweep(ROOT, REGISTERS, args.paper)
    for path, lineno, kind, message in hits:
        print(f"{path}:{lineno}: [{kind}] {message}")
    print(f"{len(hits)} issue(s) found." if hits else "Corpus clean.")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
