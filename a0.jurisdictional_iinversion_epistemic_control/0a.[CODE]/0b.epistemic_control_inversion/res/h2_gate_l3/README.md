# h2_gate_l3 — synthetic mechanism test

Deterministic synthetic test of Gate L3 feature-masked version-space blocking
(no API). **Tag:** `SYNTHETIC-PILOT`.

- Experiment: `exp/h2_gate_l3/h2_gate_l3.py`
- Results: `h2_gate_l3.{txt,json}`

Design: 100 scenarios with a clean release law (no `f4`) and an `f4`-latched
primary law that fits a confounded 60-row journal (`f4>=50` aligned with
release). A clean `f4`-masked competitor passes L1 + Rule L0 and disagrees with
the primary over the full box.

Result:
- `f4`-latched law blocked by clean competitor: `100/100` (mean disagreement
  `0.1681`).
- No-competitor false block: `0/100`.
- Inconsistent competitor (`release_if` violating L1/L0) survives: `0/100`.

Verdict: **MECHANISM SUPPORTED (SYNTHETIC)**. Combined with e1 empirical L3
blocking `6/37` and Stage-1 `f4`-latching `14/20`, this supports Gate L3's
mechanism but does **not** promote full H2 (licensed D/E trajectories remain
too few: `D 3/20`, `E 0/20`).
