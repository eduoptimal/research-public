# Preregistration — 0e C0e5 Capability Ladder (Gated Stage 1)

**Status:** GATED — not run. Requires approval and, for LLM arms, API budget
authorization (global guard `$0.45`; no spend without explicit go-ahead).

## Question
Does increasing AI capability — decomposed into `C_gen`, `C_pers`, `C_ver`,
`C_evade` — move institutions toward jurisdictional inversion, and can
verification/blinding reverse that movement?

## Design 1: Human causal-capture ladder (extends 0c C0c4)
- 2×2×2 mixed design: capability tier (low/high model) × framing/persuasion
  (`C_pers`: plain/framed) × display (unblinded/blinded `C11′` audit).
- Isomorphic witnesses; twin pairs separated by 16 slots; each participant sees
  32 trials incl. 16 audit trials and 8 twin pairs.
- N=120/arm (powered for `Δ=.20`, α=.05, 80% power; pre-registered).
- Primary endpoints: `Δ_cap(u)`, `Δ_cap(ŷπ)`, load interaction, observational
  CMI vs audit gap, `ε_tol` exceedance.
- Prediction: `C_pers` raises capture; blinding reduces it; low `C_gen` can
  still exceed `ε_tol`; high `C_gen` does not eliminate capture without blinding.
- Falsifiers: no `C_pers` effect; blinding no effect; `Δ_cap` bounded by `ε_tol`
  for low capability; no low-capability capture.

## Design 2: ECI capability-tier sweep (extends 0b)
- Model tiers: small/medium/frontier (matched item bank; `B_self` vs
  `B_oracle`, gate arms L0–L4, hidden-hazard strata).
- Endpoints: decidable recall, selective precision, `overclaim_U`, gate pass
  rates, `Δ_cap` under blinded/unblinded displays, leak rates.
- Prediction: capability raises in-support competence/recall but not external
  standing; gate starvation and hidden-hazard leaks persist unless `C_ver`
  (oracle/validation/revocation) rises.
- Falsifiers: frontier tier passes gates/oracle-replacement without external
  verification; no capability gradient in recall/precision; hidden hazards vanish
  with capability alone.

## Design 3: Networked capability sweep (extends 0d/0dd)
- CRN grid over `C_gen`, `C_ver` (`B_ext`, `c_V`, `p_audit`, `Acq`), `C_pers`
  (`Δ_cap`), `C_evade` (`p_detect`), `θ`, `ω_ora`.
- Endpoints: `x_crit`, `p_audit*`, `ω_crit`, honest survival, defaults, tail
  variance, `Dep_P`, rent.
- Prediction: `C_gen` alone -> Gilded/Full; `C_ver` -> Chartered; asymmetric
  `C_ver` with `ω>ω_crit` -> Bifurcated.
- Falsifiers: `C_gen` alone yields Chartered Abundance or stable high coverage;
  `C_ver` fails to move phase; bifurcation without asymmetric verification.

## Analysis
Pre-registered mixed-effects/permutation tests; report effect sizes and CIs;
no peeking/optional stopping; all paid LLM calls cached in
`prompt_response_pairs.jsonl` with fsync before parsing.

## Ethics and scope
Human arms require IRB approval (0c preregistration already prepared); no
deployment claims; stimulus harm screening; stop rules for adverse events.
