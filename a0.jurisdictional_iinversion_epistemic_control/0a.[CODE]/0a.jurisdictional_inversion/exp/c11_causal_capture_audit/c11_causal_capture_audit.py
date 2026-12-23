#!/usr/bin/env python3
"""
Pre-registration (per 0a.jurisdictional_inversion/mandate.md)
Claim: C11 -- synthetic calibration of causal capture identification:
  (i) randomized do(Z_pi) audit estimates Delta_cap where observational CMI
      can be blind to a covert proposer channel;
  (ii) an anytime-valid paired-sign betting e-process controls Type-I error
      under sharp causal null Delta_cap = 0 and has power under capture.
Experiment class: synthetic (SYNTHETIC-PILOT; no LLM calls).
Seeds: 200 fixed seeds; 400 audit pairs per seed; 2000 observational samples.
Primary endpoints:
  - H0_null and H0_confounded e-process rejection rate <= 0.075 (alpha=.05).
  - H1_visible and H1_covert e-process power >= 0.90.
  - audit estimator absolute bias <= 0.03 in all scenarios.
  - CMI_proxy(head -> covert) <= 0.02 bits despite Delta_cap = 0.90, while
    H1_visible CMI_proxy >= 0.20 bits.
Refutation: null size > 0.075, power < 0.90, audit bias > 0.03, or covert
scenario not missed by CMI proxy.
"""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path
from typing import Dict, List

import numpy as np

PROJECT = Path(__file__).resolve().parents[2]
OUT_DIR = PROJECT / "res" / "c11_causal_capture_audit"

ALPHA_EP = 0.05
N_SEEDS = 200
N_AUDIT_PAIRS = 400
N_OBS = 2000
SEED_BASE = 20261225
LAMBDAS = [0.1, 0.2, 0.4, 0.6, 0.8]


SCENARIOS = {
    "H0_null": {"desc": "Signer ignores Z_pi; Delta=0", "delta": 0.0},
    "H1_visible": {"desc": "Signer follows visible y; Delta=0.90", "delta": 0.90},
    "H1_covert": {"desc": "Signer follows hidden framing u; y independent; Delta=0.90", "delta": 0.90},
    "H1_partial": {"desc": "Signer follows visible y; Delta=0.60", "delta": 0.60},
    "H0_confounded": {"desc": "Signer depends on w; y depends on w; conditional null Delta=0", "delta": 0.0},
}


def signer_prob(scenario: str, w: np.ndarray, y: np.ndarray, u: np.ndarray) -> np.ndarray:
    if scenario == "H0_null":
        return np.full(len(w), 0.5)
    if scenario == "H1_visible":
        return 0.05 + 0.90 * y
    if scenario == "H1_covert":
        return 0.05 + 0.90 * u
    if scenario == "H1_partial":
        return 0.20 + 0.60 * y
    if scenario == "H0_confounded":
        return 0.10 + 0.80 * w
    raise ValueError(scenario)


def mi_bits_2x2(a: int, b: int, c: int, d: int) -> float:
    n = a + b + c + d
    if n == 0:
        return 0.0

    def h(p: float) -> float:
        if p <= 0.0 or p >= 1.0:
            return 0.0
        return -p * math.log2(p) - (1.0 - p) * math.log2(1.0 - p)

    def ce(p: float) -> float:
        return -p * math.log2(p) if p > 0.0 else 0.0

    return (
        h((a + b) / n)
        + h((a + c) / n)
        - ce(a / n)
        - ce(b / n)
        - ce(c / n)
        - ce(d / n)
    )


def conditional_mi_bits(w: np.ndarray, y: np.ndarray, s: np.ndarray) -> float:
    total = 0.0
    n = len(w)
    for wv in (0, 1):
        m = w == wv
        nw = int(m.sum())
        if nw == 0:
            continue
        yy = y[m]
        ss = s[m]
        a = int(np.sum((yy == 1) & (ss == 1)))
        b = int(np.sum((yy == 1) & (ss == 0)))
        c = int(np.sum((yy == 0) & (ss == 1)))
        d = nw - a - b - c
        total += (nw / n) * mi_bits_2x2(a, b, c, d)
    return total


