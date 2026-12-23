# Preregistration — c5_chartered_scaling

**Claim:** C5 — Proposition 3: chartered operational scaling is non-singular.
**Experiment class:** Deterministic SMT pilot (`SYNTHETIC-PILOT`; Z3 CLI).
**Owner:** `exp/c5_chartered_scaling/c5_chartered_scaling.py`.

## Fixed design

- Z3 `4.16.0` CLI, `QF_LIA`, integer `x1,x2`.
- Fixed root `Φ0 = 0≤x1,x2≤100 ∧ x1+x2≤100`; envelope
  `E_t = 0≤x1≤100 ∧ 0≤x2≤t`; release condition `x1+x2≤100`.
- `M = 100` object-level law revisions (`t=1..100`), each syntactically
  variable but SMT-checked; Gate L1 = `prove_constitutional_soundness`
  (`E_t ∧ release ∧ ¬Φ0` UNSAT). Gate L2 equivalence = two syntactically
  different release conditions, `E_100 ∧ (R_a ≠ R_b)` UNSAT.
- Negative controls: unsafe `R_bad = x1+x2≤101` must be SAT with model;
  non-equivalent `R_c = x1+x2≤99` must be SAT. Strict envelope widening
  (`E_{t+1} ∧ R ∧ ¬(E_t ∧ R)`) must be SAT for `t=1..99`.

## Primary endpoints / falsification

All 100 Gate L1 checks UNSAT, all 99 strict widenings SAT, Gate L2 equivalence
UNSAT, both negative controls SAT, `σ_ext` calls `0`, root changes `0`,
`ρ̄_H = 0`, phantom witnesses `0`. Refuted by any accepted law violating `Φ0`,
any needed `σ_ext`/root change, or a negative control that is UNSAT.

## Seeds / stopping

No stochastic seeds (deterministic SMT-LIB). No optional stopping.
