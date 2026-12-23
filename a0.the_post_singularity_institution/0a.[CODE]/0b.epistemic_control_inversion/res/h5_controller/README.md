# h5_controller — controller-only H5 pilot

LLM Σ_R controller-only pilot with synthetic diagnostics and explicit
economics (`c_ep=1/row`, `c_pet=3`, `c_haz=25`), 10 seeds; no full law
execution. **Tag:** `SYNTHETIC-PILOT`.

- Experiment: `exp/h5_controller/h5_controller.py`
- Results: `h5_controller.{txt,json}`, `prompt_response_pairs.jsonl`

Result:
- Ep rejected petitions: `E 0.40` vs always-request `D 4.00` (ratio `0.100`).
- Ep **good-checkpoint request rate E `0.100`** (misses 90% of good petitions).
- Nom preemptive checks: **shift detection `0.000`**; stationary false alarm
  `0.000`; f4-noise false alarm `0.000` — the controller chose `stay` on every
  Nom check.

Verdict: **NOT SUPPORTED** — low rejected petitions came from near-universal
abstention (`stay_episodic`/`stay`), not standing judgment; H5 non-degeneracy
and preemptive revocation failed.
