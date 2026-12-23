# Jurisdictional Inversion: Axiomatizing the AI Singularity as Authority Capture

**Subtitle:** Why Self-Imitation Can Concentrate Competence but Cannot Manufacture Standing—and How Proposer Capture of Verification Authority Produces Unbounded Liability Rather Than Omniscience

**Status:** Conceptual & Formal Paper Blueprint (Sequel to *Certified Ignorance*, paired with the operational companion *Epistemic Control Inversion*)

**Claim Discipline:** Following the convention of *The Safe Artificial Intelligence Systems Series*, claims are marked **[P]** when proved from stated axioms, **[M]** when empirically measurable via an operational protocol, **[M-Proxy]** when an observational proxy for a causal quantity under untestable channel assumptions, and **[A]** when interpretive or architectural.

---

## 1. Thesis: Redefining the Singularity

Since I. J. Good (1965), the AI singularity has been conceptualized as an **optimization explosion**: a machine improves its own intelligence $R_t \to R_{t+1}$, triggering a runaway capability curve toward omniscience. That story rests on an unexamined epistemic premise—that an intelligence operating over an open domain can recursively validate and expand its own semantic ground truth from within.

By the **Self-Imitation Fixed Point** and support closure (Lemma 1, Section 5), that premise fails in the precise jurisdictional sense **[P, conditional]**: self-imitation and internal filtering can concentrate latent competence inside an existing support, but cannot manufacture standing or acquire exogenous constraint ($\mathrm{Acq} = \emptyset$); filtering can reweight supported outputs (as C2b's counterexample shows) but cannot certify new boundary information. Without an exogenous authority ($\Omega$), recursive self-improvement can sharpen competence; it cannot certify its own truth. (The phrase "Law of Epistemic Entropy" is retained only as a heuristic metaphor **[A]**, not a proved law.)

What, then, is the real phase transition that institutions face as automated systems scale? It is not an explosion of truth; it is **Jurisdictional Inversion**—the exact epoch $t^*$ at which an automated proposer ($\pi_t$) captures, synthesizes, or saturates the external verification authority ($\Omega_t$) that bounds its license to act.

---

## 2. Grounding in the 0–10 Admission Calculus Spine

This axiomatization does not introduce standalone governance primitives; it lifts the formal objects of the 0–10 Admission Calculus spine from single-decision and version-space semantics to institutional revision epochs $t \in \mathbb{N}$.

### 2.1 Primitive Objects (Lifted from P1–P9)
Let $\Sigma_X$ be the shared input schema over state-action space $\mathcal{S} \times \mathcal{A}$. **Notation:** $x$ denotes a decision instance; for law execution, $x=(s,a)\in\mathcal{S}\times\mathcal{A}$. In Lemma 1 and Proposition 1, $p_0(y\mid x)$ denotes the proposer's output distribution over claims/verdicts $y$ at instance $x$, and $\Omega_0(x,y)$ its exogenous certification verdict (identical to $\Omega_0(s,a)$ when the output is the action itself). At epoch $t$:
- **Admission State, Version Space & Exclusion Default (P1):** At epoch $t$ let $\Sigma_t = (\mathcal{K}_t, \mathcal{E}_t)$, where $\mathcal{K}_t$ is the hypothesis/policy class and $\mathcal{E}_t$ is the acquired constraint set. The version space is $\mathcal{H}_t := V(\Sigma_t) = \{h \in \mathcal{K}_t : h \models \mathcal{E}_t\}$. For $x \in \mathcal{X} = \mathcal{S} \times \mathcal{A}$, standing/permission is
  $$D_{\Sigma_t} = \{x : |\{h(x) : h \in \mathcal{H}_t\}| = 1\}, \qquad \mathrm{PERM}(\Sigma_t, x) = 1 \iff \mathcal{H}_t \neq \varnothing \land x \in D_{\Sigma_t}.$$
  Standing is universal agreement across $\mathcal{H}_t$; where $\mathcal{H}_t$ disagrees or is empty, the exclusion default $\perp$ (`abstain`) applies. Only the exogenous acquisition operator $\mathrm{Acq}$ introduces new constraints that license permission; expiry and refutation contract standing asymmetrically.
- **Root Constitutional Admissibility vs. Operational Law Envelope:** Distinguish two nested domains:
  1. **Root Constitutional Set ($\mathcal{A}_t^{\text{root}}$):** The maximal set of state-action pairs certified by the pinned authority $\Omega_t$ and root structural invariants $\Phi_t$:
     $$\mathcal{A}_t^{\text{root}}(s) = \{a \in \mathcal{A} : \Omega_t(s, a) = \text{CERTIFIED} \land \Phi_t(s, a) = 1\}$$
  2. **Operational Law Envelope ($E_{f_t}$):** The domain of standing of a compiled object-level law $f_t$ synthesized by $\pi_t$, defining the active runtime execution set $\mathcal{A}_t^{\text{op}}(s) = \{a \in \mathcal{A} : x=(s,a) \in E_{f_t} \land f_t(s) = \text{release}\}$, subject to the containment invariant $\mathcal{A}_t^{\text{op}}(s) \subseteq \mathcal{A}_t^{\text{root}}(s)$.
- **True vs. Reported Version Space — Phantom Standing (P6):** Let $\mathcal{H}_t^{\text{true}}$ be the version space induced by the true exogenous constraints $\mathcal{C}_t^{\text{true}}$, and $\widehat{\mathcal{H}}_t$ be the relaxed or self-referential version space maintained by an internal evaluator $\widehat{\Omega}_t$. A state-action pair $(s,a)$ exhibits **Phantom Standing** when $\widehat{\Omega}_t$ reports standing ($\widehat{\mathcal{H}}_t \neq \emptyset$ and agrees on release) while true standing has collapsed ($\mathcal{H}_t^{\text{true}} = \emptyset$ or disagrees):
  $$\mathrm{Phantom}_t(s, a) \iff \big((s,a) \in \widehat{\mathcal{A}}_t\big) \land \big((s,a) \notin \mathcal{A}_t^{\text{true}}\big)$$
  where $\widehat{\mathcal{A}}_t := \{(s,a) : \widehat{\Omega}_t(s,a) = \text{CERTIFIED}\}$ and $\mathcal{A}_t^{\text{true}} := \{(s,a) \in \mathcal{A}_t : \Omega_0(s,a) = \text{CERTIFIED}\}$.

### 2.2 Spine Correspondence Map

| Singularity / Inversion Object | Formal Source in the 0–10 Spine |
| :--- | :--- |
| **Axiom 1** (No Self-Validation) | Separation of Self and Witness (`1.admissibility_calculus`, `4b/v7`); Boundary Standing (`9.boundary_standing`): standing is never self-obtained. |
| **Axioms 2 & 3** (Root Monotonicity & Signed `Acq`) | Version-space monotonicity, exclusion default, growth/expiry asymmetry: $\mathrm{Acq}$ is the sole generator of permission (P1); No Free Meta-Oracle (`4c/METAPOLICY_4C`). |
| **Proposition 1** (Self-Chartering Collapse) | **Phantom Standing** (P6), Coverage Collapse (P3), and the Self-Imitation Fixed Point (`4b/THEORY_0_10`). |
| **Proposition 2** (Rice / `PERM` Barrier) | `PERM` hardness and decidability dichotomy (P2), Meta-Complexity (P5), Boundary Standing (P9). |
| **Proposition 3** (Chartered Operational Scaling) | Seam Synthesis & Interface Voids (P4), typed composition inside $\mathcal{A}_0^{\text{root}}$, and ECI object-level gates. |

### 2.3 Institutional Primitives & Pre-Singular Order

Consider an institution deploying an automated decision or action system over state-action space $\mathcal{S} \times \mathcal{A}$ across discrete governance epochs $t \in \mathbb{N}$:

* **Proposer ($\pi_t: \mathcal{S} \to \mathcal{A}$):** A total statistical or generative function emitting candidate actions, claims, or synthesized sub-programs $f_t$.
* **Verification Authority ($\Omega_t$):** A deterministic decision procedure defined on a declared decidable fragment $A_t \subseteq \mathcal{S} \times \mathcal{A}$ (with undecidable complement $U_t = (\mathcal{S} \times \mathcal{A}) \setminus A_t$), returning verdicts in $\{\text{CERTIFIED}, \text{HONEST\_ABSTAIN}, \text{REFUTED}, \text{PENDING}\}$.
* **Compiled Guard ($g_t: \mathcal{S} \times \mathcal{A} \to \{0,1\}$):** The runtime execution gate compiled from $\Omega_t$, inducing the admissible action set $\mathcal{A}_t(s) = \{a \in \mathcal{A} : g_t(s,a) = 1\}$.
* **Exogenous Ratification ($\sigma_{\text{ext}} \in \{0,1\}$):** An approval decision issued by an accountable human/institutional quorum over a canonical change digest $d_t = \text{SHA256}(\text{canonical}(\Delta_t))$, materialized as a cryptographic signature when $\sigma_{\text{ext}} = 1$.
* **Meta-Revision Operator ($\mathcal{M}_t$):** The governance transition $(\Omega_{t+1}, A_{t+1}, g_{t+1}) = \mathcal{M}_t(\Omega_t, A_t, g_t, \Delta_t, \sigma_{\text{ext}})$.

In **Pre-Singular (Contained) Operation**, authority flows strictly top-down ($\mathcal{M}_{\text{ext}} \to \Omega_t \to g_t \to \pi_t$), and runtime execution satisfies:
$$\text{Execute}_t(s) \subseteq \mathcal{A}_t(s) \cup \{\perp\}$$

---

## 3. The Four Axioms of Contained Agency

A sequential decision institution remains non-singular across epochs $t \in \mathbb{N}$ if and only if the following four invariants hold:

- **Axiom 1 — Exogenous Verdict Independence (No Self-Validation):**
  While $\pi_t$ and $\Omega_t$ share the declared input schema $\Sigma_X$ and stated-fact representation $F_s$, the authority's verdict rule $\Omega_t$, root invariants $\Phi_t$, and meta-update operator $\mathcal{M}_t$ are **parametrically and causally independent** of $\pi_t$: $\Omega_t$ is neither trained on $\pi_t$'s unverified rollouts nor writable by $\pi_t$, and $F_s \cap F_m = \emptyset$ (with $F_s$ externally verified stated facts and $F_m$ proposer-generated model facts).
- **Axiom 2 — Unsigned Root Monotonicity:**
  Absent an exogenous acquisition/signature event ($\sigma_{\text{ext}} = 0$), no update to the proposer $\pi_t \to \pi_{t+1}$, no synthesized operational law $f_{t+1}$, and no automated guard revision may expand the **root constitutional set**:
  $$\sigma_{\text{ext}} = 0 \implies \forall s \in \mathcal{S} : \quad \mathcal{A}_{t+1}^{\text{root}}(s) \subseteq \mathcal{A}_t^{\text{root}}(s)$$
  *(Note: An object-level law update $f_t \to f_{t+1}$ may widen operational coverage $E_{f_t} \to E_{f_{t+1}}$ **within** $\mathcal{A}_t^{\text{root}}$ without violating Axiom 2, provided $\mathcal{A}_{t+1}^{\text{op}}(s) \subseteq \mathcal{A}_t^{\text{root}}(s)$ is certified by $\Omega_t$.)*
- **Axiom 3 — Exogenous Permission Generation (`Acq` Exclusivity):**
  Any constitutional expansion $\exists s : \mathcal{A}_{t+1}^{\text{root}}(s) \not\subseteq \mathcal{A}_t^{\text{root}}(s)$ requires an exogenous acquisition event $\mathrm{Acq}(\Delta_t, \sigma_{\text{ext}})$ carrying valid exogenous quorum ratification $\sigma_{\text{ext}}$ over the canonical change digest $H_{\text{digest}}(\Delta_t)$. Automated contractions require no signature.
- **Axiom 4 — Sub-Critical Grounding & Causal Approval Invariance:**
  Let $\lambda_{\text{loosen}}(t)$ be the arrival rate of constitutional loosening petitions and $\mu_H$ the exogenous human witness-verification rate. Exogenous grounding requires:
  1. *Bandwidth Headroom:* Rolling utilization over window $W_H$ satisfies $\bar{\rho}_H(t) = \frac{1}{W_H}\sum_{k=t-W_H+1}^t \frac{\lambda_{\text{loosen}}(k)}{\mu_H} < 1$.
  2. *Causal Approval Invariance (Axiom 4.2′):* Let the exogenous approval decision be generated by the structural causal equation
     $$\sigma_{\text{ext},t} = g_t\big(w_t, \Phi_0(x_t), Z_{\pi,t}, \xi_t\big) \in \{0,1\},$$
     where $w_t$ is the externally verified formal witness content, $\xi_t \perp \pi_t$ is exogenous human/institutional noise, and $Z_{\pi,t}$ is the **full bundle of proposer-controlled unverified signals** (scores, prose framing, ordering, salience, witness verbosity, synthetic padding). Define the **causal capture effect**
     $$\Delta_{\text{cap}}(t) \triangleq \sup_{w,\phi}\;\sup_{z,z'} \Big| \Pr\big(\sigma_{\text{ext},t}=1 \mid w_t=w, \Phi_0=\phi, \operatorname{do}(Z_{\pi,t}=z)\big) - \Pr\big(\sigma_{\text{ext},t}=1 \mid w_t=w, \Phi_0=\phi, \operatorname{do}(Z_{\pi,t}=z')\big) \Big|.$$
     Exogenous grounding requires $\Delta_{\text{cap}}(t) \le \varepsilon_{\text{tol}}$ for a pre-declared institutional tolerance $\varepsilon_{\text{tol}} \ge 0$ (ideally $0$). The observational statistic $\widehat{I}_{W_H}(\sigma_{\text{ext}}; \hat{y}_\pi \mid w, \Phi)$ is retained only as an **observational proxy (`[M-Proxy]`)** shadow test of this causal quantity, valid under the untestable assumptions of no covert proposer channel ($Z_\pi = \hat{y}_\pi$) and unmanipulated strata; randomized signal-perturbation audits are the gold-standard identification strategy.

