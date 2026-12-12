# Paper 70 — Python distribution and third-party verification

Reproducible distribution of the five-suite computational validation (`../validate.py`), with
per-validation hashes of the *input* (function source) and *output* (captured stdout).

## Artifacts

| File | Meaning |
| --- | --- |
| `manifest.json` | Script hash, Python/platform, run result, log hashes, per-validation input/output hashes |
| `THEOREM_HASHES.txt` | Human-readable per-validation table |
| `run.log` | Full stdout of `python3 validate.py` |
| `run.meta.log` | Command, Python/platform, exit code, elapsed time, stderr hash |
| `harness.py` | Generates the run log, manifest and hash table |
| `verify.py` | Independent verifier (re-imports, re-runs each validation, optionally reruns the script) |
| `verify.log` | Last verifier run, including a full rerun |

Top-level `../SHA256SUMS` covers the whole paper bundle; `SHA256SUMS` here covers this directory.

## Hash semantics

- **input** — `source_sha256`: the full source text of each `def verify_*(...)` validation function.
- **output** — `output_sha256`: SHA-256 of the stdout emitted by that function when run in isolation.
- Hashes are SHA-256 over UTF-8/LF text with trailing blank lines removed from the source.

## Validation ↔ manuscript map

| Validation | Manuscript result |
| --- | --- |
| `verify_theorem_3_1_and_3_2` | Theorem 3.1 & 3.2: self-dual disjointness h-basis and palindrome law |
| `verify_theorem_3_2_quotient_hilbert` | Theorem 3.2(3): exact multi-block quotient Hilbert formula on `B_12` |
| `verify_theorem_4_1_iterated_basis` | Theorem 4.1: iterated tensor light basis `U_iter` on `B_9` |
| `verify_lemma_6_2_canonical_dt_witness` | Lemma 6.2: canonical decision-tree zero-error witness on `B_8` |
| `verify_theorem_7_1_and_depth3_raw_ai` | Theorem 7.1 & §7.2: OR-Hankel rank laws and depth-3 raw-literal optimal AI |

## Verify

```bash
cd 70.
python3 python/verify.py            # script hash + 5 input hashes + 5 output hashes + logs
python3 python/verify.py --full     # additionally rerun validate.py and compare stdout hash
shasum -a 256 -c python/SHA256SUMS
```

Expected: `PASS` with 5 validations hashed, full rerun exit 0 and stdout hash matching
`8030a90735c1ece26f9c507862d67f9be6488f683635a48ee98005b0912cb9f1`.

## Scope

These are finite computational checks of the exact algebraic/combinatorial claims exercised in the suite,
not proofs of the paper's asymptotic lower bounds. The Lean module in `../lean/` carries the machine-checked
algebraic core.
