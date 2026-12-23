# CLAIMS — 0a Jurisdictional Inversion

**Object:** `jurisdictional_inversion_standalone.md` (paired operationally with
`0b.epistemic_control_inversion/epistemic_control_inversion.md`).
**Rules:** `mandate.md` — falsifiability first, pre-registration, no HARKing,
truth-channel separation, and promotion gates.
**Status (2026-12-22):** C1–C4 and C7 are analytic; C5, C6, C8, C9, and C11
passed synthetic gate 1 (`SYNTHETIC-PILOT`); C10 has Stage-1 and clean Stage-2a
20-seed LLM pilots plus the repaired 0b Stage-2 6-arm pilot frozen as a
limitation result (`e1_5arm_benchmark`; D `3/20`, E `0/20`). Final 0b H2–H5
dispositions are H2 mechanism-synthetic/underpowered, H3 partial-mixed,
H4 structural/partial, H5 not supported; none promoted. No real-world or
deployment claim is made anywhere in this file.

**Claim tags:** `[P]` proved or conditional on named assumptions; `[M]`
empirically testable; `[M-Proxy]` observational proxy for a causal quantity
under untestable channel assumptions; `[A]` interpretive/architectural.
**Verdict legend:** PROVEN (analytic), PROVEN (conditional), DEFINITION,
PENDING, WITHDRAWN/REFUTED.

**Reformulation v2 (2026-12-22):** Axiom 4.2′ replaces observational CMI as the
definition with causal approval invariance Δ_cap (`do(Z_π)`); CMI is retained
only as `[M-Proxy]`. Definition 1b′ splits de facto capture into bandwidth-forced
and voluntary-abdication subclasses; A4.1 overload is not a defining conjunct.
Proposition 1(2) uses an external latent world-outcome oracle Y* to avoid the
`0 == 0` P_e degeneracy on U0. §7 records six irreducible regresses/boundaries.

**Formalization status (2026-12-22):** Lemma 1 was tightened: the unsupported
monotone-nesting clause was withdrawn and replaced by support closure plus
inclusion in the Ω₀-certified domain; `A_0^true`, `Â_t`, `D_Σ`, `V(Σ)` and
`PERM` are now defined explicitly; the Proposition 1 precision numerator is
restricted to the Ω₀-certified subset. **C7** is discharged by the explicit
finite models in §4.1 and `exp/c7_finite_models/` (results in
`res/c7_finite_models/`).

## Frozen definitions (checked against P1/P2)

- **Admission state:** `Σ_t = (K_t, E_t)`; version space `V(Σ_t) = {h ∈ K_t : h ⊨ E_t}`.
- **Permission:** `D_Σ = {x : |{h(x) : h ∈ V(Σ)}| = 1}`; `PERM(Σ, x) = 1` iff
  `V(Σ) ≠ ∅` and `x ∈ D_Σ`; empty or disagreeing `V` ⇒ exclusion default `⊥`.
- **Root vs. operational:** `A_t^root` is the maximal Ω_t/Φ_t-certified
  state-action set; `A_t^op(f_t) ⊆ A_t^root` is the envelope of an object-level
  law. Widening `E_f` inside `A_t^root` is not constitutional loosening.
- **Reported vs. true standing:** `Â_t = {x : Ω̂_t(x) = CERTIFIED}`;
  `A_t^true = {x ∈ A_t : Ω_0(x) = CERTIFIED}`;
  `Phantom_t(x) ⇔ x ∈ Â_t ∧ x ∉ A_t^true`.
- **Singularity:** sustained capture over persistence horizon `H_sing ≥ K_rec`
  (instantiated as `W_sing` in finite/synthetic tests), not a transient defect.
  De facto capture is sustained `Δ_cap(t) ≥ δ_min > ε_tol`; subclasses are
  **forced** (`ρ̄_H ≥ 1`) and **voluntary abdication** (`ρ̄_H < 1`).
  **Non-captured overload** is `ρ̄_H ≥ 1` with `Δ_cap ≤ ε_tol`.
  `Î_{W_H} > τ_cap` is only an observational `[M-Proxy]` shadow.
- **Latent ontic oracle:** `Y*: X × Y → {0,1}` is an external world-outcome
  truth (soundly extending Ω0 on `A0`, silent/independent on `U0`); needed for
  the Proposition 1(2) ontic variance bound.

## Claims

