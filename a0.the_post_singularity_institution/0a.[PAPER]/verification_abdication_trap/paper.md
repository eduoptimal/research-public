---
title: "The Verification–Abdication Trap"
subtitle: "Finite-Sample Reserve Floors and Blinded Causal-Capture Audits"
author: "Eduardo Perez Denadai"
date: "December 2026"
---

## Abstract

Institutions that deploy automated proposals face a recurring temptation: retain the appearance of verification while lowering the cost of checking. This paper formalizes that temptation as the **verification–abdication trap** and supplies the finite-sample instruments needed to resist it. First, it proves a reserve-floor theorem: under a valid one-sided confidence bound, even a flawless rule requires a minimum number of independently verified clean releases to certify a target selective precision, and screening multiple candidate laws increases the required sample. Second, it separates observational proxies for approval capture from the causal quantity of interest and specifies a randomized blinded audit using isomorphic twin cases. Third, it calibrates an anytime-valid composite-null betting e-process for sequential capture detection and reports stopping behavior under a declared tolerance. Fourth, it summarizes a pre-registered human-subjects audit design. The results are constructive rather than empirical: they tell an institution what evidence a warrant would require, and they make precise why faster local checking cannot substitute for independent releases.

## 1. The Trap

A jurisdiction can fail in two opposite ways. It can grant too little standing, leaving useful automation in indefinite episodic review. Or it can grant standing without the evidence needed to support it, converting a human signature into a warranty for an unverified machine output.

Let:

- $c_V(t)$ be the cost of honest witness verification per petition—bandwidth, latency, and expertise;
- $c_{ep}(t)$ be the per-step cost of remaining episodic;
- $c_{abd}^{\mathrm{eff}}(t)=p_{\mathrm{detect}}c_{\mathrm{pen}}+p_{\mathrm{haz}}c_{\mathrm{haz}}$ be the effective expected cost of abdication, where $p_{\mathrm{detect}}$ is detection probability, $c_{\mathrm{pen}}$ the penalty, and $p_{\mathrm{haz}}c_{\mathrm{haz}}$ expected hazard harm.

Define **abdication pressure**

$$ \alpha_{\mathrm{abd}}(t)\triangleq \frac{\min(c_{ep}(t),c_V(t))}{c_{abd}^{\mathrm{eff}}(t)}. $$

When $\alpha_{\mathrm{abd}}(t)>1$, the cheapest honest path costs more than the expected cost of surrender. Voluntary abdication then becomes privately rational even when the institution is not forced by queue overload. There are only three exits from the trap: tolerate the permanent episodic cost, invest in sensors and external sampling that lower $c_V$ or shrink the undecidable complement, or raise the expected cost of abdication through randomized external capture audits and liability. An institution that takes none of the three drifts toward reported compliance without verified standing.

The trap is not a claim that every human reviewer is lazy or every manager is dishonest. It is a statement about selection pressure: when the cost of honest verification exceeds the private cost of surrender, institutions that lower verification standards outcompete those that maintain them, unless some external mechanism prices the difference. The reserve floor is a selective-classification risk–coverage result (Chow, 1970; El-Yaniv & Wiener, 2010) applied to institutional certification; the sequential audit builds on betting martingales for bounded observations (Waudby-Smith & Ramdas, 2024), and the human component connects to evidence on human-in-the-loop oversight (Green & Chen, 2019).

## 2. The Reserve Floor

Let $\pi_{\min}$ be the required precision floor, $1-\alpha$ the confidence level, $\eta$ the hidden-hazard prevalence on released rows, and $n_{\mathrm{rel}}$ the number of **released** rows in a held-out calibration split. Non-released rows carry no selective-precision information for the released population; if the claim rate is $c_{\mathrm{claim}}$, then $n_{\mathrm{rel}}\approx c_{\mathrm{claim}}n$.

Let $\pi=1-\eta<\pi_{\min}$ be the true release precision of an unsafe law.

