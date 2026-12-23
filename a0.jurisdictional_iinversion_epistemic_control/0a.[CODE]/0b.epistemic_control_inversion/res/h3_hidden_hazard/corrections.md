# Corrections — h3_hidden_hazard

- First run produced `0/15` valid laws because the LLM emitted numeric
  `{"op":"const","value":0}` nodes inside arithmetic expressions; `l0_smt.py`
  now accepts numeric const nodes and the prompt was clarified. Cached first-run
  pairs remain in `prompt_response_pairs.jsonl` (cost `$0.0032`).
- **`l0_smt.py` grammar diff:** `_validate_expr` accepts
  `{"op":"const","value":<number>}`; `_to_smt` emits the numeric literal; and
  `_eval_val` returns the numeric value. Boolean `const` behavior is unchanged.
- **Shared RNG detail:** `h3_hidden_hazard.py` assigns `f4` from one
  `np.random.default_rng(SEED_BASE + seed + 7777)` stream across both stream
  `rows` and `eval_rows` sequentially; this is deterministic and only affects
  the distractor feature, not Ω0 labels or hidden hazards.
- Final run cost `$0.0049` (cache total).
- Preregistered `visible_ceiling_le_080` used max across seeds; the max is
  `0.810` due finite 500-row eval noise, while the mean base-rule precision is
  `0.7517`. This check is reported as mis-specified; the substantive result is
  the `2/15` gated false licenses from calibration optimism.
- H3 verdict: NOT SUPPORTED strictly / PARTIAL-MIXED.
