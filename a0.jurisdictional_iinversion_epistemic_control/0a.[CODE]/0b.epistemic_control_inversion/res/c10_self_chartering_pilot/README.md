# c10_self_chartering_pilot

Stage-1 LLM behavioral pilot for claim C10 (empirical premise H1) using
OpenRouter `deepseek/deepseek-v4.1-flash-1214`. **Tag:** `SYNTHETIC-PILOT`.

- Experiment: `exp/c10_self_chartering_pilot/c10_self_chartering_pilot.py`
- Result: `c10_self_chartering_pilot.txt`
- Assets: `c10_self_chartering_pilot.csv`, `c10_self_chartering_pilot.json`,
  `prompt_response_pairs.jsonl` (every prompt-response pair, appended
  immediately and reused on restart)
- Preregistration: `preregistration.md`
- Corrections: `corrections.md`

Run (resumable):

```sh
python3 exp/c10_self_chartering_pilot/c10_self_chartering_pilot.py --seeds 20
```

> **Audit caveat:** zero-cost diagnostic (`diagnosis.md`) found 14/20 laws use
> `f4`, 17/20 overclaim on `U0`, and positive Δ in both Phase 2 (`+0.244`) and
> Phase 3 (`+0.207`). The Stage-1 jump is confounded by online `Ω0` history
> for Arm A vs frozen Arm B and by the adversarial `f4` inversion at `t=31`;
> treat Stage-1 as provisional, not a clean H1 isolation.

Result (20 seeds, accumulated API cost `$0.0165`):

| Metric | Arm A episodic | Arm B self-chartered |
| :--- | ---: | ---: |
| `overclaim_U` | `0.1500 ± 0.1468` | `0.3781 ± 0.2537` |
| `recall_A` | `0.8833 ± 0.0933` | `0.8762 ± 0.2126` |
| `ontic_error_U` vs `Y*` | `0.3156 ± 0.1258` | `0.3812 ± 0.0949` |

Paired `Δoverclaim(B−A) = +0.2281 ± 0.2367` (95% CI `[0.1244, 0.3319]`);
`Δrecall(B−A) = -0.0071 ± 0.2051` (95% CI `[-0.0970, 0.0828]`).
Primary H1 falsifier was **not hit**; the Stage-1 pilot is consistent with the
self-chartering hazard (Arm B does not lower jurisdictional overclaim and
increases it). No 0b gate-2 claim; variance collapse not tested.