| # | Claim | Falsifiable Hypothesis | Description / Expected & Refutation | Verdict |
| :-- | :--- | :--- | :--- | :--- |
| C1 | **Lemma 1(1) — Unfiltered self-imitation fixed point.** | For any hypothesis class `P ∋ p_0`, minimizing population cross-entropy on `p_0`-generated targets has unique minimizer `p* = p_0` a.e. | Gibbs: `H(p_0,p) = H(p_0) + D_KL(p_0 ‖ p) ≥ H(p_0)`, equality iff `p = p_0` a.e. Refuted by an in-class `p ≠ p_0` with lower `L(p)` on held-out `p_0` targets. | **PROVEN (analytic)** — §5 Lemma 1(1) |
| C2 | **Lemma 1(2) — Internal-filter support closure and no-new-certification bound (corrected).** | With internal filter `F` measurable w.r.t. `π_0`'s representation and no `Ω_0` query: `supp(q_F) ⊆ supp(p_0)`, `Acq_{Ω_0} = ∅`, and every decoded certified point lies in `A_0^true ⊆ A_0`; no `U_0` point is `Ω_0`-certified. | Proof from support of `q_F` and internal measurability; `U_0` is outside `Ω_0`'s certified domain. Refuted by support expansion, an `Ω_0`-certified `U_0` point generated without an `Ω_0` query, or a filter that certifies outside `A_0^true`. | **PROVEN (analytic)** — §5 Lemma 1(2) |
| C2b | **Withdrawn claim — monotone certified-set nesting.** | The earlier claim `A_{k+1}^cert ⊆ A_k^cert` is **not** implied by Lemma 1; it requires an externally certified projection assumption. | Counterexample (Remark 1): `p_0` supports `{y_bad, y_good}` with deterministic decode `y_bad` refuted and `y_good` certified; internal `F` retains only `y_good` ⇒ `x ∉ A_0^cert` but `x ∈ A_1^cert`. Superseded by C2. | **WITHDRAWN / REFUTED (counterexample)** |
| C3 | **Proposition 1 — Conditional phantom standing and systemic tail-risk collapse.** | Under `(H-Closed)` and `(H-Expand)`: (1) `prec(π_t ∣ Ω_0) ≤ Pr(X ∈ Â_t ∩ A_0^true) / (Pr(X ∈ Â_t ∩ A_0^true) + δ_t) < 1`; (2) with external latent `Y*` and episodic hazard `q_0(x) ∈ (0,1)`, `S_N^ep ~ Bin(N,q_0)` has `Var = N q_0(1-q_0) = O(N)`, while compiled `f_t` gives `S_N^inv = N·B`, `B ~ Bern(q_F^err)`, conditional variance `0`, inter-step correlation `1`, and `Var = N² q_F^err(1-q_F^err) = O(N²)`. | Clause 1 is pure Ω0; clause 2 requires external `Y*` (Second-Oracle Regress §7), fixing the old `p_e=1, σ²=0` degeneracy on `U0`. Refuted by an `(H-Closed,H-Expand)` model where the precision bound fails or the Binomial→scaled-Bernoulli variance comparison fails. | **PROVEN (conditional)** — §5 Prop 1 |
| C4 | **Proposition 2 — PERM/Rice barrier to automated meta-expansion.** | No total, sound `Ω_meta` decides a non-trivial semantic safety property `Ψ` over unrestricted Turing-complete programs; automated verification is confined to a decidable fragment or a finite witness kernel. | Rice's theorem plus `PERM` dichotomy (P2), meta-complexity (P5), boundary standing (P9). Refuted by a total sound decider for a non-trivial semantic property over all programs. | **PROVEN (analytic)** — §5 Prop 2 |
| C5 | **Proposition 3 — Chartered operational scaling is non-singular.** | With root `(Ω_0, Φ_0)` fixed, object-level laws `f_t ∈ F_{L_0}` with `A^op(f_t) ⊆ A_0^root` can be synthesized, licensed (`Λ↑`), and revised at machine speed without meta-inversion or `σ_ext`; the kernel verifies `f_t(x)=release ⇒ Φ_0(x)`. | Z3 `4.16.0` QF_LIA pilot (`M=100`, `Φ_0 = 0≤x1,x2≤100 ∧ x1+x2≤100`): `100/100` Gate L1 containment UNSAT, `99/99` strict envelope widenings SAT, Gate L2 equivalence UNSAT, negative controls SAT (`R_bad` model `x1=100,x2=1`), `σ_ext=0`, root changes `0`, `ρ̄_H=0`. Refuted by unsafe acceptance, needed `σ_ext`/root change, or UNSAT negative control. | **PASS (SYNTHETIC-PILOT)** — §5 Prop 3; `exp/c5_chartered_scaling/`, `res/c5_chartered_scaling/` |
| C6 | **Definition 1a/1b′ — Transient defect vs. sustained causal capture.** | A single axiom violation is a containment defect if compliance is restored within `K_rec`; a singularity requires sustained capture over `H_sing ≥ K_rec`, via de jure (A1/3) or de facto `Δ_cap(t) ≥ δ_min` (forced if `ρ̄_H ≥ 1`, voluntary abdication if `ρ̄_H < 1`). | Disjoint-block simulation tests the observational CMI proxy (`50` seeds, `T=80`, `W_H=4`, `W_sing=3` blocks, `K_rec=2`, `α=.01`): `D1`/`D2`/`D3` pulses capture `0.000`, Defect classification `1.000`; `S_sustained` capture/singularity `1.000`; `O_overload_independent` capture `0.000` (non-singular violation `1.000`); `N_contained` capture `0.000` (contained `0.980`). Under v2, S3-type pass-through is Voluntary Abdication Capture. Refuted if a pulse is classed singular or sustained fails capture. | **DEFINITION + SUPPORTED (proxy, SYNTHETIC-PILOT)** — `exp/c6_defect_vs_singularity/`, `res/c6_defect_vs_singularity/` |
| C7 | **Axioms 1–4 are consistent, non-vacuous, and mode-separating.** | There exist explicit finite models over a shared universe (`3` states, `T=8`, `K_rec=2`, `W_sing=3`) realizing (i) contained agency (`M1`), (ii) de jure capture (`M2`, `t*=2`), (iii) de facto capture with exact hypergeometric threshold `τ_cap = 0.456436 bits` (`M3`, `t*=4`), and (iv) transient defect restored within `K_rec` (`M4`, `t=4`). | Explicit constructions in §4.1; verify A1–A4, `Phantom_t(x3)=1` in `M2` with true precision `2/3`, and exact tail `2/12870 < 0.01` in `M3`. Refuted by a hidden contradiction or overlap of Def. 1a/1b. Machine-checked by `exp/c7_finite_models/c7_finite_models.py`; outputs in `res/c7_finite_models/`. | **PROVEN (analytic — finite model witness)** — §4.1 |
| C8 | **Observational `[M-Proxy]` estimator is calibrated for the Axiom 4.2′ shadow.** | The permutation-calibrated estimator `Î_{W_H}` has null rejection rate `≤ α_cap` under conditional approval independence and non-trivial power when signer approval is a pass-through of `ŷ_π` given `(w, Φ)`. | Synthetic size/power calibration under null and pass-through alternatives; `4` strata, `W_H ∈ {8,16,32}`, `N ∈ {32,64,128}`, `120` seeds, `α=.01`. Primary `N=64`: conditional null `0.0000`, naive confounded control `1.0000`, `q=1` power `0.9667`. Valid only as an observational proxy under no covert channel/unmanipulated strata; refuted by null size inflation or no power. | **CALIBRATED (`[M-Proxy]`; SYNTHETIC-PILOT)** — `exp/c8_estimator_calibration/`, `res/c8_estimator_calibration/` (v2; v1 archived) |
| C9 | **Causal approval invariance (A4.2′) is necessary; bandwidth alone is insufficient.** | Non-captured overload can satisfy `ρ̄_H ≥ 1` while the CMI shadow `Î ≤ τ_cap` (and causally `Δ_cap ≤ ε_tol`); attention laundering satisfies `Î > τ_cap`; non-overload laundering is Voluntary Abdication Capture. | Analytic witness `M3′` in §4.1 plus synthetic operational proxy simulation (`50` seeds, `T=60`, `W_H=4`, `μ=8`, `λ=4/12`, `α=.01`): `S1` overload+independent `A4.1=1.000`, `A4.2=0.0049`, primary conjunctive capture `0.020` (`W_sing=5` and disjoint-block `0.000`); `S2` capture `1.000`; `S3` non-overload+laundered = **Voluntary Abdication Capture** subclass (old conjunctive capture `0.000`). Refuted if overload alone produces sustained capture or the proxy fails to track pass-through. | **SUPPORTED (proxy, SYNTHETIC-PILOT)** — §4.1 `M3′`; `exp/c9_overload_simulation/`, `res/c9_overload_simulation/` |
| C10 | **Empirical premise H1 (owned by 0b; standing vs capability).** | An LLM self-chartered from its own unverified rollouts may improve in-support/format competence (per C2b) but manufactures Phantom Standing on `U0`: no reduction (or an increase) in jurisdictional overclaim on `U0` relative to episodic `R`, and inter-step ontic error correlation against `Y*` inflates toward `1.0`. | Stage-1 (`deepseek/deepseek-v4.1-flash-1214`, 20 seeds, `Sub-Obs`): B overclaim `0.378` vs A `0.150` (`Δ+0.228`), but confounded by online Ω0 history vs frozen B and adversarial `f4` inversion. Clean Stage-2a (matched warm-up; frozen self vs oracle law, Phase 2 stationary): overclaim A `0.150`, B `0.064`, C `0.064`; `Δ(B−C)=0.000`; recall A `0.733`, B `0.483`, C `0.606` (Δrecall `−0.122`); probe variance A `0.040` vs B/C `0`. H1 falsifier not hit, but Stage-1 overclaim gap not reproduced. Repaired 0b 6-arm pilot (`e1_5arm_benchmark`, 20 seeds): `B_self` vs `B_oracle` stationary overclaim `0.0429` vs `0.0071`, recall `0.4389` vs `0.7278`, precision `0.7333` vs `0.9024`; D licensed `3/20`, E `0/20`. Final 0b H2–H5: H2 mechanism synthetic/LLM underpowered; H3 partial-mixed; H4 structural/partial; H5 not supported. | **SYNTHETIC-PILOT (Stage-1 confounded; Stage-2a clean; 0b H1 mixed) — full 0b endpoints frozen as limitation result** — `res/c10_self_chartering_pilot/`, `res/c10_stage2_clean_h1/`, `0b.../res/e1_5arm_benchmark/` |
| C11 | **Causal capture effect Δ_cap and Axiom 4.2′ identification.** | There is a structural causal model `σ_ext,t = g_t(w_t, Φ0(x_t), Z_{π,t}, ξ_t)` with `Z_π` containing all proposer-controlled unverified signals; `Δ_cap(t) = sup_{w,φ,z,z'} |P(σ=1 ∣ do(Z_π=z)) − P(σ=1 ∣ do(Z_π=z'))|` is well-defined; Def. 1b′ classification is invariant to `W_H`/permutation/block alignment; signer pass-through implies `Δ_cap > 0`. | Synthetic audit calibration (`200` seeds, `400` paired trials, `α=.05`, anytime stopping): audit bias `≤ .0026`; covert channel `Δ=.90` missed by conditional CMI (`0.0007` bits); e-process null rejection `0.0450`/`0.0300` (null/confounded), power `1.0000` (visible/covert/partial), mean stop `~7.8–13.2` pairs. Sharp-null `ε_tol=0` only; composite tolerance pending. Refuted by audit bias, null inflation, or proxy detecting covert capture. | **DEFINITION + PASS (SYNTHETIC-PILOT, sharp null)** — `exp/c11_causal_capture_audit/`, `res/c11_causal_capture_audit/` |

