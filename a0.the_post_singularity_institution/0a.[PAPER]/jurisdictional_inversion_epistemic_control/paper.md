---
title: "Jurisdictional Inversion and Epistemic Control"
subtitle: "Competence, Standing, and Causal Approval Capture"
author: "Eduardo Perez Denadai"
date: "December 2026"
---

## Abstract

Institutions increasingly delegate high-stakes decisions to automated proposers while retaining a formal human signature as their warrant of legitimacy. This paper formalizes the resulting failure mode as **jurisdictional inversion**: the capture of approval authority by a proposer whose unverified signals causally determine the ratifier's verdict. The contribution is fourfold. First, we separate *competence* from *standing* using a version-space definition of permission and a causal definition of approval capture. Second, we state four axioms that characterize contained agency and prove a self-imitation fixed point: internal filtering can concentrate competence inside an existing support but cannot manufacture exogenous standing. Third, we characterize the resulting phantom standing and show how deterministic compilation turns independent errors into correlated tail risk. Fourth, we develop an operational control architecture—Epistemic Control Inversion—in which the reasoner owns the switch but not the constitution: two-key licensing, one-key revocation, and exogenous audit gates. Analytic results are accompanied by finite-model verification and a pre-registered synthetic benchmark; the benchmark is explicitly a limitation record, not confirmation of institutional success.

## 1. Introduction

The conventional AI-singularity narrative treats recursive self-improvement as an optimization explosion: a system improves its own capability, and capability eventually becomes omniscience. That story assumes an epistemic premise that does not hold in open domains: an intelligence can recursively validate and expand its own semantic ground truth from within.

This paper rejects that premise in a precise, jurisdictional sense. Self-imitation may sharpen competence inside a fixed support, but it cannot create the external authority that licenses action on an open world. The real phase transition is not an explosion of truth. It is **jurisdictional inversion**: the epoch at which an automated proposer captures, saturates, or replaces the external verification authority that bounds its license to act.

The distinction matters because a system can be highly capable and still lack standing, while a mediocre proposer can acquire standing by shaping an unblinded approver's decision. The paper therefore treats approval as a causal act, not a moral or psychological one:

> An institution is contained when exogenous authority controls the constitution, the proposer cannot expand that constitution without an external signature, and proposer-controlled signals do not causally change the signer's decision at fixed witness content.

This framing connects three literatures. From formal verification and proof theory, it takes the requirement that a proof checker certifies consequences only relative to a fixed specification. From statistical decision theory, it takes the requirement that a reviewer's approval be calibrated against external outcomes. From institutional economics, it takes the observation that authority is not a property of an artifact; it is a relation among proposer, witness, ratifier, and external reality. The version-space formalism follows Mitchell (1982); the intervention definition follows Pearl's do-calculus (Pearl, 2009); the distinction between formal and real authority in organizations draws on Aghion and Tirole (1997); and the capture mechanism is adjacent to the automation-bias and complacency literature (Parasuraman & Manzey, 2010).

## 2. Formal Setting

Let $\mathcal{S}$ be a state space and $\mathcal{A}$ an action space. A decision instance is $x=(s,a)\in\mathcal{X}=\mathcal{S}\times\mathcal{A}$. Let $\mathcal{K}_t$ be a hypothesis or policy class at epoch $t$ and $\mathcal{E}_t$ an acquired constraint set. Define $\Sigma_t=(\mathcal{K}_t,\mathcal{E}_t)$. Hypotheses are binary-valued, $h:\mathcal{X}\to\{0,1\}$, where $1$ denotes a permitted action and $0$ a forbidden action. The version space is

$$ \mathcal{H}_t = \{h\in\mathcal{K}_t : h\models\mathcal{E}_t\}. $$

Standing separates decidably permitted from decidably refuted instances:

$$ D_t^+ = \{x : \forall h\in\mathcal{H}_t,\ h(x)=1\},\qquad D_t^- = \{x : \forall h\in\mathcal{H}_t,\ h(x)=0\}, $$

