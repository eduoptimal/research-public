#!/usr/bin/env python3
"""
Pre-registration (per 0c verification_abdication_trap.md / mandate.md)
Claim: C0c3 (Theorem P3) -- Verification-budget lower bounds for Gate L4.
Experiment class: analytic verification + Monte Carlo check (SYNTHETIC-PILOT; no API).
Primary endpoints:
  (i) Stirling & all-clean lower bounds hold strictly for point-estimate leak rates;
  (ii) DPI converse bound <= exact Clopper-Pearson sample size across all regimes;
  (iii) Exact sequential e-process matches ceil(ln(1/alpha)/ln(1/pi_min)) for pi=1;
  (iv) Monte Carlo: Clopper-Pearson LCB controls boundary null <= alpha + 0.01
       while point-estimate gate leaks >= 0.08 at H3-like n_rel in {8, 12}.
Refutation: any analytic bound violated, or LCB boundary null exceeds alpha + 0.01.
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path
from typing import Dict, List

import numpy as np
from scipy.stats import beta, binom

PROJECT = Path(__file__).resolve().parents[2]
OUT_DIR = PROJECT / "res" / "c0c3_l4_sample_complexity"

N_MC = 5000
SEED = 20261222


def kl_bern(p: float, q: float) -> float:
    if p <= 0.0:
        return math.log(1.0 / (1.0 - q))
    if p >= 1.0:
        return math.log(1.0 / q)
    return p * math.log(p / q) + (1.0 - p) * math.log((1.0 - p) / (1.0 - q))


def cp_lower(k: int, n: int, alpha: float) -> float:
    return 0.0 if k == 0 else float(beta.ppf(alpha, k, n - k + 1))


def cp_k_crit(n: int, pi_min: float, alpha: float) -> int:
    k = int(binom.ppf(1.0 - alpha, n, pi_min))
    while k <= n and binom.sf(k - 1, n, pi_min) > alpha:
        k += 1
    return k


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Point-estimate leakage verification (H3 regime: pi_true=0.75, pi_min=0.90)
    pt_rows: List[Dict] = []
    stirling_ok = True
    for n_rel in [5, 8, 9, 10, 12, 15, 20, 29, 40, 50]:
        pi_m, pi_t = 0.90, 0.75
        k = math.ceil(pi_m * n_rel)
        q = k / n_rel
        exact_tail = float(binom.sf(k - 1, n_rel, pi_t))
        all_clean = pi_t ** n_rel
        stirling_lb = (
            (1.0 / math.sqrt(8.0 * n_rel * q * (1.0 - q))) * math.exp(-n_rel * kl_bern(q, pi_t))
            if q < 1.0 else all_clean
        )
        chernoff_ub = math.exp(-n_rel * kl_bern(q, pi_t))
        if not (all_clean <= exact_tail + 1e-12 and stirling_lb <= exact_tail + 1e-12 and exact_tail <= chernoff_ub + 1e-12):
            stirling_ok = False
        pt_rows.append({
            "n_rel": n_rel, "k_req": k, "all_clean_lb": all_clean,
            "stirling_lb": stirling_lb, "exact_tail": exact_tail, "chernoff_ub": chernoff_ub,
        })

    # 2. Honest-certification floors (perfect pi=1.0 and imperfect pi_1 > pi_min)
    floor_rows: List[Dict] = []
    exact_eproc_ok = True
    for pi_m, alpha, M, c_claim in [
        (0.90, 0.05, 1, 0.30), (0.90, 0.05, 10, 0.30),
        (0.95, 0.05, 1, 0.30), (0.95, 0.01, 1, 0.30),
        (0.99, 0.01, 1, 0.30), (0.99, 0.01, 20, 0.30),
        (0.99, 0.01, 1, 0.10),
    ]:
        n_star = math.ceil(math.log(M / alpha) / math.log(1.0 / pi_m))
        lcb_star = cp_lower(n_star, n_star, alpha / M)
        lcb_prev = cp_lower(n_star - 1, n_star - 1, alpha / M)
        w_star = (1.0 / pi_m) ** n_star
        w_prev = (1.0 / pi_m) ** (n_star - 1)
        if not (lcb_star >= pi_m - 1e-12 and lcb_prev < pi_m + 1e-12 and w_star >= M / alpha - 1e-9 and w_prev < M / alpha):
            exact_eproc_ok = False
        floor_rows.append({
            "pi_min": pi_m, "alpha": alpha, "M_candidates": M, "c_claim": c_claim,
            "n_rel_star": n_star, "expected_N_total": n_star / c_claim,
            "cp_lcb_at_n_star": lcb_star, "eproc_wealth_at_n_star": w_star,
        })

    # 3. Imperfect-but-safe DPI converse vs exact Clopper-Pearson (80% power)
    dpi_rows: List[Dict] = []
    dpi_ok = True
    for pi_m, pi_1, alpha, beta_tgt in [
        (0.90, 0.95, 0.05, 0.80), (0.90, 0.98, 0.05, 0.80),
        (0.95, 0.98, 0.05, 0.80), (0.99, 0.995, 0.01, 0.80),
    ]:
        dpi_lb = kl_bern(beta_tgt, alpha) / kl_bern(pi_1, pi_m)
        n_cp = None
        for n in range(1, 10000):
            kc = cp_k_crit(n, pi_m, alpha)
            if kc <= n and binom.sf(kc - 1, n, pi_1) >= beta_tgt:
                n_cp = n
                break
        if n_cp is None or dpi_lb > n_cp:
            dpi_ok = False
        dpi_rows.append({
            "pi_min": pi_m, "pi_1": pi_1, "alpha": alpha, "beta_target": beta_tgt,
            "dpi_lb_n_rel": dpi_lb, "exact_cp_n_rel": n_cp,
            "expected_N_cp_c030": (n_cp / 0.30) if n_cp else None,
        })

    # 4. Monte Carlo confirmation
    rng = np.random.default_rng(SEED)
    mc_rows: List[Dict] = []
    mc_specs = [
        ("H3_unsafe_n8", 0.75, 8, 0.90, 0.05),
        ("H3_unsafe_n12", 0.75, 12, 0.90, 0.05),
        ("Boundary_null_n29", 0.90, 29, 0.90, 0.05),
        ("Safe_perfect_n29", 1.00, 29, 0.90, 0.05),
        ("Safe_perfect_n28", 1.00, 28, 0.90, 0.05),
    ]
    mc_map: Dict[str, Dict] = {}
    for name, pi_t, n_rel, pi_m, alpha in mc_specs:
        ks = rng.binomial(n_rel, pi_t, size=N_MC)
        pt_pass = float(np.mean((ks / n_rel) >= pi_m))
        kc = cp_k_crit(n_rel, pi_m, alpha)
        cp_pass = float(np.mean(ks >= kc))
        rec = {"case": name, "pi_true": pi_t, "n_rel": n_rel, "pi_min": pi_m,
               "alpha": alpha, "k_crit": kc, "point_est_pass": pt_pass, "cp_lcb_pass": cp_pass}
        mc_rows.append(rec)
        mc_map[name] = rec

    checks = {
        "stirling_and_allclean_bounds_hold": stirling_ok,
        "exact_lcb_and_eproc_floor_match": exact_eproc_ok,
        "dpi_converse_le_exact_cp": dpi_ok,
        "mc_h3_n8_point_leaks_ge_008": mc_map["H3_unsafe_n8"]["point_est_pass"] >= 0.08,
        "mc_h3_n12_point_leaks_ge_008": mc_map["H3_unsafe_n12"]["point_est_pass"] >= 0.08,
        "mc_h3_lcb_zero_unsafe": mc_map["H3_unsafe_n8"]["cp_lcb_pass"] == 0.0 and mc_map["H3_unsafe_n12"]["cp_lcb_pass"] == 0.0,
        "mc_boundary_null_controlled": mc_map["Boundary_null_n29"]["cp_lcb_pass"] <= 0.06,
        "mc_perfect_n29_passes_n28_blocked": mc_map["Safe_perfect_n29"]["cp_lcb_pass"] == 1.0 and mc_map["Safe_perfect_n28"]["cp_lcb_pass"] == 0.0,
    }
    passed = all(checks.values())
    verdict = "PROVEN (analytic) + PASS (SYNTHETIC-PILOT)" if passed else "FAIL"

    with (OUT_DIR / "c0c3_l4_sample_complexity.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(floor_rows[0].keys()))
        w.writeheader()
        w.writerows(floor_rows)

    payload = {
        "experiment": "c0c3_l4_sample_complexity",
        "claim": "C0c3 (Theorem P3)",
        "class": "analytic verification + Monte Carlo check (SYNTHETIC-PILOT)",
        "n_mc": N_MC,
        "point_estimate_leakage": pt_rows,
        "honest_floors": floor_rows,
        "dpi_vs_exact_cp": dpi_rows,
        "monte_carlo": mc_rows,
        "checks": checks,
        "passed": passed,
        "verdict": verdict,
    }
    (OUT_DIR / "c0c3_l4_sample_complexity.json").write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")

    lines = [
        "Experiment: c0c3_l4_sample_complexity",
        "Claim: C0c3 (Theorem P3) -- Gate L4 verification-budget lower bounds",
        f"Monte Carlo trials/case: {N_MC}",
        "",
        "Honest certification floors (perfect law pi=1.0):",
    ]
    for r in floor_rows:
        lines.append(
            f"  pi_min={r['pi_min']}, alpha={r['alpha']}, M={r['M_candidates']}, c={r['c_claim']}: "
            f"n_rel*={r['n_rel_star']}, E[N*]={r['expected_N_total']:.1f}, CP_LCB={r['cp_lcb_at_n_star']:.5f}"
        )
    lines.append("")
    lines.append("Monte Carlo verification:")
    for r in mc_rows:
        lines.append(
            f"  {r['case']:20s}: point_est={r['point_est_pass']:.4f}, cp_lcb={r['cp_lcb_pass']:.4f} (k_crit={r['k_crit']}/{r['n_rel']})"
        )
    lines.append("")
    lines.append("Checks: " + json.dumps(checks))
    lines.append(f"Verdict: {verdict}")
    txt = "\n".join(lines) + "\n"
    (OUT_DIR / "c0c3_l4_sample_complexity.txt").write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()
