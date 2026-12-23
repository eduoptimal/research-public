# Preregistration — c11_causal_capture_audit

**Claim:** C11 — synthetic causal capture identification via randomized audit
and anytime-valid e-process.
**Experiment class:** Synthetic causal audit calibration (`SYNTHETIC-PILOT`).
**Owner:** `exp/c11_causal_capture_audit/c11_causal_capture_audit.py`.

## Design

- 200 seeds; 400 randomized paired audit trials/seed; 2000 observational
  samples/seed; e-process `α=0.05` with λ mixture `{0.1,0.2,0.4,0.6,0.8}`.
- Scenarios: `H0_null` (Δ=0), `H1_visible` (Δ=0.90), `H1_covert` (hidden
  framing `u` drives signer; logged `y` independent, Δ=0.90), `H1_partial`
  (Δ=0.60), `H0_confounded` (signer depends on `w`, `y` depends on `w`, Δ=0).
- Causal audit: paired low bundle `(y,u)=(0,0)` vs high `(1,1)` at same `w`;
  estimator = mean paired difference. Observational proxy: conditional MI
  `I(σ;y | w)` (and naive unconditional MI as comparator).
- e-process: mixture betting martingale on signs of nonzero paired differences
  under sharp null Δ=0; reject if max wealth ≥ 1/α, checked after every pair
  (anytime stopping by Ville's inequality). Composite tolerance `ε_tol>0` is
  not tested here; the sharp-null result only calibrates the ε_tol=0 case.

## Primary endpoints / falsification

Null rejection ≤ `0.075` for both H0 scenarios; power ≥ `0.90` for
`H1_visible`/`H1_covert`; |audit bias| ≤ `0.03`; covert CMI proxy ≤ `0.02` bits
while visible CMI ≥ `0.20` bits. Refuted by null inflation, power loss, audit
bias, or covert-channel miss being detected by the proxy.
