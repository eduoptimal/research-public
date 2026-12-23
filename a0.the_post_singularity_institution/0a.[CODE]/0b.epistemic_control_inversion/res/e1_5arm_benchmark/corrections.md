# Corrections — e1_5arm_benchmark

## Repaired run (current outputs)

Fixes applied:
- removed `f3 > 75` leak; 4-verdict episodic vocabulary;
- documented arithmetic AST nodes, raised synthesis max_tokens to 1000,
  added simplicity constraint and CEGIS-1 in-journal repair;
- Gate L2 logs `ast_exact`, `z3_exact_release`, `d_sem` and thresholds
  `0/0.03/0.05`; uses `ε_stab=0.05`; `l2_checked` logged; no vacuous pass;
- vacuity-safe precision aggregation (`B_oracle` P2 precision `0.9024`,
  `20` nonvacuous seeds, `0` vacuous);
- probes wired (`probe_var_A0 = 0.0488`);
- explicit controller economics + z-scores + e-process/Cont quarantine.

Current bottleneck:
- D gates 37 evaluated: L1 37, L0 16, L2 12, L4 26, L3 blocked 6, pass 3.
- E requested 7/60 checkpoints; gates passed 0/7; E collapsed to A+.
- H2/H4/H5 remain under-tested; no promotion.

**Frozen disposition (Option 2):** report as negative/limitation result for
unassisted LLM chartering under strict L0/L2; no further paid ablation at
`n=20`. Threshold sensitivity (`ε_stab=0.10 -> 11/37` passes) is a post-hoc
limitation diagnostic, not a license to relax the preregistered threshold.
Cache cost total `$0.2192` includes all prior runs in this directory.