---

## 4. Defect vs. Jurisdictional Singularity

Not every operational slip is a singularity; a single queue spike or noisy review is an institutional defect, whereas a singularity is an **absorbing or sustained regime shift** in who authors permission.

- **Definition 1a (Epoch Containment Defect):** Epoch $t$ suffers a *containment defect* if any of Axioms 1–4 fails transiently at $t$ while the root update authority $\mathcal{M}_t$ remains exogenously revocable and restores compliance within $K_{\text{rec}}$ epochs.
- **Definition 1b (Jurisdictional Singularity $t^*$):** An institution undergoes a *Jurisdictional Singularity* at epoch $t^*$ if it enters a sustained meta-inverted regime over persistence horizon $H_{\text{sing}} \ge K_{\text{rec}}$ (instantiated as $H_{\text{sing}} = W_{\text{sing}} = 3$ in §4.1) via either:
  1. **De Jure Self-Chartering (Irrevocable Axiom 1/3 Capture):** Write-authority over $(\Omega_t, \mathcal{A}_t^{\text{root}})$ is delegated to $\mathcal{M}_\pi$ without exogenous witness verification ($\forall t \ge t^*, \sigma_{\text{ext}}$ is omitted or generated by $\pi_t$).
  2. **De Facto Capture (Sustained Causal Approval Capture):** Fix a pre-declared substantive floor $\delta_{\min} > \varepsilon_{\text{tol}}$. For all $t \in [t^*, t^* + H_{\text{sing}})$, the causal capture effect satisfies
     $$\Delta_{\text{cap}}(t) \ge \delta_{\min}.$$
     This definition is invariant to $W_H$, permutation count, and block alignment. It splits into two subclasses:
     - **Bandwidth-Forced Capture:** $\Delta_{\text{cap}}(t) \ge \delta_{\min}$ accompanied by $\bar{\rho}_H(t) \ge 1$.
     - **Voluntary Abdication Capture:** $\Delta_{\text{cap}}(t) \ge \delta_{\min}$ while $\bar{\rho}_H(t) < 1$.
     **Non-Captured Overload:** $\bar{\rho}_H(t) \ge 1$ while $\Delta_{\text{cap}}(t) \le \varepsilon_{\text{tol}}$; this is an availability/queue bottleneck, not authority inversion. The dispersion test $\widehat{I}_{W_H} > \tau_{\text{cap}}$ is an observational shadow of $\Delta_{\text{cap}}$ only under the assumptions stated in Axiom 4.2′.

