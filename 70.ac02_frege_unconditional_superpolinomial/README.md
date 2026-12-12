# Paper 70 — reproduction bundle

*Unconditional Superpolynomial Lower Bounds for Unrestricted Depth-3 and Parity-Layer AC⁰[2]-Frege.*

## Contents

- `paper.md` / `paper70_*.tex` / `paper70_*.pdf` — manuscript
- `lean.md` — formalization index and theorem-status table
- `lean/*.lean` — six Lean 4 modules (full-strength exact theorems)
- `validate.py`, `python/` — five-suite computational validation and its hash distribution
- `index.md` — build status, scope, verification instructions

## Requirements

- Lean toolchain `leanprover/lean4:v4.36.0` with Mathlib, inside the repository Lake project
  `3.complexity_avg_case/lean_mathlib` (the default; override with `--lake-dir`).
- Python 3 (standard library only) for `validate.py` and the Python distribution.
- Pandoc + XeLaTeX for rebuilding the PDF.

## Verify from scratch

```bash
cd 70.
python3 validate.py
python3 lean/verify.py --compile       # all six Lean modules
python3 python/verify.py --full
shasum -a 256 -c SHA256SUMS
python3 build_paper.py                 # optional PDF rebuild
```

## Provenance

Every Lean declaration is hashed (statement = input, proof = output) in `lean/THEOREM_HASHES.txt` (179
declarations); `lean/manifest.json` records file hashes, toolchain, Mathlib revision, and compile status.
Python validation hashes are in `python/THEOREM_HASHES.txt`.

## Scope

The exact theorems (3.1, 3.2, 4.1, Lemmas 2.1–2.3, Lemma 6.2, Theorem 7.1) are machine-checked at full
strength. Asymptotic size lower bounds (Theorems 4.4, 4.5, 5.4, 6.3 and asymptotic clauses of 7.1) and the
probabilistic estimates (Lemmas 4.2, 5.1, 5.2) are proved in the manuscript but are not formalized.

## Licensing / citation

Code, formal proofs, and manuscript are released under the repository license (CC BY 4.0, `LICENSE`). Cite as *Eduardo Perez Denadai, “Unconditional Superpolynomial Lower
Bounds for Depth-3 and Parity-Layer AC⁰[2]-Frege,” optimality.ai (2026)*. DOI: [10.5281/zenodo.25133713](https://doi.org/10.5281/zenodo.25133713).
