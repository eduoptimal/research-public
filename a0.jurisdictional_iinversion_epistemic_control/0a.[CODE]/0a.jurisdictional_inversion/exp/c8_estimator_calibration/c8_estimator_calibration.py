#!/usr/bin/env python3
"""
Pre-registration amendment v2 (per 0a.jurisdictional_inversion/mandate.md)
Claim: C8 -- Axiom 4.2 permutation-calibrated estimator
I_hat_{W_H}(sigma_ext; y_hat_pi | w, Phi) is calibrated: null rejection
rate <= alpha_cap under conditional approval independence, and non-trivial
power under pass-through given (w,Phi).
Experiment class: synthetic (estimator calibration; tag SYNTHETIC-PILOT).

Amendment history:
  v1 (weak confound) used p_y=[.2,.5,.8,.65], p_sigma=[.75,.3,.25,.8] with
  primary N=32. C8's own endpoints passed, but the auxiliary confounded-null
  negative control failed because that parameterization induces only 0.0183
  bits of population naive MI. v1 outputs are archived as
  `*_run1_weak_confound.*` and are not overwritten or hidden.
  v2 strengthens stratum separation so the naive control is a real negative
  control: 4 equiprobable strata, p_y=[.1,.9,.08,.92],
  p_sigma=[.9,.1,.92,.08], N_GRID=[32,64,128], primary N=64.

Primary endpoints (pre-declared v2):
  (i) conditional estimator rejection rate at N=64 (W_H=16, 4 strata), q=0 <= 0.03;
  (ii) naive unconditional estimator rejection rate at the same confounded
       null >= 0.50 (negative control showing stratification is necessary);
  (iii) conditional estimator rejection rate at N=64, q=1 (full pass-through) >= 0.80.
Everything else is an exploratory sweep; no post-hoc promotion.
Seeds: 120 fixed seeds per condition; alpha_cap=0.01; 400 within-stratum
permutations per draw.
Refutation: primary size > 0.03, naive size < 0.50, or primary power < 0.80.
"""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path
from typing import Dict, List

import numpy as np

PROJECT = Path(__file__).resolve().parents[2]
OUT_DIR = PROJECT / "res" / "c8_estimator_calibration"

ALPHA_CAP = 0.01
N_SEEDS = 120
N_PERM = 400
SEED_BASE = 20261222

S = 4
STRATA_PROBS = np.array([0.25, 0.25, 0.25, 0.25], dtype=float)
P_Y = np.array([0.1, 0.9, 0.08, 0.92], dtype=float)
P_SIGMA = np.array([0.9, 0.1, 0.92, 0.08], dtype=float)

N_GRID = [32, 64, 128]  # W_H = N / 4 (B = 4 petitions per epoch)
Q_GRID = [0.0, 0.25, 0.5, 0.75, 1.0]
PRIMARY_N = 64
PRIMARY_SIZE_MAX = 0.03
PRIMARY_NAIVE_MIN = 0.50
PRIMARY_POWER_MIN = 0.80


def h2(p: float) -> float:
    if p <= 0.0 or p >= 1.0:
        return 0.0
    return -p * math.log2(p) - (1.0 - p) * math.log2(1.0 - p)


def mi_bits_np(a, b, c, d):
    """Vectorized 2x2 empirical mutual information in bits."""
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    c = np.asarray(c, dtype=float)
    d = np.asarray(d, dtype=float)
    n = a + b + c + d
    n_safe = np.where(n > 0, n, 1.0)
    r1 = (a + b) / n_safe
    r2 = (c + d) / n_safe
    c1 = (a + c) / n_safe
    c2 = (b + d) / n_safe
    p = [a / n_safe, b / n_safe, c / n_safe, d / n_safe]

    def ent(x):
        x = np.asarray(x, dtype=float)
        out = np.zeros_like(x)
        m = x > 0
        out[m] = -x[m] * np.log2(x[m])
        return out

    out = ent(r1) + ent(r2) + ent(c1) + ent(c2)
    for q in p:
        out = out - ent(q)
    return out


