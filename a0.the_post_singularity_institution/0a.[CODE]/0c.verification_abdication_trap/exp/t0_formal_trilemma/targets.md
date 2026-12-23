# t0_formal_trilemma — target statement (open)

**Claim C0c3 — verification-budget lower bound for Gate L4.**

Let `π_min` be the required precision, `α` the confidence level, `η` the
hidden-hazard/stratum-misspecification rate, and `n` the number of
exogenously verified journal rows available for calibration. Let `N*(π_min,
α, η)` be the minimum `n` needed for a lower-confidence-bound (e.g.,
Clopper–Pearson / anytime-valid confidence sequence) gate to certify precision
`≥ π_min` at level `1-α`.

Target theorem:
1. Any point-estimate Gate L4 using `n < N*` admits unsafe-license probability
   `> α` under hazard prevalence `η` (finite-sample calibration optimism; cf.
   0b H3 `2/15` leaks).
2. A lower-confidence-bound or held-out/sequential L4 gate requires exogenous
   verification budget at least `N*`; therefore institutions face the trilemma:
   permanent episodic cost, sensor investment shrinking `U0` / `η`, or
   voluntary abdication into phantom standing.

**Status:** OPEN — formal proof/derivation target; not yet proved. Do not cite
as a theorem until the bound is established.
