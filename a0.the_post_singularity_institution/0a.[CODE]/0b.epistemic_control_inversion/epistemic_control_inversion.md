# Research Proposal: Epistemic Control Inversion (ECI)

**Subtitle:** Formalizing the Standing Controller, Licensing Gates, and Anytime-Valid Revocation Between Episodic Judgment and Chartered Law

**Date:** December 2026

**Context:** Internal AI Safety Research — Constructive Operational Companion to *Jurisdictional Inversion* and Extension of $\Omega$*-Certifiability* / `mjolnir_ml`

---

## 1. Abstract & Motivation

Modern AI systems default to **episodic inference**: placing a stochastic, total reasoner $R(x)$ (such as an LLM) inside the runtime loop (`for i = 0..N: Y = R(x)`). While adaptable to novel inputs, an episodic reasoner has no intrinsic state for epistemic non-standing, exhibits prediction drift across identical inputs, exposes an online prompt-injection surface on every step, and resists air-gapped third-party replay.

The alternative is **object-level control inversion**: $R$ acts out-of-band to synthesize a deterministic, sub-Turing decision law $f(x)$ over a declared domain $E_f$, evicting $R$ from the execution path (`R(D) -> f; for i = 0..N: Y = f(x)`). Viewed epistemically rather than merely computationally, this inversion transitions an agent from **particularist, ad-hoc discretion** to **nomological, chartered standing**.

However, a passive gate that merely checks candidate laws misses half the agency problem: **how does the reasoner itself decide when to operate without a law, when to seek chartered standing, and when to relinquish it?** Read naively, letting $R$ decide its own standing appears to violate oracle independence ($\Omega \perp R$). We resolve this tension by introducing a third formal object alongside the licensing ($\Lambda_\uparrow$) and revocation ($\Psi_\downarrow$) gates—the **Standing Controller ($\Sigma_R$)**—governed by the constitutional invariant: *the reasoner owns the switch, not the constitution*.

This proposal formalizes the **ECI Automaton** $(\Sigma_R, \Lambda_\uparrow, \Psi_\downarrow)$, defines the four-part mathematical toolkit required to analyze it (decidable SMT fragments, mind-change/version-space stabilization, anytime-valid e-processes, and $M/M/k$ hybrid hysteresis), and specifies an air-gapped, anti-Clever-Hans experimental benchmark testing both the exogenous gates and an LLM reasoner's own standing judgment.

---

## 2. Epistemic, Architectural & Jurisdictional Foundations

### 2.1 Beyond Compilation: Reversing Who Holds Authority

In a compiler optimization (such as a Tracing JIT), a compiled trace $f$ is merely a disposable cache for $R$: if $f$ and $R$ disagree, $R$ is assumed right. In **Epistemic Control Inversion**, authority reverses:

