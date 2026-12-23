# t0_formal_trilemma — preliminary results (analytic + synthetic; no API)

> **Superseded/extended by** `res/c0c3_l4_sample_complexity/` (Theorem P3 full
> verification + Monte Carlo) and `res/c11_prime_composite_audit/` (two-sided
> composite-null e-process with negative/confounded/adversarial scenarios and
> Wilson CIs). These earlier outputs are retained for provenance; see
> `res/c0c3_l4_sample_complexity/README.md` and
> `res/c11_prime_composite_audit/README.md` for the contrast.

- `t0_verify_bounds.{txt,csv,json}` from `exp/t0_formal_trilemma/verify_bounds.py`.
- `composite_eprocess_calibration.{txt,csv,json}` from
  `exp/t0_formal_trilemma/composite_eprocess_calibration.py`.

## P3 / C0c3 numerical verification
- H3 point-estimate leak: `n_rel=8 -> P(hat pi >= .90) = 0.1001`; `n_rel=10 ->
  0.2440` (matches 0b H3 `2/15 = 0.133` calibration optimism).
- `pi_min=.90, alpha=.05, c_claim=.30`: exact point-estimate min `n_rel=18`;
  Sanov approx `42`; honest floor `n_rel*=29` (`M=1`), `51` (`M=10`), `73`
  (`M=100`), corresponding to `~97/170/244` held-out labeled petitions.
- `pi_min=.99, alpha=.01, c_claim=.30`: honest floor `n_rel*=459` (`M=1`),
  `688` (`M=10`), `917` (`M=100`), i.e. `~1530/2294/3057` held-out petitions.

## Composite-null e-process calibration (C0c5, eps_tol=.05)
- 200 seeds, 400 pairs, lambdas `{0.1,0.2,0.4,0.6,0.8}`, alpha=.05.
- Size: `0.010` at `Δ=0`, `0.030` at boundary `Δ=0.05`.
- Power: `0.160` at `Δ=0.10`, `0.945` at `Δ=0.20`, `1.000` at `Δ=0.40/0.90`.
- Mean stop when rejected: `8.84` pairs at `Δ=0.90`.
- Verdict: CALIBRATED (SYNTHETIC).
