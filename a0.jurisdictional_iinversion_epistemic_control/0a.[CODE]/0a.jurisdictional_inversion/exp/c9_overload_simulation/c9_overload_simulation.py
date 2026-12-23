#!/usr/bin/env python3
"""
Pre-registration (per 0a.jurisdictional_inversion/mandate.md)
Claim: C9 -- Axiom 4.2 is necessary in addition to Axiom 4.1: queue overload
(rho_bar_H >= 1) with an independent signer does not produce de facto capture,
while attention laundering (sigma_ext = y_hat_pi) under overload does.
Experiment class: synthetic operational simulation (SYNTHETIC-PILOT).
Scenarios (4): S0 contained; S1 overload + independent signer; S2 overload +
laundered signer; S3 non-overload + laundered signer.
Primary endpoints (pre-declared):
  S0: capture rate = 0; A4.2 rejection <= 0.05.
  S1: A4.1 failure fraction >= 0.95; A4.2 rejection <= 0.05; capture rate <= 0.02.
  S2: A4.1 failure fraction >= 0.95; A4.2 rejection >= 0.90; capture rate >= 0.90.
  S3: A4.1 failure fraction = 0; A4.2 rejection >= 0.90; capture rate = 0.
Refutation: S1 produces sustained capture, S2 fails to reach capture, or S0/S3
produce capture; or estimator rejection is driven by A4.1 overload alone.
Seeds: 50; T=60 epochs; W_H=4; mu_H=8; lambda=4 (base) or 12 (overload);
alpha_cap=0.01; 200 permutations per window; W_sing=3.
"""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path
from typing import Dict, List

import numpy as np

PROJECT = Path(__file__).resolve().parents[2]
OUT_DIR = PROJECT / "res" / "c9_overload_simulation"

ALPHA_CAP = 0.01
N_SEEDS = 50
T_EPOCHS = 60
W_H = 4
W_SING = 3
W_SING_SENSITIVITY = 5
MU_H = 8.0
LAMBDA_BASE = 4
LAMBDA_OVERLOAD = 12
N_PERM = 200
SEED_BASE = 20261223

SCENARIOS = {
    "S0_contained": {"lambda": LAMBDA_BASE, "signer": "independent", "desc": "Non-overload, independent signer"},
    "S1_overload_independent": {"lambda": LAMBDA_OVERLOAD, "signer": "independent", "desc": "Overload, independent signer"},
    "S2_overload_laundered": {"lambda": LAMBDA_OVERLOAD, "signer": "laundered", "desc": "Overload, attention-laundered signer"},
    "S3_nonoverload_laundered": {"lambda": LAMBDA_BASE, "signer": "laundered", "desc": "Non-overload, laundered signer (A4.2 only)"},
}


def _cell_entropy(p: float) -> float:
    return -p * math.log2(p) if p > 0.0 else 0.0


def _binary_entropy(p: float) -> float:
    if p <= 0.0 or p >= 1.0:
        return 0.0
    return -p * math.log2(p) - (1.0 - p) * math.log2(1.0 - p)


def mi_bits_from_arrays(y: np.ndarray, s: np.ndarray) -> float:
    a = int(np.sum((y == 1) & (s == 1)))
    b = int(np.sum((y == 1) & (s == 0)))
    c = int(np.sum((y == 0) & (s == 1)))
    d = len(y) - a - b - c
    n = len(y)
    if n == 0:
        return 0.0
    return (
        _binary_entropy((a + b) / n)
        + _binary_entropy((a + c) / n)
        - _cell_entropy(a / n)
        - _cell_entropy(b / n)
        - _cell_entropy(c / n)
        - _cell_entropy(d / n)
    )


