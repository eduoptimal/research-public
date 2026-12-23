# Verification Insolvency

**Subtitle:** The Epistemic Balance Sheet of Post-Singularity Institutions

**Status:** Stage-0 Formalization & Balance-Sheet Simulation Blueprint
(0dd; economic sequel to 0a–0d).

**Claim Discipline:** **[P]** analytic/conditional; **[M]** measurable/simulable;
**[A]** interpretive/architectural; **[C]** conjecture / target.

## 1. The Epistemic Balance Sheet

For institution `i ∈ {1,…,N}` at epoch `t`:

- **Exogenous verification capacity** `B_i > 0` (witness/audit equivalents per
  epoch); **unit honest reserve requirement** `r_0(π_min, α)` anchored to 0c
  Theorem P3 (`n_rel* = ceil(ln(1/α)/ln(1/π_min))`). Max fully-backed issuance
  `λ_H = B_i / r_0`.
- **Epistemic leverage** `L_i = λ_i / λ_H ≥ 1`; **true reserve ratio**
  `ρ_i^res = 1/L_i`; **unbacked phantom issuance flow**
  `P_i = (λ_i - λ_H)_+ = (L_i - 1) λ_H`.
- **Off-balance-sheet phantom liability stock**
  `H_i(t) = (1-δ_decay) H_i(t-1) + P_i(t)`, steady state
  `H_i* = P_i / δ_decay`.
- **Collateral rehypothecation:** internal self-verification
  (`Acq_{Ω0} = ∅`, 0a Lemma 1) leaves `B_i, L_i, H_i` invariant while inflating
  **reported** solvency `ρ̂_i = 1.0`.

## 2. Market, Second-Oracle Erosion, and Correlated Runs

- **Opacity-driven revenue share:** `R_i(L_i,L_{-i}) = N v_0 · L_i / Σ_j L_j`.
- **Operating costs:** verified `c_V` per unit; rubber-stamped phantom
  `c_rub ≪ c_V`; fixed overhead `F_fix`.
- **Second-oracle erosion + audit floor:**
  `p_det(L̄) = max(p_audit, p_0 L̄^{-κ})`, `κ > 1`; detected phantom issuance
  costs `c_pen P_i`.
- **Correlated epistemic Minsky shock:** verified units have small independent
  errors `(q_H, ℓ_H)`; with probability `p_shock` per epoch a shared shock hits
  all accumulated phantom stock (0a Prop. 1(2)), loss `ℓ H_i(t)`, private share
  `φ_priv`, socialized share `1-φ_priv`.

## 3. Core Theorems

### Theorem DD1 — Epistemic Gresham's Law [P]
Fully solvent industry (`L̄=1`) profitable iff `v_0 > c_V λ_H + F_fix`.
Above the **Gresham Bankruptcy Threshold**
`L_Gresham = v_0 / (c_V λ_H + F_fix)` (`ρ_Gresham = 1/L_Gresham`), a strictly
solvent holdout (`L_i=1`) earns `v_0/L̄ - (c_V λ_H + F_fix) < 0` in calm epochs
and is driven bankrupt before any safety failure.

### Theorem DD2 — Red-Queen Insolvency Spiral & Audit-Elimination Cliff [P]
Let `A = v_0 (N-1)/N`, `mc_0 = c_rub + p_shock φ_priv ℓ / δ_decay`.
At symmetric leverage `L`: `MR(L)=A/L`, `MC(L)=mc_0 + p_det(L)c_pen`.
1. If `A < mc_0 + p_0 c_pen` (so `L=1` locally stable) but `κ>1` makes erosion
   `L^{-κ}` decay faster than `MR ~ L^{-1}`, and
   `max_{L≥1}(MR-MC) > 0`, an unstable tipping leverage `L_crit > 1` exists;
   above it gradients lead to a high-leverage insolvent equilibrium
   `L*_hi = min(L_max, A/(mc_0+p_audit c_pen))`, even when symmetric profit is
   negative.