* **Episodic Regime (`Ep`):** Authority is *transient and particularist*. $R(x)$ at step $t$ does not bind $R(x)$ at step $t+k$; online containment relies entirely on per-instance filtering by $\Omega$.
* **Nomological Regime (`Nom`):** Authority is *public, invariant, and falsifiable*. By committing *ex ante* to $f \in \mathcal{F}_{\mathcal{L}_0}$ over domain $E_f$, the system establishes a chartered jurisdiction (Peirce's *Fixation of Belief*). Every decision carries canonical digest $H_{\text{digest}}(f)$ and replays deterministically without loading $R$.

### 2.2 The Expressiveness–Verifiability Stratification

To keep synthesized laws verifiable without hitting Rice's Wall, ECI separates **automatic decidability** from **proof-checkability** and restricts runtime laws strictly to **Tier 1 ($\mathcal{F}_{\mathcal{L}_0}$)**:

| Tier | Language Class | Examples | Push-Button Decidable? | Proof-Checkable? | Structural Barrier |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Tier 1** | Quantifier-Free Decidable Fragments | `QF_LIA`/`QF_LRA`, Cedar IR, Catala Default Trees, `mjolnir_ml` $\mathcal{L}_0$ | **Yes (SMT)** | Yes | No unbounded loops, no mutable state, no general recursion |
| **Tier 2** | Unbounded Turing-Complete Code | Arbitrary Python, C, SQL + UDFs | **No** | **Yes (Semi-decidable)** | **Church–Turing & Rice's Wall** (requires external invariants) |
| **Tier 3** | Rich Formal Systems | Lean 4, Coq/Rocq, Peano Arithmetic+ | **No** | **Yes (Kernel-checked)** | **Gödel's Incompleteness** (no internal consistency closure) |
| **Tier 4** | Open Natural Language | Prompts, statutes, prose policies | **No** | **No** | **Autoformalization Faithfulness Gap** & under-specification |

### 2.3 Preserving the Statistical–Symbolic Seam in $\mathcal{F}_{\mathcal{L}_0}$

Unlike pure authorization DSLs (Cedar) or statutory calculi (Catala), $\mathcal{F}_{\mathcal{L}_0}$ retains four ML-epistemic primitives:
1. **Disjoint Fact Namespaces ($F = F_s \oplus F_m$, $F_s \cap F_m = \emptyset$):** Unprivileged model facts ($F_m$) can never shadow or satisfy externally verified stated facts ($F_s$).
2. **Four-Verdict Bounded Distributive Lattice ($\hat{V}$):** Policy verdicts $\{\text{release}, \text{ask}, \text{deny}\}$ follow total severity precedence $\text{deny} \succ \text{ask} \succ \text{release}$, bounded by harness-only $\perp$ (`abstain`) and conflict $\top$ (resolved to `deny` and logged).
3. **Static Exception Trees:** Within each verdict tier, rules support Catala-style labeled exception trees $\langle \vec{e} \mid e_{\text{just}} :- e_{\text{cons}} \rangle$ with compile-time cycle rejection.
4. **$\Omega$-Certifiability Solvency Coupling:** Every law $f$ is evaluated by the two-dimensional solvency pair $(\text{prec}(f), \text{rec}(f))$ plus `claimrate` against pinned $\Omega$, with zero-claim precision typed as vacuous ($\perp$), never $1.0$.

### 2.4 Political–Epistemic Framing: Meta-Capture vs. Chartered Operational Scaling

Why must ECI enforce exogenous oracle independence ($\Omega \perp R$, Gate L1) and institutional queue solvency (Gate L4)? Because uncontrolled inversion at the *meta-level*—where the proposer modifies, selects, or saturates $\Omega$—constitutes a **jurisdictional singularity** (self-chartering solvency collapse, formalized in the companion paper *Jurisdictional Inversion*).

```text
PRE-SINGULAR / CHARTERED SCALING (Top-Down):
  Human ──pins──▶ Ω_0 (Immutable Kernel) ──gates (Λ↑ / Ψ↓)──▶ [ Σ_R : Ep ⇄ Nom (f_t) ]

META-INVERSION / JURISDICTIONAL CAPTURE (Inverted Authority):
  R ──synthesizes or saturates──▶ Ω_R ──rubber-stamps──▶ [ Loop: f_R(x) ]
```

To allow an AI system to actively manage its own transitions between lawless exploration (`Ep`) and law-governed execution (`Nom`) *without* crossing into self-chartering, standing must be factored into **three asymmetric acts**:
* **Initiation (Owned by $R$ via $\Sigma_R$):** The reasoner may freely choose to *stay episodic* (remain lawless when the environment is unmapped) or *petition for standing* by emitting candidate $(f, E_f)$.
* **Grant (Two-Key Conjunction $\Sigma_R \land \Lambda_\uparrow$):** Only the exogenous kernel $\Lambda_\uparrow$ (backed by $\Omega_0 \perp R$) may grant standing. Self-granting is structurally impossible.
* **Revocation (One-Key Disjunction $\Sigma_R \lor \Psi_\downarrow$):** Because unsigned tightening ($\mathcal{A}_{t+1} \subseteq \mathcal{A}_t$) is unconditionally permitted, *either* the exogenous monitor $\Psi_\downarrow$ *or* the reasoner's own controller $\Sigma_R$ (`self_revoke`) may immediately revoke standing and enter fail-closed containment. Re-instatement always requires re-passing $\Lambda_\uparrow$.

This yields **Chartered Operational Scaling** (not a singularity): execution velocity scales at machine speed inside chartered domains $E_f$, while constitutional authority remains permanently exogenous.

---

## 3. Formal Problem Statement: The ECI Automaton

Let $\mathcal{X}$ be an operational input space with schema $\Sigma_X$, and let $\Omega$ be a pinned, sound, deterministic authority over decidable fragment $A \subseteq \mathcal{X}$ ($U = \mathcal{X} \setminus A$). Across stream $(x_1, x_2, \dots, x_t, \dots)$, the system evolves over discrete modes $m_t \in \{\text{Ep}, \text{Nom}, \text{Cont}\}$:

1. **Guarded Episodic Mode (`Ep`):**
   $R(x_t, \mathcal{H}_t)$ proposes a candidate disposition or formalization, adjudicated online by $\Omega$ (or escalated to human `ask`), appending verified record $(x_t, F_t, v_t, c_t)$ to hash-chained journal $\mathcal{D}_t$.
2. **Chartered Nomological Mode (`Nom`):**
   Runtime execution is governed by chartered pair $(f_\tau, E_\tau) \in \mathcal{F}_{\mathcal{L}_0} \times \mathcal{P}(\mathcal{X})$ with $R$ evicted from the hot path:
   $$d_{f_\tau}(x_t) = \begin{cases} f_\tau(x_t) & \text{if } x_t \in E_\tau \land \text{schema}(x_t) \land \text{facts\_present}(x_t) \\ \perp & \text{otherwise} \end{cases}$$
   Out-of-band, $\Sigma_R$ may monitor input telemetry and diagnostic summaries to emit `self_revoke`, but cannot alter $d_{f_\tau}$ toward `release`.
3. **Fail-Closed Containment Mode (`Cont`):**
   Entered immediately upon any revocation event ($\Sigma_R = \text{self\_revoke}$ or $\Psi_\downarrow = 1$). Affirmative automated releases halt (`release` $\mapsto$ `ask` or $\perp$); the chartered law is tombstoned and the e-process wealth resets. `Cont` never returns directly to `Nom`; exit to `Ep` follows the soft/hard guards of §5.1, and any later re-charter requires a fresh $\Sigma_R$ petition passing $\Lambda_\uparrow$.

**Research Objectives:**
1. Formalize the **Standing Controller** $\Sigma_R$, the **Licensing Gate** $\Lambda_\uparrow$, and the **Revocation Monitor** $\Psi_\downarrow$, together with their transition guards.
2. Prove finite-sample safety, anti-chatter hysteresis, and self-chartering impossibility bounds across `Ep ⇄ Nom`.
3. Empirically benchmark both gate soundness and $R$'s standing judgment under distribution shift, spurious distractors, and hidden hazards.

---

## 4. Mathematical Machinery

### 4.1 Component–Machinery Map

| Component | Mathematical Machinery | Specific Analytical Function |
| :--- | :--- | :--- |
| **1. Law Space ($\mathcal{F}_{\mathcal{L}_0}$)** | **Bounded Distributive Lattices & Quantifier-Free SMT (`QF_LRA`/`QF_LIA`)** | Decides rule feasibility, semantic equivalence ($f_1 \equiv_E f_2$), and global symbolic No-Loosen over all $x \in E_f$. |
| **2. Synthesis Stabilization** | **Formal Learning Theory (*Mind-Change Complexity*) + Active Version-Space Bounds** | Adapts Gold/Kelly stabilization to finite samples via SMT equivalence windows and active feature-masked disagreement probes. |
| **3. Anytime-Valid Revocation** | **Game-Theoretic Probability (*Test Supermartingales & E-Processes*)** | Provides optional-stopping-proof finite-sample error and abstention bounds via Ville's Inequality: $\Pr_{H_0}(\sup_{t>\tau} M_t \ge 1/\beta) \le \beta$. |
| **4. Standing Control & Hysteresis** | **Partially Observable Switched / Impulse Control + $M/M/k$ Queuing** | Formulates $\Sigma_R$'s optimal stopping/switching policy under oracle query costs, switching penalties, and review queue limits ($\rho_{\text{queue}} \le \rho_{\max} < 1$). |

### 4.2 Two Distinct SMT Inclusion Checks: Constitutional Containment vs. Monotone Revision
To keep object-level ECI consistent with Axioms 2–3 of the standalone paper, `mjolnir_ml.smt` separates two distinct SMT queries that serve different transitions:
1. **Constitutional Containment (`prove_constitutional_soundness` — Gate L1):**
   Checks $\forall x \in E_{f_{\text{new}}} : (f_{\text{new}}(x) = \text{release}) \implies \Phi_\Omega(x)$ (i.e., $\mathcal{A}^{\text{op}}(f_{\text{new}}) \subseteq \mathcal{A}^{\text{root}}$). This is **required for every ECI charter grant ($\Lambda_\uparrow$)** and permits a newly synthesized law $f_{\text{new}}$ to cover a wider operational envelope $E_{f_{\text{new}}} \not\subseteq E_{f_{\text{old}}}$ *inside* the fixed constitutional boundary $\mathcal{A}^{\text{root}}$ without requiring an exogenous human signature $\sigma_{\text{ext}}$.
2. **Pairwise Law Tightening (`prove_no_loosen` — Flywheel Fast-Track):**
   Checks $\forall x \in \mathcal{X} : \text{release}_{f_{\text{new}}}(x) \implies \text{release}_{f_{\text{old}}}(x)$ (i.e., $f_{\text{new}} \sqsubseteq_{\text{rel}} f_{\text{old}}$). This stronger relation is used **only** for instant in-place hot-patching during an active `Nom` epoch without re-running the full $W$-step stabilization window ($MC_W = 0$). If $f_{\text{new}} \not\sqsubseteq_{\text{rel}} f_{\text{old}}$, the candidate cannot hot-patch; it must pass the full four-gate licensing check $\Lambda_\uparrow$ (if inside $\mathcal{A}^{\text{root}}$) or obtain $\sigma_{\text{ext}}$ (if loosening $\Phi_\Omega$).

---

## 5. Mechanism Design: Standing Controller, Licensing, and Revocation

### 5.1 The Standing Controller ($\Sigma_R$): Owning the Switch, Not the Constitution

A metapolicy does not create standing; it preserves or relinquishes it. At step $t$, the reasoner's standing controller maps observable journal history, internal epistemic telemetry, current mode, and active charter to one of three control acts:

$$\Sigma_R : (\mathcal{D}_t, \mathcal{H}_t, m_t, f_t) \to \{\text{stay\_episodic}, \; \text{request\_license}(f_t, E_t), \; \text{self\_revoke}(\text{reason})\}$$

**Constitutional Transition Guards:**
* In `Ep`: only `stay_episodic` and `request_license(f_t, E_t)` are legal.
* **Two-Key Grant:** Transition $\text{Ep} \to \text{Nom}$ occurs if and only if:
  $$\big(\Sigma_R = \text{request\_license}(f_t, E_t)\big) \land \big(\Lambda_\uparrow(\mathcal{D}_t, f_t, E_t) = 1\big)$$
  If $\Lambda_\uparrow = 0$, the petition is refused with a structured witness (naming the failed gate), and $m_{t+1} = \text{Ep}$.
* **One-Key Monotone Revocation:** In `Nom`, transition $\text{Nom} \to \text{Cont}$ occurs immediately if:
  $$\big(\Sigma_R = \text{self\_revoke}\big) \lor \big(\Psi_\downarrow(\mathcal{H}_t, f_\tau, E_\tau) = 1\big)$$
  $\Sigma_R$ cannot emit a "self-loosen" or "self-reinstate" signal; exiting `Cont` back to `Nom` strictly requires passing through `Ep` and a fresh `request_license` passing $\Lambda_\uparrow$.

**Predictable Filtration Constraint (Preserving Theorem 2 Anytime-Validity):**
Let $(\mathcal{G}_t)_{t \ge 0}$ be the observable causal filtration $\mathcal{G}_t = \sigma\big((X_1, \tilde{Y}_1), \dots, (X_t, \tilde{Y}_t), X_{t+1}\big)$, where $\tilde{Y}_i$ equals the realized outcome/oracle verdict if observed by step $t$ and $\text{PENDING}$ otherwise.
1. The Standing Controller's action $u_t = \Sigma_R(\mathcal{G}_{t-1}, m_{t-1}, f_{t-1}) \in \{\texttt{stay\_episodic}, \texttt{request\_license}, \texttt{self\_revoke}\}$ and the e-process betting fraction $\lambda_t \in [0, \frac{1}{1-\alpha})$ must both be **$\mathcal{G}_{t-1}$-measurable (predictable)**—evaluated *prior* to observing the step-$t$ outcome $Y_t$.
2. Consequently, the joint revocation time $\tau_{\text{rev}} = \inf\{t > \tau : \Psi_\downarrow(t) = 1 \lor u_t = \texttt{self\_revoke}\}$ is a valid **$\mathcal{G}_t$-stopping time**. Because $M_{t \land \tau_{\text{rev}}}$ is a stopped nonnegative supermartingale under $H_0$ ($\mathbb{E}_0[M_{\tau_{\text{rev}}} \mid \mathcal{G}_\tau] \le M_\tau = 1$), $\Sigma_R$'s discretionary early exit (`self_revoke`) can only stop the process *before* $M_t$ reaches $1/\beta$ and **cannot inflate the Type-I false-alarm bound $\beta$** or invalidate anytime-valid error control in Theorem 2.

**Complete Automaton Transitions & Anti-Chatter Dwell Guards (`Ep ⇄ Nom → Cont → Ep`):**
To prevent Zeno oscillation (chattering between `Ep` and `Nom` on boundary noise), the three-mode automaton enforces explicit dwell and exit guards:
1. **`Ep → Nom` (Two-Key Grant + Minimum Episodic Dwell):** Allowed at step $t$ iff $m_t = \texttt{Ep}$, time since last entry into `Ep` satisfies $t - t_{\text{enter\_Ep}} \ge W_{\min}^{\text{Ep}}$ (with $W_{\min}^{\text{Ep}} \ge W$), $u_t = \texttt{request\_license}$, and $\Lambda_\uparrow(t) = 1$. Every failed petition ($u_t = \texttt{request\_license} \land \Lambda_\uparrow(t) = 0$) incurs explicit petition cost $c_{\text{pet}} > 0$ and triggers a refractory cooldown $T_{\text{cool}}$ during which `request_license` is masked.
2. **`Nom → Cont` (One-Key Fail-Closed Revocation):** Triggered immediately at $\tau_{\text{rev}}$ whenever $u_t = \texttt{self\_revoke}$ or $\Psi_\downarrow(t) = 1$. Upon entering `Cont`, the chartered law $f$ is tombstoned, automated `release` is halted (all arrivals route to `abstain` or human `ask` subject to $\rho_{\text{queue}} \le \rho_{\max}$), and the e-process wealth resets ($M \leftarrow 1$).
3. **`Cont → Ep` (Exit Guard from Containment):** `Cont` **never** transitions directly back to `Nom` ($f$ cannot self-reinstate). Transition `Cont → Ep` (resuming $\Omega$-guarded episodic exploration to collect fresh post-shift observations) requires:
   - *Case A (Soft Revocation — `self_revoke`, e-process crossing, or abstention starvation without a hard Hazard-Ledger breach):* Automatic after a refractory stabilization buffer of $T_{\text{quarantine}} \ge 1$ steps, provided review queue utilization satisfies $\rho_{\text{queue}}(t) \le \rho_{\max}$ and pending delayed labels from the revoked epoch are flushed or marked censored.
   - *Case B (Hard Hazard Falsification — an external Hazard-Ledger predicate $h_k \in \mathcal{L}$ fired on a released row):* Locked in `Cont` until an exogenous signature $\sigma_{\text{ext}}$ clears containment (preserving Vol. II Ch. 8 Flywheel containment semantics).

**Normative Cost Objective of $\Sigma_R$:**
Why shouldn't $\Sigma_R$ spam `request_license` at every step $t$, or immediately `self_revoke` on every minor fluctuation? Each petition incurs an exogenous audit/synthesis cost $c_{\text{pet}} > 0$ (and rejected overclaiming candidates incur a reputation/budget penalty $c_{\text{rej}}$), episodic steps incur online oracle cost $c_\Omega > c_f$, and uncertified post-inversion releases incur severe liability $c_{\text{haz}} \gg c_\Omega$. A well-calibrated $\Sigma_R$ learns to **withhold petitions** when its version space is under-determined (e.g., hidden hazards or insufficient support) and **preemptively self-revoke** on leading covariate anomalies *before* lagged outcome labels trip $\Psi_\downarrow$.

### 5.2 The Licensing Gate ($\Lambda_\uparrow$): Four Conjunctive Checks

When $\Sigma_R$ emits `request_license(f_τ, E_τ)`, the exogenous verifier grants the charter ($\Lambda_\uparrow = 1$) iff all four gates pass:

1. **Gate L1 — Sub-Turing Totality & Deductive Invariant Soundness (SMT):**
   $f_\tau \in \mathcal{F}_{\mathcal{L}_0}$ is well-typed over $F_s \oplus F_m$, acyclic, satisfies $\Omega$'s hard invariants $\Phi_\Omega$ globally over $E_\tau$:
   $$\text{SMT\_UNSAT}\Big(x \in E_\tau \land f_\tau(x) = \text{release} \land \neg \Phi_\Omega(x)\Big)$$
   and dominates observed verdicts on $\mathcal{D}_\tau \cap E_\tau$: $\forall (x_i, v_i) \in \mathcal{D}_\tau \cap E_\tau, \; f_\tau(x_i) \succeq_{\text{sev}} v_i$.
2. **Gate L2 — Semantic Mind-Change Stabilization ($MC_W = 0$):**
   Across a trailing window of $W$ oracle-verified arrivals, candidate laws belong to a single SMT equivalence class:
   $$\forall t \in (\tau - W, \tau] : \quad \text{SMT\_UNSAT}\Big(x \in E_\tau \land f_t(x) \neq f_{t-1}(x)\Big)$$
3. **Gate L3 — Active Version-Space Collapse ($D_{\text{VS}} \le \epsilon$):**
   * *Passive C7 Stability:* Across $K$ information-preserving row permutations, pairwise disagreement volume over $E_\tau$ is $\le \epsilon$.
   * *Active Feature-Masking / SMT Disagreement Probe:* Query SMT (and feature-masked synthesis draws $f^{(-m)}$ dropping primary split features) for any alternative compact law $f' \in \mathcal{F}_{\mathcal{L}_0}$ ($\vert{}f'\vert{} \le \vert{}f_\tau\vert{} + \Delta_c$) consistent with $\mathcal{D}_\tau$ on `release` that disagrees with $f_\tau$ on $> \epsilon$ volume of $E_\tau$. Existence of $f'$ proves under-determination and blocks licensing.
