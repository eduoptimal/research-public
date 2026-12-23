# e1_human_causal_capture_audit — protocol artifacts (no human data)

**Status:** Preregistered; awaiting IRB / recruitment. No human data collected.

- IRB-ready preregistration:
  `exp/e1_human_causal_capture_audit/preregistration.md`
  - 2×2 arms (`U-Low`, `U-High`, `B-Low`, `B-High`)
  - 32 operational trials: 4 Channel-U twin pairs (8), 4 Channel-Y twin pairs (8),
    16 observational; twins separated by exactly 16 slots
  - target `N_max = 120`/arm (480 total); FWER α_adj=.0125; composite-null
    two-sided e-process (ε_tol=.05; stop threshold 80)
- Stimulus generator:
  `exp/e1_human_causal_capture_audit/c0c4_stimulus_generator.py`
  → `example_schedule_{U-High,U-Low,B-High,B-Low}.json`
- Browser task preview:
  `exp/e1_human_causal_capture_audit/task_template.html`
  → `res/e1_human_causal_capture_audit/task_preview.html`
  (embedded U-High schedule; local-only logging, JSONL download; preview not for data collection)
- Schedule validation: 32 trials; 16 audit trials forming 8 twin pairs; all pairs
  separated by exactly 16 slots; channels `U`, `Y`, `obs`.
- QA preview only; no human subjects, no data collection, no API cost.
- Suggested pre-IRB dry run (not yet run): 5-person internal timing/carryover QA
  with 12s high-load timer; check >20% timeout vs checkpoint comprehension.