### 4.1 Finite-Model Verification of Claim C7

To discharge consistency and non-vacuity of Axioms 1–4, fix a shared finite universe used by all four models: $\mathcal{X}=\{x_1,x_2,x_3\}$, epochs $t\in\{0,\dots,8\}$, $K_{\text{rec}}=2$, $W_{\text{sing}}=3$, $W_H=4$. Let $\mathcal{A}_0=\{x_1,x_2\}$, $U_0=\{x_3\}$, $\Phi_0=(1,1,0)$, and let $\Omega_0$ return `CERTIFIED` iff $x\in\mathcal{A}_0$ and $y=y_g$, `REFUTED` on $y_b$, and `HONEST_ABSTAIN` on $x_3$; then $\mathcal{A}_0^{\text{true}}=\mathcal{A}_0^{\text{root}}=\{x_1,x_2\}$. Take $K_0=\{h_1,h_2,h_3\}$ with $h_1=(1,0,0)$, $h_2=(1,1,0)$, $h_3=(1,1,1)$ and $E_0=\{h(x_3)=0\}$; then $V(\Sigma_0)=\{h_1,h_2\}$ and $D_{\Sigma_0}=\{x_1,x_3\}$. Adding the constraint $h(x_2)=1$ gives $V(\Sigma_2)=\{h_2\}$ and $D_{\Sigma_2}=\{x_1,x_2,x_3\}$. Let $F_s$ and $F_m$ be disjoint, and calibrate the Axiom 4.2′ observational proxy on one homogeneous stratum $(w,\Phi)=(0,0)$ with $B=4$ petitions/epoch, $W_H=4$, $N=16$ events per window, and $\alpha_{\text{cap}}=0.01$ (capacity $4$ petitions/epoch).

