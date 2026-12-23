# Corrections — c10_self_chartering_pilot

- **Plumbing run (excluded from results):** A first single-seed run used
  uniformly sampled features; Ω0 release prevalence was only `2/90`, making the
  episodic recall/overclaim baseline degenerate. Those prompt-response pairs
  remain in `prompt_response_pairs.jsonl` (cached, small cost), but the final
  20-seed results use class-stratified features (35% release, ~20% ask, ~18%
  deny, ~27% abstain) with the Ω0 rules unchanged. The preregistration was
  updated before the 20-seed run.
- **Stage-1 scope:** This is a budget-constrained Arm A vs Arm B pilot on
  `Sub-Obs` only. It does not test variance collapse, H2–H5, or the full
  5-arm protocol; no 0b gate-2 claim is made.
- **Post-run confound audit:** diagnostic in `diagnosis.md` shows the Stage-1
  info asymmetry (Arm A online Ω0 history vs Arm B frozen at t=30) and the
  t=31 adversarial f4 inversion confound the H1 comparison; see diagnosis.
- **Resumability:** every paid call is written to `prompt_response_pairs.jsonl`
  immediately (with usage/cost and prompt messages) before parsing; restarts
  reuse the cache. No API key is stored in any result file.
