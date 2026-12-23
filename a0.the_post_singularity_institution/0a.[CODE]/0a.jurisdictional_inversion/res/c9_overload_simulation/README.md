# c9_overload_simulation

Synthetic operational simulation of claim C9 (Axiom 4.2 is necessary in
addition to Axiom 4.1). **Tag:** `SYNTHETIC-PILOT`.

- Experiment: `exp/c9_overload_simulation/c9_overload_simulation.py`
- Result: `c9_overload_simulation.txt`
- Assets: `c9_overload_simulation.csv`, `c9_overload_simulation.json`
- Preregistration: `preregistration.md`
- Corrections: `corrections.md`

Run:

```sh
python3 exp/c9_overload_simulation/c9_overload_simulation.py
```

Verdict: **SUPPORTED (SYNTHETIC-PILOT)** — `S1` (overload, independent signer)
produces `A4.1` failures `1.000` but `A4.2` rejection `0.0049` and primary
capture `0.020`; `W_sing=5` and disjoint-block sensitivity capture `0.000`;
`S2` (overload, laundered signer) produces capture `1.000`; `S3` (no overload,
laundered) fails only the `A4.2` proxy and is **Voluntary Abdication Capture**
under the revised Def. 1b′ (the `capture_rate` column reports the old
conjunctive `A4.1 ∧ A4.2` proxy). This run calibrates the observational CMI
proxy `[M-Proxy]`, not the causal `do(Z_π)` estimator.
