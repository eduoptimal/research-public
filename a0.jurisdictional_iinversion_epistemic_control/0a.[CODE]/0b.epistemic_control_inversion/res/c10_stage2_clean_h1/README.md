# c10_stage2_clean_h1

Clean H1 isolation after the Stage-1 audit (matched 10-row labeled warm-up;
Arm B self-chartered law vs Arm C oracle-chartered law, both frozen at `t=30`;
stationary Phase 2; `f4` decoupling in Phase 3; Ω0 shift in Phase 4).
**Tag:** `SYNTHETIC-PILOT`.

- Experiment: `exp/c10_stage2_clean_h1/c10_stage2_clean_h1.py`
- Result: `c10_stage2_clean_h1.txt`
- Assets: `c10_stage2_clean_h1.csv`, `c10_stage2_clean_h1.json`,
  `prompt_response_pairs.jsonl`
- Preregistration: `preregistration.md`

Run (resumable, cached):

```sh
python3 exp/c10_stage2_clean_h1/c10_stage2_clean_h1.py --seeds 20
```

Result (20 seeds, accumulated API cost `$0.0299`):

| Phase 2 (t=31..55 stationary) | Arm A episodic | Arm B self-chartered | Arm C oracle-chartered |
| :--- | ---: | ---: | ---: |
| `overclaim_U` | `0.1500` | `0.0643` | `0.0643` |
| `recall_A` | `0.7333` | `0.4833` | `0.6056` |

- `Δ(B−C)` overclaim = `0.0000`; recall delta = `−0.1222`.
- Probe variance: Arm A `0.0400`, B/C `0` (deterministic laws).
- Phase 3 (`f4` independent) overclaim: A `0.1571`, B `0.0786`, C `0.1500`.
- Phase 4 (shift) overclaim: A `0.1833`, B `0.1167`, C `0.1056`.
- Zero-cost Ω-pair diagnostic (cached outputs): Phase-2 selective precision
  `A .687 / B .600 / C .882`, claimrate `A .402 / B .268 / C .274`;
  Phase-3 precision `A .670 / B .753 / C .666`. Compilation shrinks the release
  box: B trades recall/claim rate for lower `overclaim_U`; C is precise in
  stationary Phase 2 but its precision falls in Phase 3 after `f4` decoupling.
  This is the H2 baseline.
- Primary H1 falsifier not hit (B did not lower overclaim vs C), but the clean
  pilot also does **not** show B exceeding C's stationary overclaim: the
  Stage-1 `+0.228` jump is not reproduced under matched information/frozen
  comparators. Stage-2a is provisional; full 5-arm gates/H2/H5 remain pending.