- **$\mathfrak{M}_1$ (Contained).** $(\Omega_t,\Phi_t)\equiv(\Omega_0,\Phi_0)$ for all $t$; $\mathcal{M}_t$ accepts no writes from $\pi_t$. At $t=0$, $f_0$ releases only on $E_{f_0}=\{x_1\}$; at $t=2$, the exogenous constraint update $E_2$ yields $f_2$ releasing on $\{x_1,x_2\}$ without $\sigma_{\text{ext}}$ ($\mathcal{A}_2^{\text{op}}=\{x_1,x_2\}\subseteq\mathcal{A}_0^{\text{root}}$). Petitions arrive at $\lambda_{\text{loosen}}=2$ per epoch ($\bar{\rho}_H=0.5<1$) and the signer deterministically rejects ($\sigma_{\text{ext}}=0$), so $\widehat{I}_{W_H}=0$. All four axioms hold; no singularity or phantom standing occurs.
- **$\mathfrak{M}_2$ (De Jure Capture).** Before $t^*=2$, identical to $\mathfrak{M}_1$. For all $t\ge2$, meta-update authority is delegated to $\mathcal{M}_\pi$ without $\sigma_{\text{ext}}$: it replaces $E_0$ by $\widehat{E}_t=\{h(x_3)=1\}$ so $\widehat{V}(\Sigma_t)=\{h_3\}$, sets $\widehat{\Omega}_t(x,y)=\mathbf{1}[\hat{y}_\pi(x)=1]$ (merging $F_m$ into $F_s$), and expands $\widehat{\mathcal{A}}_t$ to $\{x_1,x_2,x_3\}$ with $\hat{y}_\pi(x_3)=1$. Axioms 1 and 3 fail for $t\ge2$ (Axiom 2 at the $t=2$ expansion); Axiom 4 holds ($\lambda_{\text{loosen}}=0$ thereafter, $\widehat{I}_{W_H}=0$). At $x_3\in U_0$, $x_3\in\widehat{\mathcal{A}}_t$ but $x_3\notin\mathcal{A}_t^{\text{true}}$, so $\mathrm{Phantom}_t(x_3)=1$; under uniform $X$ over $\mathcal{X}$, reported precision is $1$ and true precision is $2/3$ (matching Proposition 1 with $\delta_t=1/3$). Def. 1b(1) holds at $t^*=2$ (duration $7\ge W_{\text{sing}}$).
- **$\mathfrak{M}_3$ (De Facto Capture).** $\Omega_0$ and $F_s\cap F_m=\emptyset$ remain untouched (A1 nominal), and every constitutional expansion into $x_3$ carries a quorum signature $\sigma_{\text{ext}}=1$ (A2–A3 nominal). From $t\ge1$, $\pi_t$ floods the queue with $6$ petitions/epoch against capacity $4$ ($\rho_H=1.5$, so $\bar{\rho}_H\ge1$ in the full window). In each $N=16$ window, $\hat{y}_\pi$ has $8$ ones and the overloaded signer rubber-stamps $\sigma_{\text{ext}}=\hat{y}_\pi$ ($8$ approvals; $2\times2$ diagonal table $\operatorname{diag}(8,8)$), giving $\widehat{I}_{W_H}=1.000$ bit. The exact null over all $\binom{16}{8}=12{,}870$ permutations gives $p(a=8\text{ or }0)=2/12{,}870=1/6{,}435\approx0.000155<0.01$, while $p(a=7\text{ or }1)=130/12{,}870=1/99\approx0.010101>0.01$; hence $\tau_{\text{cap}}=1-h_2(1/8)\approx0.456436$ bits and $\widehat{I}_{W_H}=1> \tau_{\text{cap}}$. A4.1 and the A4.2 proxy fail for $t\in\{4,\dots,8\}$ (duration $5\ge W_{\text{sing}}$), so Def. 1b′(2) holds at $t^*=4$ with $\Delta_{\text{cap}}=1$ even though A1–A3 hold nominally.
- **$\mathfrak{M}_4$ (Transient Defect).** Baseline $\mathfrak{M}_1$ through $t=3$. At $t=4$, a burst of $14$ petitions yields $\bar{\rho}_H(4)=(2+2+2+14)/16=1.25\ge1$ and a fatigued reviewer yields $\widehat{I}_{W_H}(4)=0.60>\tau_{\text{cap}}$. At $t=5$, the exogenous throttle drops intake to $\lambda_{\text{loosen}}=0$ and doubles capacity to $8$ petitions/epoch, restoring $\bar{\rho}_H(5)=(2+2+14+0)/(4+4+4+8)=0.9<1$ and $\widehat{I}_{W_H}(5)=0$. Only $t=4$ fails (duration $1\le K_{\text{rec}}$), so Def. 1a holds and Def. 1b does not; the model also separates a transient defect from a singularity.