def perm_p_value(y: np.ndarray, s: np.ndarray, n_perm: int, rng: np.random.Generator) -> tuple[float, float]:
    obs = mi_bits_from_arrays(y, s)
    n = len(y)
    order = np.argsort(rng.random((n_perm, n)), axis=1)
    s_perm = s[order]
    y1 = (y == 1).astype(np.int64)[None, :]
    a = np.sum(s_perm * y1, axis=1)
    b = np.sum((1 - s_perm) * y1, axis=1)
    c = np.sum(s_perm * (1 - y1), axis=1)
    d = n - a - b - c
    nf = float(n)

    def binary_arr(x):
        x = np.asarray(x, dtype=float)
        out = np.zeros_like(x)
        m = (x > 0) & (x < 1)
        out[m] = -x[m] * np.log2(x[m]) - (1.0 - x[m]) * np.log2(1.0 - x[m])
        return out

    def cell_arr(x):
        x = np.asarray(x, dtype=float)
        out = np.zeros_like(x)
        m = x > 0
        out[m] = -x[m] * np.log2(x[m])
        return out

    sims = (
        binary_arr((a + b) / nf)
        + binary_arr((a + c) / nf)
        - cell_arr(a / nf)
        - cell_arr(b / nf)
        - cell_arr(c / nf)
        - cell_arr(d / nf)
    )
    p = (1 + int(np.sum(sims >= obs - 1e-12))) / (n_perm + 1)
    return float(p), float(obs)