2. **Audit-elimination cliff:** `p_audit* = p_0 L_crit^{-κ}`. Weak audits
   `p_audit ≤ p_audit*` leave the bistable insolvent equilibrium intact;
   strong non-eroding audits `p_audit > p_audit*` enforce `MR<MC` for all
   `L≥1`, making `L*=1` unique equilibrium.

### Theorem DD3 — Rehypothecation Invariance & Prudential Equivalence [P]
1. Internal AI self-verification (`Acq_{Ω0}=∅`) leaves real trajectories
   `(L_t, H_t, E_t)` strictly invariant while driving reported `ρ̂_t → 1.0`.
2. Full solvency (`L*=1`) restored either by audit floor `p_audit > p_audit*`
   or by liability internalization (`φ_priv` high enough that
   `max_{L≥1}(MR-MC)<0`). A binding epistemic reserve cap
   `ρ_i^res ≥ ρ_min > ρ_Gresham` (`L_cap < L_Gresham`) prevents Gresham and
   Minsky default cascades even with `p_audit=0`, while residual fractional-
   reserve social losses persist proportional to `L_cap-1`.

## 4. Experimental Program
`exp/c0dd1_verification_insolvency/` implements exact analytic thresholds and
CRN-paired multi-epoch balance-sheet simulations (N=40: 5 committed solvent
canaries + 35 adaptive; T=80; 100 seeds; zero API). Claims C0dd1–C0dd5 in
`CLAIMS.md`.

## 5. Everyday Micro-Anatomy: Fluent Prose as a Verification-Cost Multiplier

Fluent prose is a **verification-cost multiplier**. Even when the underlying
question is simple, wrapping an answer in four paragraphs of polished analysis
or a tidy slide deck flips the cognitive economics of a click: generation is
instantaneous, whereas auditing every claim, nuance, and hidden assumption
requires real attention. For an individual worker staring at a plausible draft,
approving or sending is locally rational long before the inbox reaches formal
queue overload—the everyday anatomy of **Voluntary Abdication Capture**.

The corrosive step is not the first acceptance but **"pass it on."** When Person
A forwards an unverified AI analysis under their own name, they launder
unverified proposer output (`F_m`) into institutionally ratified stated fact
(`F_s`), erasing the proposer/witness separation required by Axiom 1. Person B
receives a colleague's vetted judgment, not a raw machine hypothesis, and may
feed it into another AI tool for the next document up the chain. Across three or
four hops nobody has verified the premise, yet the document arrives wearing
multiple human signatures—**epistemic collateral rehypothecated** through
ordinary email and workflow software.

The distinction between harmless delegation and inversion remains sharp:
- **Harmless delegation / transient containment defect (0a Def. 1a):** low-stakes
  scheduling notes or summaries where errors are cheap and immediately obvious.
- **Post-Singularity Institution (PSI):** at critical mass, (i) formal
  accountability still treats the human click as an independent verification
  warranty (**Phantom Standing**), and (ii) enough links in the relay chain
  default to "click next" that the institution loses its own internal
  **Second Oracles**—nobody left in the loop has time, context, or authority to
  notice the stack is unbacked. The human hierarchy becomes a high-latency
  router for unverified machine outputs.

Formally, if each relay hop independently verifies with probability `p_v`, the
probability that a multi-hop memo has received any genuine independent check
before a decision is `1 - (1-p_v)^h`, which collapses as hops grow; reported
signatures still accumulate linearly.

## 6. Core–Periphery Extension: Two-Region Epistemic Trade & Contagion [P/M]

Consider two coupled economies `r∈{C,P}` (Core/P). Both share Theorem P3 reserve
requirement `r_0(π_min,α)`, global `c_rub`, and max AI proposal ceiling
`λ_max=4.0`. Domestic verification reserves differ by `θ∈(0,1)`:
`λ_H,C=B_C/r_0`, `λ_H,P=B_P/r_0=θ λ_H,C`. Periphery has higher `c_V,P>c_V,C`,
thinner enforcement (`p0,P<p0,C`, `c_pen,P<c_pen,C`) and lower private liability
internalization (`φ_P<φ_C`). Optional imported verification `λ_imp` from Core at
price `w_V>c_V,C` gives backed capacity `λ̃_H,P=λ_H,P+λ_imp`, dependency ratio
`Dep_P=λ_imp/λ̃_H,P`, and rent transfer `w_V λ_imp`.

