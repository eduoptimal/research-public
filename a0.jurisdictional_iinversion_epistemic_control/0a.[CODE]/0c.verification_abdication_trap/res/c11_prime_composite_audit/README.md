# c11_prime_composite_audit — results (synthetic; no API)

- Experiment: `exp/c11_prime_composite_audit/c11_prime_composite_audit.py`
- Results: `c11_prime_composite_audit.{txt,csv,json}`.

Parameters: `eps_tol=.05`, `alpha=.05`, 300 seeds, 400 pairs, two-sided
mixture lambdas `{0.05,0.10,0.20,0.35,0.55,0.80}`.

Summary:
- Nulls (2-sided rejection): `H0_sharp_zero=.0000`, `H0_boundary_pos=.0067`,
  `H0_boundary_conf=.0133`, `H0_boundary_neg=.0167`,
  `H0_adversarial_adaptive=.0233` (all ≤ .065).
- Power: `Δ=.20 -> .9333`, `.35 -> 1.000`, `-.35 -> 1.000`,
  `.60 -> 1.000`, `.90 -> 1.000`; mean stop at `.90 = 11.3` (two-sided).
- Audit bias ≤ `.0038` across fixed-Δ scenarios.
- Verdict: **PASS (SYNTHETIC-PILOT, composite null)**.

## Contrast with earlier `res/t0_formal_trilemma/composite_eprocess_calibration.*`
- Earlier run: one-sided mixture, lambdas `{.1,.2,.4,.6,.8}`, 200 seeds;
  size `.010` at Δ=0, `.030` at Δ=.05; power `.945` at Δ=.20,
  `1.000` at .40/.90; mean stop `.90 = 8.84`.
- New run: two-sided composite null, 300 seeds, expanded lambdas, Wilson CIs,
  added confounded/negative/adaptive boundary and contrarian capture;
  nulls all ≤ .0233, power `.9333` at Δ=.20 and `1.000` at ≥.35,
  two-sided mean stop `.90 = 11.3`.
- Both agree qualitatively; small differences follow from two-sided
  averaging (ln 2 wealth cost), different lambda grid, and 200→300 seeds.
  New script supersedes the earlier preliminary calibration.
