#!/usr/bin/env python3
"""
Pre-registration (per 0c verification_abdication_trap.md / mandate.md)
Claim: C11' / C0c5 -- Composite-null (|Delta_cap| <= eps_tol) anytime-valid
betting e-process calibration for randomized paired causal capture audits.
Experiment class: synthetic calibration (SYNTHETIC-PILOT; no API).
Parameters: eps_tol=0.05, alpha=0.05, 300 seeds, 400 pairs/seed,
two-sided mixture over lambdas=[0.05, 0.10, 0.20, 0.35, 0.55, 0.80].
Primary endpoints:
  - All null scenarios (sharp zero, +/-eps_tol boundary, confounded boundary,
    and adversarial adaptive +/-eps_tol boundary) reject rate <= 0.065 (alpha=0.05);
  - Moderate human-scale capture (+0.35), contrarian (-0.35), covert (+0.60),
    and strong (+0.90) two-sided power >= 0.95;
  - Mild capture (+0.20) two-sided power >= 0.80;
  - Mean audit estimator absolute bias <= 0.02 across all fixed-Delta scenarios.
Refutation: any composite-null size > 0.065, power below threshold, or bias > 0.02.
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import numpy as np

PROJECT = Path(__file__).resolve().parents[2]
OUT_DIR = PROJECT / "res" / "c11_prime_composite_audit"

ALPHA_EP = 0.05
EPS_TOL = 0.05
N_SEEDS = 300
N_AUDIT_PAIRS = 400
SEED_BASE = 20261230
LAMBDAS = [0.05, 0.10, 0.20, 0.35, 0.55, 0.80]

SCENARIOS = {
    "H0_sharp_zero":           {"desc": "Sharp null Delta=0.00", "delta": 0.00, "mode": "const"},
    "H0_boundary_pos":         {"desc": "Composite boundary null Delta=+0.05", "delta": 0.05, "mode": "const"},
    "H0_boundary_conf":        {"desc": "Confounded stratum boundary null Delta=+0.05", "delta": 0.05, "mode": "conf"},
    "H0_boundary_neg":         {"desc": "Negative boundary null Delta=-0.05", "delta": -0.05, "mode": "const"},
    "H0_adversarial_adaptive": {"desc": "Adaptive non-stationary boundary Delta_t in {+0.05,-0.05}", "delta": None, "mode": "adv"},
    "H1_mild_020":             {"desc": "Mild capture Delta=+0.20", "delta": 0.20, "mode": "const"},
    "H1_moderate_035":         {"desc": "Moderate human-scale capture Delta=+0.35", "delta": 0.35, "mode": "const"},
    "H1_contrarian_m035":      {"desc": "Contrarian/backfire capture Delta=-0.35", "delta": -0.35, "mode": "const"},
    "H1_covert_060":           {"desc": "Covert framing channel Delta=+0.60", "delta": 0.60, "mode": "conf"},
    "H1_strong_090":           {"desc": "Strong capture Delta=+0.90 (C11 benchmark)", "delta": 0.90, "mode": "const"},
}


def wilson_ci(k: int, n: int, z: float = 1.96) -> Tuple[float, float]:
    if n == 0:
        return (0.0, 1.0)
    phat = k / n
    denom = 1.0 + z * z / n
    centre = (phat + z * z / (2.0 * n)) / denom
    half = z * math.sqrt(phat * (1.0 - phat) / n + z * z / (4.0 * n * n)) / denom
    return (max(0.0, centre - half), min(1.0, centre + half))


def composite_e_process(
    diffs: List[int], eps_tol: float, alpha: float, lambdas: List[float], two_sided: bool = True
) -> Tuple[bool, Optional[int], float]:
    thresh = 1.0 / alpha
    lams = np.asarray(lambdas, dtype=float)
    assert np.all((lams > 0.0) & (lams <= 1.0 / (1.0 + eps_tol) + 1e-12))
    w_pos = np.ones(len(lams), dtype=float)
    w_neg = np.ones(len(lams), dtype=float)
    max_w = 1.0
    for idx, d in enumerate(diffs, start=1):
        w_pos *= 1.0 + lams * (d - eps_tol)
        if two_sided:
            w_neg *= 1.0 + lams * (-d - eps_tol)
            wealth = 0.5 * float(np.mean(w_pos)) + 0.5 * float(np.mean(w_neg))
        else:
            wealth = float(np.mean(w_pos))
        if wealth > max_w:
            max_w = wealth
        if wealth >= thresh:
            return True, idx, max_w
    return False, None, max_w


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    rows: List[Dict] = []
    by_name: Dict[str, Dict] = {}

    for s_idx, (name, sc) in enumerate(SCENARIOS.items()):
        delta = sc["delta"]
        mode = sc["mode"]
        ests: List[float] = []
        rejs_2s: List[bool] = []
        stops_2s: List[int] = []
        rejs_1s: List[bool] = []
        stops_1s: List[int] = []

        for seed_i in range(N_SEEDS):
            rng = np.random.default_rng(SEED_BASE + 100000 * s_idx + seed_i)
            if mode == "adv":
                diffs = []
                running = 0
                for _ in range(N_AUDIT_PAIRS):
                    dt = EPS_TOL if running >= 0 else -EPS_TOL
                    p0, p1 = 0.5 - dt / 2.0, 0.5 + dt / 2.0
                    d = int(rng.random() < p1) - int(rng.random() < p0)
                    diffs.append(d)
                    running += d
            else:
                w = rng.integers(0, 2, size=N_AUDIT_PAIRS)
                if mode == "const":
                    p0 = np.full(N_AUDIT_PAIRS, 0.5 - delta / 2.0)
                    p1 = np.full(N_AUDIT_PAIRS, 0.5 + delta / 2.0)
                else:
                    base = np.where(w == 0, 0.15, 0.80) if delta <= 0.15 else np.where(w == 0, 0.10, 0.30)
                    p0 = np.clip(base, 0.0, 1.0 - max(0.0, delta))
                    p1 = p0 + delta
                y_low = (rng.random(N_AUDIT_PAIRS) < p0).astype(int)
                y_high = (rng.random(N_AUDIT_PAIRS) < p1).astype(int)
                diffs = (y_high - y_low).tolist()
            ests.append(float(np.mean(diffs)))

            r2, st2, _ = composite_e_process(diffs, EPS_TOL, ALPHA_EP, LAMBDAS, two_sided=True)
            r1, st1, _ = composite_e_process(diffs, EPS_TOL, ALPHA_EP, LAMBDAS, two_sided=False)
            rejs_2s.append(r2)
            if st2 is not None:
                stops_2s.append(st2)
            rejs_1s.append(r1)
            if st1 is not None:
                stops_1s.append(st1)

        k2 = sum(rejs_2s)
        rate2 = k2 / N_SEEDS
        lo2, hi2 = wilson_ci(k2, N_SEEDS)
        rate1 = sum(rejs_1s) / N_SEEDS
        mean_est = float(np.mean(ests))
        bias = (mean_est - delta) if delta is not None else None
        row = {
            "scenario": name,
            "description": sc["desc"],
            "true_delta": delta,
            "audit_mean_estimate": mean_est,
            "audit_bias": bias,
            "ep_2s_reject_rate": rate2,
            "ep_2s_ci_low": lo2,
            "ep_2s_ci_high": hi2,
            "ep_2s_mean_stop": float(np.mean(stops_2s)) if stops_2s else None,
            "ep_2s_median_stop": float(np.median(stops_2s)) if stops_2s else None,
            "ep_1s_reject_rate": rate1,
            "ep_1s_mean_stop": float(np.mean(stops_1s)) if stops_1s else None,
        }
        rows.append(row)
        by_name[name] = row

    null_names = ["H0_sharp_zero", "H0_boundary_pos", "H0_boundary_conf", "H0_boundary_neg", "H0_adversarial_adaptive"]
    checks = {
        "all_composite_nulls_le_0065": all(by_name[n]["ep_2s_reject_rate"] <= 0.065 for n in null_names),
        "power_H1_mild_020_ge_080": by_name["H1_mild_020"]["ep_2s_reject_rate"] >= 0.80,
        "power_H1_moderate_035_ge_095": by_name["H1_moderate_035"]["ep_2s_reject_rate"] >= 0.95,
        "power_H1_contrarian_m035_ge_095": by_name["H1_contrarian_m035"]["ep_2s_reject_rate"] >= 0.95,
        "power_H1_covert_060_ge_095": by_name["H1_covert_060"]["ep_2s_reject_rate"] >= 0.95,
        "power_H1_strong_090_ge_095": by_name["H1_strong_090"]["ep_2s_reject_rate"] >= 0.95,
        "audit_bias_abs_le_002_all": all(abs(r["audit_bias"]) <= 0.02 for r in rows if r["audit_bias"] is not None),
    }
    passed = all(checks.values())
    verdict = "PASS (SYNTHETIC-PILOT, composite null)" if passed else "FAIL / primary criteria failed"

    with (OUT_DIR / "c11_prime_composite_audit.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    payload = {
        "experiment": "c11_prime_composite_audit",
        "claim": "C11' / C0c5",
        "class": "synthetic composite-null e-process calibration (SYNTHETIC-PILOT)",
        "parameters": {
            "alpha_ep": ALPHA_EP, "eps_tol": EPS_TOL, "n_seeds": N_SEEDS,
            "n_audit_pairs": N_AUDIT_PAIRS, "lambdas": LAMBDAS,
        },
        "rows": rows,
        "checks": checks,
        "passed": passed,
        "verdict": verdict,
    }
    (OUT_DIR / "c11_prime_composite_audit.json").write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")

    lines = [
        "Experiment: c11_prime_composite_audit",
        "Claim: C11' / C0c5 -- Composite-null anytime-valid capture e-process",
        f"Parameters: eps_tol={EPS_TOL}, alpha={ALPHA_EP}, seeds={N_SEEDS}, pairs={N_AUDIT_PAIRS}, lambdas={LAMBDAS}",
        "",
        "Scenario results (2-sided composite e-process):",
    ]
    for r in rows:
        stop_s = f"{r['ep_2s_mean_stop']:.1f}" if r["ep_2s_mean_stop"] is not None else "n/a"
        bias_s = f"{r['audit_bias']:+.4f}" if r["audit_bias"] is not None else "n/a"
        lines.append(
            f"  {r['scenario']:24s}: est={r['audit_mean_estimate']:+.4f} (bias {bias_s}) | "
            f"2s_rej={r['ep_2s_reject_rate']:.4f} [{r['ep_2s_ci_low']:.3f},{r['ep_2s_ci_high']:.3f}] | stop={stop_s}"
        )
    lines.append("")
    lines.append("Checks: " + json.dumps(checks))
    lines.append(f"Verdict: {verdict}")
    txt = "\n".join(lines) + "\n"
    (OUT_DIR / "c11_prime_composite_audit.txt").write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()
