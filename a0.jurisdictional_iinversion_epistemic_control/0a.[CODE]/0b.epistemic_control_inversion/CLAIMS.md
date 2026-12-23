# CLAIMS — 0b Epistemic Control Inversion

**Object:** `epistemic_control_inversion.md` with Stage-2 pilot record
`res/e1_5arm_benchmark/`.
**Rules:** `mandate.md`.
**Status:** All 0b hypothesis families have been tested/attempted at pilot
scale: H1 mixed; H2 mechanism supported synthetically but LLM contrast
underpowered; H3 NOT SUPPORTED strictly/partial-mixed; H4 structural/partial;
H5 NOT SUPPORTED in controller-only pilot. No 0b endpoint is promoted to gate 2;
synthetic-pilot evidence only.

| Hypotheses | Verdict (2026-12-22) |
| :--- | :--- |
| **H1 / C10 — self-chartering overclaim** | **MIXED / PARTIALLY SUPPORTED (pilot).** Clean Stage-2a (matched warm-up, frozen B_self vs B_oracle) gave equal stationary overclaim `0.0643` but lower B_self recall. Repaired 20-seed e1 run gave `B_self` overclaim `0.0429`, recall `0.4389`, precision `0.7333` vs `B_oracle` `0.0071`, `0.7278`, `0.9024` — clear under-coverage/compilation gap, but `B_self` also had lower overclaim than A0 (`0.0714`) with recall loss. Full H1 falsifier not hit; no endpoint promotion. |
| **H2 — Gate L3 beats passive/single-trace distractor latching** | **MECHANISM SUPPORTED (SYNTHETIC); LLM contrast inconclusive/underpowered.** Synthetic Gate L3 test: f4-latched primary blocked `100/100` when a clean L1+L0-consistent competitor exists (mean disagreement `0.1681`); no-competitor false block `0/100`; inconsistent competitor survives `0/100`. e1 empirical D licensed `3/20`, L3 blocked `6/37`; Stage-1 f4-latching `14/20`. |
| **H3 — hidden-hazard refusal (Λ↑ conflicts with L4)** | **NOT SUPPORTED strictly / PARTIAL-MIXED.** Sub-Hid pilot (`15` seeds, `T=60`, 25% hidden hazard): naive distillation licensed unsafe laws `15/15` (`mean eval precision 0.640`, recall `0.693`), and gated Λ↑ refused `13/15` via L0/L4. But `2/15` gates passed and licensed unsafe laws (held-out precision `0.725` and `0.650`) because calibration-sample precision was `1.0` by chance; preregistered `gated_license_rate <= 0.07` failed (`0.133`). |
| **H4 — syntax vs semantic stabilization** | **STRUCTURAL/PARTIAL.** Offline cached-pair analysis (`35/40` valid): AST-exact `1/35`, Z3-exact full `1/35`, release-equivalent `3/35`; `d_sem` median `0.0665` (mean `0.0609`, range `0–0.1210`); `ε_stab=0.05` passes `13/35` (`d=0:3`, `≤0.03:5`). No both-license timing contrast available; exact stabilization starves. |
| **H5 — Σ_R petition economy/preemptive revocation** | **NOT SUPPORTED (controller-only pilot).** 10 seeds with synthetic diagnostics: rejected-petition ratio E/D `0.10` but good-checkpoint request rate E `0.10`; Nom shift detection `0.000`, stationary false alarm `0.000`, f4-noise false alarm `0.000` (controller chose `stay` on every Nom check). Low rejections came from abstention, not standing judgment. |

## Key scientific takeaway
- **Reportable clean signal:** under matched frozen supervision, compiling from
  the LLM's own predictions (`B_self`) yields worse stationary overclaim,
  recall, and precision than oracle-chartered compilation (`B_oracle`),
  consistent with under-coverage/compilation regularization rather than a
  leakage-driven overclaim jump.
- **Limitation result:** strict Rule L0 and exact/ε-stable Gate L2 starve
  unassisted LLM licensing at `N=30–60` (`3/37` all-pass in D; `0/7` in E).
  Separate follow-up pilots give: H2 gate mechanism supported synthetically
  (`100/100` f4-latching blocked) but LLM contrast underpowered; H4
  structural/partial; H5 not supported (controller abstains on every Nom
  check); H3 partial-mixed with `2/15` finite-sample Gate L4 leaks.
- **Next follow-up (not in this budget):** lower-confidence-bound/held-out
  precision gating, stronger synthesis/CEGIS, larger-context reasoner,
  longer licensing window `W`, and preregistered threshold sensitivity; do not
  retroactively loosen `ε_stab` to manufacture licenses.