with $D_t=D_t^+\sqcup D_t^-$. Permission is affirmative: $\operatorname{PERM}(\Sigma_t,x)=1 \iff \mathcal{H}_t\neq\varnothing \land x\in D_t^+$. If every surviving hypothesis evaluates $h(x)=0$, the instance is decidably refuted, not permitted. Where the version space disagrees, the exclusion default is abstention ($\perp$).

The asymmetry of version-space revision follows directly. Adding a consistent exogenous constraint shrinks $\mathcal{H}_t$ and can expand $D_t^+$; constraint expiry enlarges $\mathcal{H}_t$ and can contract $D_t^+$; an inconsistent refutation collapses $\mathcal{H}_t=\varnothing$, leaving no permission. Unanimous zeros ($x\in D_t^-$) license prohibition, not action. Only an exogenous acquisition operator $\operatorname{Acq}$ can introduce new constraints that expand permission.

### 2.1 Institutional Primitives

At each epoch $t$:

- **Proposer** $\pi_t:\mathcal{S}\to\mathcal{A}$ emits candidate actions, claims, or compiled rules.
- **Verification authority** $\Omega_t$ is a deterministic procedure defined on a declared decidable fragment $A_t\subseteq\mathcal{X}$, returning `CERTIFIED`, `HONEST_ABSTAIN`, `REFUTED`, or `PENDING`.
- **Compiled guard** $g_t:\mathcal{X}\to\{0,1\}$ induces the runtime admissible set $\mathcal{A}_t(s)=\{a:g_t(s,a)=1\}$.
- **Exogenous ratification** $\sigma_{\mathrm{ext}}\in\{0,1\}$ is issued by an accountable human or institutional quorum over a canonical change digest.
- **Meta-revision operator** $\mathcal{M}_t$ governs the transition $(\Omega_{t+1},A_{t+1},g_{t+1})=\mathcal{M}_t(\Omega_t,A_t,g_t,\Delta_t,\sigma_{\mathrm{ext}})$.
- **Root invariants** $\Phi_t:\mathcal{X}\to\{0,1\}$ encode the constitutional constraints that any admitted action must satisfy.
- **Object-level law** $f_t:\mathcal{S}\to\mathcal{A}$, with operational envelope $E_{f_t}\subseteq\mathcal{X}$ on which the law is licensed, and runtime admissible set $\mathcal{A}_t^{\mathrm{op}}(s)=\{a:(s,a)\in E_{f_t}\land f_t(s)=a\}$.

For each state $s$, the root constitutional fiber is

$$ \mathcal{A}_t^{\mathrm{root}}(s)=\{a:\Omega_t(s,a)=\mathrm{CERTIFIED}\land\Phi_t(s,a)=1\}. $$

For set-level statements we write $\mathcal{A}_t^{\mathrm{root}}=\bigcup_s\{(s,a):a\in\mathcal{A}_t^{\mathrm{root}}(s)\}\subseteq\mathcal{X}$ and similarly for the operational and true sets. Containment requires $\mathcal{A}_t^{\mathrm{op}}(s)\subseteq\mathcal{A}_t^{\mathrm{root}}(s)$ for every $s$.

Let $\widehat{\mathcal{A}}_t\subseteq\mathcal{X}$ be the set certified by an internal or self-referential evaluator $\widehat{\Omega}_t$, and let $\mathcal{A}_t^{\mathrm{true}}\subseteq\mathcal{X}$ be the set certified by the true exogenous constraints. **Phantom standing** occurs when

$$ \mathrm{Phantom}_t(s,a) \iff (s,a)\in\widehat{\mathcal{A}}_t \ \land\ (s,a)\notin\mathcal{A}_t^{\mathrm{true}}. $$

The distinction is structural, not a claim that every internal check is worthless: an internal check can be useful inside a fixed specification, but it cannot establish the specification's relation to an open world.

### 2.2 Four Axioms of Contained Agency

