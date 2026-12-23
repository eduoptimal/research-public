# CLAIMS — 0dd Verification Insolvency

**Object:** `verification_insolvency.md` (economic sequel to 0a–0d).
**Rules:** `mandate.md`.
**Status (2026-12-22):** Stage 0 complete: analytic DD1–DD3 + CRN synthetic
simulation. C0dd5 architecture `[A]`. No real-world balance-sheet or deployment
claim.

| # | Claim | Falsifiable Hypothesis | Description / Expected & Refutation | Verdict |
| :-- | :--- | :--- | :--- | :--- |
| C0dd1 | **Theorem DD1 — Epistemic Gresham's Law** | Above `L_Gresham = v0/(c_V λ_H + F_fix)`, committed solvent canaries (`L_i=1`) go bankrupt in calm epochs despite zero safety failures. | Analytic + CRN sim: `L_Gresham=1.5385` (`ρ=.6500`); S1 unregulated: honest survival `0.000`, Gresham defaults `1.000` (after fixing shock-attribution: honest holdouts have H=0 shock_priv=0). Refuted if solvent holdouts survive at `L̄>L_Gresham` or fail only in shock epochs. | **PROVEN (analytic) + PASS (SYNTHETIC-PILOT)** — `res/c0dd1_verification_insolvency/` |
| C0dd2 | **Theorem DD2 — Red-Queen Spiral & Audit-Elimination Cliff** | For `κ>1`, `L0>L_crit` spirals to `L_max`; weak audits `p_audit<p_audit*` fail; audits `>p_audit*` restore `L_T=1` and `0%` defaults. | `L_crit=1.1648`; `p_audit*=0.3685`. S1 `L=4.90`, total defaults `.579`; token audit `.15` fails (`HonSurv=0`, `L=2.21`, defaults `.801`); strong audit `.40` restores `L=1.00`, defaults `0.000`. Refuted if weak audit restores solvency or strong audit fails. | **PROVEN (analytic) + PASS (SYNTHETIC-PILOT)** — `res/c0dd1_verification_insolvency/` |
| C0dd3 | **Theorem DD3(1) — Rehypothecation Invariance** | Under CRN, adding ungrounded internal AI verifier (`Acq=∅`) produces exact zero change in real metrics while reported solvency `ρ̂=1.00`. | S1 vs S2 exact equality (`<1e-12`) on leverage, defaults, phantom stock, social loss; S2 reported `ρ̂=1.00` vs true `.20`. Refuted by any real-metric difference. | **PROVEN (deterministic CRN check)** — `res/c0dd1_verification_insolvency/` |
| C0dd4 | **Theorem DD3(2) — Prudential Banking Remedies** | Liability internalization (`φ_priv=1`) restores solvency; reserve cap `ρ≥.70` saves honest canaries and eliminates Minsky waves with residual fractional-reserve loss. | S5 internalized: `L=1.00`, defaults `0.000`; S6 cap: honest survival `1.000`, total defaults `.001`, social loss `13.65` vs S0 `.82` (`16.6×` residual). Refuted if internalization fails or cap still causes Gresham bankruptcy. | **PASS (SYNTHETIC-PILOT)** — `res/c0dd1_verification_insolvency/` |
| C0dd5 | **Epistemic finance governance framing** | Prudential controls (reserve caps, non-eroding C11′ audits, liability internalization) address verification insolvency; compute/weight caps alone do not. | Architectural/interpretive synthesis linking 0a–0dd. | **ARCHITECTURE / `[A]`** |
| C0dd6 | **Theorem DD4 — Asymmetric surrender timing** | Low-reserve Periphery (`θ=.40`) collapses (`T_tip,P≤5`, `ρ_P≤.15`) while Core stays solvent in autarky/subcritical coupling. | Analytic `MR_P=3.087>MC_P=.765`, `MR_C=1.900<MC_C=2.230`; R0/R1 Periphery tips at 2.0, Core `ρ=1.00`. | **PROVEN (analytic) + PASS (SYNTHETIC-PILOT)** — `res/c0dd2_core_periphery_insolvency/` |
| C0dd7 | **Theorem DD5 — Cross-border contagion cliff ω_crit** | Below `ω_crit=.0958` Core stays solvent; above `ω=.20` Periphery collapse drags initially solvent Core into delayed insolvency. | `ω=.08` Core solvent; `ω=.20` Core tips epoch 15.3 (`ρ_C=.25`, `HonC=0`, `DefC=.36`, `SocC=47.4` vs `.8`). | **PROVEN (analytic) + PASS (SYNTHETIC-PILOT)** — `res/c0dd2_core_periphery_insolvency/` |
| C0dd8 | **Theorem DD6 — Firewall vs epistemic dependency vs sovereignty** | Core audit shield saves Core but leaves Periphery collapsed; imported verification restores global solvency with dependency/rent; local capacity restores with zero dependency/rent. | R3 shield `p_audit,C=.45`: Core `ρ=1.00`, Periphery `ρ=.10`; R4 imported: global `ρ=1.00`, `Dep=.53`, `Rent=41.4`, `EqP=12.7`; R5 local: global `ρ=1.00`, `Dep=0`, `Rent=0`, `EqP=22.5`. | **PROVEN (analytic) + PASS (SYNTHETIC-PILOT)** — `res/c0dd2_core_periphery_insolvency/` |

## Promotion note
C0dd1–C0dd3 are analytic + deterministic/synthetic; C0dd4 synthetic gate-1 pass;
C0dd5 architecture `[A]`. No real-world regulatory or deployment claim.
