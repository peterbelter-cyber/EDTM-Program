# Build the S1-corrected manuscript

This is the targeted S1 repair of manuscript v2.91. The source and all fourteen referenced figure assets are included. References are embedded in the TeX source; no separate bibliography database is required.

From this directory, with a complete TeX Live installation:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error PAPER1_V2_91_S1_CORRECTED.tex
```

The source uses the `newtx` fonts, the TeX Gyre fonts, and `binhex.tex` from `kastrup`, in addition to its declared LaTeX packages. Minimal TeX installations may need these installed before compilation. The distributed PDF was built with pdfTeX 1.40.25; its build log is included at `../logs/MANUSCRIPT_BUILD.log`.

To rebuild the corrected Figure 13 first, run the following from the package root:

```bash
python3 manuscript_assets/build_figure13_corrected.py --root . --out manuscript_assets
cp manuscript_assets/FIGURE_13_S1_CORRECTED_2026-10-11.pdf manuscript/figures/
```

Then build the manuscript with the command above. Figure 13 uses the corrected 150-pair outcome counts and the first 30 paired trajectories. The two sample sizes have different purposes and are explicitly distinguished in its caption.

The included PDF has 100 pages. The S1 repair changes text on pages 85, 86 and 92; the other 97 pages retain the original v2.91 text. This package does not certify or repair the other findings of the full manuscript audit.
