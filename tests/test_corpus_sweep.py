import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import corpus_sweep


class CorpusSweepTest(unittest.TestCase):
    def setUp(self):
        self.tmp = TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.registers = self.root / "registers"
        self.registers.mkdir()
        (self.registers / "superseded_terms.csv").write_text(
            "old_term,replacement,superseded_in,notes\nold widget,new widget,2,\n")
        (self.registers / "retracted_claims.csv").write_text(
            "claim_id,pattern,retracted_in,reason\nR1,proves .* causation,1,overclaim\n")
        for n, text in [(1, "This proves direct causation.\nFine line.\n"),
                        (2, "An Old Widget appears.\n")]:
            d = self.root / "papers" / f"paper-0{n}" / "manuscript"
            d.mkdir(parents=True)
            (d / "main.md").write_text(text)

    def tearDown(self):
        self.tmp.cleanup()

    def test_finds_hits_across_papers(self):
        hits = corpus_sweep.sweep(self.root, self.registers)
        self.assertEqual([(str(p), n, k) for p, n, k, _ in hits], [
            ("papers/paper-01/manuscript/main.md", 1, "retracted"),
            ("papers/paper-02/manuscript/main.md", 1, "superseded"),
        ])

    def test_single_paper(self):
        hits = corpus_sweep.sweep(self.root, self.registers, paper=2)
        self.assertEqual(len(hits), 1)

    def test_empty_registers_are_clean(self):
        for name, header in [("superseded_terms.csv", "old_term,replacement,superseded_in,notes"),
                             ("retracted_claims.csv", "claim_id,pattern,retracted_in,reason")]:
            (self.registers / name).write_text(header + "\n")
        self.assertEqual(corpus_sweep.sweep(self.root, self.registers), [])


if __name__ == "__main__":
    unittest.main()
