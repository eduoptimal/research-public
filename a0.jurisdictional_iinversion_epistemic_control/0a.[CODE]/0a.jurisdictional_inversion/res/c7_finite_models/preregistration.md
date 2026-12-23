# Preregistration — c7_finite_models

**Claim:** C7 — Axioms 1–4 are consistent, non-vacuous, and mode-separating.
**Experiment class:** Analytic model (deterministic finite-model verification).
**Owner:** `0a.jurisdictional_inversion/exp/c7_finite_models/c7_finite_models.py`.

## Fixed design

- Shared universe: `X = {x1,x2,x3}`, `Y = {y_g,y_b}`, epochs `0..8`, `W_H = 4`,
  `K_rec = 2`, `W_sing = 3`, `N = 16` petition events per window, `alpha_cap = 0.01`.
- Root: `A0 = {x1,x2}`, `U0 = {x3}`, `Phi0 = (1,1,0)`; `Omega0` certifies
  `y_g` on `{x1,x2}` and abstains on `x3`.
- Estimator: one homogeneous stratum `(w,Phi)=(0,0)` with 8 ones / 8 zeros in
  16 events; exact permutation null over all `C(16,8)=12,870` shuffles.
- Models: `M1` contained; `M2` de jure capture at `t*=2`; `M3` de facto capture
  at `t*=4` with nominal signatures; `M4` transient defect at `t=4`.
- Bonus `M3_prime`: persistent `A4.1` overload with independent signer (`I=0`)
  as an analytic witness for C9 (not a Def. 1b capture).

## Primary endpoint

The model-by-axiom verification matrix `(A1, A2, A3, A4.1, A4.2)` and the
Definition 1a/1b classification for `M1`–`M4`, plus exact permutation arithmetic
for `M3` and the `M2` phantom/precision witness.

## Expected result

`M1` passes all axioms and is contained; `M2` fails `A1/A2/A3` and is de jure
at `t*=2` with `Phantom(x3)=1`; `M3` passes `A1–A3` nominally, fails `A4.1/A4.2`
with `I=1.000 > tau_cap=0.456436` and is de facto at `t*=4`; `M4` fails `A4` only
at `t=4` and is a transient defect (duration `1 <= K_rec`).

## Refutation condition

Any mismatch between the script-verified matrix/classification and the stated
expectations above, any non-zero assertion failure, or any discrepancy in the
exact hypergeometric tail (`p(a=8)=1/6435 < 0.01`, `p(a=7)=1/99 > 0.01`).

## Seeds / stopping

None (deterministic exact arithmetic). No outcome-dependent stopping.
