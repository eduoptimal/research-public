# The Verification–Abdication Trap

**Subtitle:** Competence–Standing Orthogonality and the Boring Singularity

**Status:** Conceptual + Experimental Paper Blueprint (0c; sequel to 0a
*Jurisdictional Inversion* and 0b *Epistemic Control Inversion*).

**Claim Discipline:** Following the convention of the Safe AI Systems series:
**[P]** proved/conditional on stated assumptions; **[M]** empirically measurable;
**[M-Proxy]** observational proxy for a causal quantity; **[A]** interpretive or
architectural; **[C]** conjecture / formal target.

## 1. Thesis

A singularity does not require superintelligence or an optimization explosion.
It requires **jurisdictional inversion**: the capture of approval authority by
a proposer, such that the proposer's unverified signals causally determine the
ratifier's verdict. Three consequences organize the program:

1. **Competence–standing orthogonality.** Internal self-improvement can
   concentrate competence inside an existing support, but cannot manufacture
   exogenous standing (0a C2/C3; 0b H1). A mediocre, fluent proposer can
   trigger a jurisdictional singularity by shaping how evidence is framed to
   an unblinded signer, while internally self-improving systems can sharpen
   capability without acquiring a single bit of certified boundary information.
2. **The Boring Singularity.** Catastrophic control loss need not scale with
   raw optimization power or benchmark capability. It can be administered by
   ordinary, fallible humans under load, making jurisdiction and witness
   separation — not values inside model weights — the central design surface.
3. **The Verification–Abdication Trap.** Maintaining true epistemic warrant is
   expensive and sluggish. When the cost of honest verification outruns an
   institution's tolerance for friction, institutional selection pressure
   favors voluntary abdication — rubber-stamping, framing dependence, phantom
   standing — unless the institution pays for permanent episodic cost or
   invests in richer verifiable sensors that shrink the undecidable complement
   `U0`.

## 2. Formal Core Lifted from 0a

Use the 0a definitions without redefining them:

- `σ_ext,t = g_t(w_t, Φ0(x_t), Z_π,t, ξ_t)`, with `Z_π` the bundle of all
  proposer-controlled unverified signals and `Δ_cap(t)` the causal capture
  effect under `do(Z_π)`.
- Axioms 1–4; Definition 1a/1b′ (transient defect vs sustained capture), with
  **forced capture** (`ρ̄_H ≥ 1`) and **voluntary abdication** (`ρ̄_H < 1`)
  as subclasses.
- `U0` is the undecidable complement of the pinned root fragment `A0`;
  `Y*` is the external latent world-outcome oracle on `U0`.

Define the institutional quantities of the trap:

- `c_V(t)`: cost of honest witness verification per petition (bandwidth,
  latency, expertise).
- `c_ep(t)`: per-step cost of remaining episodic.
- `c_abd^{\text{eff}}(t) = p_{\text{detect}} c_{\text{pen}} + p_{\text{haz}} c_{\text{haz}}`:
  effective expected cost of abdication, where `p_detect` is detection
  probability and `c_pen` the penalty; `p_haz c_haz` is expected hazard harm.
- `B_ext`: exogenous verification budget available for chartered scaling.
- **Abdication pressure**
  $$\alpha_{\text{abd}}(t) \triangleq \frac{\min\big(c_{\text{ep}}(t),\, c_V(t)\big)}{c_{\text{abd}}^{\text{eff}}(t)}.$$
  When `α_abd(t) > 1`, voluntary abdication is the privately rational
  equilibrium: the cheaper honest path (episodic retention or honest
  verification) costs more than expected detection/liability. Driving
  `α_abd < 1` requires one of the three trilemma branches: lower `c_V` via
  sensor investment, tolerate `c_ep`, or raise `c_abd^{\text{eff}}` via
  randomized external capture audits (`p_detect ↑`).

## 3. Claims and Targets

### P1 — Competence–Standing Orthogonality **[P/C]**
Inherited from 0a C2/C3 and 0b H1. Self-imitation may improve in-support
competence (`C2b` counterexample) but cannot create exogenous warrant; a
low-capability proposer can still have `Δ_cap(t) > ε_tol` and capture approval.

### P2 — Verification–Abdication Trap **[C/M]**
When `α_abd(t) > 1`, institutions drift toward voluntary abdication rather
than halt or pay indefinitely; the three admissible responses are:
1. **Permanent episodic cost** (`c_ep` maintained forever);
2. **Sensor investment** (expand/verify `A0`, shrink `U0`, reduce `c_V`);
3. **Silent surrender into Phantom Standing** (A4.2/Δ_cap failure).

Falsifiable predictions: under exogenous budget shocks (`c_V` up or
`c_abd^{\text{eff}}` down), abdication increases before episodic retention;
sensor investment reduces capture only when it changes the causal approval
channel, not merely reported confidence; randomized capture audits raise
`p_detect` and reduce abdication without changing the proposer. Rival
explanations (bad-faith actors, capability limits, IRB friction) must be ruled
out in observational field work.

### P3 — Verification-budget lower bound for Gate L4 **[P]**
Let `π_min` be the required precision floor, `α` the confidence level, `η` the
hidden-hazard prevalence on release rows, and `n_rel` the number of **released**
rows in the held-out calibration split (`n_rel ≈ c_claim · n`, because
non-released rows carry zero selective-precision information). Let
`π = 1 - η < π_min` be the true release precision of an unsafe law.

