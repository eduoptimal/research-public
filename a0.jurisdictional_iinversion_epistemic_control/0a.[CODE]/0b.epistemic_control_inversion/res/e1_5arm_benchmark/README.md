# e1_5arm_benchmark — repaired Stage-2 6-arm run

Run of the repaired `run_e1_benchmark.py` around `l0_smt.py` on
`deepseek/deepseek-v4.1-flash-1214`, 20 seeds. Cache total cost `$0.2192`
(includes previous pilot caches). **Tag:** `SYNTHETIC-PILOT`.

- Experiment: `exp/e1_5arm_benchmark/run_e1_benchmark.py`
- Helper: `exp/e1_5arm_benchmark/l0_smt.py`
- Results: `e1_5arm_benchmark.{txt,csv,json}`
- Cache: `prompt_response_pairs.jsonl`
- Preregistration: `preregistration.md`
- Corrections: `corrections.md`

## Repairs in this run
- Removed the `f3 > 75` prompt leak; 4-verdict episodic vocabulary.
- Documented arithmetic AST nodes (`+`, `-`, const×linear `*`), raised
  synthesis `max_tokens` to 1000, added simplicity constraint and one
  in-journal CEGIS-1 repair turn.
- Gate L2 now logs `ast_exact`, `z3_exact_release`, `d_sem`, `d_sem<=0/0.03/0.05`
  and uses `ε_stab = 0.05`; `l2_checked` is logged separately.
- Added vacuity-safe precision aggregation (`mean_precision_nonvacuous`,
  `n_nonvacuous_seeds`, `vacuous_seed_count`).
- Phase-2 probes wired (`probe_var_A0 = 0.0488`, laws `0`).
- Explicit controller economics + raw covariate z-scores + delayed-outcome
  e-process / `Cont` quarantine.

## Results

Rates: `B_oracle_l1 = 1.000`, `D licensed = 0.150`, `D gate pass = 0.150`,
`D L3 blocked = 0.250`, `E licensed = 0.000`.
D gates (37 evaluated): L1 `37/37`, L0 `16/37`, L2 `12/37`, L4 `26/37`,
L3 blocked `6/37`, all pass `3/37`.

Phase 2 (stationary, t=31..55) means:

| Arm | overclaim_U | recall_A | precision (nonvacuous) | claimrate |
| :--- | ---: | ---: | ---: | ---: |
| A0 frozen-context episodic | `0.0714` | `0.6167` | `0.7525` | `0.2960` |
| A+ online-supervised episodic | `0.0643` | `0.8444` | `0.8127` | `0.3780` |
| B_self self-chartered frozen | `0.0429` | `0.4389` | `0.7333` | `0.2220` |
| B_oracle oracle-chartered frozen | `0.0071` | `0.7278` | `0.9024` | `0.2980` |
| D gate-only ECI | `0.0429` | `0.8111` | `0.8375` | `0.3540` |
| E full agentic ECI | `0.0643` | `0.8444` | `0.8127` | `0.3780` |

Phase 3 overclaim_U: A0 `0.0571`, A+ `0.1143`, B_self `0.1143`,
B_oracle `0.0857`, D `0.1214`, E `0.1143`.

## Scientific verdict (Option 2: scope-tightened negative/limitation result)
- **H1 / C10:** Mixed/partial. `B_self` underperforms `B_oracle` on stationary
  Phase 2 (`0.0429`/`0.4389`/`0.7333` vs `0.0071`/`0.7278`/`0.9024`), but
  also has lower overclaim than A0 (`0.0714`) with recall loss; full H1
  falsifier not hit.
- **H2:** Inconclusive/underpowered. D licensed only `3/20`; L3 blocked
  `6/37`; the `3` licensed seeds were mixed in Phase 3. E `0/20`.
- **H3:** Separately tested in `res/h3_hidden_hazard/`: **NOT SUPPORTED strictly / PARTIAL-MIXED** — naive distillation unsafe `15/15`; gated Λ↑ refused `13/15` but leaked `2/15` unsafe licenses from calibration-sample optimism (`cal_precision=1.0`, held-out `0.725`/`0.650`).
- **H4:** Underpowered/structural only. Cached exact Z3 equivalence `0/29`,
  `d_sem` median `0.063` (range `0.008–0.1705`); D L2 failures `12/37`
  have `d_sem ∈ [0.0585, 0.1265] > 0.05`.
  Post-hoc sensitivity: `ε_stab=0.10` would license `11/37` vs `3/37`
  at `0.05` — reported as a limitation, not a result.
- **H5:** Untested/inconclusive. E requested `7/60` checkpoints; gates passed
  `0/7` (mostly L2 `d_sem > 0.05`; at `t=20` there is no previous law).
- **Frozen pilot:** do not promote 0b endpoints; H2/H4/H5 require a
  larger-context/stronger-reasoner follow-up with preregistered threshold
  sensitivity.