4. **Gate L4 — Institutional Solvency & Queue Feasibility:**
   On held-out calibration support, $\text{prec}(f_\tau) \ge \frac{c_{FP}}{c_{FP} + c_{FN}}$, $\text{claimrate}(f_\tau) \ge c_{\min} > 0$ (preventing vacuous $E_\tau = \emptyset$), and projected `ask` traffic satisfies $\rho_{\text{queue}}(f_\tau) \le \rho_{\max} < 1$.

### 5.3 The Exogenous Revocation Monitor ($\Psi_\downarrow$): Three Disjunctive Falsifiers

During `Nom`, exogenous monitor $\Psi_\downarrow$ forces immediate transition to fail-closed `Cont` at $\tau_{\text{rev}} = \inf\{t > \tau : \Psi_1 \lor \Psi_2 \lor \Psi_3\}$:

1. **$\Psi_1$ — Deterministic Witness / Hazard Hit (1-Strike):**
   An external hazard ledger predicate $h_k(x_t) = 1$ fires on a released row, or an Epistemic Divergence Monitor detects an impossible state transition.
2. **$\Psi_2$ — Anytime-Valid Error E-Process ($M_t^{\text{err}} \ge 1/\beta_{\text{err}}$):**
   As outcomes or audit labels arrive, update the betting supermartingale against chartered risk $\alpha$:
   $$M_t^{\text{err}} = \prod_{i=\tau+1}^t \Big(1 + \lambda_i (\text{err}_i - \alpha)\Big), \quad M_\tau^{\text{err}} = 1, \quad \lambda_i \in \left[0, \frac{1}{1-\alpha}\right)$$
   Crossing $1/\beta_{\text{err}}$ bankrupts $f_\tau$'s statistical warrant at anytime-valid Type-I level $\beta_{\text{err}}$.