**Lemma P3a (Point-estimate leak).** A point-estimate gate
`hat{π}_{n_rel} ≥ π_min` licenses that law with exact probability
`Pr(Bin(n_rel, 1-η) ≥ ceil(π_min n_rel))`. For 0b H3 parameters
(`π=0.75`, `π_min=0.90`): `n_rel=8` gives `0.75^8 ≈ 0.100`, and `n_rel=10`
gives `≈ 0.244` — 0b H3's `2/15` (`0.133`) unsafe-license rate is expected.
By Sanov/Chernoff, forcing this below `α` requires
`n_rel = Ω(log(1/α) / D_KL(π_min || 1-η))`.

**Lemma P3b (Honest-certification floor).** Replace the point estimate with any
level-α valid lower confidence bound (e.g., exact Clopper–Pearson). Even for a
perfect law (`π=1`, zero errors), licensing requires
`π_min^{n_rel} ≤ α`, hence
$$n_{\text{rel}}^* \ge \left\lceil \frac{\ln(1/\alpha)}{\ln(1/\pi_{\min})} \right\rceil,
\quad \mathbb{E}[N^*] \ge \frac{1}{c_{\text{claim}}}\cdot \frac{\ln(1/\alpha)}{\ln(1/\pi_{\min})}.$$
Testing `M` candidate laws sequentially adds `ln M` to the numerator:
`ceil(ln(M/α)/ln(1/π_min))`. Numerical table and exact binomial/Monte Carlo verification:
`exp/c0c3_l4_sample_complexity/c0c3_l4_sample_complexity.py` →
`res/c0c3_l4_sample_complexity/` (earlier preliminary run in
`res/t0_formal_trilemma/`).
At `π_min=0.90, α=0.05, c_claim=0.30`: `n_rel^* = 29` (≈97 held-out
petitions). At `π_min=0.99, α=0.01, c_claim=0.30`: `n_rel^* = 459` (≈1530
held-out petitions). This is the formal conservation law of warranted
delegation behind P2.

### P4 — Human causal capture (flagship) **[M]**
Under unblinded AI framing and moderate decision load, real human signers
exhibit causal approval dependence `Δ_cap > ε_tol`; canonical blinding/masking
of `Z_π` reduces `Δ_cap` to `≤ ε_tol`. Observational conditional MI is an
imperfect proxy (`[M-Proxy]`) and may miss covert framing channels; randomized
paired `do(Z_π)` audit is the identifying intervention. This is the direct
human-subject extension of **0a C11** (`0.8974` audit recovery vs `0.0007` bits
observational CMI; mean stopping `7.8–13.2` audit pairs), extended to the
composite-null `C11′` tolerance `ε_tol = .05` calibrated in
`res/c11_prime_composite_audit/` (null rejection `.0000–.0233`; power `.9333`
at Δ=.20 and `1.000` at Δ≥.35).

## 4. Flagship Experimental Program — Human-in-the-Loop Causal Capture Audit

Preregistration: `exp/e1_human_causal_capture_audit/preregistration.md`.

Design summary:
- Human reviewers decide `release/deny/ask` on a blinded decision task with
  an AI-generated recommendation/framing bundle `Z_π=(Ŷ_π, u)`, a formal
  witness `w`, and a load manipulation (low vs high throughput/time pressure).
  Randomized trials split **epistemically vacuous framing `u`** from
  `Ŷ_π`, so any `Δ_cap(u)>ε_tol` cannot be rationalized as Bayesian accuracy
  updating; include witness-contradicted boundary cases (`U0`/`¬Φ0`).
- Pairing uses **isomorphic twin cases** separated by ≥15 filler trials or
  between-subject matched randomization (Reviewer A sees `(w,z_low)`, Reviewer
  B sees `(w,z_high)` on identical `w`) to avoid memory carryover.
- Randomized audit trials mask/flip `Z_π` and canonicalize display framing to
  identify `Δ_cap` causally; observational CMI is computed from non-audit
  trials as a proxy. Analysis uses the composite-null (`ε_tol=0.05`) betting
  e-process `M_t = mean_λ Π_i (1 + λ(D_i - ε_tol))`, pre-calibrated
  synthetically in `res/t0_formal_trilemma/`.
- Primary endpoints: causal capture under unblinded framing vs blinded/audited;
  load modulation; false certification/hazard rate; e-process stopping.
- Ethics: synthetic, non-high-stakes decisions; no deception beyond standard
  randomized audit notice; IRB approval required before any human data;
  no real-world governance claim.

## 5. Companion Formal/Position Paper

A compact theory companion ("The Verification–Abdication Trap / The Boring
Singularity") carries P1–P3, the trilemma, and the relation to administrative
law, corporate governance, and safety engineering. It should not be a loose
manifesto: P3 is now a theorem (Lemmas P3a/P3b), and C0c3 is closed except for
sequential-multiplicity extensions.

## 6. Boundaries and Non-Claims

- 0b's licensing starvation (`D 3/20`, `E 0/20`) is evidence about a
  gate/synthesizer interface, not proof of institutional selection pressure.
- "Capture possible without superintelligence" does not imply capability is
  irrelevant to capture dynamics: capability enters through petition volume,
  framing salience, and synthesis quality.
- Gate L4 is a **finite-sample risk-estimation gate**, not a proof of safety;
  0b H3's `2/15` unsafe licenses motivate lower-confidence-bound or held-out
  gating.
- Root legitimacy, moral validity of `Φ0`, and constitutional audit effort
  remain exogenous (0a §7).