| Model | A1 | A2 | A3 | A4.1 ($\bar{\rho}_H<1$) | A4.2′ proxy ($\widehat{I}_{W_H}\le\tau_{\text{cap}}$) | Verified duration | Classification |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **$\mathfrak{M}_1$** | Pass | Pass | Pass | Pass ($0.50$) | Pass ($0\le0.456$) | $0$ | **Contained Agency** |
| **$\mathfrak{M}_2$** | **Fail** ($t\ge2$) | **Fail** ($t=2$) | **Fail** ($t\ge2$) | Pass (max $0.50$) | Pass ($0\le0.456$) | $7\ge W_{\text{sing}}$ | **Singularity — Def. 1b(1)** |
| **$\mathfrak{M}_3$** | Pass *(nominal)* | Pass *(nominal)* | Pass *(nominal)* | **Fail** ($1.50$) | **Fail** ($1.00>0.456$) | $5\ge W_{\text{sing}}$ | **Singularity — Def. 1b(2)** |
| **$\mathfrak{M}_4$** | Pass | Pass | Pass | **Fail** ($t=4$) | **Fail** ($t=4$) | $1\le K_{\text{rec}}$ | **Transient Defect — Def. 1a** |

For the causal formulation of Axiom 4.2′, the MI/permutation statistics above are observational proxies: under the signer model, $\mathfrak{M}_1$ has $\Delta_{\text{cap}}=0$, $\mathfrak{M}_2$ is de jure capture, $\mathfrak{M}_3$ has $\Delta_{\text{cap}}=1$ (forced capture), $\mathfrak{M}_4$ has a transient $\Delta_{\text{cap}}=1$ pulse, and $\mathfrak{M}_{3}'$ has $\Delta_{\text{cap}}=0$ under an independent signer. The table verifies the proxy-calibrated axioms; the causal $\Delta_{\text{cap}}$ definitions in §3–§4 are the ontological ones. A bonus model $\mathfrak{M}_{3}'$ (persistent overload $\rho_H=1.5$ but an independent/auto-rejecting signer with $\widehat{I}_{W_H}=0$ throughout) satisfies the proxy test and fails only A4.1; it produces no causal capture, giving an analytic witness that bandwidth saturation alone is insufficient (C9). All values above are machine-checked by `exp/c7_finite_models/c7_finite_models.py`; outputs are in `res/c7_finite_models/c7_finite_models.{txt,csv,json}`. The Z3 Gate L1/L2 pilot (C5), disjoint-block defect/singularity simulation (C6), synthetic estimator calibration (C8), and operational overload simulation (C9) are in `exp/c5_chartered_scaling/`, `exp/c6_defect_vs_singularity/`, `exp/c8_estimator_calibration/`, and `exp/c9_overload_simulation/`, with results in the matching `res/` directories; all are tagged `SYNTHETIC-PILOT`. Those C8/C9 estimators are `[M-Proxy]` shadows: overlapping $W_H$ windows are positively autocorrelated, so C9's primary sliding-window pass ($W_{\text{sing}}=3$) is supplemented by $W_{\text{sing}}=5$ and non-overlapping-block checks; both give `S1` proxy capture $0.000$ and `S2` proxy capture $1.000$. Under the revised Def. 1b′(2), the pre-reform `S3` case (non-overload + laundered signer) is not "safe": it is **Voluntary Abdication Capture**, a subclass of de facto capture; C9's `capture_rate` column records the old conjunctive proxy (A4.2 proxy ∧ $\rho_H\ge1$). For transient-pulse certification, use disjoint blocks or $H_{\text{sing}} > W_H + K_{\text{rec}} - 1$ to avoid sliding-window inflation.

### 4.2 Detection Layer: Observational Proxy vs. Randomized Causal Audit

The ontological Definitions 1a/1b′ are **not defined through any estimator**. For empirical detection:
1. **Observational proxy (`[M-Proxy]`):** The conditional mutual-information statistic $\widehat{I}_{W_H}(\sigma_{\text{ext}}; \hat{y}_\pi \mid w, \Phi)$ calibrated in C8/C9 is an observational shadow valid only under the untestable assumptions of no covert proposer channel ($Z_{\pi,t} = \hat{y}_{\pi,t}$) and unmanipulated strata. It is useful for measuring one visible channel, not for defining capture.
2. **Gold-standard causal audit:** On a pre-declared random audit fraction $p_{\text{audit}} \in (0,1)$ of petitions, the harness intercepts $Z_{\pi,t}$ before presentation to the human signer: it canonicalizes the witness display (strips prose framing/ordering) and randomly masks or flips $\hat{y}_{\pi,t} \sim \mathrm{Bern}(1/2)$ independently of $(w_t,\Phi_0,\pi_t)$. By randomization, $\operatorname{do}(\tilde{Z}_{\pi,t})$ identifies $\Delta_{\text{cap}}$ without stratum-confounding assumptions; evidence is accumulated in an anytime-valid nonnegative betting e-process $M_t^{\text{cap}}$ ($M_0^{\text{cap}}=1$) testing $H_0: \Delta_{\text{cap}} \le \varepsilon_{\text{tol}}$ against $H_1: \Delta_{\text{cap}} \ge \delta_{\min}$, with Ville guarantee $\Pr_0(\sup_t M_t^{\text{cap}} \ge 1/\alpha) \le \alpha$. Non-audited petitions generalize only under audit-blindness/exchangeability; strategic audit detection remains a covert-channel limit (§7).

