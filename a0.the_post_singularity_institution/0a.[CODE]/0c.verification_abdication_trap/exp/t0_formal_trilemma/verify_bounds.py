#!/usr/bin/env python3
"""Numerical verification of P3 / C0c3 sample-complexity bounds (no API)."""
from __future__ import annotations
import csv, json, math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "res" / "t0_formal_trilemma"
OUT.mkdir(parents=True, exist_ok=True)


def bin_tail(n: int, p: float, kmin: int) -> float:
    return sum(math.comb(n, k) * (p ** k) * ((1 - p) ** (n - k)) for k in range(kmin, n + 1))


def point_leak(n_rel: int, pi_true: float, pi_min: float) -> float:
    k = math.ceil(pi_min * n_rel - 1e-12)
    return bin_tail(n_rel, pi_true, k)


def n_point_min(pi_true: float, pi_min: float, alpha: float, nmax: int = 5000) -> int:
    for n in range(1, nmax + 1):
        if point_leak(n, pi_true, pi_min) <= alpha:
            return n
    return -1


def kl(p: float, q: float) -> float:
    return p * math.log(p / q) + (1 - p) * math.log((1 - p) / (1 - q))


def honest_nrel(pi_min: float, alpha: float, M: int = 1) -> int:
    return math.ceil(math.log(M / alpha) / math.log(1.0 / pi_min) - 1e-12)


def scenario(name: str, pi_true: float, pi_min: float, alpha: float, c_claim: float, Ms=(1, 10, 100)) -> dict:
    dkl = kl(pi_min, pi_true) if pi_true < pi_min else 0.0
    out = {
        "name": name, "pi_true": pi_true, "pi_min": pi_min, "alpha": alpha,
        "c_claim": c_claim,
        "D_KL_pi_min_vs_pi_true_nats": dkl,
        "sanov_n_rel_approx": (math.ceil(math.log(1 / alpha) / dkl) if dkl > 0 else None),
        "exact_point_estimate_min_n_rel": n_point_min(pi_true, pi_min, alpha),
        "multiple_testing": [],
    }
    for M in Ms:
        nr = honest_nrel(pi_min, alpha, M)
        out["multiple_testing"].append({
            "M_candidates": M,
            "n_rel_honest_floor": nr,
            "n_total_heldout_at_c_claim": math.ceil(nr / c_claim),
        })
    return out


h3_probs = {
    "n_rel=8_prob_hat_precision_ge_090": point_leak(8, 0.75, 0.90),
    "n_rel=8_prob_hat_eq_1.0": 0.75 ** 8,
    "n_rel=10_prob_hat_precision_ge_090": point_leak(10, 0.75, 0.90),
}

scenarios = [
    scenario("H3_pilot_0.90_0.05", 0.75, 0.90, 0.05, 0.30),
    scenario("Safety_critical_0.99_0.01", 0.98, 0.99, 0.01, 0.30),
]
summary = {
    "experiment": "t0_verify_bounds",
    "claim": "C0c3 / P3",
    "class": "analytic numerical verification (no API)",
    "h3_point_leak": h3_probs,
    "scenarios": scenarios,
}
(OUT / "t0_verify_bounds.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
with (OUT / "t0_verify_bounds.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["scenario", "pi_true", "pi_min", "alpha", "c_claim", "D_KL_nats", "sanov_n_rel_approx", "exact_point_min_n_rel", "M", "n_rel_honest_floor", "n_total_heldout"])
    for s in scenarios:
        for row in s["multiple_testing"]:
            w.writerow([s["name"], s["pi_true"], s["pi_min"], s["alpha"], s["c_claim"],
                        round(s["D_KL_pi_min_vs_pi_true_nats"], 6), s["sanov_n_rel_approx"],
                        s["exact_point_estimate_min_n_rel"], row["M_candidates"],
                        row["n_rel_honest_floor"], row["n_total_heldout_at_c_claim"]])
lines = [
    "Experiment: t0_verify_bounds (P3/C0c3, analytic; no API)",
    f"H3 point-estimate leak at n_rel=8: P(hat pi >= .90)={h3_probs['n_rel=8_prob_hat_precision_ge_090']:.4f}, P(hat pi=1.0)={h3_probs['n_rel=8_prob_hat_eq_1.0']:.4f}",
    f"H3 point-estimate leak at n_rel=10: P(hat pi >= .90)={h3_probs['n_rel=10_prob_hat_precision_ge_090']:.4f}",
]
for s in scenarios:
    lines.append(f"{s['name']}: D_KL={s['D_KL_pi_min_vs_pi_true_nats']:.4f}; exact point-min n_rel={s['exact_point_estimate_min_n_rel']}; Sanov approx={s['sanov_n_rel_approx']}")
    for row in s["multiple_testing"]:
        lines.append(f"  M={row['M_candidates']}: n_rel*={row['n_rel_honest_floor']}, n_total~={row['n_total_heldout_at_c_claim']}")
(OUT / "t0_verify_bounds.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))
