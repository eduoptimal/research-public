# Paper 70 — bundle index and verification status

**Paper.** *Unconditional Superpolynomial Lower Bounds for Unrestricted Depth-3 and Parity-Layer AC⁰[2]-Frege.*

**Bundle.**

| File | Role |
| --- | --- |
| `paper.md` | manuscript |
| `lean.md` | Lean 4 formalization index and theorem-status table |
| `lean/*.lean` | six final Lean modules |
| `validate.py` | five-suite computational validation (Python stdlib only) |
| `paper70_*.tex/.pdf` | LaTeX source and compiled manuscript |

---

## 1. Build status (2026-12-12)

| Build | Command | Result |
| --- | --- | --- |
| PDF | `python3 build_paper.py` (Pandoc → LaTeX → `pdflatex`, NeurIPS style) | compiled |
| Python | `python3 validate.py` | **all five suites passed** |
| Lean | six modules, `lake env lean` (`leanprover/lean4:v4.36.0` + Mathlib) | **6/6 exit 0, 0 errors, 0 `sorry`** |
| Distribution | `python3 lean/verify.py --compile` | **PASS** (files, 179 declaration hashes, logs, recompile) |

**Editorial standard.** Reviewed against `EDITORIAL_STANDARD.md`: neutral register, no prohibited anchors,
plain-text mathematical headings, one Verification paragraph with per-theorem status, no promotional vocabulary.

## 2. Full-strength Lean coverage

| Module | Manuscript result |
| --- | --- |
| `lean/Theorem3_1.lean` | Theorem 3.1: self-dual disjointness `h`-basis, Gram/determinant identities, structural facts, direct-sum decomposition `ℬ_m = V_{I'} ⊕ f·V_{I'}` |
| `lean/Theorem3_2.lean` | Theorem 3.2: support disjointness, palindromic identity, multi-block quotient Hilbert formula |
| `lean/Theorem4_1.lean` | Theorem 4.1: iterated tensor light basis `U_iter`, exact finrank, complementarity, sub-block Majority containment |
| `lean/Lemmas2_1_to_2_3.lean` | Lemmas 2.1–2.3: tensor `h`-basis synthesis, β-degree/lifted closure, idempotent kernel separation |
| `lean/Lemma6_2.lean` | Lemma 6.2(1)–(3): canonical decision-tree compilation, witness absorption, `⋀`-introduction closure, mixed Layer-2 degree |
| `lean/Theorem7_1.lean` | Theorem 7.1: OR-Hankel Gram factorization, exact algebraic immunity, top-fanin subadditivity |

Every module is quantified over the paper's full parameter range and contains no `sorry` or custom axiom.

## 3. Not formalized

Asymptotic clauses (Theorems 4.4, 4.5, 5.4, 6.3 and the size lower bounds of 7.1) and probabilistic estimates
(Lemmas 4.2, 5.1, 5.2) are proved in the manuscript but are **not** machine-checked. No L4-registry asset
covers this paper.

## 4. Distribution and third-party verification

| Artifact | Purpose |
| --- | --- |
| `lean/manifest.json` | file hashes, toolchain, Mathlib commit, compile status, per-declaration hashes |
| `lean/THEOREM_HASHES.txt` | human-readable 179-declaration hash table |
| `lean/compile.log`, `lean/extract.log`, `lean/verify.log` | build/verification records |
| `lean/verify.py` | independent verifier (hashes + optional recompile) |
| `python/manifest.json`, `python/THEOREM_HASHES.txt` | per-validation Python hashes |
| `SHA256SUMS` | checksums for the whole bundle |

```bash
cd 70.
python3 lean/verify.py --compile    # 6 modules, 179 declarations
python3 python/verify.py --full
shasum -a 256 -c SHA256SUMS
```
