# c5_chartered_scaling

Deterministic Z3 pilot for Proposition 3 / claim C5: object-level law revisions
inside a fixed root pass Gate L1 and Gate L2 with zero `σ_ext` calls and zero
root authority changes. **Tag:** `SYNTHETIC-PILOT`.

- Experiment: `exp/c5_chartered_scaling/c5_chartered_scaling.py`
- Result: `c5_chartered_scaling.txt`
- Assets: `c5_chartered_scaling.csv`, `c5_chartered_scaling.json`
- Preregistration: `preregistration.md`

Run:

```sh
python3 exp/c5_chartered_scaling/c5_chartered_scaling.py
```

Verdict: **PASS (SYNTHETIC-PILOT)** — `100/100` Gate L1 soundness UNSAT,
`99/99` strict widenings SAT, Gate L2 equivalence UNSAT, both negative controls
SAT (`R_bad` model `x1=100,x2=1`), `σ_ext=0`, root changes `0`, `ρ̄_H=0`.