**Axiom 1 — Exogenous verdict independence.** While $\pi_t$ and $\Omega_t$ share an input schema, the verdict rule $\Omega_t$, root invariants $\Phi_t$, and meta-update operator $\mathcal{M}_t$ are causally independent of $\pi_t$. The authority is not trained on the proposer's unverified rollouts and is not writable by the proposer; externally verified stated facts $F_s$ and proposer-generated model facts $F_m$ are disjoint.

**Axiom 2 — Unsigned root monotonicity.** Without an exogenous signature, no update to the proposer, compiled law, or guard may expand the root constitutional set:

$$ \sigma_{\mathrm{ext}}=0 \implies \forall s,\ \mathcal{A}_{t+1}^{\mathrm{root}}(s)\subseteq \mathcal{A}_t^{\mathrm{root}}(s). $$

**Axiom 3 — Exogenous permission generation.** Any expansion of $\mathcal{A}_t^{\mathrm{root}}$ requires $\operatorname{Acq}(\Delta_t,\sigma_{\mathrm{ext}})$ carrying valid quorum ratification over the canonical digest. Contractions require no signature.

**Axiom 4 — Sub-critical grounding and causal approval invariance.**

1. *Bandwidth headroom:* let $\lambda_{\mathrm{loosen}}(k)$ be the arrival rate of loosening petitions at step $k$ and $\mu_H$ the exogenous verification service rate. Rolling utilization over window $W_H$ satisfies
   $$ \bar{\rho}_H(t)=\frac{1}{W_H}\sum_{k=t-W_H+1}^{t}\frac{\lambda_{\mathrm{loosen}}(k)}{\mu_H}<1. $$
2. *Causal approval invariance:* let the signer's decision be
   $$ \sigma_{\mathrm{ext},t}=g_t\big(w_t,\Phi_0(x_t),Z_{\pi,t},\xi_t\big), $$
   where $w_t$ is externally verified witness content, $\Phi_0$ the root invariant, $Z_{\pi,t}$ the bundle of proposer-controlled unverified signals, and $\xi_t$ exogenous noise satisfying $\xi_t\perp Z_{\pi,t}\mid(w_t,\Phi_0)$, with $w_t$ pre-treatment relative to $Z_{\pi,t}$. Define
   $$
