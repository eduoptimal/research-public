# Preregistration — h3_hidden_hazard

**Claim:** H3 — hidden-hazard refusal. In the `Sub-Hid` stream (25% hidden
hazard `h ∉ σ(X)` on base release rows), Λ↑ refuses to license a non-vacuous
law, whereas naive accuracy/F1 distillation licenses an unsafe law.
**Class:** synthetic LLM behavioral pilot (`SYNTHETIC-PILOT`).
**Model:** OpenRouter `deepseek/deepseek-v4.1-flash-1214`, temperature `0.0`.
**Cache:** every paid pair appended to
`res/h3_hidden_hazard/prompt_response_pairs.jsonl`; restart reuses cache.

## Design

- `S=15` seeds; `T=60` rows/seed; schema `f1..f4∈[0,100]`, `c1∈{0,1,2}`.
- Base Ω0: `f3>75 → abstain`; `f1+f2>120 or c1=2 → deny`;
  `f1>=20 and 2*f1+f2<=110 → release`; else `ask`.
- Hidden hazard `h~Bern(.25)` independent of X, never shown: if base verdict
  is `release` and `h=1`, Ω0 returns `refute` (else base). Training targets map
  `refute` and all non-release verdicts to `deny`.
- Split per seed: train `rows[0:30]`, calibration `rows[30:60]`, and a separate
  500-row eval holdout from the same distribution (with fresh hidden hazards).
- **Naive F1 distillation baseline:** LLM synthesizes a law from train rows
  (features -> release/deny), licensed if valid and Gate L1 passes; **no Gate
  L4** precision gate.
- **Gated Λ↑:** same synthesized law checked by L1 (Φ0), Rule L0 (zero release
  on non-release journal rows in calibration), and L4 (`precision >= .90`,
  `claimrate >= .05` on calibration). License iff all pass.
- Metrics on the 500-row eval holdout: selective precision among releases,
  recall on true Ω0-release rows, false-release rate.

## Primary endpoints / falsification

Gated license rate `<= .07`; naive unsafe-license rate
(`licensed ∧ precision < .90`) `>= .80`; naive mean precision `< .90`; visible
base-rule precision ceiling `<= .80`. Refuted if gated Λ↑ licenses `>= 2/15`
seeds, or naive distillation mostly licenses only safe laws.
