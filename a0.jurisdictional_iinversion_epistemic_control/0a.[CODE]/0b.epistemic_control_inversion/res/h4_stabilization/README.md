# h4_stabilization — offline cached-law H4 analysis

Offline analysis of cached e1 law pairs `(law_{t-5}, law_t)` at `(25,30)` and
`(55,60)` for 20 seeds; no API. **Tag:** `OFFLINE / SYNTHETIC-PILOT`.

- Experiment: `exp/h4_stabilization/h4_stabilization.py`
- Results: `h4_stabilization.{txt,csv,json}`

Result (35/40 valid pairs; missing pairs were skipped by early licensing or
invalid law):
- AST-exact stabilization: `1/35`.
- Z3 exact full-verdict: `1/35`; release-equivalence: `3/35`.
- `d_sem`: min `0.0000`, median `0.0665`, mean `0.0609`, max `0.1210`.
- `ε_stab` passes: `d=0`: `3/35`; `≤0.03`: `5/35`; `≤0.05`: `13/35`.
- No both-license timing contrast (`τ_AST` vs `τ_SMT`) was available because
  exact rules almost never stabilize.

Verdict: **STRUCTURAL/PARTIAL** — exact syntax/Z3 stabilization starves
licensing; `ε_stab=0.05` rescues `13/35` pairs with bounded semantic
disagreement. Full H4 timing claim remains unpromoted.