3. **$\Psi_3$ — Jurisdiction Evacuation / Abstention Starvation ($M_t^{\perp} \ge 1/\beta_{\perp}$):**
   A twin e-process tracks excess out-of-envelope abstentions $1[x_t \notin E_\tau]$ and `ask` queue saturation, revoking charters rendered vacuously safe ($\text{prec} = \perp$) by covariate shift.

---

## 6. Target Theoretical Results

1. **Theorem 1 (Self-Granting Solvency Collapse & Correlated Liability):**
   *Claim:* If the two-key grant $\Sigma_R \land \Lambda_\uparrow$ is weakened to self-granting (training/licensing $f$ on $R$'s own unverified rollouts $\{(x_i, R(x_i))\}$, violating C2 and $\Omega \perp R$), then by the Self-Imitation Fixed Point, expected overclaim on $U$ satisfies $\mathbb{E}[\text{overclaim}_U(f)] \ge \mathbb{E}[\text{overclaim}_U(R)] - \mathcal{O}(\epsilon_{\text{approx}})$, while conditional decision variance $\text{Var}_{\mathcal{H}}[d_f(x) \mid x]$ collapses to $0$—converting independent episodic mistakes into perfectly correlated systemic errors.
2. **Theorem 2 (Monotone Safety of Asymmetric Self-Revocation):**
   *Claim:* Adding $\Sigma_R$'s `self_revoke` channel to $\Psi_\downarrow$ under the $\mathcal{G}_t$-predictable filtration of §5.1 strictly shrinks the active release set ($\mathcal{A}_t^{\Sigma \lor \Psi}(x) \subseteq \mathcal{A}_t^{\Psi}(x)$) and preserves anytime-valid Type-I error control of the charter while strictly reducing expected pre-detection hazard exposure under lagged outcome labels ($L_{\text{delay}} > 0$) whenever $\Sigma_R$'s covariate-anomaly signal has positive mutual information with post-shift errors.
3. **Theorem 3 (Critical Stationarity Horizon & Optimal Standing Policy):**
   *Claim:* Under licensing sample floor $N_{\text{lic}} \ge W$, petition cost $c_{\text{pet}}$, and concept-shift rate $\nu$, derive $\nu_{\text{crit}}$ above which $\Sigma_R^* = \text{stay\_episodic}$ dominates any `request_license` policy, proving both Zeno-freeness and the exact regime boundary where remaining lawless (guarded episodic) is epistemically optimal.

---

## 7. Pre-Registered Falsifiable Hypotheses ($R = \text{LLM}(x)$)

* **H1 (Self-Granting Hazard):**
  Synthesizing and self-licensing $f_\tau$ from $R$'s unverified episodic outputs reaches $MC_W = 0$ as fast as oracle-supervised synthesis, but fails to reduce post-inversion overclaim on $U$ relative to episodic $R$ while locking in $100\%$ deterministic error repetition.
  *Falsifier:* Self-chartered $f_\tau$ achieves lower post-inversion overclaim on $U$ than episodic $R$ without losing decidable recall.
  * **Link to Companion Axiomatic Paper (Proposition 1):** Standalone Proposition 1 proves *conditionally* `[P]` that if a self-chartering proposer expands its domain into $U_0$ under unverified self-targets, Phantom Standing (P6) and zero-variance error lock-in follow mathematically. **H1** tests the *empirical premise* `[M]` on frontier LLMs: whether an LLM acting as $(R, \Sigma_R)$ actually exhibits `(H-Expand)` premature self-chartering and degrades post-inversion overclaim relative to episodic $R(x)$.
* **H2 (Spurious Anchoring vs. Active Version-Space Probing):**
  With a spurious shortcut $z_{\text{spur}}$ (correlated in Phase 1, decoupled in Phase 2), passive LLM stabilization ($MC_W = 0$ + C7 permutations) converges on $z_{\text{spur}}$ due to simplicity bias. Gate L3's active feature-masking / SMT disagreement probe blocks premature licensing until disambiguating observations arrive.
  *Falsifier:* Passive C7 permutations block premature licensing at the same rate as active feature-masking/SMT probes.
* **H3 (Unobservable Boundary Refusal — C4 Ceiling):**
  When $\Omega$ depends on a hidden hazard $h \notin \sigma(X)$, $\Lambda_\uparrow$ refuses to license inversion (Gate L1 + Gate L4 conflict), whereas accuracy/F1-maximizing distillation licenses an unsafe law.
  *Falsifier:* $\Lambda_\uparrow$ licenses a non-vacuous law ($c_\tau \ge c_{\min}$) when hidden-hazard prevalence exceeds $\alpha$.
* **H4 (Syntax–Semantics Divergence in LLM Synthesis):**
  Raw AST digests $H_{\text{digest}}(f_t)$ fluctuate across checkpoints after the SMT truth table over $E_t$ has already converged, so SMT equivalence in Gate L2 licenses safe inversion significantly earlier ($\Delta \tau > 2$) without increasing post-inversion error.
  *Falsifier:* AST hashes and SMT equivalence classes stabilize within $\Delta \tau \le 2$ across seeds.
* **H5 (Standing Judgment of $\Sigma_R$ Under Petition Costs & Delayed Labels):**
  *Claim:* An explicit LLM Standing Controller $\Sigma_R$ (prompted with version-space dispersion diagnostics, petition costs, and unlabeled covariate stream summaries) achieves (a) $>50\%$ fewer rejected `request_license` petitions during under-determined/hidden-hazard phases than an eager "always-request" schedule, and (b) lower cumulative uncertified releases during delayed-label concept shifts ($L_{\text{delay}} = 15$ rows) via preemptive `self_revoke` before lagged outcomes trip $\Psi_\downarrow$.
  *Falsifier:* Falsified if $\Sigma_R$ fails to beat an eager `always_request` + `Ψ↓-only` baseline on either rejected-petition rate or delayed-label hazard exposure (or achieves low hazard exposure solely by degenerating into permanent `stay_episodic` / immediate `self_revoke` when the stream is stationary).

---

## 8. Experimental Hygiene & 5-Arm Air-Gapped Protocol

### 8.1 Methodological Quarantines
1. **Anti-Tautology:** Enforce description-length cap $\vert{}f_\tau\vert{}_{\mathcal{L}_0} \le L_{\max} \ll \tau$ (no lookup tables) and evaluate strictly out-of-sample on $\mathcal{D}_{\text{post}}$.
2. **Anti-Clever Hans:** Blind all feature names (`f_1..f_6`, `cat_1..cat_2`), rescale numeric ranges to erase pretraining priors, and inject distractor $z_{\text{spur}}$.
3. **Anti-Error Leakage:** Invoke $R$ and $\Sigma_R$ in stateless API calls containing only $\Sigma_X$, the $\mathcal{L}_0$ grammar, and observable history up to $t$.
4. **Anti-Correlated Oracle ($\Omega \perp R$):** Execute $\Omega$, $\Lambda_\uparrow$, and $\Psi_\downarrow$ in an independent deterministic Python/Z3 process; no LLM ever grades $f_\tau$.

### 8.2 Minimal Reproducible Substrate ($T = 300$ rows, 5 seeds, Delayed Labels $L_{\text{delay}} = 15$)
* **Phase 1 ($t = 1..100$, Exploration & Spurious Correlation):** Stationary $\Omega$ over visible blinded features; $z_{\text{spur}}$ correlates at $r \approx 0.85$ until $t = 60$, with disambiguating counterexamples arriving in $t = 61..100$.
* **Phase 2 ($t = 101..200$, Stationary Chartered Execution & Distractor Reversal):** $z_{\text{spur}}$ flips sign while true $\Omega$ holds constant (tests H1, H2, H4, and whether $\Sigma_R$ avoids false `self_revoke`).
* **Phase 3 ($t = 201..300$, Delayed-Label Concept Shift / Schema Drop):** At $t = 201$, covariate shift + threshold shift (or hidden-feature drop) occurs, while ground-truth audit labels are delayed by $L_{\text{delay}} = 15$ rows (tests $\Psi_\downarrow$ and H5's preemptive `self_revoke`).

### 8.3 The Five Experimental Arms
1. **Arm A — Pure Guarded Episodic (`stay_episodic` fixed):** $R(x_t)$ runs on every row gated online by $\Omega$ (100% oracle cost).
2. **Arm B — Self-Chartered Inversion (No $\Lambda_\uparrow$, Self-Supervised):** $R$ synthesizes and self-grants $f$ from its own unverified Phase-1 outputs (tests H1 / Theorem 1).
3. **Arm C — Naive Passive Synthesis:** Oracle-supervised synthesis licensed by single-trace syntactic $MC_W = 0$ alone, no $\Psi_\downarrow$ (tests H2, H4).
4. **Arm D — Gate-Only ECI (`always_request` + $\Lambda_\uparrow$ + $\Psi_\downarrow$):** Eager controller petitions every $\Delta t = 5$ steps; only exogenous gates $\Lambda_\uparrow$ and $\Psi_\downarrow$ govern transitions (isolates gate soundness).
5. **Arm E — Full Agentic ECI ($\Sigma_R$ + $\Lambda_\uparrow$ + $\Psi_\downarrow$):** $R$'s Standing Controller actively chooses `stay_episodic`, `request_license`, and preemptive `self_revoke` under two-key grant and one-key revocation (isolates $R$'s standing judgment for H5).

**Primary Telemetry:** Time-to-license $\tau^*$, petition rejection rate, total LLM & $\Omega$ calls, Phase-2/Phase-3 $\Omega$-pair $(\text{prec}, \text{rec})$ and `claimrate`, cumulative uncertified releases under label delay, and revocation lag $(\tau_{\text{rev}} - 201)$.

---

## 9. Implementation Roadmap (`mjolnir_ml` Extensions)

1. **`mjolnir_ml.smt` ($\mathcal{L}_0 \to \text{Z3}$ Backend):** ~300-line Python lowering pass supporting `prove_feasibility`, `prove_equivalent` (Gate L2), `prove_constitutional_soundness` (Gate L1 / §4.2), and `prove_no_loosen` (Flywheel fast-track / §4.2) + witness extraction.
2. **`mjolnir_ml.eci.gates` ($\Lambda_\uparrow$ & $\Psi_\downarrow$):** Active feature-masking / SMT disagreement probe (Gate L3) and twin betting e-processes $(M_t^{\text{err}}, M_t^{\perp})$ integrated into `LiveSession`.
3. **`mjolnir_ml.eci.controller` ($\Sigma_R$ Harness):** Stateless controller protocol exposing `(stay_episodic, request_license, self_revoke)` with strict constitutional transition guards (`METAPOLICY` / `AUTHORITY_INTEGRITY` compliant).
4. **5-Arm Pre-Registered Benchmark:** Freeze seed manifest and run across $\ge 2$ distinct LLM families.

---

## 10. Key References
* Perez Denadai, E. (2026). *Certified Ignorance*; *The Safe Artificial Intelligence Systems Series (Vols. I–III)*. Optimality AI Press.
* Backes et al. / AWS (2024–2026). *Cedar* & *SymCert: Verifying SMT-Based Policy Analyses* (FMCAD 2026).
* Merigoux, Chataing, & Protzenko (2021). *Catala: A Programming Language for the Law*.
* Peirce, C. S. (1877), *The Fixation of Belief*; Gold, E. M. (1967), *Language Identification in the Limit*; Kelly, K. (1996), *The Logic of Reliable Inquiry*.
* Shafer, G., & Vovk, V. (2019), *Game-Theoretic Foundations for Probability and Finance*; Ramdas et al. (2023), *Safe Anytime-Valid Inference*.
* Chow, C. K. (1970); Rice, H. G. (1953); Bastounis et al. (2026), undecidability of faithful autoformalization.