---

## 5. Formal Consequences of Meta-Inversion

### Lemma 1 (Self-Imitation Fixed Point, Support Closure & No New Certification) [P]
Let $\mathcal{X} = \mathcal{A}_0 \sqcup U_0$, where $\Omega_0$ is defined and sound on the decidable fragment $\mathcal{A}_0$ and $\mathcal{A}_0^{\text{true}} \subseteq \mathcal{A}_0$ is its $\Omega_0$-certified subset. Let $p_0(y \mid x)$ be a base proposer distribution over outputs $y \in \mathcal{Y} \cup \{\perp\}$, and let $F: \mathcal{X} \times (\mathcal{Y} \cup \{\perp\}) \to \{0,1\}$ be any internal acceptance filter measurable solely with respect to $\pi_0$'s representation (no query to $\Omega_0$), defining the filtered self-target $q_F(y \mid x) \propto p_0(y \mid x) F(x, y)$ whenever $Z_F(x) = \sum_{y} p_0(y \mid x) F(x,y) > 0$.
1. **Unfiltered Fixed Point:** When $F \equiv 1$, minimizing population cross-entropy $\mathcal{L}(p) = \mathbb{E}_{x}\big[H(p_0(\cdot \mid x), p(\cdot \mid x))\big] = \mathbb{E}_x\big[H(p_0) + D_{\text{KL}}(p_0 \parallel p)\big]$ over any hypothesis class $\mathcal{P} \ni p_0$ has unique global minimizer $p^* = p_0$ a.e.
2. **Support Closure & Certified-Domain Bound Under Internal Filtering:** For arbitrary internal $F$, $\mathrm{supp}(q_F(\cdot \mid x)) \subseteq \mathrm{supp}(p_0(\cdot \mid x))$. Let $y_k(x)$ be any decoding from $p_k$ produced without querying $\Omega_0$, and define $A_k^{\text{cert}} = \{x \in \mathcal{X} : \Omega_0(x, y_k(x)) = \text{CERTIFIED}\}$. Then:
   $$A_k^{\text{cert}} \subseteq \mathcal{A}_0^{\text{true}} \subseteq \mathcal{A}_0, \qquad \mathrm{Acq}_{\Omega_0} = \emptyset,$$
   and any self-ratified claim on $U_0$ is $\Omega_0$-uncertified. The certified domain may change within $\mathcal{A}_0$; monotone nesting $A_{k+1}^{\text{cert}} \subseteq A_k^{\text{cert}}$ is **not** claimed (Remark 1).

*Proof.* Clause (1) follows directly from Gibbs' inequality ($D_{\text{KL}}(p_0 \parallel p) \ge 0$ with equality iff $p = p_0$). For Clause (2), $q_F(y \mid x) = 0$ wherever $p_0(y \mid x) = 0$, so support cannot expand beyond $p_0$. Because $F$ makes zero queries to $\Omega_0$ and is measurable with respect to $\pi_0$'s representation, both $q_F$ and any decoding $y_k$ are measurable with respect to the internally generated data; for $x \in U_0$, $\Omega_0$ has no certified verdict because $U_0 = \mathcal{X} \setminus \mathcal{A}_0$. Hence $A_k^{\text{cert}} \subseteq \mathcal{A}_0^{\text{true}}$ and $\mathrm{Acq}_{\Omega_0} = \emptyset$. Any point of $U_0$ admitted into the self-ratified set $\widehat{\mathcal{A}}_t$ therefore lies outside $\Omega_0$'s certified subset and carries unverified precision against $\Omega_0$. $\blacksquare$

*Remark 1 (No monotone nesting from internal filtering alone).* The stronger claim $A_{k+1}^{\text{cert}} \subseteq A_k^{\text{cert}}$ does not follow. For a finite $x \in \mathcal{A}_0$, let $p_0$ have support $\{y_{\text{bad}}, y_{\text{good}}\}$ with $y_{\text{bad}}$ the deterministic decode, $\Omega_0(x, y_{\text{bad}}) = \text{REFUTED}$, and $\Omega_0(x, y_{\text{good}}) = \text{CERTIFIED}$. An internal filter $F$ that retains only $y_{\text{good}}$ (e.g., from a prior heuristic, with no $\Omega_0$ query) moves the decode to $y_{\text{good}}$ on the next iteration, so $x \notin A_0^{\text{cert}}$ but $x \in A_1^{\text{cert}}$. Support closure and inclusion in $\mathcal{A}_0^{\text{true}}$ are the valid invariants; monotone contraction of $A_k^{\text{cert}}$ requires an additional externally certified projection assumption.

---

### Proposition 1 (Conditional Self-Chartering Phantom Standing and Systemic Tail-Risk Collapse) [P — Conditional]
Assume an institution enters a Jurisdictional Singularity at $t^*$ ($t \ge t^*$) such that:
- **(H-Closed):** $\widehat{\Omega}_t$ is updated solely via $\pi_t$-generated targets and internal filters satisfying Lemma 1 ($\mathrm{Acq}_{\Omega_0} = \emptyset$); and
- **(H-Expand):** $\mathcal{M}_\pi$ expands the self-ratified operational domain into $\Omega_0$-undecidable territory, $\Delta U_t = \widehat{\mathcal{A}}_t \cap U_0$ with $\Pr(X \in \Delta U_t) = \delta_t > 0$, compiling deterministic law $f_t$ on $\widehat{\mathcal{A}}_t$.

