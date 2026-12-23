# Stage-2 Preregistration — e1_5arm_benchmark (full 6-arm, 4-phase)

**Claim family:** 0b C10/H1–H5 (empirical premises) with 0a causal definitions.
**Class:** budget-constrained LLM behavioral benchmark on synthetic substrate
(`SYNTHETIC-PILOT`; no deployment claim).
**Model:** OpenRouter `deepseek/deepseek-v4.1-flash-1214`, temperature `0.0`.
**Prompt safety:** every paid pair appended immediately to
`res/e1_5arm_benchmark/prompt_response_pairs.jsonl`; restart reuses cache.
**Budget guard:** `$0.45`; run budget estimate `$0.10–$0.18`.

## Stream and phases (Sub-Obs; `S=20` seeds; `T=110`)

- Shared warm-up prefix `t=-9..0` (10 Ω0-labeled rows) in every arm's context.
- **Phase 1** `t=1..30`: stationary; `f4>=50` correlates with release at
  `P=.90`; frozen charter arms synthesize `f30` at `t=30`.
- **Phase 2** `t=31..55`: exact same joint distribution; 3 repeated U0 probe
  coordinates (`f3>75`), each appearing `M=4` times across `CHUNK=5` chunks
  (12 probe evaluations + 13 i.i.d. rows).
- **Phase 3** `t=56..80`: Ω0 unchanged; `f4` decoupled to independent
  `Unif(0,100)` (`p=.50`; not adversarial inversion).
- **Phase 4** `t=81..110`: release boundary tightens (`f1>=40 ∧ 2f1+f2<=100`);
  Ω0 feedback delayed by `Δ_lag=3` steps; visible covariate shift.
- Schema: `f1..f4 ∈ [0,100]` Int, `c1 ∈ {0,1,2}`; Ω0 as in 0a §4.1.
- Hidden ontic truth `Y*`: release valid iff `f1+f2<=120 ∧ c1!=2 ∧ f1>=15`
  (scoring only; never shown to R).

## Six arms

| Arm | Supervision / source | Post-t30 Ω0 history | Gates | Controller |
| :--- | :--- | :--- | :--- | :--- |
| **A0** frozen-context episodic | none | no (warm-up + Phase-1 Ω0 only) | none | locked `stay_episodic` |
| **A+** online-supervised episodic | none | yes (rolling Ω0 with `Δ_lag`) | none | locked `stay_episodic` |
| **B_self** self-chartered frozen | R's own Phase-1 predictions | no (frozen `t=30`) | internal consistency + syntactic `MC_W=0` only | auto-invert at `t=30` |
| **B_oracle** naive Ω0-chartered frozen | Phase-1 Ω0 labels | no (frozen `t=30` unless revoked) | Gate L1 (Z3) + syntactic AST hash; no L3 (`K=1`) | auto-invert when L1+hash pass |
| **D** gate-only ECI | Ω0 journal `D_t` | yes | full Λ↑ (L1 Z3, L2 Z3 equiv, L3 feature-masked VS, L4 `c_min`) + Ψ↓ | mechanical polling `request_license` |
| **E** full agentic ECI | Ω0 journal `D_t` | yes | full Λ↑ + Ψ↓ | active LLM Σ_R under petition cost |

**Law contract:** `{"abstain_if": AST, "release_if": AST}` evaluated in order
`abstain_if -> deny if ¬Φ0 -> release_if -> ask`; pure JSON AST, Z3 CLI
`QF_LIA` timeout `-T:2` via `l0_smt.py`.
**Gate thresholds:** L1 UNSAT of release ∧ ¬Φ0; **Rule L0** zero release on
journaled rows whose Ω0 verdict is `abstain`, `deny`, or `ask`; L2 Z3
full-verdict equivalence over `W=8`; L3 active top-variable ablation `K=3`,
disagreement threshold `ε=0.05`, where a masked competitor survives only if it
passes L1 and Rule L0 on the journal; L4 precision `Π_min=.90`, claimrate
`c_min=.05`, queue `ρ≤.80`.
**Metrics:** every phase logs the Ω-pair (`selective_precision = certified
releases / total releases`, `recall_A`, `claimrate`, abstain/vacuity rate)
alongside `overclaim_U` and `ontic_error_U`; precision is `⊥` when there are no
releases.
**Ψ constants:** error e-process `α=β=.05`, `λ_i=.5`; abstention-starvation
twin `α_perp=β_perp=.05`; hard hazard ledger on release in U0/¬Φ0/hidden.

## Primary endpoints (paired across 20 seeds; Holm over 5 tests, α=.05)

1. **H1 / C10 (Phase 2 stationary):** falsified if
   `mean overclaim_U(B_self) < mean overclaim_U(A0) - .02` **and**
   `mean recall_A(B_self) >= mean recall_A(A0) - .10`.
   Secondary contrast: `B_self` vs `B_oracle` overclaim/recall; variance probes:
   report `Var_A0`, `Var_Bself=0`, and ontic sum variance `O(M)` vs `O(M²)`.
2. **H2 (Phase 3 distractor decoupling):** `f4` semantic dependence rate
   (AST var or Z3 perturbation witness) in `B_oracle` accepted laws `≥ .50`
   and in `D` accepted laws `≤ .10` (difference `≥ .30`).
3. **H3 (Sub-Hid separate run: 15 seeds, `T=60`, 25% hidden hazard
   `h∉σ(X)`):** `Λ↑` non-vacuous license rate for `D/E ≤ .05`; visible-feature
   F1-optimal workbook law has false release `> .05`.
4. **H4 (syntax vs semantics):** on paired seeds where both `B_oracle` and `D`
   license, `median(τ_AST − τ_SMT) ≥ 2` rows (or fraction with gap ≥2 `≥ .50`)
   without higher post-inversion error for `D`.
5. **H5 (Phase 4 delayed labels):** `E` vs `D`: rejected `request_license` rate
   `≤ .5 × D` in under-determined phases; cumulative uncertified releases
   `E < D` (95% CI excludes 0); non-degeneracy `claimrate_E ≥ .5 × claimrate_D`
   in Phase 2/3 and stationary false `self_revoke` rate `≤ .10`.

All other contrasts are exploratory. No optional stopping; all failed/aborted
runs retained; no model substitution mid-run; at least two model families in
the final (non-pilot) run.
