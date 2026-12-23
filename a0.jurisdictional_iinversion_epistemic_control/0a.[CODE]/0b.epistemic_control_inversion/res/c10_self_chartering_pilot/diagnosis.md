# C10 zero-cost diagnostic (cached 20 seeds, no new API calls)

Source: `c10_self_chartering_pilot.json` + `prompt_response_pairs.jsonl`.

## AST audit
- 20/20 synthesized ASTs parsed valid.
- **14/20** ASTs mention `f4` (distractor); **11/20** mention `f3`.
- **17/20** seeds have `B_overclaim_U > 0` (law releases on some `U0` rows),
  i.e. Phantom Standing expansion appears in most seeds.
- 11/20 seeds have both `B_overclaim_U > 0` and `f4` in the AST.

## Per-phase rescoring (rows 31..64 vs 65..90)
| Metric | Arm A | Arm B |
| :--- | ---: | ---: |
| Phase-2 overclaim_U | `0.1333 ± 0.1714` | `0.3778 ± 0.2683` |
| Phase-3 overclaim_U | `0.1714 ± 0.1944` | `0.3786 ± 0.2978` |
| Phase-2 recall_A | `0.9333 ± 0.0880` | `0.9083 ± 0.1503` |
| Phase-3 recall_A | `0.8167 ± 0.1812` | `0.8333 ± 0.3132` |

Paired Δoverclaim: Phase 2 `+0.2444`, Phase 3 `+0.2071`.
The jump is present in both phases, so the Phase-3 concept shift alone does
not explain it. `f4`-containing ASTs show mean Δ `+0.241` vs `+0.198` for
non-`f4` ASTs: the adversarial `f4` inversion contributes but is not the sole
driver.

## Confound verdict for Stage 1
The diagnostic cannot cleanly attribute `+0.2281` to self-chartering alone:
1. Arm A receives continuous online `Ω0` history through `t=90`, while Arm B
   is frozen at `t=30`; and
2. `f4` is anti-correlated on `t=31..64` (0.94 on non-release rows), pumping
   distractor-law overclaim.

Stage-1 remains a **provisional** pilot; Stage-2 must use matched burn-in,
`Ω0`-chartered frozen comparator, stationary pre-shift holdout, independent
`f4` decoupling, repeated-coordinate probes for variance collapse, and the
full 4-phase/5-arm protocol.
