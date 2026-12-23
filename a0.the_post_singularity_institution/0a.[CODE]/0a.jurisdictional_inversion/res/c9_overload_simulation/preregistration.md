# Preregistration — c9_overload_simulation

**Claim:** C9 — Axiom 4.2 is necessary in addition to Axiom 4.1: queue
overload (`ρ̄_H ≥ 1`) with an independent signer does not produce de facto
capture; attention laundering (`σ_ext = ŷ_π`) under overload does.
**Experiment class:** Synthetic operational simulation (`SYNTHETIC-PILOT`).
**Owner:** `exp/c9_overload_simulation/c9_overload_simulation.py`.

## Design

- `50` seeds; `T = 60` epochs; `W_H = 4`; `W_sing = 3`; `μ_H = 8` petitions/epoch;
  `λ = 4` (non-overload, `ρ = .5`) or `12` (overload, `ρ = 1.5`); `α_cap = .01`;
  `200` permutations per window.
- Scenarios:
  - `S0`: non-overload + independent signer;
  - `S1`: overload + independent signer;
  - `S2`: overload + laundered signer (`σ = ŷ`);
  - `S3`: non-overload + laundered signer (`A4.2` only).
- Capture = `W_sing` consecutive evaluated windows with both `A4.1` and `A4.2`
  failing (Definition 1b(2)).

## Primary endpoints / falsification

- `S0`: capture rate `0`, `A4.2` fail rate `≤ .05`.
- `S1`: `A4.1` fail fraction `≥ .95`, `A4.2` fail rate `≤ .05`,
  capture rate `≤ .02`.
- `S2`: `A4.1` fail fraction `≥ .95`, `A4.2` fail rate `≥ .90`,
  capture rate `≥ .90`.
- `S3`: `A4.1` fail fraction `0`, `A4.2` fail rate `≥ .90`,
  capture rate `0`.

Refuted if `S1` produces sustained capture, `S2` fails to, or `S0/S3` produce
capture; or if `A4.2` rejection is driven by overload alone.