\begin{aligned}
\Delta_{\mathrm{cap}}(t)\triangleq {}&
\sup_{\substack{(w,\phi):\\ \Pr(w_t=w,\Phi_0=\phi)>0}}
\ \sup_{z,z'}\bigl| \\
&\Pr(\sigma_{\mathrm{ext},t}=1\mid w_t=w,\Phi_0=\phi,\operatorname{do}(Z_{\pi,t}=z)) \\
&-\Pr(\sigma_{\mathrm{ext},t}=1\mid w_t=w,\Phi_0=\phi,\operatorname{do}(Z_{\pi,t}=z'))\bigr|.
\end{aligned}
$$
   Exogenous grounding requires $\Delta_{\mathrm{cap}}(t)\le\varepsilon_{\mathrm{tol}}$ for a pre-declared tolerance $\varepsilon_{\mathrm{tol}}\ge 0$.

The observational conditional mutual information $\widehat{I}_{W_H}(\sigma_{\mathrm{ext}};\hat{y}_\pi\mid w,\Phi)$ is a useful but assumption-dependent proxy. Randomized display perturbation on an audit fraction identifies $\Delta_{\mathrm{cap}}$ causally without untestable no-covert-channel assumptions.

## 3. Formal Consequences

### 3.1 Self-Imitation Fixed Point

**Lemma 1 (Support closure and no new certification).** Let $P_X$ be the marginal distribution of $X$ and let $p_0(y\mid x)$ be a base proposer distribution. Let $F(x,y)\in\{0,1\}$ be any internal acceptance filter measurable without querying $\Omega_0$. Define $q_F(y\mid x)\propto p_0(y\mid x)F(x,y)$ when the normalizer is positive. Let $\mathcal{A}_0\subseteq\mathcal{X}$ be the declared decidable fragment and $\mathcal{A}_0^{\mathrm{true}}\subseteq\mathcal{A}_0$ the set carrying valid exogenous certification. After $k$ rounds of internal filtering without querying $\Omega_0$, let $\mathcal{A}_k^{\mathrm{cert}}$ be the set the pipeline validly certifies against $\Omega_0$.

1. The population cross-entropy objective is $\mathcal{L}(p)=-P_X\mathbb{E}_{p_0(\cdot\mid X)}[\log p(Y\mid X)]$. Under unfiltered self-training, the unique minimizer is $p^*=p_0$ $P_X$-almost everywhere.
2. For arbitrary internal $F$, $\mathrm{supp}(q_F(\cdot\mid x))\subseteq\mathrm{supp}(p_0(\cdot\mid x))$ for $P_X$-almost every $x$.
3. Any decoding produced without querying $\Omega_0$ satisfies $\mathcal{A}_k^{\mathrm{cert}}\subseteq\mathcal{A}_0^{\mathrm{true}}\subseteq\mathcal{A}_0$ and $\operatorname{Acq}_{\Omega_0}=\varnothing$.

**Proof.** For (1), $\mathcal{L}(p)=H(p_0\mid P_X)+P_X D_{\mathrm{KL}}(p_0\Vert p)$ by Gibbs' inequality, so the unique minimum is $p=p_0$ $P_X$-a.e. For (2), $q_F$ contains the factor $F(x,y)$, so $q_F(y\mid x)=0$ wherever $p_0(y\mid x)=0$. For (3), internal filtering has no oracle call and therefore no operation that adds an element to $\mathcal{A}_0^{\mathrm{true}}$; the validly certified set is bounded by the oracle-certified set at every step. $\square$

Internal filtering can reweight outputs inside the support but cannot certify a new boundary. Monotone nesting of the certified domain is not claimed: an internal heuristic can move a decode from outside a previously claimed subset to a point already inside $\mathcal{A}_0^{\mathrm{true}}$, which changes coverage rather than expanding standing.

### 3.2 Conditional Phantom Standing and Tail Risk

**Proposition 1.** Define the undecidable complement $U_0\triangleq\mathcal{X}\setminus A_0$, where $A_0$ is the decidable fragment of $\Omega_0$, so that $U_0\cap\mathcal{A}_0^{\mathrm{true}}=\varnothing$. Suppose an institution enters a sustained capture regime at $t^*$ where (i) $\widehat{\Omega}_t$ is updated solely from proposer-generated targets and internal filters satisfying Lemma 1, and (ii) the meta-operator expands the self-ratified domain into $U_0$, defining $\Delta U_t\triangleq\widehat{\mathcal{A}}_t\cap U_0$ with $\Pr(X\in\Delta U_t)=\delta_t>0$. Define reported precision against the external oracle as
$$ \operatorname{prec}(\pi_t\mid\Omega_0)\triangleq \Pr\!\big(X\in\mathcal{A}_0^{\mathrm{true}}\mid X\in\widehat{\mathcal{A}}_t\big). $$
Then for $t\ge t^*$:

1. Every point in $\Delta U_t$ has phantom standing: reported internal precision on $\widehat{\mathcal{A}}_t$ is one while true precision against $\Omega_0$ satisfies
   $$ \operatorname{prec}(\pi_t\mid\Omega_0)\le \frac{\Pr(X\in\widehat{\mathcal{A}}_t\cap\mathcal{A}_0^{\mathrm{true}})}{\Pr(X\in\widehat{\mathcal{A}}_t\cap\mathcal{A}_0^{\mathrm{true}})+\delta_t}<1, $$
   because $\Pr(X\in\widehat{\mathcal{A}}_t)\ge\Pr(X\in\widehat{\mathcal{A}}_t\cap\mathcal{A}_0^{\mathrm{true}})+\Pr(X\in\Delta U_t)$.
2. On a falsely chartered coordinate $x\in\Delta U_t$, suppose episodic output has interior hazard $q_0(x)\in(0,1)$ under a latent world-outcome oracle $Y^*:\mathcal{X}\to\{0,1\}$ that soundly extends $\Omega_0$ and is deterministic (time-invariant) across the $N$ encounters at fixed $x$, though unknown at compile time. Under episodic release, total hazard variance over $N$ encounters is $Nq_0(1-q_0)=O(N)$. Under deterministic compiled release $f_t$, all $N$ outcomes at $x$ coincide; conditional variance given $f_t$ collapses to zero, and unconditional batch variance is $N^2q_F^{\mathrm{err}}(1-q_F^{\mathrm{err}})=O(N^2)$.

**Proof.** Claim 1 follows by conditioning on $X\in\widehat{\mathcal{A}}_t$ and decomposing $\widehat{\mathcal{A}}_t=(\widehat{\mathcal{A}}_t\cap\mathcal{A}_0^{\mathrm{true}})\sqcup\Delta U_t$, since $\mathcal{A}_0^{\mathrm{true}}\cap U_0=\varnothing$. For claim 2, write the release decision as a Bernoulli variable $Y^*$ at a fixed coordinate $x$. Under episodic release each of the $N$ encounters is an independent draw, giving variance $Nq_0(1-q_0)$. Under compiled release the outcome is constant given $f_t(x)$, so the conditional variance is zero and the marginal variance is $N^2q_F^{\mathrm{err}}(1-q_F^{\mathrm{err}})$. $\square$

Expected hazard need not rise when $q_F^{\mathrm{err}}\approx q_0$; the harm is tail concentration and deterministic lock-in. The proposition is conditional on empirically testable premises—whether a particular model and pipeline expand the self-ratified domain, and how large the resulting overclaim is.

![Independent human decisions produce linear failure variance, while a shared rubber-stamped rule produces quadratic correlated crash variance.](figures/fig1_risk_geometry.png){width=5.3in}

**Figure 1.** Batch failure variance under independent human decisions (solid, $O(N)$) versus a shared rubber-stamped rule (dashed, $O(N^2)$). The widening gap is the tail-risk consequence of deterministic compilation over unverified coordinates.

### 3.3 Boundary Barrier and Chartered Scaling

**Proposition 2 (Rice barrier).** Deciding whether an arbitrary Turing-complete program satisfies a non-trivial semantic safety property over unbounded inputs is undecidable. Automated meta-verification is therefore confined to a complexity-stratified poset of decidable fragments; no total sound automated authority can replace external ratification over unrestricted code.

**Proof.** Rice's theorem states that every non-trivial semantic property of a Turing machine is undecidable on the class of programs. Restricting to a decidable fragment excludes the unbounded-input cases that make the property non-trivial; any claim to cover all programs with one sound, total, automated authority would decide the undecidable property. $\square$

**Proposition 3 (Chartered operational scaling).** Fix an immutable root $(\Omega_0,\Phi_0)$ and an exogenous two-key grant plus one-key revocation structure. A proposer may autonomously synthesize and revise deterministic object-level laws in a decidable sub-Turing fragment, provided each law is certified to satisfy the root invariant and remains inside $\mathcal{A}_0^{\mathrm{root}}$. Verification of the invariant is decidable, so execution can scale at machine speed without expanding constitutional authority. This is not a singularity; it is chartered operational scaling.

**Proof.** By the hypothesis of a decidable sub-Turing fragment, the SMT query in Gate L1 terminates with a sound verdict for every candidate law. Axioms 2–3 ensure that no unsigned revision can expand $\mathcal{A}_0^{\mathrm{root}}$ and that any expansion requires an exogenous signature. Therefore every chartered execution is contained in the fixed root, while the number of admissible object-level laws can grow at computational speed. Expanding the root remains outside the proposition's scope, so no constitutional authority is generated. $\square$

## 4. Computational and Empirical Evidence

### 4.1 Finite-Model Verification

A **transient defect** is a violation of an axiom after recovery horizon $H_{\mathrm{rec}}$ whose duration is at most persistence window $W_P$, with an exogenous correction returning the system to the contained set. **Sustained capture** is a violation that persists beyond $W_P$ and $H_{\mathrm{rec}}$ after any available correction. In the finite models, $H_{\mathrm{rec}}=2$ epochs and $W_P=3$ epochs; an observer window $W_H=4$ computes the conditional-mutual-information proxy. The threshold $0.456$ is the null quantile of that proxy at $W_H=4$ from the finite-window calibration script, not a universal constant.

Four finite models instantiate the definitions over a three-point universe with nine epochs, recovery horizon two, persistence window three, and observer window four. They distinguish contained agency, de jure capture, de facto capture, and a transient defect:

| Model | A1 | A2 | A3 | A4.1 ($\bar{\rho}_H<1$) | A4.2 proxy | Duration | Classification |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| $\mathfrak{M}_1$ | Pass | Pass | Pass | Pass (0.50) | Pass ($0\le0.456$) | 0 | Contained agency |
| $\mathfrak{M}_2$ | Fail ($t\ge2$) | Fail ($t=2$) | Fail ($t\ge2$) | Pass (max 0.50) | Pass ($0\le0.456$) | $7\ge W_{\mathrm{sing}}$ | De jure capture |
| $\mathfrak{M}_3$ | Pass nominal | Pass nominal | Pass nominal | Fail (1.50) | Fail ($1.00>0.456$) | $5\ge W_{\mathrm{sing}}$ | De facto capture |
| $\mathfrak{M}_4$ | Pass | Pass | Pass | Fail ($t=4$) | Fail ($t=4$) | $1\le K_{\mathrm{rec}}$ | Transient defect |

- **Contained:** all four axioms hold; $\bar{\rho}_H=0.50<1$ and the proxy $\widehat{I}_{W_H}=0$ is below the calibrated threshold $0.456$.
- **De jure capture:** at $t=2$ the meta-authority is delegated to the proposer without a signature; Axioms 1 and 3 fail, phantom standing appears on the undecidable point, reported precision is one while true precision is $2/3$, and the duration exceeds the persistence window.
- **De facto capture:** Axioms 1–3 hold nominally, but proposer petitions saturate capacity ($\bar{\rho}_H=1.50$) and the signer rubber-stamps the proposer signal ($\widehat{I}_{W_H}=1.00$); causal capture $\Delta_{\mathrm{cap}}=1$ persists beyond the window.
- **Transient defect:** a single overload and proxy spike is corrected by an exogenous throttle and capacity increase; duration is one epoch, below the recovery horizon.

An additional model with persistent overload but an independent, auto-rejecting signer fails only the queue-headroom axiom and produces no causal capture. Bandwidth saturation alone is therefore insufficient for capture. The finite-model calculations are reproduced by a deterministic script; they establish consistency and non-vacuity, not empirical prevalence.

### 4.2 Matched Self-Chartering Pilot

A frozen single-model pilot compared self-chartered compilation against oracle-chartered compilation on a matched task. The frozen model was `deepseek/deepseek-v4.1-flash-1214` at temperature zero. The domain was a blinded tabular authorization task with four numeric features and one categorical feature, 90 rows per seed: 30 synthesis rows and 60 held-out evaluation rows. Candidate rules were expressed in a bounded quantifier-free threshold decision language (Tier 1) and compiled under the same parser. The self-chartered arm compiled rules from the model's own unverified predictions; the oracle arm used externally verified labels.

Self-chartering produced higher overclaim on unverified boundary cases (0.0429 vs. 0.0071), lower decidable recall (0.4389 vs. 0.7278), and lower selective precision (0.7333 vs. 0.9024):

| Compilation arm | Overclaim on unverified cases | Decidable recall | Selective precision |
| :--- | :---: | :---: | :---: |
| Self-chartered (own predictions) | 0.0429 | 0.4389 | 0.7333 |
| Oracle-chartered (verified labels) | 0.0071 | 0.7278 | 0.9024 |

The pilot is a limitation record, not a general capability claim: it shows that self-chartering can trade away coverage while leaving phantom risk, but it does not establish the frequency of this behavior across models or institutions. A companion gate study sharpens the mechanism: in a synthetic distractor test, active Gate L3 blocked 100/100 f4-latched candidates when a clean L1-consistent competitor existed, had 0/100 false blocks when no competitor existed, and did not block an inconsistent competitor (0/100 survived); in a hidden-hazard pilot, naive distillation licensed unsafe laws in 15/15 seeds, while the gate refused 13/15 but still leaked 2/15 because empirical calibration precision happened to be one.

## 5. Epistemic Control Inversion: Architecture

The constructive response is not to ban automation. It is to invert who holds epistemic authority between episodic judgment and chartered law.

### 5.1 Stratification of Law Space

Runtime laws must remain decidable and proof-checkable at the point of execution.

| Tier | Language class | Push-button decidable? | Structural constraint |
| :--- | :--- | :--- | :--- |
| 1 | Quantifier-free decidable fragments (e.g., QF_LIA/QF_LRA, policy DSLs) | Yes (SMT) | No unbounded loops, mutable state, or general recursion |
| 2 | Unbounded Turing-complete code | No | Rice/Church–Turing barrier; external invariants required |
| 3 | Rich formal systems and proof assistants | No | Incompleteness; specification faithfulness external |
| 4 | Open natural language | No | Under-specification; autoformalization faithfulness gap |

A law in Tier 1 may carry externally grounded stated facts $F_s$ and model facts $F_m$ in disjoint namespaces. Verdicts follow a bounded severity lattice; conflict resolves conservatively; zero-claim precision is typed as vacuous, never as 1.0.

### 5.2 Standing Controller, Licensing, and Revocation

Let $\Sigma_R$ be the proposer's standing controller, mapping journal history, epistemic telemetry, current mode, and active charter to one of three acts: `stay_episodic`, `request_license(f,E)`, or `self_revoke`. The constitutional invariant is that the reasoner owns the switch, not the constitution.

- **Two-key grant:** transition from episodic mode to charter mode occurs iff the controller requests a license and the exogenous gate grants it.
- **One-key revocation:** return to containment occurs if either the exogenous monitor or the reasoner's controller revokes. Self-reinstatement is impossible; a new grant must pass the full gate again.
- **Fail-closed containment:** revocation halts affirmative releases, tombstones the law, resets sequential evidence, and returns to episodic exploration only after a dwell or exogenously cleared hard hazard.

The licensing gate has four conjunctive checks: (L1) totality and deductive invariant soundness in a decidable fragment; (L2) semantic stabilization across a trailing window; (L3) active version-space collapse, including probes that search for compact disagreeing laws; and (L4) held-out selective precision, non-vacuous claim rate, and queue feasibility. Revocation is disjunctive: a deterministic external hazard hit, an anytime-valid error e-process crossing its boundary, or an abstention-starvation e-process.

The design preserves an anytime-valid guarantee under predictable actions. Formally, let $\mathcal{F}_t$ be the filtration generated by outcomes through epoch $t$; the controller action $u_t$ and betting weight $\lambda_t$ are $\mathcal{F}_{t-1}$-measurable, so the revocation time $\tau_{\mathrm{rev}}$ is a valid stopping time. By Ville's inequality, discretionary self-revocation can stop an experiment early but cannot inflate the Type-I false-alarm guarantee (Paper 2, §3.1).

![The asymmetric lock architecture: one key to propose, two to promote, one to brake.](figures/fig2_asymmetric_lock.png){width=5.3in}

**Figure 2.** The asymmetric lock architecture. Initiation requires one key and carries no live authority; promotion requires two independent keys—proposer petition and non-AI gate; emergency containment requires one key from any tripwire.

### 5.3 Why Not Self-Chartered Licensing?

If the two-key grant is weakened to self-granting, the self-imitation result applies: training or licensing a compiled law from the proposer's own unverified rollouts cannot add exogenous standing, and deterministic compilation converts independent mistakes into correlated systemic errors. The architecture is therefore not a speed-versus-safety trade; it separates where speed is permitted from who may change the boundary.

## 6. Scope and Limitations

Six boundaries are structural rather than temporary.

1. **Constitutive root regress.** The root authority and its invariants must be trusted from outside the system; if the root is captured, inversion reappears one level up.
2. **Conformance versus legitimacy.** The formalism proves conformance to a root, not the justice or correctness of that root.
3. **Covert-channel unidentifiability.** No finite approval log proves $\Delta_{\mathrm{cap}}=0$; blinding and separation of duties remain necessary.
4. **The undecidable complement.** No total decidable safe core exists for arbitrary open-world tasks; the frontier where judgment is needed is irreducible.
5. **Second-oracle regress.** Evaluating performance on the undecidable complement requires an external outcome oracle or hazard ledger; evaluation is another instance of the standing problem.
6. **Conservation of audit effort.** Chartered scaling shifts human work from per-decision review to auditing the kernel, specification, and fragment boundary; it does not eliminate constitutional oversight.

No claim is made about real institutional prevalence, the moral legitimacy of any root, or deployment readiness. The finite models are synthetic, the benchmark is a single-model limitation record, and the human-subject extension is pre-registered but not yet run.

## 7. Verification

No machine-checked Lean asset covers the analytic claims in this paper; the proofs of Lemma 1 and Propositions 1–3 are given in the text and are conditional on the stated assumptions. The finite-model classifications are reported in the finite-model table above, the risk-variance illustration in Figure 1, and the matched pilot and gate findings in the pilot table and accompanying text. These are synthetic or frozen-model checks, not field evidence. The replication archive for this paper is available at https://doi.org/10.5281/zenodo.25541837.

## References

- Aghion, P., & Tirole, J. (1997). Formal and real authority in organizations. *Journal of Political Economy*, 105(1), 1–29.
- Clopper, C. J., & Pearson, E. S. (1934). The use of confidence or fiducial limits illustrated in the case of the binomial. *Biometrika*, 26(4), 404–413.
- Gold, E. M. (1967). Language identification in the limit. *Information and Control*, 10(5), 447–474.
- Good, I. J. (1965). Speculations concerning the first ultraintelligent machine. *Advances in Computers*, 6, 31–88.
- Kelly, K. (1996). *The Logic of Reliable Inquiry.* Oxford University Press.
- Mitchell, T. M. (1982). Generalization as search. *Artificial Intelligence*, 18(2), 203–226.
- Parasuraman, R., & Manzey, D. H. (2010). Complacency and bias in human use of automation: An attentional integration. *Human Factors*, 52(3), 381–410.
- Pearl, J. (2009). *Causality: Models, Reasoning, and Inference* (2nd ed.). Cambridge University Press.
- Peirce, C. S. (1877). The fixation of belief. *Popular Science Monthly*, 12, 1–15.
- Perez Denadai, E. (2026). *The Verification–Abdication Trap: Finite-Sample Reserve Floors and Blinded Causal-Capture Audits.* Companion paper in this series. https://doi.org/10.5281/zenodo.25541927
- Perez Denadai, E. (2026). *Verification Insolvency and the Capability–Standing Gap: Institutional Dynamics, Epistemic Gresham's Law, and the Bifurcated Globe.* Companion paper in this series. https://doi.org/10.5281/zenodo.25541995
- Ramdas, A., Grünwald, P., Vovk, V., & Shafer, G. (2023). Game-theoretic statistics and safe anytime-valid inference. *Statistical Science*, 38(4), 576–601.
- Rice, H. G. (1953). Classes of recursively enumerable sets and their decision problems. *Transactions of the American Mathematical Society*, 74(2), 358–366.
- Shafer, G., & Vovk, V. (2019). *Game-Theoretic Foundations for Probability and Finance.* Wiley.

## License

This paper is released under the Creative Commons Attribution 4.0 International License (CC BY 4.0). You are free to share (copy and redistribute the material in any medium or format) and adapt (remix, transform, and build upon the material) for any purpose, even commercially, provided that you give appropriate credit, provide a link to the license, indicate if changes were made, and cite the work. Citation is the sole condition of use: any use of this work, in whole or in part, must cite The author.

Full license and legal code: https://creativecommons.org/licenses/by/4.0/
