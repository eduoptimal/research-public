# Paper 70 — Lean 4 full-strength formalization (final)

Canonical distribution of the six verified modules for Paper 70. Every file compiles with
`leanprover/lean4:v4.36.0` + Mathlib with **zero `sorry`** and no custom axioms.

## Modules

| File | Manuscript result | Status |
| --- | --- | --- |
| `lean/Theorem3_1.lean` | Theorem 3.1: self-dual disjointness `h`-basis, direct-sum decomposition `ℬ_m = V_{I'} ⊕ f·V_{I'}`, unconditional Gram/determinant identities, structural facts (`∅ ∈ I'`, downward closure, `|I'| = 2^{m−1}`) | **Full strength** |
| `lean/Theorem3_2.lean` | Theorem 3.2: support disjointness, palindromic identity `P_U + P_H = (1+z)^m`, multi-block quotient Hilbert formula | **Full strength** |
| `lean/Theorem4_1.lean` | Theorem 4.1: iterated tensor light basis `U_iter`, `1 ∈ U_iter`, exact finrank, complementarity `IsCompl U (h · U)`, sub-block Majority containment | **Full strength** |
| `lean/Lemmas2_1_to_2_3.lean` | Lemmas 2.1–2.3: tensor `h`-basis synthesis, beta-degree/lifted closure, idempotent kernel separation and rank–nullity bound | **Full strength** |
| `lean/Lemma6_2.lean` | Lemma 6.2(1)–(3): canonical decision-tree compilation `P_T = δ_CNF`, zero-error witness absorption and `⋀`-introduction closure, mixed Layer-2 degree bound | **Full strength** |
| `lean/Theorem7_1.lean` | Theorem 7.1: OR-Hankel Gram factorization, depth-3 raw-literal optimal algebraic immunity, top-fanin subadditivity bound | **Full strength** |

## Not formalized

The paper's asymptotic lower bounds (Theorems 4.4, 4.5, 5.4, 6.3, 7.1's asymptotic clauses) and the
probabilistic estimates (Lemmas 4.2, 5.1, 5.2) are proved in the manuscript and are **not** machine-checked.
No L4-registry asset covers this paper.

## Verification

`lean/manifest.json` records each file hash, toolchain, Mathlib commit, compile status, and per-declaration
statement/proof hashes. `lean/THEOREM_HASHES.txt` is the human-readable table. Reproduce with:

```bash
cd 70.
python3 lean/verify.py              # file + per-declaration hashes and logs
python3 lean/verify.py --compile    # additionally recompile all six modules
shasum -a 256 -c SHA256SUMS
```
