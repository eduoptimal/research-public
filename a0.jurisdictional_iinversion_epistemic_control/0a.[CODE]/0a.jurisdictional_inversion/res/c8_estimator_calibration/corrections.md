# Corrections and amendments — c8_estimator_calibration

## v1 (archived as `*_run1_weak_confound.*`)

- **Design:** 4 strata with `probs=[.4,.3,.2,.1]`, `p_y=[.2,.5,.8,.65]`,
  `p_sigma=[.75,.3,.25,.8]`, `N=32` primary.
- **Outcome:** C8's own endpoints passed — conditional null rejection rate
  `0.0083`, conditional `q=1` power `0.9750`. The auxiliary negative-control
  criterion failed: naive unconditional rejection at the confounded null was
  `0.0250` (< .50).
- **Why:** the chosen stratum distributions induce only `0.0183` bits of
  population naive MI; the confounded-null comparator was too weak to be a
  meaningful negative control. This does not weaken the conditional estimator's
  size/power result.
- **Disposition:** v1 script, text, CSV, and JSON are retained verbatim under
  `*_run1_weak_confound.*`; no v1 output was deleted or overwritten.

## v2 (current canonical run)

- **Amendment:** stronger stratum separation (`p_y=[.1,.9,.08,.92]`,
  `p_sigma=[.9,.1,.92,.08]`, equiprobable strata), `N` grid `[32,64,128]`, and
  primary size/power at `N=64`. Population naive MI is now `0.3571` bits; this
  is a meaningful negative control.
- **Result:** all primary criteria passed — conditional null rejection `0.0000`
  (≤ .03), naive null rejection `1.0000` (≥ .50), conditional `q=1` power
  `0.9667` (≥ .80). Verdict: `CALIBRATED (SYNTHETIC-PILOT)`.
- **Scope:** synthetic calibration only; no real-world or deployment claim.
- **Note on conservative size (`0.0000`):** the Phipson–Smyth Monte Carlo
  p-value `(1 + #≥obs)/(N_PERM+1)` is valid; with `N_PERM=400` the minimum
  p-value is `1/401 ≈ .0025` and discrete tie mass in ~16-event strata makes
  the test conservative at `N=64`. This does not threaten Type-I control;
  power at `q=1` remains `0.9667`.
