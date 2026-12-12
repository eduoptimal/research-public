# Paper 70 — Lean 4 distribution (six final modules)

All six modules compile with `leanprover/lean4:v4.36.0` + Mathlib, zero `sorry`, no custom axioms.

| Module | Manuscript result |
| --- | --- |
| `Theorem3_1.lean` | Theorem 3.1 (Gram/determinant, structural facts, direct-sum decomposition) |
| `Theorem3_2.lean` | Theorem 3.2 (support, palindromic, Hilbert) |
| `Theorem4_1.lean` | Theorem 4.1 (`U_iter`, finrank, complementarity, containment) |
| `Lemmas2_1_to_2_3.lean` | Lemmas 2.1–2.3 |
| `Lemma6_2.lean` | Lemma 6.2(1)–(3) |
| `Theorem7_1.lean` | Theorem 7.1 (OR-Hankel, algebraic immunity, fan-in bound) |

## Verify

```bash
cd 70.
python3 lean/verify.py              # file + 179 declaration hashes + logs
python3 lean/verify.py --compile    # recompile all six modules
shasum -a 256 -c SHA256SUMS
```

`manifest.json` records file hashes, toolchain/Mathlib revision, and per-declaration `statement_sha256`
(input), `proof_sha256` (output), `declaration_sha256`. `THEOREM_HASHES.txt` is the human-readable table.
