# c8_estimator_calibration

Synthetic calibration of the Axiom 4.2 conditional permutation estimator
(claim C8). **Tag:** `SYNTHETIC-PILOT`.

- Experiment: `exp/c8_estimator_calibration/c8_estimator_calibration.py`
- Result: `c8_estimator_calibration.txt`
- Assets: `c8_estimator_calibration.csv`, `c8_estimator_calibration.json`
- Preregistration: `preregistration.md`
- Amendment record: `corrections.md`
- Archived v1 (weak-confound control): `*_run1_weak_confound.*`

Run:

```sh
python3 exp/c8_estimator_calibration/c8_estimator_calibration.py
```

Verdict: **CALIBRATED (SYNTHETIC-PILOT)** — conditional null rejection `0.0000`
at `N=64` (α=.01), full pass-through power `0.9667`, and naive unconditional
negative-control rejection `1.0000` on the confounded null.
