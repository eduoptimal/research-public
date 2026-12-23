# Corrections and amendments — c6_defect_vs_singularity

## v1 (archived as `c6_defect_vs_singularity_v1_pre_audit.*`)

- **Issue 1:** `span = last_overload − first_overload + 1` misclassified two
  isolated single-epoch pulses (e.g., `t=10` and `t=50`) as a persistent
  violation (`span=41 > K_rec`).
- **Issue 2:** `transient` was computed only on A4.1 (`overload_flags`), so a
  random isolated A4.2-only block false positive in `N_contained` was labeled
  `Non-singular containment violation` rather than `Defect - Def. 1a`.
- v1 script and outputs are retained verbatim; no result deleted.

## v2 (current canonical run)

- **Fix:** classification now uses `max_contiguous_run` for A4.1 epochs and
  for disjoint-block A4.2 failures. `persistent = a41_max_run > K_rec or
  a42_max_run_blocks > 1`; an isolated single-block A4.2 rejection is treated
  as a transient defect; multi-pulse `D3_two_pulses` (pulses at `t=10, t=50`)
  is a regression scenario.
- **Result:** `D1`, `D2`, `D3` capture `0.000`, Defect classification `1.000`;
  `S_sustained` capture/singularity `1.000`; `O_overload_independent` capture
  `0.000`, non-singular violation `1.000`; `N_contained` capture `0.000`,
  contained `0.980`, isolated A4.2 false-positive Defects `0.020`, persistent
  non-singular violations `0.000`. Verdict: `SUPPORTED (SYNTHETIC-PILOT)`.