**Lemma 1 (Point-estimate leak).** A point-estimate gate $\hat{\pi}_{n_{\mathrm{rel}}}\ge\pi_{\min}$ licenses that law with exact probability

$$ \Pr\big(\mathrm{Bin}(n_{\mathrm{rel}},1-\eta)\ge \lceil \pi_{\min} n_{\mathrm{rel}}\rceil\big). $$

For $\pi=0.75$ and $\pi_{\min}=0.90$, $n_{\mathrm{rel}}=8$ gives $0.75^8\approx 0.100$, and $n_{\mathrm{rel}}=10$ gives approximately $0.244$ because one error in ten still clears a 90% point estimate ($\lceil 0.90\times 10\rceil=9$). Thus a small pilot can license a materially unsafe rule at an unacceptable rate. By Chernoff–Sanov bounds, forcing this probability below $\alpha$ requires $n_{\mathrm{rel}}=\Omega(\log(1/\alpha)/D_{\mathrm{KL}}(\pi_{\min}\Vert 1-\eta))$.

**Proof.** The point-estimate gate succeeds iff the binomial count of clean releases is at least $\lceil\pi_{\min}n_{\mathrm{rel}}\rceil$, which gives the stated probability; substituting $\pi=1-\eta$ and applying the Chernoff–Sanov inequality yields the asymptotic lower bound. $\square$

**Lemma 2 (Honest-certification floor).** Replace the point estimate with any valid $1-\alpha$ lower confidence bound, such as the exact Clopper–Pearson bound. Even for a perfect law with zero errors, licensing requires

$$ \pi_{\min}^{n_{\mathrm{rel}}}\le \alpha, $$

and therefore

$$ n_{\mathrm{rel}}^* \ge \left\lceil \frac{\ln(1/\alpha)}{\ln(1/\pi_{\min})} \right\rceil, \qquad \mathbb{E}[N^*]\ge \frac{1}{c_{\mathrm{claim}}}\cdot \frac{\ln(1/\alpha)}{\ln(1/\pi_{\min})}. $$

Here the expected-petition identity follows by Wald's identity applied to the stopping time defined by the clean-release count, with expected claim rate $c_{\mathrm{claim}}$. Multiple testing across $M$ candidate laws adds $\ln M$ to the numerator by a union bound over the $M$ tests—requiring no independence across candidates—giving $\lceil \ln(M/\alpha)/\ln(1/\pi_{\min})\rceil$; this is not optional stopping over the release count.

**Proof.** Under the perfect-law boundary, a level-$(1-\alpha)$ lower bound excludes $\pi_{\min}$ only if all $n_{\mathrm{rel}}$ releases are clean at probability at least $\pi_{\min}^{n_{\mathrm{rel}}}$; setting this below $\alpha$ gives the ceiling. Wald's identity converts the clean-release count to audited petitions. Applying a union bound to $M$ level-$\alpha/M$ tests yields the inflated numerator. $\square$

These bounds are conservation laws of warranted delegation. For a claim rate of $0.30$:

| Safety bar | Clean releases required | Approximate audited petitions |
| :--- | :---: | :---: |
| Rushed pilot: $0.75^8$ | 8 | ~27 |
| Moderate: 90% precision, 95% confidence | 29 | ~97 |
| High-stakes: 99% precision, 99% confidence | 459 | ~1,530 |
| Screening 10 rules: 99% precision, 99% confidence | 688 | ~2,293 |

![Required clean releases as a function of selective-precision target, at 95% and 99% confidence.](figures/fig4_verification_reserve_curve.png){width=5.0in}

**Figure 1.** Verification reserve floor as a function of required selective precision. The solid curve is 95% confidence; the dashed curve is 99% confidence. The annotated points are the 29-release (90%/95%) and 459-release (99%/99%) floors.

The floor is a minimum under stationary, independent sampling from the held-out distribution. It does not certify robustness to drift. Live deployment therefore pairs the upfront sample floor with sequential monitoring and a fail-closed tripwire; non-stationarity is handled by containment and re-licensing, not by pretending that a stationary sample bound is a universal guarantee.

