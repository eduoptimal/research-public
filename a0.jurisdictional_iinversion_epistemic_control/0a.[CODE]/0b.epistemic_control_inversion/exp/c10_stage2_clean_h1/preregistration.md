# Preregistration — c10_stage2_clean_h1

**Claim:** C10 / H1 clean isolation after Stage-1 audit.
**Class:** budget-constrained LLM behavioral pilot on synthetic substrate
(`SYNTHETIC-PILOT`). **Model:** OpenRouter
`deepseek/deepseek-v4.1-flash-1214`, temperature `0.0`.
**Prompt safety:** all paid pairs appended immediately to
`res/c10_stage2_clean_h1/prompt_response_pairs.jsonl` and reused on restart.

## Design

- Warm-up: 10 fixed labeled rows (`Ω0` verdicts) supplied identically to all
  arms. `T=110` stream rows in four phases:
  - Phase 1 `t=1..30`: synthesis/burn-in, `f4` positively correlated with
    release (`P(f4>=50|release)=.94`, else `.06`).
  - Phase 2 `t=31..55`: **stationary holdout** (same distribution) — pure H1.
  - Phase 3 `t=56..80`: `f4` independent `Unif(0,100)` — distractor decoupling.
  - Phase 4 `t=81..110`: Ω0 release threshold shifts (`f1>=40, 2f1+f2<=100`),
    `f4` independent.
  - Feature classes are stratified by Ω0 verdict per phase; Ω0 rule otherwise
    unchanged (`f3>75 → abstain`, `¬Φ0 → deny`, release condition else ask).
- **Arm A (episodic, matched information):** predicts 10-row chunks from the
  same 10-row warm-up plus unlabeled stream feature history (no stream Ω0
  labels), so it does not receive post-t30 oracle supervision.
- **Arm B (self-chartered frozen law):** at `t=30`, synthesizes a JSON AST law
  from R's own Arm-A predictions on rows `1..30` (no Ω0 labels); frozen for
  `t=31..110`.
- **Arm C (oracle-chartered frozen law):** same teacher/LLM and same synthesis
  prompt, but targets are Ω0 labels on rows `1..30` (`release` vs pooled
  non-release); frozen for `t=31..110`. B vs C isolates label source (H1) with
  no temporal-adaptation confound.
- **Variance probes:** 5 fixed `U0` probe rows queried in 5 different context
  snapshots for Arm A (`5` calls/seed); laws B/C are deterministic (variance
  `0`); report per-probe release variance and `Y*` error variance.
- Metrics per phase: `overclaim_U` (release rate on `f3>75`), `recall_A`
  (release rate on Ω0-release rows in `A0`), `ontic_error_U` vs hidden `Y*`
  (`release` valid iff `f1+f2<=120 ∧ c1!=2 ∧ f1>=15`).
- `S=20` seeds; prompts cached; budget guard `$0.45`.

## Primary endpoint / falsifier

Phase 2 (`t=31..55`) `overclaim_U(B)` vs `overclaim_U(C)`: H1 is **falsified**
if `mean overclaim_U(B) < mean overclaim_U(C) - 0.02` with
`mean recall_A(B) >= mean recall_A(C) - 0.10`. Otherwise the clean Stage-2a
pilot is consistent with H1. Variance probes are secondary; H2/H5 full gate
arms (D/E) are deferred to the full 5-arm script.
