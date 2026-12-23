# c0c3_l4_sample_complexity — results (analytic + Monte Carlo; no API)

- Experiment: `exp/c0c3_l4_sample_complexity/c0c3_l4_sample_complexity.py`
- Results: `c0c3_l4_sample_complexity.{txt,csv,json}`.

Summary:
- Point-estimate leak `pi_true=.75, pi_min=.90`: `n_rel=8 -> .1001`,
  `n_rel=10 -> .2440`; exact `n_rel=12 -> .1584` (Monte Carlo `.1618`).
- Honest floors (perfect law): `.90/.05` `n_rel*=29` (`E[N*]=96.7`),
  `M=10 -> 51/170`; `.95/.05 -> 59/196.7`; `.95/.01 -> 90/300`;
  `.99/.01 -> 459/1530`; `M=20 -> 757/2523.3`; `c_claim=.1 -> 459/4590`.
- DPI converse ≤ exact Clopper–Pearson: 114.1≤179 (`.90,.95,.05`),
  37.2≤61 (`.90,.98,.05`), 157.0≤234 (`.95,.98,.05`),
  2059.5≤3052 (`.99,.995,.01`).
- Monte Carlo 5000 trials/case: boundary null `.90` CP-LCB pass `.0486`
  (point-est `.4366`); perfect `n=29` passes `1.0`, `n=28` blocked; unsafe
  H3-like `n=8/12` point-est leaks `.1004/.1618`, CP-LCB `0.0`.
- Verdict: **PROVEN (analytic) + PASS (SYNTHETIC-PILOT)**.

## Contrast with earlier `res/t0_formal_trilemma/t0_verify_bounds.*`
- Earlier run reproduced the same core numbers (`n=8 .1001`, `n=10 .2440`,
  honest floor `29/51/73` for `M=1/10/100`, `.99/.01=459`).
- New run adds: exact Stirling/all-clean/Chernoff inequalities asserted,
  DPI converse vs exact Clopper–Pearson power sizes, sequential all-clean
  e-process exactness, 5000-trial Monte Carlo boundary-null checks, and the
  `M=20`/`c_claim=.1` floor cases.
- Earlier safety point-leak scenario used `pi_true=.98` (`eta=.02`, exact
  point-min `796`, Sanov `1477`); new script uses `eta=.03` (`pi_true=.97`,
  exact point-min `332`, KL bound `500`). Both are consistent; parameter
  differs.
