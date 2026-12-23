# 0d Post-Singularity Institutions — Stage 0 results

- Proposal: `post_singularity_institutions.md`
- Claims: `CLAIMS.md`
- Mandate: `mandate.md`

Stage 0 (zero API):
- `exp/c0d1_psi_tipping_dynamics/` → `res/c0d1_psi_tipping_dynamics/` (C0d1 + C0d2):
  - Theorem D1: stag-hunt `x_crit(0)=0.3404`, `p_nat=0.2175`, `p_audit*=0.3000`;
    weak audits `≤p_nat` leave `x_crit` invariant; `p_audit=.25/.28` raise
    `x_crit=.6000/.8400`; `p_audit=.35` gives CONTAINED.
  - Network (N=60,T=40,100 seeds): below `x_crit` maj `0.00`; above unmitigated
    `xT=1.000`, maj `1.00`, `loss_var=0.1616` vs contained `0.0003`
    (`568.6x` tail-variance inflation); weak audit `.20` still `maj=1.00`
    (`xT=0.950`); strong `.35` `maj=0.00`; PD unmitigated `maj=1.00`,
    sensor investment / strong audit `maj=0.00`.
- `exp/c0d2_spec_vs_exec_psi/` → `res/c0d2_spec_vs_exec_psi/` (C0d3):
  - 2000 sims: execution detection lag `5.14` (p95 liability `15.0`) vs
    specification lag `33.88` (p95 `100.0`).
  - Coupled witness (`dL_priv_eff=q_surf*L_scale`): at dc=1.50 exec x_crit
    `.3404` vs spec `.1474`; at dc=2.50 exec Stag Hunt (`x_crit .0688`) vs spec
    Dominant Surrender (`x_crit 0`).
- `exp/c0d3_agentic_llm_psi_arena/preregistration.md`: gated Stage 1, not run.

Verdicts: C0d1 analytic+deterministic PASS; C0d2/C0d3 synthetic PASS;
C0d4 gated; C0d5 taxonomy `[A]`. No deployment claims.