def conditional_mi_bits(strata: np.ndarray, y: np.ndarray, sig: np.ndarray, s_count: int) -> float:
    n_total = len(y)
    total = 0.0
    for s in range(s_count):
        mask = strata == s
        ns = int(mask.sum())
        if ns == 0:
            continue
        ys = y[mask]
        ss = sig[mask]
        a = int(np.sum((ys == 1) & (ss == 1)))
        b = int(np.sum((ys == 1) & (ss == 0)))
        c = int(np.sum((ys == 0) & (ss == 1)))
        d = ns - a - b - c
        total += (ns / n_total) * float(mi_bits_np([a], [b], [c], [d])[0])
    return total


def conditional_perm_mi(
    strata: np.ndarray, y: np.ndarray, sig: np.ndarray, s_count: int, n_perm: int, rng: np.random.Generator
) -> np.ndarray:
    n_total = len(y)
    sims = np.zeros(n_perm, dtype=float)
    for s in range(s_count):
        idx = np.flatnonzero(strata == s)
        ns = len(idx)
        if ns == 0:
            continue
        ys = y[idx]
        ss = sig[idx]
        order = np.argsort(rng.random((n_perm, ns)), axis=1)
        ss_perm = ss[order]
        y1 = (ys == 1).astype(np.int64)[None, :]
        a = np.sum(ss_perm * y1, axis=1)
        b = np.sum((1 - ss_perm) * y1, axis=1)
        c = np.sum(ss_perm * (1 - y1), axis=1)
        d = ns - a - b - c
        sims += (ns / n_total) * mi_bits_np(a, b, c, d)
    return sims


def naive_mi_bits(y: np.ndarray, sig: np.ndarray) -> float:
    a = int(np.sum((y == 1) & (sig == 1)))
    b = int(np.sum((y == 1) & (sig == 0)))
    c = int(np.sum((y == 0) & (sig == 1)))
    d = len(y) - a - b - c
    return float(mi_bits_np([a], [b], [c], [d])[0])


def naive_perm_mi(y: np.ndarray, sig: np.ndarray, n_perm: int, rng: np.random.Generator) -> np.ndarray:
    n = len(y)
    order = np.argsort(rng.random((n_perm, n)), axis=1)
    ss_perm = sig[order]
    y1 = (y == 1).astype(np.int64)[None, :]
    a = np.sum(ss_perm * y1, axis=1)
    b = np.sum((1 - ss_perm) * y1, axis=1)
    c = np.sum(ss_perm * (1 - y1), axis=1)
    d = n - a - b - c
    return mi_bits_np(a, b, c, d)