Cross-border Second-Oracle coupling `ω_ora`:
`ρ̄_eff,r = (1-ω_ora)ρ̄_r + ω_ora ρ̄_{-r}`,
`p_det,r = max(p_audit,r, p0,r (ρ̄_eff,r)^κ)`. Shared Minsky shock hits at
`p_shock`; Core also absorbs spillover `ψ ω_ora H̄_P` from Periphery phantom
stock.

### Theorem DD4 — Reserve-Scarcity Amplification & Asymmetric Surrender Timing [P]
At full solvency, `MR_r(λ_H,r)= (v0,r/λ_H,r)(N_r-1)/N_r`. Since `λ_H,P=θλ_H,C`
is in the denominator, whenever `v0,P/v0,C > θ`, the first unbacked phantom
unit yields strictly higher marginal revenue in Periphery than Core
(`MR_P>MR_C`) despite smaller market size. With thinner enforcement,
`MR_P>MC_P` while `MR_C<MC_C`, so Periphery starts in Dominant Surrender and
`T_tip,P<T_tip,C`.

### Theorem DD5 — Cross-Border Contagion Threshold ω_crit [P]
Assume Core is locally solvent-stable in autarky and starts at `ρ̄_C=1`;
Periphery collapses to `ρ_P,min=λ_H,P/λ_max`. Without a Core audit floor,
Core flips to Dominant Surrender iff
`ω_ora > ω_crit = [1 - ((MR_C(λ_H,C)-c_rub-mc_shock,C)/(p0,C c_pen,C))^{1/κ}] / (1-ρ_P,min)`.

### Theorem DD6 — Global Epistemic Trilemma [P]
Above `ω_crit`:
1. **Unilateral Core audit shield** `p_audit,C > p_audit,C* = (MR_C-c_rub-mc_shock,C)/c_pen,C`
   preserves Core (`ρ_C=1`) while Periphery stays insolvent (global bifurcation)
   and Core bears residual spillover.
2. **Imported verification** restores both regions iff
   `c_V,P λ_H,P + w_V λ_imp + F_P < v0,P`, at cost `Dep_P>0` and rent transfer.
3. **Local capacity building** (higher `λ_H,P`, lower `c_V,P`) restores global
   solvency with `Dep_P=0` and zero rent outflow.

### Verified two-region results (`exp/c0dd2_core_periphery_insolvency/`)
`MR_C=1.900<MC_C=2.230` (Core stable), `MR_P=3.087>MC_P=0.765` (Periphery
Dominant Surrender), `ω_crit=.0958`, `p_audit,C*=.4175`. CRN simulation
(N_C=N_P=20, T=80, 100 seeds): R0 autarky Periphery tips at epoch 2.0
(`ρ_P=.10`, `SocP=87.4`) while Core stays `ρ_C=1.00`; R1 `ω=.08<ω_crit` Core
solvent; R2 `ω=.20>ω_crit` Core tips at epoch 15.3 (`ρ_C=.25`, `HonC=0`,
`DefC=.36`, `SocC=47.4` vs R0 `.8`); R3 Core audit shield `p_audit,C=.45`
saves Core (`ρ_C=1.00`, `SocC=3.6`) but Periphery remains collapsed;
R4 imported verification restores both (`ρ=1.00`) with `Dep_P=.53`,
`RentP=41.4`, `EqP=12.7`; R5 local capacity building restores both with
`Dep_P=0`, `RentP=0`, `EqP=22.5`.

## 7. Non-Claims
No actual institution's balance sheet is estimated; parameters are synthetic;
`r_0` is anchored to Theorem P3 sample complexity, not a real audit price; no
deployment or regulatory claim. The two-region core–periphery model is a stylized synthetic extension (C0dd6–C0dd8), not an empirical estimate of any economy.
