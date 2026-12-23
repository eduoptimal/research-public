# c11_causal_capture_audit

Synthetic calibration of causal capture identification and e-process
(claim C11). **Tag:** `SYNTHETIC-PILOT`.

- Experiment: `exp/c11_causal_capture_audit/c11_causal_capture_audit.py`
- Result: `c11_causal_capture_audit.txt`
- Assets: `c11_causal_capture_audit.csv`, `c11_causal_capture_audit.json`
- Preregistration: `preregistration.md`

Run:

```sh
python3 exp/c11_causal_capture_audit/c11_causal_capture_audit.py
```

Verdict: **PASS (SYNTHETIC-PILOT)** — randomized audit estimates Δ within
`±0.003`; observational CMI misses covert capture (`0.0007` bits despite
Δ=0.90); anytime-stopping e-process null rejection `0.0450` (`H0_null`) and
`0.0300` (`H0_confounded`) at α=.05, power `1.0000` on visible/covert capture,
mean stopping time `~7.8–13.2` pairs.