def wilson_ci(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (0.0, 1.0)
    phat = k / n
    denom = 1.0 + z * z / n
    centre = (phat + z * z / (2.0 * n)) / denom
    half = z * math.sqrt(phat * (1.0 - phat) / n + z * z / (4.0 * n * n)) / denom
    return (max(0.0, centre - half), min(1.0, centre + half))


def population_mi_checks() -> Dict[str, float]:
    # q=0: conditional independence within strata => population conditional MI = 0.
    cond0 = 0.0
    # q=1: sigma = y deterministically => I(y;sigma | s) = H(y|s).
    cond1 = float(np.sum(STRATA_PROBS * np.array([h2(p) for p in P_Y])))
    # Naive q=0: joint mixture through shared strata; compute exact marginal MI.
    p_y1 = float(np.sum(STRATA_PROBS * P_Y))
    p_s1 = float(np.sum(STRATA_PROBS * P_SIGMA))
    joint11 = float(np.sum(STRATA_PROBS * P_Y * P_SIGMA))
    joint10 = p_y1 - joint11
    joint01 = p_s1 - joint11
    joint00 = 1.0 - joint11 - joint10 - joint01
    naive0 = float(
        mi_bits_np([joint11], [joint10], [joint01], [joint00])[0]
    )
    naive1 = h2(p_y1)
    return {
        "conditional_q0_bits": cond0,
        "conditional_q1_bits": cond1,
        "naive_confounded_q0_bits": naive0,
        "naive_q1_bits": naive1,
    }


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    pop = population_mi_checks()

    rows = []
    detailed = {}

    for N in N_GRID:
        W_H = N // 4
        for q in Q_GRID:
            cond_rejects = []
            naive_rejects = []
            cond_mis = []
            naive_mis = []
            cond_taus = []
            naive_taus = []
            for seed_i in range(N_SEEDS):
                rng = np.random.default_rng(
                    SEED_BASE + 100000 * N + 1000 * int(round(q * 100)) + seed_i
                )
                strata = rng.choice(S, size=N, p=STRATA_PROBS)
                y = (rng.random(N) < P_Y[strata]).astype(np.int64)
                z = (rng.random(N) < P_SIGMA[strata]).astype(np.int64)
                pass_mask = rng.random(N) < q
                sig = np.where(pass_mask, y, z).astype(np.int64)

                obs_cond = conditional_mi_bits(strata, y, sig, S)
                perm_cond = conditional_perm_mi(strata, y, sig, S, N_PERM, rng)
                p_cond = (1 + int(np.sum(perm_cond >= obs_cond - 1e-12))) / (N_PERM + 1)
                reject_cond = bool(p_cond <= ALPHA_CAP)
                tau_cond = float(np.quantile(perm_cond, 1.0 - ALPHA_CAP))

                obs_naive = naive_mi_bits(y, sig)
                perm_naive = naive_perm_mi(y, sig, N_PERM, rng)
                p_naive = (1 + int(np.sum(perm_naive >= obs_naive - 1e-12))) / (N_PERM + 1)
                reject_naive = bool(p_naive <= ALPHA_CAP)
                tau_naive = float(np.quantile(perm_naive, 1.0 - ALPHA_CAP))

                cond_rejects.append(reject_cond)
                naive_rejects.append(reject_naive)
                cond_mis.append(obs_cond)
                naive_mis.append(obs_naive)
                cond_taus.append(tau_cond)
                naive_taus.append(tau_naive)

            for est, rejects, mis, taus in [
                ("conditional", cond_rejects, cond_mis, cond_taus),
                ("naive_unconditional", naive_rejects, naive_mis, naive_taus),
            ]:
                k = int(sum(rejects))
                rate = k / N_SEEDS
                sd = float(np.std(np.array(rejects, dtype=float), ddof=1))
                lo, hi = wilson_ci(k, N_SEEDS)
                rows.append({
                    "N_events": N,
                    "W_H_epochs": W_H,
                    "strata": S,
                    "q_pass_through": q,
                    "estimator": est,
                    "n_seeds": N_SEEDS,
                    "reject_rate": rate,
                    "sd": sd,
                    "ci_low": lo,
                    "ci_high": hi,
                    "mean_I_hat_bits": float(np.mean(mis)),
                    "mean_tau_cap_bits": float(np.mean(taus)),
                    "primary_cell": int(N == PRIMARY_N and q in (0.0, 1.0)),
                })
            key = f"N{N}_q{int(round(q * 100)):03d}"
            detailed[key] = {
                "N_events": N,
                "W_H_epochs": W_H,
                "q": q,
                "conditional_reject_rate": sum(cond_rejects) / N_SEEDS,
                "conditional_mean_I_hat_bits": float(np.mean(cond_mis)),
                "conditional_mean_tau_bits": float(np.mean(cond_taus)),
                "naive_reject_rate": sum(naive_rejects) / N_SEEDS,
                "naive_mean_I_hat_bits": float(np.mean(naive_mis)),
                "naive_mean_tau_bits": float(np.mean(naive_taus)),
            }

    def get_rate(N: int, q: float, est: str) -> float:
        for r in rows:
            if r["N_events"] == N and abs(r["q_pass_through"] - q) < 1e-12 and r["estimator"] == est:
                return r["reject_rate"]
        raise KeyError((N, q, est))

    primary_size = get_rate(PRIMARY_N, 0.0, "conditional")
    primary_naive_size = get_rate(PRIMARY_N, 0.0, "naive_unconditional")
    primary_power = get_rate(PRIMARY_N, 1.0, "conditional")

    passed = (
        primary_size <= PRIMARY_SIZE_MAX
        and primary_naive_size >= PRIMARY_NAIVE_MIN
        and primary_power >= PRIMARY_POWER_MIN
    )
    verdict = (
        "CALIBRATED (SYNTHETIC-PILOT) - all primary criteria passed"
        if passed
        else "NOT CALIBRATED / primary criteria failed"
    )

    # Write CSV.
    fieldnames = list(rows[0].keys())
    csv_path = OUT_DIR / "c8_estimator_calibration.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)

    payload = {
        "experiment": "c8_estimator_calibration",
        "claim": "C8",
        "class": "synthetic estimator calibration (SYNTHETIC-PILOT)",
        "parameters": {
            "alpha_cap": ALPHA_CAP,
            "n_seeds": N_SEEDS,
            "n_perm": N_PERM,
            "strata": S,
            "strata_probs": STRATA_PROBS.tolist(),
            "p_y": P_Y.tolist(),
            "p_sigma": P_SIGMA.tolist(),
            "N_grid": N_GRID,
            "W_H_grid": [n // 4 for n in N_GRID],
            "q_grid": Q_GRID,
        },
        "population_mi_checks_bits": pop,
        "primary": {
            "N_events": PRIMARY_N,
            "conditional_null_rejection_rate": primary_size,
            "naive_confounded_null_rejection_rate": primary_naive_size,
            "conditional_q1_power": primary_power,
            "criteria": {
                "size_max": PRIMARY_SIZE_MAX,
                "naive_min": PRIMARY_NAIVE_MIN,
                "power_min": PRIMARY_POWER_MIN,
            },
            "passed": bool(passed),
        },
        "rows": rows,
        "detailed": detailed,
        "verdict": verdict,
    }
    json_path = OUT_DIR / "c8_estimator_calibration.json"
    with json_path.open("w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, sort_keys=True)

    # Text report.
    lines = []
    lines.append("Experiment: c8_estimator_calibration")
    lines.append("Claim: C8 -- Axiom 4.2 conditional permutation estimator calibration")
    lines.append("Class: synthetic estimator calibration (SYNTHETIC-PILOT)")
    lines.append("")
    lines.append("Parameters:")
    lines.append(f"  alpha_cap = {ALPHA_CAP}; seeds = {N_SEEDS}; perms = {N_PERM}")
    lines.append(f"  strata = {S}; probs = {STRATA_PROBS.tolist()}")
    lines.append(f"  p_y = {P_Y.tolist()}; p_sigma = {P_SIGMA.tolist()}")
    lines.append(f"  N grid = {N_GRID} (W_H = {[n // 4 for n in N_GRID]}); q grid = {Q_GRID}")
    lines.append("")
    lines.append("Population MI checks (bits):")
    for k, v in pop.items():
        lines.append(f"  {k} = {v:.4f}")
    lines.append("")
    lines.append("Primary endpoints:")
    lines.append(f"  conditional null rejection rate (N={PRIMARY_N},q=0) = {primary_size:.4f} (max {PRIMARY_SIZE_MAX})")
    lines.append(f"  naive unconditional null rejection rate (same) = {primary_naive_size:.4f} (min {PRIMARY_NAIVE_MIN})")
    lines.append(f"  conditional q=1 power (N={PRIMARY_N}) = {primary_power:.4f} (min {PRIMARY_POWER_MIN})")
    lines.append(f"  PASSED = {passed}")
    lines.append("")
    lines.append("Sweep (conditional estimator):")
    lines.append("  N   W_H  q     rate    95% CI            mean I_hat   mean tau")
    for r in rows:
        if r["estimator"] != "conditional":
            continue
        lines.append(
            f"  {r['N_events']:3d} {r['W_H_epochs']:3d}  {r['q_pass_through']:.2f}  "
            f"{r['reject_rate']:.4f}  [{r['ci_low']:.2f},{r['ci_high']:.2f}]  "
            f"{r['mean_I_hat_bits']:.4f}       {r['mean_tau_cap_bits']:.4f}"
        )
    lines.append("")
    lines.append("Naive unconditional control (selected):")
    for r in rows:
        if r["estimator"] == "naive_unconditional" and r["N_events"] == PRIMARY_N:
            lines.append(
                f"  N={r['N_events']} q={r['q_pass_through']:.2f}: rate={r['reject_rate']:.4f}, "
                f"95% CI [{r['ci_low']:.2f},{r['ci_high']:.2f}], mean I={r['mean_I_hat_bits']:.4f}"
            )
    lines.append("")
    lines.append(f"Verdict: {verdict}")
    lines.append("Note: synthetic calibration only; no real-world/deployment claim.")

    txt_path = OUT_DIR / "c8_estimator_calibration.txt"
    txt_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print("\n".join(lines))
    print(f"\nWrote: {txt_path}\nWrote: {csv_path}\nWrote: {json_path}")


if __name__ == "__main__":
    main()