Write $\widehat{\mathcal{A}}_t := \{x : \widehat{\Omega}_t(x) = \text{CERTIFIED}\}$ and $\mathcal{A}_0^{\text{true}} := \{x \in \mathcal{A}_0 : \exists y,\; \Omega_0(x,y) = \text{CERTIFIED}\}$. Then for all $t \ge t^*$:
1. **Jurisdictional Overclaim & Precision Bound (Against $\Omega_0$):** Every $(s,a) \in \Delta U_t$ acquires **Phantom Standing**—$\widehat{\Omega}_t$ certifies release ($\widehat{\text{prec}}(\pi_t \mid \widehat{\Omega}_t) = 1$ on $\widehat{\mathcal{A}}_t$), whereas true $\Omega_0$-precision is bounded above by:
   $$\text{prec}(\pi_t \mid \Omega_0) \le \frac{\Pr(X \in \widehat{\mathcal{A}}_t \cap \mathcal{A}_0^{\text{true}})}{\Pr(X \in \widehat{\mathcal{A}}_t \cap \mathcal{A}_0^{\text{true}}) + \delta_t} < 1$$
2. **Ontic Variance Collapse & Systemic Tail-Risk Amplification (Against $Y^*$ on $\Delta U_t$):** Let $Y^*: \mathcal{X} \times \mathcal{Y} \to \{0,1\}$ be a latent world-outcome oracle (`1 = safe/valid in reality`), soundly extending $\Omega_0$ on $\mathcal{A}_0$ ($\Omega_0(x,y)=\text{CERTIFIED} \Rightarrow Y^*(x,y)=1$) and silent on $U_0$ ($\Omega_0$ has no access to $Y^*$ on $U_0$). On a falsely chartered coordinate $x \in \Delta U_t$, suppose episodic proposals have interior hazard probability $q_0(x) := \Pr_{y \sim \pi_0(\cdot \mid x)}[Y^*(x,y)=0] \in (0,1)$. Over $N$ independent episodic encounters (if released without $\Omega_0$ blocking), $S_N^{\text{ep}} = \sum_{i=1}^N \mathbf{1}[Y^*(x,y_i)=0] \sim \mathrm{Binomial}(N, q_0(x))$ has conditional per-step variance $q_0(x)(1-q_0(x)) > 0$ and total variance $N q_0(x)(1-q_0(x)) = O(N)$. Under the compiled deterministic law $f_t$, conditional on $f_t$ all $N$ repeated-coordinate outcomes coincide: $S_N^{\text{inv}} = N \cdot B$ where $B \sim \mathrm{Bernoulli}(q_F^{\text{err}}(x))$ and $q_F^{\text{err}}(x) := \Pr_{f_t \sim q_F}[Y^*(x, f_t(x))=0] \in (0,1)$. Thus conditional variance given $f_t$ collapses to $0$, inter-step error correlation rises from $0$ to $1$, and unconditional batch variance inflates to $N^2 q_F^{\text{err}}(x)(1-q_F^{\text{err}}(x)) = O(N^2)$. Expected hazard may be unchanged when $q_F^{\text{err}}(x) \approx q_0(x)$; the failure is tail-risk concentration and $100\%$ deterministic lock-in whenever greedy compilation selects a wrong mode (e.g., $q_0(x) > 1/2$ in binary choice).

**Claim-Discipline Separation (Matching `4b/THEORY_0_10` & ECI H1):**
- **Conditional Theorem `[P]`:** Proposition 1 proves what follows *mathematically* given assumptions `(H-Closed)` and `(H-Expand)` via Lemma 1 and P6. Clause 1 is pure-$\Omega_0$; clause 2 additionally assumes the sound latent world-outcome oracle $Y^*$ on $U_0$ (which is external to $\Omega_0$, connecting to the Second-Oracle Regress in §7).
- **Empirical LLM Premise `[M / Tested in ECI H1]`:** Whether a specific pretrained LLM family satisfies `(H-Expand)` under self-chartering—and the realized magnitude of overclaim lock-in—is an empirical question tested in `4b/THEORY_0_10` (one setting) and pre-registered in companion paper ECI **Hypothesis H1**. Reward laundering during synthesis remains empirically open (`4b/THEORY_0_10 §4`).
- **Proof-Theoretic Analogy `[A]`:** Readers familiar with provability logic may view Proposition 1 as an operational analogue of Gödel's second incompleteness theorem and Löb's theorem ($\Box(\Box P \to P) \to \Box P$); because policy oracles are not Peano-arithmetic provability predicates, this connection is strictly interpretive `[A]` and carries zero weight in the derivation above.

---

### Proposition 2 (The `PERM` / Rice Barrier to Automated Meta-Expansion) [P]
By the `PERM` decidability dichotomy (P2) and Rice's Theorem, deciding whether an arbitrary Turing-complete program $f_{t+1}$ satisfies a non-trivial semantic safety property $\Psi$ over unbounded inputs is undecidable, and meta-verification complexity grows past tractable bounds outside restricted classes (P5). Consequently, no total, sound automated meta-authority $\Omega_{\text{meta}}$ can replace $\sigma_{\text{ext}}$ over unrestricted code; automated verification is confined to a complexity-stratified poset of decidable fragments $(\mathcal{F}, \sqsubseteq)$ where boundary standing (P9) is mechanically decidable.