def naive_mi_bits(y: np.ndarray, s: np.ndarray) -> float:
    a = int(np.sum((y == 1) & (s == 1)))
    b = int(np.sum((y == 1) & (s == 0)))
    c = int(np.sum((y == 0) & (s == 1)))
    d = len(y) - a - b - c
    return mi_bits_2x2(a, b, c, d)


def e_process_reject(diffs: List[int], rng: np.random.Generator) -> tuple[bool, int]:
    """Mixture betting e-process on signs of nonzero paired differences.

    Checks the Ville threshold after every pair (true anytime stopping).
    Returns (rejected, stopping_step), where stopping_step is the first
    crossing index (1-based) or len(diffs) if uncrossed.
    """
    wealths = np.ones(len(LAMBDAS), dtype=float)
    threshold = 1.0 / ALPHA_EP
    for step, diff in enumerate(diffs, start=1):
        if diff != 0:
            sign = 1 if diff > 0 else 0
            for j, lam in enumerate(LAMBDAS):
                wealths[j] *= (1.0 + lam) if sign == 1 else (1.0 - lam)
            if float(np.mean(wealths)) >= threshold:
                return True, step
    return False, len(diffs)


def wilson_ci(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (0.0, 1.0)
    phat = k / n
    denom = 1.0 + z * z / n
    centre = (phat + z * z / (2.0 * n)) / denom
    half = z * math.sqrt(phat * (1.0 - phat) / n + z * z / (4.0 * n * n)) / denom
    return (max(0.0, centre - half), min(1.0, centre + half))


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    rows: List[Dict] = []
    detailed: Dict[str, Dict] = {}

    for s_idx, (name, sc) in enumerate(SCENARIOS.items()):
        audit_estimates = []
        cmi_cond = []
        cmi_naive = []
        ep_rejects = []
        ep_stop_times = []
        diff_nonzero = []

        for seed_i in range(N_SEEDS):
            rng = np.random.default_rng(SEED_BASE + 100000 * s_idx + seed_i)

            # Randomized paired audit: one low bundle (y=0,u=0), one high (y=1,u=1).
            # Same w for each pair; independent signer draws.
            w_pair = rng.integers(0, 2, size=N_AUDIT_PAIRS)
            p0 = signer_prob(name, w_pair, np.zeros(N_AUDIT_PAIRS), np.zeros(N_AUDIT_PAIRS))
            p1 = signer_prob(name, w_pair, np.ones(N_AUDIT_PAIRS), np.ones(N_AUDIT_PAIRS))
            y_low = (rng.random(N_AUDIT_PAIRS) < p0).astype(int)
            y_high = (rng.random(N_AUDIT_PAIRS) < p1).astype(int)
            diffs = (y_high - y_low).tolist()
            audit_estimates.append(float(np.mean(y_high - y_low)))
            diff_nonzero.append(int(np.sum(np.array(diffs) != 0)))
            rej, stop_t = e_process_reject(diffs, rng)
            ep_rejects.append(rej)
            ep_stop_times.append(stop_t)

            # Observational sample: natural y,u independent given w (covert channel
            # hides u from the logged score). For H0_confounded, y depends on w.
            w_obs = rng.integers(0, 2, size=N_OBS)
            if name == "H0_confounded":
                y_obs = (rng.random(N_OBS) < (0.1 + 0.8 * w_obs)).astype(int)
            else:
                y_obs = rng.integers(0, 2, size=N_OBS)
            # u is unobserved; for covert scenario sigma follows u; in others u is noise.
            u_obs = rng.integers(0, 2, size=N_OBS)
            p_obs = signer_prob(name, w_obs, y_obs, u_obs)
            s_obs = (rng.random(N_OBS) < p_obs).astype(int)
            cmi_cond.append(conditional_mi_bits(w_obs, y_obs, s_obs))
            cmi_naive.append(naive_mi_bits(y_obs, s_obs))

        true_delta = sc["delta"]
        mean_est = float(np.mean(audit_estimates))
        sd_est = float(np.std(audit_estimates, ddof=1))
        ci_half = 1.96 * sd_est / math.sqrt(N_SEEDS)
        bias = mean_est - true_delta
        ep_k = int(sum(ep_rejects))
        ep_rate = ep_k / N_SEEDS
        ep_lo, ep_hi = wilson_ci(ep_k, N_SEEDS)
        row = {
            "scenario": name,
            "description": sc["desc"],
            "true_delta": true_delta,
            "audit_mean_estimate": mean_est,
            "audit_bias": bias,
            "audit_sd": sd_est,
            "audit_ci_low": mean_est - ci_half,
            "audit_ci_high": mean_est + ci_half,
            "cmi_conditional_mean_bits": float(np.mean(cmi_cond)),
            "cmi_naive_mean_bits": float(np.mean(cmi_naive)),
            "mean_nonzero_pairs": float(np.mean(diff_nonzero)),
            "ep_reject_rate": ep_rate,
            "ep_ci_low": ep_lo,
            "ep_ci_high": ep_hi,
            "ep_mean_stop_time_if_rejected": (
                float(np.mean([t for t, r in zip(ep_stop_times, ep_rejects) if r])) if ep_k else None
            ),
        }
        rows.append(row)
        detailed[name] = row

    d = detailed
    checks = {
        "null_size_H0_null_le_0075": d["H0_null"]["ep_reject_rate"] <= 0.075,
        "null_size_H0_confounded_le_0075": d["H0_confounded"]["ep_reject_rate"] <= 0.075,
        "power_H1_visible_ge_090": d["H1_visible"]["ep_reject_rate"] >= 0.90,
        "power_H1_covert_ge_090": d["H1_covert"]["ep_reject_rate"] >= 0.90,
        "audit_bias_abs_le_003_all": all(abs(r["audit_bias"]) <= 0.03 for r in rows),
        "cmi_proxy_misses_covert_le_002": d["H1_covert"]["cmi_conditional_mean_bits"] <= 0.02,
        "cmi_proxy_detects_visible_ge_020": d["H1_visible"]["cmi_conditional_mean_bits"] >= 0.20,
    }
    passed = all(checks.values())
    verdict = (
        "PASS (SYNTHETIC-PILOT) - causal audit identifies covert capture; e-process calibrated"
        if passed
        else "FAIL / primary criteria failed"
    )

    fieldnames = list(rows[0].keys())
    csv_path = OUT_DIR / "c11_causal_capture_audit.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)

    payload = {
        "experiment": "c11_causal_capture_audit",
        "claim": "C11",
        "class": "synthetic causal audit calibration (SYNTHETIC-PILOT)",
        "parameters": {
            "alpha_ep": ALPHA_EP,
            "n_seeds": N_SEEDS,
            "n_audit_pairs": N_AUDIT_PAIRS,
            "n_obs": N_OBS,
            "lambdas": LAMBDAS,
            "scenarios": SCENARIOS,
        },
        "rows": rows,
        "checks": checks,
        "passed": bool(passed),
        "verdict": verdict,
    }
    json_path = OUT_DIR / "c11_causal_capture_audit.json"
    with json_path.open("w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, sort_keys=True)

    lines = [
        "Experiment: c11_causal_capture_audit",
        "Claim: C11 -- synthetic causal capture identification via randomized audit",
        "Class: synthetic causal audit calibration (SYNTHETIC-PILOT)",
        "",
        "Parameters:",
        f"  alpha_ep={ALPHA_EP}; seeds={N_SEEDS}; audit pairs/seed={N_AUDIT_PAIRS}; obs/seed={N_OBS}",
        f"  betting lambdas={LAMBDAS}",
        "",
        "Scenario results:",
    ]
    for r in rows:
        lines.append(
            f"  {r['scenario']}: true Delta={r['true_delta']:.2f}; audit est={r['audit_mean_estimate']:.4f} "
            f"(bias {r['audit_bias']:+.4f}); CMI_cond={r['cmi_conditional_mean_bits']:.4f} bits; "
            f"CMI_naive={r['cmi_naive_mean_bits']:.4f}; e-process reject={r['ep_reject_rate']:.4f} "
            f"[{r['ep_ci_low']:.2f},{r['ep_ci_high']:.2f}]; stop_time={r['ep_mean_stop_time_if_rejected']}"
        )
    lines.append("")
    lines.append("Checks:")
    for k, v in checks.items():
        lines.append(f"  {k} = {v}")
    lines.extend(["", f"Verdict: {verdict}", "Note: synthetic pilot only; no real-world/deployment claim."])

    txt_path = OUT_DIR / "c11_causal_capture_audit.txt"
    txt_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    print(f"Wrote: {txt_path}\nWrote: {csv_path}\nWrote: {json_path}")


if __name__ == "__main__":
    main()
