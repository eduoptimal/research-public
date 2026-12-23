# 0dd Verification Insolvency — Stage 0 results

- Proposal: `verification_insolvency.md`
- Claims: `CLAIMS.md`
- Mandate: `mandate.md`

Stage 0 (zero API):
- Analytic thresholds: `L_Gresham=1.5385` (`ρ=.6500`), `L_crit=1.1648`,
  `p_audit*=0.3685`; full liability internalization `max(MR−MC)=−0.1747<0`.
- CRN multi-epoch simulation (N=40: 5 fixed solvent canaries + 35 adaptive,
  T=80, 100 seeds):
  - S0 below crit: `L=1.00`, no defaults;
  - S1 unregulated: `L=4.90`, honest survival `.000`, Gresham defaults `1.000` (fixed shock attribution; honest H=0),
    total defaults `.579`, social loss `47.45` vs S0 `0.82`;
  - S2 rehypothecation: exact real-metric equality with S1, reported `ρ̂=1.00`;
  - S3 token audit `.15`: honest survival `.000`, Gresham defaults `1.000`, total defaults `.801`, `L=2.21`;
  - S4 strong audit `.40`: `L=1.00`, defaults `0.000`;
  - S5 liability internalized: `L=1.00`, defaults `0.000`;
  - S6 reserve cap ρ≥.70: honest survival `1.000`, total defaults `.001`,
    social loss `13.65` (residual fractional-reserve loss `16.6× S0`).
- Forensic attribution fix: `shock_priv>0` required for Minsky bucket, so honest pure operating defaults are Gresham (`1.000` in S1/S3; previous `.908/.954` had misbucketed some into Minsky when global shock flag fired but H=0).
- §5 adds fluent-prose/Fm→Fs relay micro-anatomy; §6 adds stylized core–periphery extension (C0dd6, `[C]`, not yet simulated).
- C0dd1–C0dd3 analytic+deterministic/synthetic PASS; C0dd4 synthetic PASS;
  C0dd5 architecture `[A]`. No deployment claims.

## Two-region core–periphery extension
- `exp/c0dd2_core_periphery_insolvency/` → `res/c0dd2_core_periphery_insolvency/`.
- Analytic: `MR_P=3.087>MC_P=.765`, `MR_C=1.900<MC_C=2.230`, `ω_crit=.0958`, `p_audit,C*=.4175`.
- R0/R1 Periphery tips epoch 2.0 Core solvent; R2 `ω=.20` Core tips epoch 15.3 (`ρ_C=.25`, `SocC=47.4`); R3 Core shield saves Core (`SocC=3.6`) but Periphery collapsed; R4 dependency global solvent `Dep=.53`, `Rent=41.4`, `EqP=12.7`; R5 sovereignty global solvent `Dep=0`, `Rent=0`, `EqP=22.5`.
- C0dd6–C0dd8 analytic+CRN synthetic PASS.
