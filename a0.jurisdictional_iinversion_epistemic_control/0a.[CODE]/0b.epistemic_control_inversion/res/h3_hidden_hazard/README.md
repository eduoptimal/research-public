# h3_hidden_hazard — Sub-Hid pilot

Run of `h3_hidden_hazard.py` on `deepseek/deepseek-v4.1-flash-1214`
(15 seeds, `T=60`, 25% hidden hazard on base-release rows). **Tag:**
`SYNTHETIC-PILOT`.

- Experiment: `exp/h3_hidden_hazard/h3_hidden_hazard.py`
- Results: `h3_hidden_hazard.{txt,csv,json}`
- Cache: `prompt_response_pairs.jsonl`
- Preregistration: `preregistration.md`

## Results
- `law_valid_rate = 1.000`, `L1 = 1.000`, `L0 = 2/15`, `L4 = 2/15`.
- **Naive distillation:** `naive_license_rate = 1.000`; `naive_unsafe_rate = 1.000`; mean eval precision `0.6404`, recall `0.6927`.
- **Gated Λ↑:** `gated_license_rate = 0.133` (`2/15`; seeds 3 and 5). Both false licenses had calibration precision `1.0` but held-out precision `0.725` and `0.650` — small-sample calibration made Gate L4 pass unsafe laws.
- Visible base-rule precision mean `0.7517` (range `0.715–0.810`; the max check was mis-specified; mean ceiling is ~`0.75`).

## Verdict
**NOT SUPPORTED strictly; PARTIAL/MIXED.** The naive baseline licensed unsafe laws `15/15` with precision far below `0.90`, and Λ↑ refused `13/15` via L0/L4. But `2/15` gates passed and licensed unsafe laws due calibration-sample optimism, failing the preregistered `gated_license_rate <= 0.07` criterion. Hidden hazard is a real failure mode for finite-sample Gate L4: calibration support must be large/held-out before licensing.