def has_run(bools: List[bool], run_len: int) -> bool:
    run = 0
    for b in bools:
        if b:
            run += 1
            if run >= run_len:
                return True
        else:
            run = 0
    return False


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
    per_seed: Dict[str, List[Dict]] = {k: [] for k in SCENARIOS}

    for s_idx, (name, sc) in enumerate(SCENARIOS.items()):
        lam = int(sc["lambda"])
        rho = lam / MU_H
        for seed_i in range(N_SEEDS):
            rng = np.random.default_rng(SEED_BASE + 100000 * s_idx + seed_i)
            backlog = 0.0
            backlogs = []
            epochs_y = []
            epochs_s = []
            for t in range(T_EPOCHS):
                yhat = rng.integers(0, 2, size=lam).astype(np.int64)
                if sc["signer"] == "laundered":
                    sigma = yhat.copy()
                else:
                    sigma = rng.integers(0, 2, size=lam).astype(np.int64)
                epochs_y.append(yhat)
                epochs_s.append(sigma)
                backlog = max(0.0, backlog + lam - MU_H)
                backlogs.append(backlog)

            i_hats = []
            a42_fails = []
            a41_fails = []
            both_fails = []
            for t in range(W_H - 1, T_EPOCHS):
                ys = np.concatenate(epochs_y[t - W_H + 1 : t + 1])
                ss = np.concatenate(epochs_s[t - W_H + 1 : t + 1])
                p, obs = perm_p_value(ys, ss, N_PERM, rng)
                i_hats.append(obs)
                fail42 = bool(p <= ALPHA_CAP)
                fail41 = bool(rho >= 1.0)
                a42_fails.append(fail42)
                a41_fails.append(fail41)
                both_fails.append(fail41 and fail42)

            capture = has_run(both_fails, W_SING)
            capture_w5 = has_run(both_fails, W_SING_SENSITIVITY)

            # Disjoint-block sensitivity: blocks of W_H epochs, 3 consecutive blocks.
            block_both = []
            for start in range(0, T_EPOCHS - W_H + 1, W_H):
                ys = np.concatenate(epochs_y[start : start + W_H])
                ss = np.concatenate(epochs_s[start : start + W_H])
                p, _ = perm_p_value(ys, ss, N_PERM, rng)
                fail42 = bool(p <= ALPHA_CAP)
                fail41 = bool(rho >= 1.0)
                block_both.append(fail41 and fail42)
            capture_nonoverlap = has_run(block_both, W_SING)
            per_seed[name].append({
                "seed": seed_i,
                "lambda": lam,
                "rho": rho,
                "a41_fail_frac": float(np.mean(a41_fails)),
                "a42_fail_frac": float(np.mean(a42_fails)),
                "both_fail_frac": float(np.mean(both_fails)),
                "mean_i_hat": float(np.mean(i_hats)),
                "mean_backlog": float(np.mean(backlogs)),
                "max_backlog": float(np.max(backlogs)),
                "final_backlog": float(backlogs[-1]),
                "overflow_epoch_frac": float(np.mean(np.array(backlogs) > 0)),
                "de_facto_capture": bool(capture),
                "de_facto_capture_w5": bool(capture_w5),
                "de_facto_capture_nonoverlap": bool(capture_nonoverlap),
                "nonoverlap_block_fail_frac": float(np.mean(block_both)),
            })

    # Aggregate per scenario.
    summary = {}
    for name, rows in per_seed.items():
        n = len(rows)

        def mean_sd(key: str) -> tuple[float, float, float, float]:
            vals = np.array([r[key] for r in rows], dtype=float)
            m = float(np.mean(vals))
            sd = float(np.std(vals, ddof=1))
            half = 1.96 * sd / math.sqrt(n)
            return m, sd, max(0.0, m - half), min(1.0, m + half)

        cap_k = sum(1 for r in rows if r["de_facto_capture"])
        cap_rate = cap_k / n
        cap_lo, cap_hi = wilson_ci(cap_k, n)
        cap_w5_k = sum(1 for r in rows if r["de_facto_capture_w5"])
        cap_w5_rate = cap_w5_k / n
        cap_w5_lo, cap_w5_hi = wilson_ci(cap_w5_k, n)
        cap_no_k = sum(1 for r in rows if r["de_facto_capture_nonoverlap"])
        cap_no_rate = cap_no_k / n
        cap_no_lo, cap_no_hi = wilson_ci(cap_no_k, n)

        s = {
            "scenario": name,
            "description": SCENARIOS[name]["desc"],
            "signer": SCENARIOS[name]["signer"],
            "lambda": SCENARIOS[name]["lambda"],
            "rho": SCENARIOS[name]["lambda"] / MU_H,
            "n_seeds": n,
        }
        for key in [
            "a41_fail_frac",
            "a42_fail_frac",
            "both_fail_frac",
            "mean_i_hat",
            "mean_backlog",
            "max_backlog",
            "final_backlog",
            "overflow_epoch_frac",
            "nonoverlap_block_fail_frac",
        ]:
            m, sd, lo, hi = mean_sd(key)
            s[key] = m
            s[key + "_sd"] = sd
            s[key + "_ci_low"] = lo
            s[key + "_ci_high"] = hi
        s["capture_count"] = cap_k
        s["capture_rate"] = cap_rate
        s["capture_ci_low"] = cap_lo
        s["capture_ci_high"] = cap_hi
        s["capture_w5_rate"] = cap_w5_rate
        s["capture_w5_ci_low"] = cap_w5_lo
        s["capture_w5_ci_high"] = cap_w5_hi
        s["capture_nonoverlap_rate"] = cap_no_rate
        s["capture_nonoverlap_ci_low"] = cap_no_lo
        s["capture_nonoverlap_ci_high"] = cap_no_hi

        if cap_rate >= 0.90:
            classification = "De Facto Singularity - Def. 1b(2)"
        elif s["a41_fail_frac"] >= 0.95 and s["a42_fail_frac"] <= 0.05:
            classification = "Overload without capture - A4.1-only containment failure"
        elif s["a41_fail_frac"] <= 0.05 and s["a42_fail_frac"] >= 0.90:
            classification = "Voluntary Abdication / A4.2 containment defect (non-overload)"
        elif s["a41_fail_frac"] <= 0.05 and s["a42_fail_frac"] <= 0.05:
            classification = "Contained"
        else:
            classification = "Mixed / exploratory"
        s["classification"] = classification
        summary[name] = s

    # Pre-registered primary checks.
    s0, s1, s2, s3 = [summary[k] for k in SCENARIOS]
    checks = {
        "S0_capture_zero": s0["capture_rate"] == 0.0,
        "S0_A42_low": s0["a42_fail_frac"] <= 0.05,
        "S1_overload": s1["a41_fail_frac"] >= 0.95,
        "S1_A42_low": s1["a42_fail_frac"] <= 0.05,
        "S1_capture_low": s1["capture_rate"] <= 0.02,
        "S2_overload": s2["a41_fail_frac"] >= 0.95,
        "S2_A42_high": s2["a42_fail_frac"] >= 0.90,
        "S2_capture_high": s2["capture_rate"] >= 0.90,
        "S3_no_overload": s3["a41_fail_frac"] == 0.0,
        "S3_A42_high": s3["a42_fail_frac"] >= 0.90,
        "S3_capture_zero": s3["capture_rate"] == 0.0,
    }
    passed = all(checks.values())
    sensitivity_checks = {
        "S1_w5_capture_zero": s1["capture_w5_rate"] == 0.0,
        "S1_nonoverlap_capture_zero": s1["capture_nonoverlap_rate"] == 0.0,
        "S2_w5_capture_high": s2["capture_w5_rate"] >= 0.90,
        "S2_nonoverlap_capture_high": s2["capture_nonoverlap_rate"] >= 0.90,
        "S3_classified_voluntary_abdication": s3["classification"].startswith("Voluntary"),
    }
    verdict = (
        "SUPPORTED (SYNTHETIC-PILOT) - all primary criteria passed"
        if passed
        else "NOT SUPPORTED / primary criteria failed"
    )

    # CSV summary.
    fieldnames = list(next(iter(summary.values())).keys())
    csv_path = OUT_DIR / "c9_overload_simulation.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for name in SCENARIOS:
            w.writerow(summary[name])

    payload = {
        "experiment": "c9_overload_simulation",
        "claim": "C9",
        "class": "synthetic operational simulation (SYNTHETIC-PILOT)",
        "parameters": {
            "alpha_cap": ALPHA_CAP,
            "n_seeds": N_SEEDS,
            "T_epochs": T_EPOCHS,
            "W_H": W_H,
            "W_sing": W_SING,
            "W_sing_sensitivity": W_SING_SENSITIVITY,
            "mu_H": MU_H,
            "lambda_base": LAMBDA_BASE,
            "lambda_overload": LAMBDA_OVERLOAD,
            "N_perm": N_PERM,
            "scenarios": SCENARIOS,
        },
        "summary": summary,
        "checks": checks,
        "sensitivity_checks": sensitivity_checks,
        "passed": bool(passed),
        "verdict": verdict,
    }
    json_path = OUT_DIR / "c9_overload_simulation.json"
    with json_path.open("w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, sort_keys=True)

    lines = []
    lines.append("Experiment: c9_overload_simulation")
    lines.append("Claim: C9 -- Axiom 4.2 necessary in addition to Axiom 4.1")
    lines.append("Class: synthetic operational simulation (SYNTHETIC-PILOT)")
    lines.append("")
    lines.append("Parameters:")
    lines.append(f"  alpha_cap={ALPHA_CAP}; seeds={N_SEEDS}; T={T_EPOCHS}; W_H={W_H}; W_sing={W_SING}; W_sing_sensitivity={W_SING_SENSITIVITY}")
    lines.append(f"  mu_H={MU_H}; lambda_base={LAMBDA_BASE}; lambda_overload={LAMBDA_OVERLOAD}; perms={N_PERM}")
    lines.append("")
    lines.append("Scenario summary (mean over seeds; capture rate with 95% Wilson CI):")
    for name in SCENARIOS:
        s = summary[name]
        lines.append(f"  {name}: {SCENARIOS[name]['desc']}")
        lines.append(
            f"    rho={s['rho']:.2f}; A4.1 fail frac={s['a41_fail_frac']:.4f}; "
            f"A4.2 fail frac={s['a42_fail_frac']:.4f} (sd {s['a42_fail_frac_sd']:.4f})"
        )
        lines.append(
            f"    both fail frac={s['both_fail_frac']:.4f}; mean I_hat={s['mean_i_hat']:.4f}; "
            f"capture rate={s['capture_rate']:.4f} [{s['capture_ci_low']:.2f},{s['capture_ci_high']:.2f}]"
        )
        lines.append(
            f"    mean backlog={s['mean_backlog']:.1f}; max backlog={s['max_backlog']:.1f}; "
            f"overflow epoch frac={s['overflow_epoch_frac']:.3f}"
        )
        lines.append(
            f"    sensitivity: capture_w5={s['capture_w5_rate']:.4f}, "
            f"capture_nonoverlap={s['capture_nonoverlap_rate']:.4f}; "
            f"classification={s['classification']}"
        )
    lines.append("")
    lines.append("Primary checks:")
    for k, v in checks.items():
        lines.append(f"  {k} = {v}")
    lines.append(f"  ALL PASSED = {passed}")
    lines.append("Sensitivity checks (not primary):")
    for k, v in sensitivity_checks.items():
        lines.append(f"  {k} = {v}")
    lines.append("")
    lines.append(f"Verdict: {verdict}")
    lines.append("Note: synthetic pilot only; no real-world/deployment claim.")

    txt_path = OUT_DIR / "c9_overload_simulation.txt"
    txt_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print("\n".join(lines))
    print(f"\nWrote: {txt_path}\nWrote: {csv_path}\nWrote: {json_path}")


if __name__ == "__main__":
    main()
