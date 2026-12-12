# Admission Calculus — Public Release

This is the public release repository of **The Admission Calculus**, a larger
research program that remains private. Only a subset of results is released here
for public inspection and reproduction; the full corpus (Papers 1–70 and the
program map) is not included.

The released item is **Paper 70**, *Unconditional Superpolynomial Lower Bounds
for AC⁰[2]-Frege at Unrestricted Depth*, together with its manuscript, Lean 4
formalization, and computational validation suites.

---

## Description

Paper 70 settles several regimes of the long-open question of whether
constant-depth Frege proofs with parity connectives admit superpolynomial
refutations, unconditionally removing the usual algebraic semi-regularity and
Frøberg-type hypotheses. It covers unrestricted Depth-3, every Depth `d ≥ 4`
with a parity layer, Depth-3.5 up to bottom fan-in `Θ(log |Q|)`, and
`Res(PC_r/F₂)` up to `r = Θ((log |Q|)²)`.

The verified core is the exact-arithmetic and Lean-formalized part of the
bundle: every theorem backed by a passing suite or a zero-`sorry` module is
machine-checked. Asymptotic clauses and probabilistic estimates that are proved
in the manuscript but not formalized are listed explicitly in the bundle's
`README.md`.

---

## File map

| Path | Contents |
| --- | --- |
| `README.md` | This file |
| `LICENSE` | CC BY 4.0 |
| `70.ac02_frege_unconditional_superpolinomial/README.md` | Paper bundle guide: requirements, verification steps, scope, provenance |
| `70.ac02_frege_unconditional_superpolinomial/index.md` | Build status, verification status, Lean coverage table |
| `70.ac02_frege_unconditional_superpolinomial/paper.md` | Manuscript source |
| `70.ac02_frege_unconditional_superpolinomial/paper70_*.tex` / `.pdf` | LaTeX source and compiled PDF |
| `70.ac02_frege_unconditional_superpolinomial/neurips_2025.sty` | NeurIPS style file |
| `70.ac02_frege_unconditional_superpolinomial/build_paper.py` | One-command PDF rebuild |
| `70.ac02_frege_unconditional_superpolinomial/lean.md` | Formalization index and theorem-status table |
| `70.ac02_frege_unconditional_superpolinomial/lean/*.lean` | Six Lean 4 modules (full-strength exact theorems) |
| `70.ac02_frege_unconditional_superpolinomial/lean/verify.py` | Lean distribution verifier (files, 179 declaration hashes, recompile) |
| `70.ac02_frege_unconditional_superpolinomial/lean/manifest.json`, `THEOREM_HASHES.txt` | Toolchain, Mathlib revision, file and declaration hashes |
| `70.ac02_frege_unconditional_superpolinomial/validate.py` | Five-suite computational validation (Python stdlib only) |
| `70.ac02_frege_unconditional_superpolinomial/python/` | Python replication distribution, its verifier, and hash ledger |
| `70.ac02_frege_unconditional_superpolinomial/SHA256SUMS` | Bundle checksums |

Start with the bundle guide at
[`70.ac02_frege_unconditional_superpolinomial/README.md`](70.ac02_frege_unconditional_superpolinomial/README.md).

---

## Citation

> E. P. Denadai, *The Admission Calculus* (public release), 2026.
> Paper 70: *Unconditional Superpolynomial Lower Bounds for AC⁰[2]-Frege at
> Unrestricted Depth*, `70.ac02_frege_unconditional_superpolinomial/`.
> DOI: [10.5281/zenodo.25133713](https://doi.org/10.5281/zenodo.25133713)

Corrections and refutations are welcome.
