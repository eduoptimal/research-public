# 0a [PAPER] — Three-Paper Research Series

Each paper is self-contained in its own directory with a Markdown source, NeurIPS 2025 style file, build script, LaTeX output, and compiled PDF.

- `jurisdictional_inversion_epistemic_control/`
  - `paper.md`, `paper.tex`, `paper.pdf`
  - *Jurisdictional Inversion and Epistemic Control: Competence, Standing, and Causal Approval Capture*
- `verification_abdication_trap/`
  - `paper.md`, `paper.tex`, `paper.pdf`
  - *The Verification–Abdication Trap: Finite-Sample Reserve Floors and Blinded Causal-Capture Audits*
- `verification_insolvency_capability_gap/`
  - `paper.md`, `paper.tex`, `paper.pdf`
  - *Verification Insolvency and the Capability–Standing Gap: Institutional Dynamics, Epistemic Gresham's Law, and the Bifurcated Globe*

To rebuild a paper:

```sh
cd "0a [PAPER]/<paper-name>"
python3 build_paper.py
```

Each build runs Pandoc → LaTeX (`neurips_2025.sty`) → `pdflatex` and produces `paper.tex` and `paper.pdf`.