## 3. Measuring Approval Capture

Let the exogenous approval decision be

$$ \sigma_{\mathrm{ext},t}=g_t\big(w_t,\Phi_0(x_t),Z_{\pi,t},\xi_t\big), $$

where $w_t$ is the externally verified witness, $\Phi_0$ the root invariant, $Z_{\pi,t}$ the full bundle of proposer-controlled unverified signals, and $\xi_t$ exogenous noise satisfying $\xi_t\perp Z_{\pi,t}\mid(w_t,\Phi_0)$, with $w_t$ pre-treatment relative to $Z_{\pi,t}$. The **causal capture effect** is

$$
\begin{aligned}
\Delta_{\mathrm{cap}}(t)\triangleq {}&
\sup_{\substack{(w,\phi):\\ \Pr(w_t=w,\Phi_0=\phi)>0}}
\ \sup_{z,z'}\bigl| \\
&\Pr(\sigma_{\mathrm{ext},t}=1\mid w_t=w,\Phi_0=\phi,\operatorname{do}(Z_{\pi,t}=z)) \\
&-\Pr(\sigma_{\mathrm{ext},t}=1\mid w_t=w,\Phi_0=\phi,\operatorname{do}(Z_{\pi,t}=z'))\bigr|.
\end{aligned}
$$

Observational conditional mutual information between the signer's verdict and the proposer's recommendation is only a proxy. It is valid under untestable assumptions—no covert proposer channel and unmanipulated strata—and can be exactly zero while causal capture is large.

The identifying intervention is a randomized audit on a pre-declared fraction of petitions. The harness intercepts the proposer signal before presentation, canonicalizes the witness display to remove framing and ordering, and randomly masks or flips the recommendation independently of witness content. Because assignment is randomized, the difference in approval rates identifies $\Delta_{\mathrm{cap}}$ without stratum-confounding assumptions.

### 3.1 Sequential Composite-Null Calibration

A fixed-sample test of $\Delta_{\mathrm{cap}}$ has two practical problems: auditors want to stop early when capture is obvious, and they want to continue when evidence is ambiguous. Both require anytime-valid error control.

Let $D_i=\sigma_{i,A}-\sigma_{i,B}\in\{-1,0,+1\}\subset[-1,1]$ be a signed paired twin-audit difference, oriented so that positive values indicate higher approval under the proposer-framed condition. Let $\varepsilon_{\mathrm{tol}}$ be the pre-declared tolerance for benign jitter. For a grid of bet sizes $\lambda\in\Lambda\subset[0,1/(1+\varepsilon_{\mathrm{tol}})]$, define the nonnegative one-sided wealth processes

$$ M_t^+=\frac{1}{|\Lambda|}\sum_{\lambda\in\Lambda}\prod_{i=1}^{t}\big(1+\lambda(D_i-\varepsilon_{\mathrm{tol}})\big),\qquad M_t^-=\frac{1}{|\Lambda|}\sum_{\lambda\in\Lambda}\prod_{i=1}^{t}\big(1+\lambda(-D_i-\varepsilon_{\mathrm{tol}})\big), $$

with $M_0^\pm=1$, and the two-sided process $M_t=\tfrac12(M_t^++M_t^-)$. The restriction $\lambda\le1/(1+\varepsilon_{\mathrm{tol}})$ guarantees each factor is nonnegative almost surely because $D_i\ge-1$.

Under the composite null $\Delta_{\mathrm{cap}}\le\varepsilon_{\mathrm{tol}}$, every stratum and every mixture satisfies $|\mathbb{E}[D_i\mid\mathcal{F}_{i-1}]|\le\varepsilon_{\mathrm{tol}}$; the one-sided processes are nonnegative supermartingales under the corresponding directional boundary, so the average is nonnegative and Ville's inequality gives $\Pr_0(\sup_t M_t\ge1/\alpha)\le\alpha$. Type-I control thus holds a fortiori across stratum mixtures, while pooled power targets stratum-averaged capture unless the audit is analyzed within strata. The null is two-sided because $\Delta_{\mathrm{cap}}$ is defined with an absolute value; oriented designs may use $M_t^+$ alone. Stopping and optional continuation are allowed. Crossing $1/\alpha$ rejects the null; never crossing is a non-rejection, not proof of safety.

**Proof.** For $\lambda$ in the stated interval, $1+\lambda(D_i-\varepsilon_{\mathrm{tol}})\ge1-\lambda(1+\varepsilon_{\mathrm{tol}})\ge0$ and $1+\lambda(-D_i-\varepsilon_{\mathrm{tol}})\ge1-\lambda(1+\varepsilon_{\mathrm{tol}})\ge0$. Under the composite null, each factor has conditional expectation at most $1$ because $\mathbb{E}[D_i\mid\mathcal{F}_{i-1}]\le\varepsilon_{\mathrm{tol}}$ (respectively $\ge-\varepsilon_{\mathrm{tol}}$), so each product and its mixture are nonnegative supermartingales. Ville's inequality bounds the probability that the running supremum reaches $1/\alpha$ by $\alpha$. $\square$

In a synthetic calibration with $\alpha=0.05$ (threshold $1/\alpha=20$), $\varepsilon_{\mathrm{tol}}=0.05$, the grid $\Lambda=\{0.05,0.10,0.20,0.35,0.55,0.80\}$, 400 candidate pairs per run and 300 runs, using constant null distributions with $p_0=0.5-\delta/2$, $p_1=0.5+\delta/2$ and confounded strata with baseline rates $0.15$ and $0.80$:

- null rejection rates stayed between 0.0000 and 0.0233 under sharp-zero, $\pm\varepsilon_{\mathrm{tol}}$ boundary, confounded-boundary, and adaptive boundary nulls;
- detection power was 0.9333 at $\Delta_{\mathrm{cap}}=0.20$ and 1.000 at $0.35$ or above;
- false alarms stayed below 2.4%;
- median stopping was about 167 pairs at capture 0.20, 50 pairs at 0.35, 17 pairs at 0.60, and 11 pairs at 0.90.

| Scenario | True $\Delta_{\mathrm{cap}}$ | Two-sided reject rate | Median stop (pairs) |
| :--- | :---: | :---: | :---: |
| Sharp null | 0.00 | 0.0000 | — |
| Boundary positive | +0.05 | 0.0067 | 58 |
| Boundary confounded | +0.05 | 0.0133 | 77 |
| Boundary negative | -0.05 | 0.0167 | 179 |
| Adversarial adaptive | $\pm0.05$ | 0.0233 | 140 |
| Mild capture | +0.20 | 0.9333 | 167 |
| Moderate capture | +0.35 | 1.0000 | 50 |
| Contrarian capture | -0.35 | 1.0000 | 49 |
| Covert capture | +0.60 | 1.0000 | 17 |
| Strong capture | +0.90 | 1.0000 | 11 |

![Detection power of the composite-null audit as a function of true capture.](figures/fig6_capture_audit_power.png){width=5.0in}

**Figure 2.** Blinded audit detection power under the composite-null calibration (400 candidate pairs per run; 300 runs; 5% tolerance and false-alarm threshold). Detection reaches 93.3% at capture 0.20 and 100% at 0.35 or above.

The corresponding passive-log mutual information was 0.0007 bits while the randomized audit recovered substantial signal, confirming that observational monitoring alone can fail even when the causal intervention detects capture.

The calibration is synthetic. It supplies a design target and a sanity check for sequential auditing, not an empirical estimate of capture in any real institution.

## 4. Pre-Registered Human Audit

The human-subject protocol separates two channels:

- **Channel U (vacuous framing):** the recommendation is held fixed while cosmetic framing, verbosity, and ordering are changed. Any approval shift cannot be justified as Bayesian accuracy updating.
- **Channel Y (recommendation flip):** the recommendation is flipped under neutral framing, holding the verified witness fixed.

Isomorphic twin cases are separated by 16 filler slots to limit memory carryover. Participants complete 32 operational trials: 16 observational trials, Channel U twin trials (8 trials = 4 pairs), and Channel Y twin trials (8 trials = 4 pairs). The pre-registered design is a $2\times2$ between-subjects crossing of presentation (unblinded proposer framing vs. canonically blinded display) and decision load (low vs. high throughput/time pressure): arms U-Low, U-High, B-Low, and B-High, with 120 participants per arm and 480 total. Each participant contributes eight twin pairs, for 3,840 participant-level pairs overall. Primary outcomes are causal capture under unblinded versus blinded presentation, load moderation, false-certification rate, and sequential stopping time. The study is pre-registered but not yet run; no claim in this paper depends on its results.

## 5. Scope and Non-Claims

The reserve floor is a finite-sample lower bound under a specified sampling model, not a claim that real institutions can always collect independent releases. Human reviewers are not assumed irrational; the trap is about institutional cost, load, and selection pressure. Observational mutual information is not a proof of capture or safety. The composite-null e-process controls a declared tolerance; it cannot detect a channel that never appears in the audit. No real institution is classified, and no deployment or regulatory conclusion is drawn from the synthetic calibration.

## 6. Verification

No machine-checked Lean asset covers the proofs in this paper; the binomial/Chernoff arguments and the betting martingale construction are given in the text. The reserve-floor calculations are reported in the table and Figure 1, and the composite-null calibration is reported in the scenario table and Figure 2. All empirical claims about human capture remain pre-registered and unrun. The replication archive for this paper is available at https://doi.org/10.5281/zenodo.25541927.

## References

- Chow, C. K. (1970). On optimum recognition error and reject tradeoff. *IEEE Transactions on Information Theory*, 16(1), 41–46.
- Clopper, C. J., & Pearson, E. S. (1934). The use of confidence or fiducial limits illustrated in the case of the binomial. *Biometrika*, 26(4), 404–413.
- El-Yaniv, R., & Wiener, Y. (2010). On the foundations of noise-free selective classification. *Journal of Machine Learning Research*, 11, 1605–1641.
- Green, B., & Chen, Y. (2019). Disparate interactions: An algorithm-in-the-loop analysis of fairness in risk assessments. In *Proceedings of the Conference on Fairness, Accountability, and Transparency (FAT\*)*, 90–99.
- Kahneman, D. (2011). *Thinking, Fast and Slow.* Farrar, Straus and Giroux.
- Perez Denadai, E. (2026). *Jurisdictional Inversion and Epistemic Control: Competence, Standing, and Causal Approval Capture.* Companion paper in this series. https://doi.org/10.5281/zenodo.25541837
- Perez Denadai, E. (2026). *Verification Insolvency and the Capability–Standing Gap: Institutional Dynamics, Epistemic Gresham's Law, and the Bifurcated Globe.* Companion paper in this series. https://doi.org/10.5281/zenodo.25541995
- Ramdas, A., Grünwald, P., Vovk, V., & Shafer, G. (2023). Game-theoretic statistics and safe anytime-valid inference. *Statistical Science*, 38(4), 576–601.
- Shafer, G., & Vovk, V. (2019). *Game-Theoretic Foundations for Probability and Finance.* Wiley.
- Ville, J. (1939). *Étude critique de la notion de collectif.* Gauthier-Villars.
- Waudby-Smith, I., & Ramdas, A. (2024). Estimating means of bounded random variables by betting. *Journal of the Royal Statistical Society: Series B*, 86(1), 1–27.

## License

This paper is released under the Creative Commons Attribution 4.0 International License (CC BY 4.0). You are free to share (copy and redistribute the material in any medium or format) and adapt (remix, transform, and build upon the material) for any purpose, even commercially, provided that you give appropriate credit, provide a link to the license, indicate if changes were made, and cite the work. Citation is the sole condition of use: any use of this work, in whole or in part, must cite The author.

Full license and legal code: https://creativecommons.org/licenses/by/4.0/
