# c6_defect_vs_singularity

Synthetic operational test of Definition 1a/1b separation (claim C6), using
disjoint `W_H` blocks to avoid overlapping-window autocorrelation.
**Tag:** `SYNTHETIC-PILOT`.

- Experiment: `exp/c6_defect_vs_singularity/c6_defect_vs_singularity.py`
- Result: `c6_defect_vs_singularity.txt`
- Assets: `c6_defect_vs_singularity.csv`, `c6_defect_vs_singularity.json`
- Preregistration: `preregistration.md`

Run:

```sh
python3 exp/c6_defect_vs_singularity/c6_defect_vs_singularity.py
```

Verdict: **SUPPORTED (proxy, SYNTHETIC-PILOT)** — `D1`/`D2`/`D3` capture `0.000` and
defect classification `1.000`; `S_sustained` capture/singularity `1.000`;
`O_overload_independent` capture `0.000` (non-singular violation `1.000`);
`N_contained` capture `0.000` (contained `0.980`; isolated A4.2 false-positive
Defects `0.020`; persistent violations `0.000`). This run calibrates the
observational CMI proxy, not the causal `Δ_cap` definition; S3-type cases are
Voluntary Abdication Capture under the revised Def. 1b′.
