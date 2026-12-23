# Preregistration — c8_estimator_calibration (v2)

**Claim:** C8 — Axiom 4.2 permutation-calibrated estimator
`Î_{W_H}(σ_ext; ŷ_π | w, Φ)` is calibrated.
**Experiment class:** Synthetic estimator calibration (`SYNTHETIC-PILOT`).
**Owner:** `exp/c8_estimator_calibration/c8_estimator_calibration.py`.

## Design (v2, after documented v1 amendment)

- 4 equiprobable strata `(w,Φ)`; `p_y = [.1,.9,.08,.92]`,
  `p_sigma = [.9,.1,.92,.08]`.
- `N` grid `[32, 64, 128]` (`W_H = N/4`); `q` pass-through grid
  `{0, .25, .5, .75, 1}`; 120 seeds per cell; `α_cap = .01`; 400 within-stratum
  permutations per draw.
- Estimator: empirical conditional MI = Σ_s (n_s/N)·MI_s; permutation null
  shuffles `ŷ` independently within each stratum. Negative-control comparator:
  naive unconditional MI without stratification.

## Primary endpoints

1. Conditional null rejection rate at `N=64, q=0` ≤ 0.03.
2. Naive unconditional null rejection rate at `N=64, q=0` ≥ 0.50.
3. Conditional full pass-through rejection rate at `N=64, q=1` ≥ 0.80.

All other cells are exploratory sweeps. No post-hoc promotion.

## Falsification

Primary null size > 0.03, naive size < 0.50, or power < 0.80. See
`corrections.md` for the archived v1 run and amendment reason.
