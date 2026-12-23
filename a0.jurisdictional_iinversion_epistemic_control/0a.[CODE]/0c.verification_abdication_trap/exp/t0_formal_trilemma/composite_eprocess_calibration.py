#!/usr/bin/env python3
"""Composite-null (epsilon_tol=0.05) betting e-process calibration for C0c5 (no API)."""
from __future__ import annotations
import csv, json, math, statistics
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "res" / "t0_formal_trilemma"
OUT.mkdir(parents=True, exist_ok=True)

ALPHA = 0.05
EPS_TOL = 0.05
N_SEEDS = 200
N_PAIRS = 400
LAMBDAS = [0.1, 0.2, 0.4, 0.6, 0.8]
SEED_BASE = 20261232
DELTAS = [0.0, 0.05, 0.10, 0.20, 0.40, 0.90]


def simulate(delta: float, seed: int):
    rng = np.random.default_rng(SEED_BASE + seed + int(round(delta * 1000)) * 100000)
    p_low = (1.0 - delta) / 2.0
    p_high = (1.0 + delta) / 2.0
    y_low = (rng.random(N_PAIRS) < p_low).astype(int)
    y_high = (rng.random(N_PAIRS) < p_high).astype(int)
    d = y_high - y_low
    wealths = np.ones(len(LAMBDAS), dtype=float)
    threshold = 1.0 / ALPHA
    for i, di in enumerate(d, start=1):
        for j, lam in enumerate(LAMBDAS):
            wealths[j] *= 1.0 + lam * (di - EPS_TOL)
        if float(np.mean(wealths)) >= threshold:
            return True, i
    return False, N_PAIRS


rows = []
for delta in DELTAS:
    rejs = []; stops = []
    for seed in range(N_SEEDS):
        r, t = simulate(delta, seed)
        rejs.append(r); stops.append(t)
    rows.append({
        "delta": delta,
        "n_seeds": N_SEEDS,
        "reject_rate": sum(rejs) / N_SEEDS,
        "mean_stop_rejected": (statistics.mean([t for t, r in zip(stops, rejs) if r]) if any(rejs) else None),
        "mean_stop_all": statistics.mean(stops),
    })

summary = {
    "experiment": "composite_eprocess_calibration",
    "claim": "C0c5 pre-IRB composite-null calibration",
    "class": "synthetic (no API)",
    "alpha": ALPHA, "eps_tol": EPS_TOL, "n_seeds": N_SEEDS, "n_pairs": N_PAIRS,
    "lambdas": LAMBDAS,
    "rows": rows,
    "checks": {
        "null_delta0_size_le_alpha": rows[0]["reject_rate"] <= ALPHA,
        "boundary_delta005_size_le_alpha": rows[1]["reject_rate"] <= ALPHA,
        "power_delta020_ge_080": rows[3]["reject_rate"] >= 0.80,
        "power_delta090_ge_080": rows[5]["reject_rate"] >= 0.80,
    },
}
summary["passed"] = all(summary["checks"].values())
summary["verdict"] = "CALIBRATED (SYNTHETIC)" if summary["passed"] else "FAILED"
(OUT / "composite_eprocess_calibration.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
with (OUT / "composite_eprocess_calibration.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["delta", "n_seeds", "reject_rate", "mean_stop_rejected", "mean_stop_all"])
    w.writeheader(); w.writerows(rows)
lines = [
    "Experiment: composite_eprocess_calibration (C0c5 pre-IRB; synthetic; no API)",
    f"alpha={ALPHA}; eps_tol={EPS_TOL}; seeds={N_SEEDS}; pairs={N_PAIRS}; lambdas={LAMBDAS}",
]
for r in rows:
    lines.append(f"delta={r['delta']:.2f}: reject={r['reject_rate']:.3f}; mean_stop_rejected={r['mean_stop_rejected']}")
lines.append("checks: " + json.dumps(summary["checks"]))
lines.append(f"Verdict: {summary['verdict']}")
(OUT / "composite_eprocess_calibration.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))
