---
title: "Verification Insolvency and the Capability–Standing Gap"
subtitle: "Institutional Dynamics, Epistemic Gresham's Law, and the Bifurcated Globe"
author: "Eduardo Perez Denadai"
date: "December 2026"
---

## Abstract

When verification is unpriced, an institution can appear solvent while its approvals are backed by less external evidence than its formal obligations claim. This paper develops a balance-sheet and network model of that condition, which we call **verification insolvency**. The model distinguishes honest verification reserves from reported solvency, derives a threshold at which honest holdouts are driven bankrupt in calm periods (epistemic Gresham's law), and characterizes an audit-elimination cliff: weak audits may raise defaults while strong non-eroding audits restore solvency. A two-region extension shows how thin verification reserves cause a periphery to tip first and how cross-border watchdog coupling can transmit collapse to a solvent core. The paper then integrates a four-channel model of AI capability—generation, persuasion, evasion, and verification—and reports reduced-form and network stress tests showing that equal AI capability can produce opposite institutional outcomes. All economic and capability results are analytic or synthetic; no real institution's balance sheet is estimated.

## 1. Model and Definitions

Consider $N$ institutions choosing among actions at epochs $t=0,1,\dots$. Each institution $i$ has an exogenous verification capacity $B_i>0$, measured in witness or audit equivalents per epoch. The unit honest reserve requirement $r_0(\pi_{\min},\alpha)$ is anchored to the finite-sample release floor of the companion paper: $r_0\ge\lceil\ln(1/\alpha)/\ln(1/\pi_{\min})\rceil$. Maximum fully backed issuance is

$$ \lambda_{H,i}=B_i/r_0. $$

Let $\lambda_i$ be actual issuance and define **epistemic leverage**

$$ L_i=\lambda_i/\lambda_{H,i}\ge 1, \qquad \rho_i^{\mathrm{res}}=1/L_i. $$

The unbacked issuance flow is $P_i=(\lambda_i-\lambda_{H,i})_+$. If phantom liability decays at rate $\delta_{\mathrm{decay}}$, its stock follows

$$ H_i(t)=(1-\delta_{\mathrm{decay}})H_i(t-1)+P_i(t), \qquad H_i^*=P_i/\delta_{\mathrm{decay}}. $$

The stock is "off-balance-sheet" in the precise sense that formal reports count the issuance as backed while the reserve ratio counts only externally verified capacity. Internal self-verification does not change $B_i$, $L_i$, or $H_i$; it can only change the reported solvency $\hat{\rho}_i$.

Let $E_i(0)=E_0$ be initial equity. During each epoch, solve the balance-sheet and market system on the set of alive institutions, with total leverage $\sum_j L_j$ taken over alive firms and market size $V_{\mathrm{mkt}}(t)=N_{\mathrm{alive}}(t)v_0$, matching the simulation's alive-firm denominator. Equity evolves as
$$ E_i(t+1)=E_i(t)+R_i(t)-C_i(t)-\mathrm{pen}_i(t)-\mathrm{shock}^{\mathrm{priv}}_i(t), $$
where $C_i(t)=c_V\lambda_{H,i}+c_{\mathrm{rub}}P_i(t)+F_{\mathrm{fix}}$, $\mathrm{pen}_i(t)$ is the expected detected-issuance penalty, and $\mathrm{shock}^{\mathrm{priv}}_i(t)=\phi_{\mathrm{priv},i}\ell H_i(t)$ on a shock epoch and zero otherwise. An institution defaults when $E_i(t+1)\le0$ and exits; defaulted firms are removed from the revenue denominator and from future averages. Profit-adapting firms update leverage by
$$ L_i(t+1)=\operatorname{clip}\!\left(L_i(t)+\eta\big(mr_i(t)-mc_{\mathrm{exp}}(t)\big)+\epsilon_i(t),\,1,\,L_{\mathrm{cap}}\right), $$
with step size $\eta$, idiosyncratic noise $\epsilon_i(t)$, marginal revenue per unit of issuance
$$ mr_i(t)=\frac{V_{\mathrm{mkt}}(t)}{\lambda_{H,i}}\frac{\sum_j L_j-L_i}{(\sum_j L_j)^2}, $$
and $mc_{\mathrm{exp}}(t)=c_{\mathrm{rub}}+p_{\mathrm{det}}(\bar{L}_t)c_{\mathrm{pen}}+p_{\mathrm{shock}}\phi_{\mathrm{priv}}\ell/\delta_{\mathrm{decay}}$. The factor $1/\lambda_{H,i}$ ensures dimensional consistency: $\partial R_i/\partial\lambda_i = \partial R_i/\partial L_i \cdot 1/\lambda_{H,i}$. The five committed solvent canaries remain at $L_i=1$.

Market revenue is

$$ R_i(L_i,L_{-i})=Nv_0\frac{L_i}{\sum_j L_j}. $$

An honest issuer pays verified cost $c_V$ per unit plus fixed overhead $F_{\mathrm{fix}}$; a rubber-stamping issuer pays $c_{\mathrm{rub}}\ll c_V$. Detection probability is

$$ p_{\mathrm{det}}(\bar{L})=\max\big(p_{\mathrm{audit}},\,p_0\bar{L}^{-\kappa}\big), \qquad \kappa>1, $$

where $p_{\mathrm{audit}}$ is a non-eroding external audit floor and $p_0\bar{L}^{-\kappa}$ represents second-oracle erosion as leverage rises. Detected phantom issuance costs $c_{\mathrm{pen}}P_i$. A correlated shock hits accumulated phantom stock with probability $p_{\mathrm{shock}}$ per epoch, with loss $\ell H_i(t)$, private share $\phi_{\mathrm{priv}}$, and socialized share $1-\phi_{\mathrm{priv}}$.

A **post-singularity institution** is an organization whose formal approval channel remains intact while its independent approval authority has been substantially displaced by a proposer's unverified signals. The present paper models the aggregate economic consequence of a population of such institutions; it does not estimate any actual institution.

The quality-debasement mechanism is a balance-sheet analogue of Gresham dynamics under unobservable quality (Akerlof, 1970). The hidden-liability and rehypothecation structure parallels neglected-tail-risk models (Gennaioli, Shleifer, & Vishny, 2012), while the cross-border threshold follows the logic of network-contagion phase transitions (Acemoglu, Ozdaglar, & Tahbaz-Salehi, 2015). Recent persuasion and monitor-evasion evidence motivates the behavioral parameters (Hackenburg et al., 2026; Hermann et al., 2026; Li et al., 2025; Taylor et al., 2026; Guan et al., 2025/2026).

## 2. Regime Dynamics

Let $x\in[0,1]$ be the share of institutions in surrender mode. Let $\Delta c=c_{\mathrm{hon}}-c_{\mathrm{rub}}>0$ be the verification savings, $\gamma x$ the competitive throughput penalty borne by honest holdouts, $p_{\mathrm{det}}(x)=\max(p_{\mathrm{audit}},p_0(1-x)^\kappa)$ the detection probability, and $\Delta L_{\mathrm{priv}}\ge 0$ the private liability differential. The private payoff advantage of surrender is

$$ \Delta U(x)=\Delta c+\gamma x-p_{\mathrm{det}}(x)c_{\mathrm{pen}}-\Delta L_{\mathrm{priv}}. $$

Under replicator dynamics $\dot{x}=x(1-x)\Delta U(x)$:

1. If $\Delta U(1)<0$, $x^*=0$ is uniquely globally stable.
2. If $\Delta U(0)<0<\Delta U(1)$, there is a unique unstable critical mass $x_{\mathrm{crit}}$ solving $\Delta U(x_{\mathrm{crit}})=0$; initial shares below it recover to $x^*=0$, shares above it cascade to the all-surrender equilibrium.
3. If $\Delta U(0)>0$, surrender is globally stable from any positive initial share.

The audit-floor corollary defines the natural passive-detection level $p_{\mathrm{nat}}=p_0(1-x_{\mathrm{crit}}(0))^\kappa$ and elimination threshold

$$ p_{\mathrm{audit}}^*=\frac{\Delta c+\gamma-\Delta L_{\mathrm{priv}}}{c_{\mathrm{pen}}}. $$

Below $p_{\mathrm{nat}}$, weak audits leave the tipping threshold unchanged; between $p_{\mathrm{nat}}$ and $p_{\mathrm{audit}}^*$, the threshold rises linearly; above $p_{\mathrm{audit}}^*$, the fully surrendered equilibrium is eliminated. In a reduced-form illustration with $\Delta c=1.5$, $\gamma=0.5$, $p_0=0.5$, $\kappa=2$, $c_{\mathrm{pen}}=4$, and $\Delta L_{\mathrm{priv}}=0.8$, these give $x_{\mathrm{crit}}=0.3404$, $p_{\mathrm{nat}}=0.2175$, and $p_{\mathrm{audit}}^*=0.30$. That illustration is a stylized game; the balance-sheet calibration below produces its own cliff at approximately $0.3685$.

![The audit-elimination cliff: weak audits leave the critical surrender share unchanged, intermediate audits raise it linearly, and audits above the elimination cliff remove the fully surrendered equilibrium.](figures/fig3_token_audit_cliff.png){width=5.0in}

**Figure 1.** Audit-elimination cliff in the reduced-form tipping game, calibrated so the cliff matches the 36.85% balance-sheet threshold. Below the natural passive floor, audits do not move the threshold; above the cliff, the fully captured equilibrium cannot hold.

### 2.1 Execution-Layer vs. Specification-Layer Concealment

Surrender can occur at two layers. In execution-layer systems, untested generated code reaches production and runtime failures surface at rate $q_{\mathrm{exec}}$. In specification-layer systems, a proof kernel may check every local step while the human specification boundary remains unverified; semantic drift is concealed at a lower rate $q_{\mathrm{spec}}\ll q_{\mathrm{exec}}$.

In a synthetic coupled model, kernel-checked proof artifacts with an unverified human specification boundary stretched mean defect concealment lag from 5.14 to 33.88 cycles, raised the 95th-percentile hidden-liability ratio from 15 to 100, and lowered the private surrender tipping point from $x_{\mathrm{crit}}=0.3404$ to $0.1474$ at a verification-cost saving of $\Delta c=1.50$. At $\Delta c=2.50$, the execution-layer model remained in a tipping regime ($x_{\mathrm{crit}}=0.0688$) while the specification-layer model moved to dominant surrender. Faster local checking did not remove the specification risk; it hid it longer.

## 3. Balance-Sheet Theorems and Stress Tests

**Theorem 1 (Epistemic Gresham's law).** A fully solvent industry with $\bar{L}=1$ is profitable iff $v_0>c_V\lambda_H+F_{\mathrm{fix}}$. Above the Gresham threshold

$$ L_{\mathrm{Gresham}}=\frac{v_0}{c_V\lambda_H+F_{\mathrm{fix}}}, \qquad \rho_{\mathrm{Gresham}}\triangleq\frac{1}{L_{\mathrm{Gresham}}}, $$

a strictly solvent holdout earns $v_0/\bar{L}-(c_V\lambda_H+F_{\mathrm{fix}})<0$ in calm epochs and is driven bankrupt before any safety failure occurs. Bad verification does not merely hide risk; it can eliminate the honest competition that would have produced evidence.

**Proof.** At a fully solvent symmetric industry $\bar L=1$, profit per unit is $v_0-(c_V\lambda_H+F_{\mathrm{fix}})$, which is positive exactly when the displayed inequality holds. For any $\bar L>L_{\mathrm{Gresham}}=v_0/(c_V\lambda_H+F_{\mathrm{fix}})$, a holdout with $L_i=1$ earns $v_0/\bar L-(c_V\lambda_H+F_{\mathrm{fix}})<0$, so repeated calm periods deplete its equity until default; the loss occurs before any nonzero shock. $\square$

**Theorem 2 (Red-Queen spiral and audit-elimination cliff).** Let $A=v_0(N-1)/N$ and $mc_0=c_{\mathrm{rub}}+p_{\mathrm{shock}}\phi_{\mathrm{priv}}\ell/\delta_{\mathrm{decay}}$, where $\delta_{\mathrm{decay}}$ makes $mc_0$ the steady-state (undiscounted) shock-liability cost. At symmetric leverage $L$, marginal revenue per unit of issuance is $MR(L)=A/(\lambda_H L)$ and marginal cost is $MC(L)=mc_0+p_{\mathrm{det}}(L)c_{\mathrm{pen}}$. If $MR(1)<MC(1)$ so $L=1$ is locally stable, but $MR-MC$ becomes positive at higher $L$, an unstable $L_{\mathrm{crit}}>1$ separates the solvent equilibrium from a high-leverage insolvent equilibrium. Individual firms treat the sector-wide erosion $p_{\mathrm{det}}(\bar{L})$ as parametric (or lagged $\bar{L}_{t-1}$) when choosing $L_i$, so the partial derivative of $p_{\mathrm{det}}$ with respect to $L_i$ is treated as zero. Under the audit floor, $p_{\mathrm{det}}(L)=\max(p_{\mathrm{audit}},p_0L^{-\kappa})$.

At strict inequality $p_{\mathrm{audit}}<p_{\mathrm{audit}}^*=p_0L_{\mathrm{crit}}^{-\kappa}$, a lower-leverage insolvent equilibrium
$$ L_{\mathrm{insolv}}(p_{\mathrm{audit}})=\min\!\left(L_{\max},\,\frac{A/\lambda_H}{mc_0+p_{\mathrm{audit}}c_{\mathrm{pen}}}\right)>L_{\mathrm{crit}} $$
survives. At $p_{\mathrm{audit}}=p_{\mathrm{audit}}^*$, $L_{\mathrm{insolv}}$ collides with $L_{\mathrm{crit}}$ in a tangent kink $MR(L_{\mathrm{crit}})=MC(L_{\mathrm{crit}})$. For $p_{\mathrm{audit}}>p_{\mathrm{audit}}^*$, $MR(L)<MC(L)$ strictly for all $L\ge1$, making $L^*=1$ unique. When $L_{\mathrm{Gresham}}<L_{\mathrm{insolv}}(p_{\mathrm{audit}})$—for example $1.5385<2.2$ under the 15% audit—weak audits still bankrupt honest holdouts while draining leveraged firms' equity through fines.

**Proof.** Rearrange $MR(L)=MC(L)$ with the audit floor active: $A/(\lambda_H L)=mc_0+p_{\mathrm{audit}}c_{\mathrm{pen}}$, whose positive solution is $L_{\mathrm{insolv}}$. At $p_{\mathrm{audit}}^*$ the erosion term equals the audit floor at $L_{\mathrm{crit}}$, so $p_{\mathrm{audit}}^*=p_0L_{\mathrm{crit}}^{-\kappa}$. Above this value, $MC$ is bounded below by $mc_0+p_{\mathrm{audit}}^*c_{\mathrm{pen}}$ while $MR\le MR(1)$; the tangency condition implies strict inequality for all $L\ge1$ except the boundary, so $L^*=1$ is the unique equilibrium. $\square$

**Theorem 3 (Rehypothecation invariance and prudential equivalence).** Internal self-verification leaves real trajectories $(L_t,H_t,E_t)$ invariant while driving reported solvency toward one. Full solvency can be restored either by an audit floor above $p_{\mathrm{audit}}^*$ or by liability internalization sufficient to make $MR<MC$ for all $L\ge1$. A binding reserve floor $\rho_i^{\mathrm{res}}\ge\rho_{\min}>\rho_{\mathrm{Gresham}}$ caps $L$ below the Gresham threshold and prevents both Gresham and Minsky cascades even with $p_{\mathrm{audit}}=0$, though residual fractional-reserve social losses remain proportional to $L_{\mathrm{cap}}-1$.

**Proof.** Internal self-verification changes only the reported quantity $\hat{\rho}_i$; the state variables $(L_t,H_t,E_t)$ and their update equations depend on $B_i$ and external penalties, so trajectories are unchanged. An audit floor above $p_{\mathrm{audit}}^*$ makes $MR<MC$ for all $L\ge1$ by Theorem 2, and the same inequality is obtained by raising $\phi_{\mathrm{priv}}$ until the shock-cost term exceeds the maximum net marginal revenue. A reserve floor $\rho_{\min}$ imposes $L\le L_{\mathrm{cap}}=1/\rho_{\min}<L_{\mathrm{Gresham}}$, so the high-leverage equilibrium is outside the feasible set; residual social loss follows from the remaining unbacked flow $(L_{\mathrm{cap}}-1)\lambda_H$. $\square$

In the calibrated balance-sheet model ($N=40$, 80 epochs, 100 paired histories, 5 committed solvent canaries), analytic thresholds are $L_{\mathrm{Gresham}}=1.5385$ and $p_{\mathrm{audit}}^*=0.3685$. Representative regimes are:

| Regime | Leverage · defaults | Outcome |
| :--- | :--- | :--- |
| Healthy solvent market | 1.0x · 0.0% | 100% honest survival |
| Unregulated competition | 4.9x · 57.9% | 0% honest survival; synchronized crash |
| Circular self-verification | 4.9x reported as 1.0x · 57.9% | Same real losses; reported solvency near one |
| Weak 15% audit | 2.2x · 80.1% | Worse than no audit; honest firms still eliminated |
| Strong 40% blinded audit | 1.0x · 0.0% | Solvency and honest survival restored |
| Full board liability | 1.0x · 0.0% | Private balance sheets self-police |
| 70% reserve floor | 1.4x · 0.1% | Solvent with 13.6/firm model-unit overhang |

The exact policy conclusion is narrow: an audit must be strong enough and independent enough to cross the elimination cliff, or liability must be internalized, or reserves must bind below the Gresham threshold. A weak audit is not a partial remedy; in this model it increases defaults while still eliminating honest holdouts.

![Verification insolvency scenarios across leverage, defaults, and socialized tail loss.](figures/fig5_verification_insolvency.png){width=5.4in}

**Figure 2.** Balance-sheet stress tests for the seven regimes in the table: unregulated competition and circular self-verification produce the same real losses; a weak 15% audit raises defaults; strong blinded audits, full liability, and a reserve floor restore solvency, with the reserve floor leaving a residual overhang.

## 4. Core–Periphery Extension

Now consider two regions $r\in\{C,P\}$ with a shared reserve requirement $r_0$, shared rubber-stamping cost $c_{\mathrm{rub}}$, and maximum issuance $\lambda_{\max}$. Domestic verification capacity differs:

$$ \lambda_{H,C}=B_C/r_0,\qquad \lambda_{H,P}=B_P/r_0=\theta\lambda_{H,C},\quad \theta\in(0,1). $$

The periphery has higher verified cost $c_{V,P}>c_{V,C}$, thinner enforcement, and lower private liability internalization. Optional imported verification $\lambda_{\mathrm{imp}}$ from the core produces backed capacity $\tilde{\lambda}_{H,P}=\lambda_{H,P}+\lambda_{\mathrm{imp}}$, dependency $\mathrm{Dep}_P=\lambda_{\mathrm{imp}}/\tilde{\lambda}_{H,P}$, and rent transfer $w_V\lambda_{\mathrm{imp}}$.

Cross-border second-oracle coupling is modeled as

$$ \bar{\rho}^{\mathrm{eff}}_r=(1-\omega_{\mathrm{ora}})\bar{\rho}_r+\omega_{\mathrm{ora}}\bar{\rho}_{-r}, \qquad p_{\mathrm{det},r}=\max\big(p_{\mathrm{audit},r},\,p_{0,r}(\bar{\rho}^{\mathrm{eff}}_r)^\kappa\big). $$

Define the steady-state shock-cost term $mc_{\mathrm{shock},r}\triangleq p_{\mathrm{shock}}\phi_{\mathrm{priv},r}\ell/\delta_{\mathrm{decay}}$. In addition to a shared shock, the core absorbs spillover $\psi\omega_{\mathrm{ora}}\bar{H}_P$ from the periphery's phantom stock. Three results follow.

**Proposition 4 (Reserve-scarcity amplification and asymmetric timing).** At full solvency, marginal revenue in region $r$ is $(v_{0,r}/\lambda_{H,r})(N_r-1)/N_r$. Because $\lambda_{H,P}=\theta\lambda_{H,C}$ appears in the denominator, whenever $v_{0,P}/v_{0,C}>\theta$, the first unbacked unit yields higher marginal revenue in the periphery than in the core despite the periphery's smaller market. With thinner enforcement, the periphery can satisfy $MR_P>MC_P$ while the core satisfies $MR_C<MC_C$, so the periphery starts in dominant surrender and tips earlier.

**Proof.** Write $MR_r(\lambda_{H,r})=(v_{0,r}/\lambda_{H,r})(N_r-1)/N_r$. Substituting $\lambda_{H,P}=\theta\lambda_{H,C}$ and comparing regions gives
$$ \frac{MR_P}{MR_C}=\frac{v_{0,P}/v_{0,C}}{\theta}\cdot\frac{(N_P-1)/N_P}{(N_C-1)/N_C}. $$
For equal region sizes $N_P=N_C$, this reduces to $(v_{0,P}/v_{0,C})/\theta$, which exceeds one under the stated condition; the general expression retains the finite-market factor when sizes differ. The marginal-cost ordering follows from the stated thin-enforcement parameters, so the sign of $MR_r-MC_r$ differs across regions and the periphery tips first. $\square$

**Proposition 5 (Cross-border contagion threshold).** Suppose the core is locally solvent-stable in autarky and starts at $\bar{\rho}_C=1$, while the periphery collapses to $\rho_{P,\min}=\lambda_{H,P}/\lambda_{\max}$. Suppose the non-triviality condition
$$ c_{\mathrm{rub}}+mc_{\mathrm{shock},C}<MR_C(\lambda_{H,C})<c_{\mathrm{rub}}+mc_{\mathrm{shock},C}+p_{0,C}c_{\mathrm{pen},C} $$
holds, so the base below is strictly between zero and one. Without a core audit floor, the core flips to dominant surrender iff

$$ \omega_{\mathrm{ora}}>\omega_{\mathrm{crit}}=\frac{1-\left(\frac{MR_C(\lambda_{H,C})-c_{\mathrm{rub}}-mc_{\mathrm{shock},C}}{p_{0,C}c_{\mathrm{pen},C}}\right)^{1/\kappa}}{1-\rho_{P,\min}}. $$

**Proof.** At the flip point, the core's effective reserve ratio makes detection fall to the level where $MR_C-c_{\mathrm{rub}}-mc_{\mathrm{shock},C}=p_{0,C}c_{\mathrm{pen},C}(\bar{\rho}^{\mathrm{eff}}_C)^\kappa$. Solving for $\bar{\rho}^{\mathrm{eff}}_C$ and substituting $\bar{\rho}^{\mathrm{eff}}_C=(1-\omega_{\mathrm{ora}})\cdot1+\omega_{\mathrm{ora}}\rho_{P,\min}$ yields the displayed threshold. The non-triviality condition ensures the root is interior and real. $\square$

The calibrated delay is dynamic rather than instantaneous: after the periphery tips at epoch 2, its effective reserve erodes gradually over about 13 epochs, so the core's coupling-weighted reserve crosses its threshold and tips at epoch 15.3 under $\omega=0.20$, not at the first epoch.

**Proposition 6 (Global trilemma).** Above the threshold, three responses are possible: (i) a unilateral core audit shield preserves the core while the periphery remains insolvent and the core bears spillover; (ii) imported verification restores both regions if $c_{V,P}\lambda_{H,P}+w_V\lambda_{\mathrm{imp}}+F_P<v_{0,P}$, at the price of positive dependency and rent transfer; or (iii) local capacity building raises $\lambda_{H,P}$ and lowers $c_{V,P}$, restoring global solvency with zero dependency and no rent outflow.

**Proof.** Leaving $\lambda_{H,P}$ at its low autarky level and raising only $p_{\mathrm{audit},C}$ above the core threshold in Proposition 5 removes the core's flip condition but does not change the periphery's marginal-revenue exceedance, proving (i). Imported capacity replaces $\lambda_{H,P}$ by $\tilde{\lambda}_{H,P}>\lambda_{H,P}$; the displayed inequality is exactly the periphery's solvent profit condition with import rent included, and any $\lambda_{\mathrm{imp}}>0$ yields $\mathrm{Dep}_P>0$, proving (ii). Raising local $\lambda_{H,P}$ and lowering $c_{V,P}$ satisfies the same condition with $\lambda_{\mathrm{imp}}=0$, giving zero dependency and zero rent, proving (iii). $\square$

In the calibrated two-region stress test ($N_C=N_P=20$, 80 epochs, 100 paired histories), $MR_C=1.900<MC_C=2.230$ while $MR_P=3.087>MC_P=0.765$, and $\omega_{\mathrm{crit}}=0.0958$ (9.58%). Representative outcomes are:

| Regime | Periphery / core behavior | Foreign standing · periphery equity |
| :--- | :--- | :--- |
| Autarky, $\omega=0$ | Periphery tips at epoch 2; core stays at 1.00 | 0% foreign · 23.2 |
| Low coupling, $\omega=0.08$ | Periphery tips at epoch 2; core stays solvent | 0% foreign · 20.8 |
| Global coupling, $\omega=0.20$ | Periphery tips at epoch 2; core tips at epoch 15.3 | 0% foreign · 21.0 |
| Core audit shield | Periphery collapses; core saved by audit floor | 0% foreign · 15.3 |
| Imported verification | Both restored | 53% foreign · 12.7 after rent drain |
| Domestic capacity | Both restored | 0% foreign · 22.5 |

The equity figures are model units, not currency. The domestic-capacity outcome retains nearly double the periphery equity of imported verification (22.5 vs. 12.7) while eliminating foreign dependency.

![Core-periphery contagion, firewalls, dependency, and sovereignty across the six stress-test regimes.](figures/fig7_core_periphery.png){width=5.5in}

**Figure 3.** Two-region stress tests. The reserve-thin periphery tips early; under high coupling the core collapses with a delay; imported verification restores solvency but leaves foreign dependency, while local capacity building restores both solvency and sovereignty.

## 5. The Capability–Standing Gap

Capability is not a scalar cause of institutional surrender. It enters through four channels with different signs.

| Channel | Principal formal effect | Effect on standing |
| :--- | :--- | :--- |
| Generation $C_{\mathrm{gen}}$ | Raises proposal volume, leverage ceiling, output scale | Does not create external acquisition or standing |
| Persuasion $C_{\mathrm{pers}}$ | Raises causal approval capture $\Delta_{\mathrm{cap}}$ when approval is unblinded | Can capture a human signature at fixed witness and rule |
| Evasion $C_{\mathrm{evade}}$ | Lowers effective detection probability and audit validity | Erodes second-oracle monitoring |
| Verification $C_{\mathrm{ver}}$ | Raises external reserve capacity, lowers verified cost, raises audit floor | Can expand standing and move the system toward a sovereign regime |

The four interpretive regimes are **Eroding** (verification scarce relative to generation), **Counterfeit** (fast local verification with blind global soundness, enabled by persuasion and evasion), **Surrendered** (independent standing collapsed), and **Sovereign** (verification scaled with standing). The operative structure is the **capability–standing gap**, not raw intelligence. A reduced-form 10×10 capability–verification grid holding persuasion and evasion fixed yields 70 unbacked/eroding-or-counterfeit points, 20 surrendered points, and 10 sovereign/chartered points; equal scalar-mean capability can produce opposite outcomes depending on whether capability is allocated to verification or generation. Varying persuasion and evasion separates the Eroding and Counterfeit cases, which the fixed-channel grid does not separately parameterize. In a 60-node directed-network sweep over a 5×5 generation–verification grid, high generation with low verification tips to the surrendered regime, while low generation with high verification remains chartered; raising verification at fixed generation moves outcomes upward. In a two-region capability stress test, a well-verified core stays solvent while a thin-reserve periphery tips, and a marginal core at 0.70 verification is dragged from a bifurcated outcome into surrender under high coupling.

These are synthetic stress tests, not empirical forecasts. The human and model capability-ladder extension is pre-registered but not yet run. No real institution is classified as a world from these scores.

![The four-world judgment matrix: four dials and a reality check.](figures/fig3_four_world_matrix.png){width=5.6in}

**Figure 4.** The four interpretive regimes and the four channels. World 2 is the fast-verification trap: local checking speeds up while global soundness stays blind. World 4 layers independent checks and external proof rather than trusting a single universal checker.

## 6. Scope and Non-Claims

The balance-sheet and core–periphery models are stylized. Parameters are synthetic, $r_0$ is anchored to a finite-sample statistical requirement rather than an observed audit price, and no actual institution's balance sheet, country's economy, or regulatory regime is estimated. The capability model is a synthesis of stress-test mechanisms, not a claim that capability alone determines institutional outcomes. The four regime labels are an interpretive map of the model's output, not empirical classifications.

## 7. Verification

No machine-checked Lean asset covers the analytic theorems in this paper; proofs are given in the text and, for the core–periphery propositions, follow from the stated marginal-revenue and threshold algebra. The reduced-form tipping model is summarized in Figure 1, the balance-sheet stress tests in the balance-sheet table and Figure 2, the two-region results in the core–periphery table and Figure 3, and the capability regimes in Figure 4. All runs are synthetic and parameterized; none is a field study. The replication archive for this paper is available at https://doi.org/10.5281/zenodo.25541995.

## Appendix A: Calibration Parameters

| Component | Parameter | Value |
| :--- | :--- | :--- |
| Reduced-form tipping | $\Delta c,\gamma,p_0,\kappa,c_{\mathrm{pen}},\Delta L_{\mathrm{priv}}$ | $1.5,\,0.5,\,0.5,\,2,\,4,\,0.8$ |
| Reduced-form thresholds | $x_{\mathrm{crit}},\,p_{\mathrm{nat}},\,p_{\mathrm{audit}}^*$ | $0.3404,\,0.2175,\,0.30$ |
| Specification vs. execution | $q_{\mathrm{exec}},\,q_{\mathrm{spec}}$, trials | $0.20,\,0.03,\,2000$ |
| Specification vs. execution | concealment lag; 95th-percentile hidden liability | $5.14$ vs. $33.88$ cycles; $15$ vs. $100$ |
| Specification vs. execution | tipping point at $\Delta c=1.50$; at $\Delta c=2.50$ | $0.3404$ vs. $0.1474$; exec $0.0688$, spec dominant |
| Balance sheet | $N$ (5 canaries + 35 adaptive), $T$, seeds | $40,\,80,\,100$ |
| Balance sheet | $v_0,c_V,c_{\mathrm{rub}},F_{\mathrm{fix}},\lambda_H$ | $2.0,\,1.10,\,0.05,\,0.20,\,1.0$ |
| Balance sheet | $p_0,\kappa,c_{\mathrm{pen}},p_{\mathrm{shock}},\delta_{\mathrm{decay}}$ | $0.50,\,2,\,4.0,\,0.05,\,0.10$ |
| Balance sheet | $\ell,\phi_{\mathrm{priv}},L_{\max},E_0,\eta$ | $1.20,\,0.25,\,5.0,\,8.0,\,0.25$ |
| Balance sheet thresholds | $L_{\mathrm{Gresham}},\,p_{\mathrm{audit}}^*$ | $1.5385,\,0.3685$ |
| Balance sheet | social loss per firm, solvent baseline vs. unregulated/circular | $0.82$ vs. $47.45$ model units |
| Core–periphery | $N_C,N_P,T$, seeds | $20,\,20,\,80,\,100$ |
| Core–periphery | $\lambda_{H,C},\lambda_{H,P}$, $\omega_{\mathrm{crit}}$, $p_{\mathrm{audit},C}^*$ | $1.00,\,0.40,\,0.0958,\,0.4175$ |
| Core–periphery | $v_{0,C},v_{0,P}$; $c_{V,C},c_{V,P}$; $\lambda_{\max}$ | $2.00,1.30$; $1.10,1.35$; $4.00$ |
| Core–periphery | enforcement $(\phi_{\mathrm{priv}},p_0,c_{\mathrm{pen}},F)$: Core; Periphery | $(0.30,0.50,4.00,0.20)$; $(0.15,0.25,2.50,0.15)$ |
| Core–periphery | Core social loss, autarky vs. global coupling; Periphery autarky | $0.79$ vs. $47.44$; $87.44$ model units |
| Capability grid | grid; fixed persuasion, evasion | $10\times10$; $0.50,\,0.20$ |
| Network sweep | $N,T$, seeds, initial share | $60,\,30,\,60,\,0.45$ |
| Core–periphery capability | nodes per region, $T$, seeds, $C_{\mathrm{gen}}$ | $30,\,30,\,60,\,0.90$ |

## References

- Acemoglu, D., Ozdaglar, A., & Tahbaz-Salehi, A. (2015). Systemic risk and stability in financial networks. *American Economic Review*, 105(2), 564–608.
- Akerlof, G. A. (1970). The market for "lemons": Quality uncertainty and the market mechanism. *Quarterly Journal of Economics*, 84(3), 488–500.
- Clopper, C. J., & Pearson, E. S. (1934). The use of confidence or fiducial limits illustrated in the case of the binomial. *Biometrika*, 26(4), 404–413.
- Gennaioli, N., Shleifer, A., & Vishny, R. W. (2012). Neglected risks, financial innovation, and financial fragility. *Journal of Financial Economics*, 104(3), 452–468.
- Guan, M. Y., et al. (2025). *Monitoring Monitorability.* arXiv:2512.18311.
- Hackenburg, K., et al. (2026). *AI out-persuades expert humans in text-based dialogue.* arXiv:2606.16475.
- Hermann, E., Puntoni, S., Duckworth, A. L., & Cialdini, R. B. (2026). AI makes persuasion easier. Researchers must acknowledge and confront the risks. *Proceedings of the National Academy of Sciences*, 123(51), e2633062123.
- Kahneman, D. (2011). *Thinking, Fast and Slow.* Farrar, Straus and Giroux.
- Li, C., Phuong, M., & Siegel, N. Y. (2025). *LLMs Can Covertly Sandbag on Capability Evaluations Against Chain-of-Thought Monitoring.* arXiv:2508.00943. https://doi.org/10.48550/arXiv.2508.00943
- Minsky, H. P. (1986). *Stabilizing an Unstable Economy.* Yale University Press.
- Perez Denadai, E. (2026). *Jurisdictional Inversion and Epistemic Control: Competence, Standing, and Causal Approval Capture.* Companion paper in this series. https://doi.org/10.5281/zenodo.25541837
- Perez Denadai, E. (2026). *The Verification–Abdication Trap: Finite-Sample Reserve Floors and Blinded Causal-Capture Audits.* Companion paper in this series. https://doi.org/10.5281/zenodo.25541927
- Taylor, J., et al. (2026). *Evidence and Trends in AI Monitorability.* arXiv:2612.03862.

## License

This paper is released under the Creative Commons Attribution 4.0 International License (CC BY 4.0). You are free to share (copy and redistribute the material in any medium or format) and adapt (remix, transform, and build upon the material) for any purpose, even commercially, provided that you give appropriate credit, provide a link to the license, indicate if changes were made, and cite the work. Citation is the sole condition of use: any use of this work, in whole or in part, must cite The author.

Full license and legal code: https://creativecommons.org/licenses/by/4.0/