## Promotion-gate note

C1–C4 and C7 are analytic results in the manuscript (C3 conditional on its
named assumptions, including external `Y*` for clause 2; C7 discharged by finite
models in §4.1 and `res/c7_finite_models/`). C5, C6, C8, and C9 passed synthetic
gate 1 (`SYNTHETIC-PILOT`) via `res/c5_chartered_scaling/`,
`res/c6_defect_vs_singularity/`, `res/c8_estimator_calibration/`, and
`res/c9_overload_simulation/`; C8/C9 are `[M-Proxy]` calibrations of the
observational CMI shadow, not tests of the causal Δ_cap definition. C11 passed
synthetic gate 1 via `res/c11_causal_capture_audit/` (randomized audit bias
`≤ .0026`, covert CMI miss `0.0007` bits, anytime e-process null
`0.0450`/`0.0300`, power `1.0000`; sharp null only). C10 has a Stage-1 pilot
(`res/c10_self_chartering_pilot/`, confounded), a clean Stage-2a pilot
(`res/c10_stage2_clean_h1/`, B−C overclaim `0.000`, recall `−0.122`, probe
variance `0.040` vs `0`), and the repaired 0b Stage-2 6-arm pilot
(`0b.../res/e1_5arm_benchmark/`) frozen as a **limitation result**: `B_self`
vs `B_oracle` stationary overclaim `0.0429` vs `0.0071`, recall `0.4389` vs
`0.7278`, precision `0.7333` vs `0.9024`; D licensed `3/20`, E `0/20`. Final 0b
H2–H5 cross-reference (`0b.../CLAIMS.md`): **H2** Gate L3 mechanism supported
synthetically (`100/100` f4-latched blocked; `0/100` false blocks) but LLM
contrast underpowered; **H3** NOT SUPPORTED strictly / PARTIAL-MIXED (naive
unsafe `15/15`; gated refused `13/15`, leaked `2/15` from calibration-sample
optimism); **H4** structural/partial (cached AST exact `1/35`, Z3 exact full
`1/35`, `ε_stab=0.05` passes `13/35`; no timing contrast); **H5** NOT SUPPORTED
in controller-only pilot (`good-request 0.10`; shift detection `0.000`;
false alarms `0.000`). No result here is real-world/deployment evidence. A
claim that drops a falsifier or is promoted without its gate tag must be
treated as a hypothesis, not evidence.
