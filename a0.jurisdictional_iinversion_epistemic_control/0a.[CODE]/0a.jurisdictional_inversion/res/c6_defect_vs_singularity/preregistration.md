# Preregistration — c6_defect_vs_singularity

**Claim:** C6 — Definition 1a/1b operational separation: transient containment
defect vs sustained jurisdictional singularity.
**Experiment class:** Synthetic operational simulation (`SYNTHETIC-PILOT`).
**Owner:** `exp/c6_defect_vs_singularity/c6_defect_vs_singularity.py`.

## Design

- `50` seeds; `T=80` epochs; `μ_H=8`; `λ=4` (base) or `12` (overload);
  `α_cap=.01`; `200` permutations; `K_rec=2`; `W_H=4`; `W_sing=3` blocks.
- Evaluation on **disjoint blocks** of `W_H=4` epochs to avoid sliding-window
  autocorrelation. Block captured = all epochs overloaded (`ρ̄_H≥1`) **and**
  block-level A4.2 permutation rejection; capture = 3 consecutive captured
  blocks. Transient defect = overload span ≤ `K_rec` without capture.
- Scenarios: `D1_pulse_1`, `D2_pulse_2` (overload+laundering pulses then
  restored), `S_sustained`, `O_overload_independent`, `N_contained`.

## Primary endpoints / falsification

`D1/D2` (and post-audit regression `D3_two_pulses`): capture `0`, Defect
classification `≥ .95`; `S_sustained`: capture `≥ .90` and Singularity
classification `≥ .90`; `O_overload_independent`: capture `≤ .05`;
`N_contained`: capture `0`. Refuted if any pulse is classified singular,
sustained fails capture, or persistent non-sustained overload captures at a
non-trivial rate.

## Amendment (post-audit v2)

Classification uses maximum contiguous violation run length, not total span,
and treats an isolated single-block A4.2 rejection as a transient defect.
See `corrections.md`; `D3_two_pulses` is the regression scenario.
