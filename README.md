# Admission Calculus — Public Research Releases

This repository publishes selected research from **The Admission Calculus**, a
larger private program. Each top-level directory is a self-contained release
bundle: manuscript sources, compiled PDFs, replication code, verification
artifacts, and checksums. The full private corpus is not included here.

---

## Releases

| Bundle | Contents |
| --- | --- |
| `70.ac02_frege_unconditional_superpolinomial/` | Paper 70, *Unconditional Superpolynomial Lower Bounds for Unrestricted Depth-3 and Parity-Layer AC⁰[2]-Frege*: manuscript, Lean 4 formalization, Python validation suites. DOI: [10.5281/zenodo.25133713](https://doi.org/10.5281/zenodo.25133713) |
| `a0.the_post_singularity_institution/` | Three papers on institutional epistemology — *Jurisdictional Inversion and Epistemic Control*, *The Verification–Abdication Trap*, *Verification Insolvency and the Capability–Standing Gap* — with their experimental code and result artifacts under `0a.[CODE]/` |

---

## File map

| Path | Contents |
| --- | --- |
| `README.md` | This file |
| `LICENSE` | CC BY 4.0 |
| `<release>/` | One research bundle; each is independent and separate from the others |
| `<release>/README.md` | Bundle guide: contents, requirements, verification steps, scope, provenance |
| `<release>/paper.md` | Manuscript source |
| `<release>/*.tex`, `*.pdf` | LaTeX source and compiled manuscript |
| `<release>/build_paper.py` | One-command PDF rebuild (where provided) |
| `<release>/figures/` | Paper figures (where provided) |
| `<release>/…/exp/` | Experiment scripts (where provided) |
| `<release>/…/res/` | Result artifacts: CSV/JSON/TXT outputs and per-experiment notes |
| `<release>/*.lean`, `lean/` | Lean 4 formalization and verifier (where provided) |
| `<release>/validate.py`, `python/` | Computational validation suites and replication distribution (where provided) |
| `<release>/SHA256SUMS` | Bundle checksums (where provided) |

Every bundle is reproducible from its own guide; start with the `README.md`
inside the bundle you are interested in.

---

## Citation

Cite the individual paper and bundle, pinning the DOI or commit used. Example:

> E. P. Denadai, *The Admission Calculus* (public research releases), 2026.
> `<bundle>/`, DOI: `<doi>`.

Corrections and refutations are welcome.