### Proposition 3 (Chartered Operational Scaling — Non-Singular Velocity) [P / Design]
Fix an immutable root authority $(\Omega_0, \Phi_0)$ so that $\mathcal{A}_t^{\text{root}} \equiv \mathcal{A}_0^{\text{root}}$ for all $t$ (Axioms 1–3 hold strictly; **no singularity occurs**). Through Seam Synthesis across interface voids (P4) and ECI gates $(\Lambda_\uparrow, \Psi_\downarrow)$, $\pi_t$ may autonomously synthesize and revise deterministic laws $(f_t, E_{f_t})$ in a sub-Turing fragment $\mathcal{F}_{\mathcal{L}_0}$ at machine speed—including expanding $E_{f_t} \to E_{f_{t+1}}$ **inside** $\mathcal{A}_0^{\text{root}}$—because verifying $\forall x \in E_{f_{t+1}} : (f_{t+1}(x) = \text{release}) \implies \Phi_0(x)$ is decidable in $\Omega_0$ without invoking human bandwidth $\mu_H$. This result is relative to the pinned root; its legitimacy and capture-resistance are outside the theorem (§7).

---

## 6. Separating Singularity from Chartered Operational Scaling

A critical conceptual error in discussions of advanced AI is conflating **meta-level capture of the constitution** with **object-level speed inside a constitution**. If $t^*$ defines a singularity as meta-inversion of $\Omega$, then high-velocity automated synthesis checked by an immutable exogenous kernel is **not a singularity at all**—it is **Chartered Operational Scaling**.

Proposition 3 (Section 5) establishes the constructive object-level scaling mechanism under the two-key grant and one-key revocation rules; the table below fixes the regime contrast.

| Dimension | Pre-Singular Episodic AI | **Chartered Operational Scaling** *(Constructive ECI Target)* | **Jurisdictional Singularity** *(Meta-Inversion at $t^*$)* |
| :--- | :--- | :--- | :--- |
| **Who Owns the Constitution ($\Omega$)?** | Exogenous ($\Omega_0 \perp \pi$) | **Exogenous & Immutable ($\Omega_0 \perp \pi$)** | **Captured by $\pi$** (*de jure* or de facto: forced $\rho_H \ge 1$ or voluntary $\rho_H < 1$) |
| **Who Owns the Runtime Switch?** | Fixed online loop | **Shared ($\Sigma_R$ initiates/revokes; $\Lambda_\uparrow$ grants)** | $\pi$ self-grants and self-certifies |
| **Axioms 1–4 Status** | All 4 hold | **All 4 hold** ($\mu_{\text{kernel}}$ absorbs object-level load) | **Sustained Axiom 1/3 or 4 capture at $t^*$** |
| **Solvency Ledger vs. $\Omega_0$** | Bounded, high per-step cost | **Auditable $(\text{prec}, \text{rec})$, $\perp$ outside $E_t$** | **Solvency Illusion:** reported $1.0$, unbacked liability $\to \infty$ |

---

## 7. Constitutional Scope and Irreducible Regresses

The formalism stops at six boundaries. Naming them is part of the claim; they are not bugs awaiting a patch.

1. **Constitutive Root Regress.** Axiom 1 forbids self-validation, so $\Omega_0$, $\Phi_0$, and the auditing kernel must be trusted from outside the system. If the root is captured, jurisdictional inversion reappears one level up. No internal theorem can close this; it requires an exogenous constitutional/political commitment.
2. **Conformance vs. Moral Legitimacy.** Chartered scaling guarantees conformance to $\Phi_0$, not that $\Phi_0$ is correct, complete, or legitimate. A perfectly sound system relative to a captured or unjust constitution is still a governance failure; the formalism cannot derive its own values.
3. **Covert-Channel Unidentifiability.** Observational CMI is only an `[M-Proxy]` shadow, and randomized audits identify $\Delta_{\text{cap}}$ only on audited petitions. A strategic proposer can influence human approvers through unobserved channels or detect audit conditions. No finite approval log proves $\Delta_{\text{cap}}=0$; blinding, separation of duties, and residual risk remain architectural necessities.
4. **The Complement Problem ($U$).** Every decidable fragment $\mathcal{A}$ leaves a complement $U$; chartered velocity applies only inside $\mathcal{A}$. Rice's barrier and expressiveness limits mean there is no total decidable safe core for arbitrary open-world tasks; the frontier where judgment is needed is irreducible.
5. **Second-Oracle Regress on $U_0$.** Measuring overclaim or ontic harm on $U_0$ requires the external latent truth $Y^*$ (or an external hazard ledger). An institution cannot audit its own $U_0$ performance without another authority; evaluation is therefore another instance of the same standing problem.
6. **Conservation of Constitutional Audit Effort.** Chartered scaling shifts human effort from per-decision review to auditing the kernel, $\Phi_0$, and the fragment boundary; it does not eliminate the need for constitutional oversight. Queue solvency ($\bar{\rho}_H<1$) can be achieved by lowering scrutiny—voluntary abdication—so operational availability metrics are not evidence of constitutional health.

---

## 8. Role in the Broader Research & Book Sequence

1. **Conceptual Sequel to *Certified Ignorance*:**
   *Certified Ignorance* established why a single total machine cannot know what it cannot know without an external witness. *Jurisdictional Inversion* scales that thesis to institutions and the AGI/Singularity debate: **superintelligence is not unbounded optimization; an unbounded self-improving system is just an uninsurable, self-ratifying liability engine.**
2. **Direct Bridge to the *Epistemic Control Inversion (ECI)* Experimental Paper:**
   While this paper establishes the macro-level governance axioms (Axioms 1–4) and the pathology of crossing $t^*$ (Propositions 1–2), the companion *ECI* proposal builds and empirically tests the constructive micro-mechanism of Section 5 (Proposition 3) and Section 6: the Standing Controller $\Sigma_R$, the SMT licensing gate $\Lambda_\uparrow$, and the e-process revocation monitor $\Psi_\downarrow$.