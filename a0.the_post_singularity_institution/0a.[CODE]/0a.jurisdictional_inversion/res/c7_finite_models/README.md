# c7_finite_models

Analytic finite-model verification of claim C7 (Axioms 1–4 consistency,
non-vacuity, and mode separation).

- Experiment: `exp/c7_finite_models/c7_finite_models.py`
- Result: `c7_finite_models.txt` (plain-text run report)
- Assets: `c7_finite_models.csv` (verification matrix),
  `c7_finite_models.json` (full per-model data, exact permutation arithmetic,
  admission-state check, assertions)
- Preregistration: `preregistration.md`

Run with:

```sh
python3 exp/c7_finite_models/c7_finite_models.py
```

Verdict: **PROVEN (analytic — finite model witness)**. `M1` contained, `M2` de
jure capture at `t*=2`, `M3` de facto capture at `t*=4` (exact permutation
threshold `tau_cap = 0.456436 bits`), `M4` transient defect at `t=4`.
