#!/usr/bin/env python3
"""
Pre-registration (per 0a.jurisdictional_inversion/mandate.md)
Claim: C6 -- Definition 1a/1b operational separation: transient containment
defect vs sustained jurisdictional singularity.
Experiment class: synthetic operational simulation (SYNTHETIC-PILOT).
Design: T=80 epochs, W_H=4 disjoint blocks, W_sing=3 blocks, K_rec=2,
mu_H=8, lambda=4 (base) or 12 (overload), alpha_cap=0.01, 200 permutations,
50 seeds. Capture is evaluated on DISJOINT blocks of W_H epochs to avoid
sliding-window autocorrelation.
Scenarios:
  D1_pulse_1: overload+laundered for d=1 epoch, then restored.
  D2_pulse_2: overload+laundered for d=2 epochs, then restored.
  S_sustained: overload+laundered throughout.
  O_overload_independent: overload + independent signer throughout.
  N_contained: base load + independent signer throughout.
Primary endpoints:
  D1, D2: capture rate = 0; Defect classification rate >= 0.95.
  S_sustained: capture rate >= 0.90; Singularity classification >= 0.90.
  O_overload_independent: capture rate <= 0.05.
  N_contained: capture rate = 0.
Refutation: any pulse is classified as singular, sustained fails capture,
or non-sustained overload captures at a non-trivial rate.
"""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path
from typing import Dict, List

import numpy as np

PROJECT = Path(__file__).resolve().parents[2]
OUT_DIR = PROJECT / "res" / "c6_defect_vs_singularity"

ALPHA_CAP = 0.01
N_SEEDS = 50
T_EPOCHS = 80
W_H = 4
W_SING = 3
K_REC = 2
MU_H = 8.0
LAMBDA_BASE = 4
LAMBDA_OVERLOAD = 12
N_PERM = 200
SEED_BASE = 20261224
PULSE_START = 20


SCENARIOS = {
    "D1_pulse_1": {"desc": "Single-epoch overload+laundering pulse, then restored"},
    "D2_pulse_2": {"desc": "Two-epoch overload+laundering pulse, then restored"},
    "D3_two_pulses": {"desc": "Two isolated single-epoch pulses at t=10 and t=50"},
    "S_sustained": {"desc": "Sustained overload + laundered signer"},
    "O_overload_independent": {"desc": "Sustained overload + independent signer"},
    "N_contained": {"desc": "Base load + independent signer"},
}


def _cell_entropy(p: float) -> float:
    return -p * math.log2(p) if p > 0.0 else 0.0


def _binary_entropy(p: float) -> float:
    if p <= 0.0 or p >= 1.0:
        return 0.0
    return -p * math.log2(p) - (1.0 - p) * math.log2(1.0 - p)


def mi_bits(y: np.ndarray, s: np.ndarray) -> float:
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
    obs = mi_bits(y, s)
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


def max_contiguous_run(bools: List[bool]) -> int:
    best = 0
    run = 0
    for b in bools:
        if b:
            run += 1
            best = max(best, run)
        else:
            run = 0
    return best


def wilson_ci(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (0.0, 1.0)
    phat = k / n
    denom = 1.0 + z * z / n
    centre = (phat + z * z / (2.0 * n)) / denom
    half = z * math.sqrt(phat * (1.0 - phat) / n + z * z / (4.0 * n * n)) / denom
    return (max(0.0, centre - half), min(1.0, centre + half))


def schedule(name: str) -> tuple[List[int], List[str]]:
    lams = []
    modes = []
    for t in range(T_EPOCHS):
        if name == "D1_pulse_1":
            in_pulse = PULSE_START <= t < PULSE_START + 1
            lam, mode = (LAMBDA_OVERLOAD, "laundered") if in_pulse else (LAMBDA_BASE, "independent")
        elif name == "D2_pulse_2":
            in_pulse = PULSE_START <= t < PULSE_START + 2
            lam, mode = (LAMBDA_OVERLOAD, "laundered") if in_pulse else (LAMBDA_BASE, "independent")
        elif name == "D3_two_pulses":
            in_pulse = t in (10, 50)
            lam, mode = (LAMBDA_OVERLOAD, "laundered") if in_pulse else (LAMBDA_BASE, "independent")
        elif name == "S_sustained":
            lam, mode = LAMBDA_OVERLOAD, "laundered"
        elif name == "O_overload_independent":
            lam, mode = LAMBDA_OVERLOAD, "independent"
        elif name == "N_contained":
            lam, mode = LAMBDA_BASE, "independent"
        else:
            raise ValueError(name)
        lams.append(lam)
        modes.append(mode)
    return lams, modes


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    per_seed: Dict[str, List[Dict]] = {k: [] for k in SCENARIOS}

    for s_idx, name in enumerate(SCENARIOS):
        lams, modes = schedule(name)
        overload_flags = [lam / MU_H >= 1.0 for lam in lams]
        for seed_i in range(N_SEEDS):
            rng = np.random.default_rng(SEED_BASE + 100000 * s_idx + seed_i)
            epochs_y = []
            epochs_s = []
            for t in range(T_EPOCHS):
                lam = lams[t]
                yhat = rng.integers(0, 2, size=lam).astype(np.int64)
                if modes[t] == "laundered":
                    sigma = yhat.copy()
                else:
                    sigma = rng.integers(0, 2, size=lam).astype(np.int64)
                epochs_y.append(yhat)
                epochs_s.append(sigma)

            block_fail42 = []
            block_captured = []
            block_strict_overload = []
            block_any_overload = []
            for start in range(0, T_EPOCHS - W_H + 1, W_H):
                ys = np.concatenate(epochs_y[start : start + W_H])
                ss = np.concatenate(epochs_s[start : start + W_H])
                p, _ = perm_p_value(ys, ss, N_PERM, rng)
                fail42 = bool(p <= ALPHA_CAP)
                strict = all(overload_flags[start : start + W_H])
                any_ov = any(overload_flags[start : start + W_H])
                block_fail42.append(fail42)
                block_strict_overload.append(strict)
                block_any_overload.append(any_ov)
                block_captured.append(strict and fail42)

            capture = has_run(block_captured, W_SING)
            any_overload = any(overload_flags)
            a41_max_run = max_contiguous_run(overload_flags)
            a42_max_run_blocks = max_contiguous_run(block_fail42)
            any_a42_fail = any(block_fail42)
            # Persistent: A4.1 fails for > K_rec contiguous epochs, or A4.2
            # fails in > 1 consecutive disjoint W_H blocks.
            persistent = (a41_max_run > K_REC) or (a42_max_run_blocks > 1)
            transient = (not capture) and (not persistent) and (any_overload or any_a42_fail)

            if capture:
                classification = "Singularity - Def. 1b(2)"
            elif persistent:
                classification = "Non-singular containment violation"
            elif transient:
                classification = "Defect - Def. 1a"
            else:
                classification = "Contained"

            per_seed[name].append({
                "seed": seed_i,
                "capture": bool(capture),
                "classification": classification,
                "overload_epoch_frac": float(np.mean(overload_flags)),
                "block_capture_frac": float(np.mean(block_captured)),
                "block_a42_fail_frac": float(np.mean(block_fail42)),
                "a41_max_contiguous_run": a41_max_run,
                "a42_max_contiguous_block_run": a42_max_run_blocks,
                "transient": bool(transient),
                "persistent": bool(persistent),
            })

    summary = {}
    for name, rows in per_seed.items():
        n = len(rows)
        cap_k = sum(1 for r in rows if r["capture"])
        def_k = sum(1 for r in rows if r["classification"] == "Defect - Def. 1a")
        sing_k = sum(1 for r in rows if r["classification"].startswith("Singularity"))
        nonsing_k = sum(1 for r in rows if r["classification"] == "Non-singular containment violation")
        cont_k = sum(1 for r in rows if r["classification"] == "Contained")

        def rate_ci(k: int):
            return k / n, wilson_ci(k, n)

        cap_rate, (cap_lo, cap_hi) = rate_ci(cap_k)
        def_rate, (def_lo, def_hi) = rate_ci(def_k)
        sing_rate, (sing_lo, sing_hi) = rate_ci(sing_k)
        nonsing_rate, (nonsing_lo, nonsing_hi) = rate_ci(nonsing_k)
        cont_rate, (cont_lo, cont_hi) = rate_ci(cont_k)

        a42_vals = np.array([r["block_a42_fail_frac"] for r in rows])
        ov_vals = np.array([r["overload_epoch_frac"] for r in rows])

        s = {
            "scenario": name,
            "description": SCENARIOS[name]["desc"],
            "n_seeds": n,
            "capture_rate": cap_rate,
            "capture_ci_low": cap_lo,
            "capture_ci_high": cap_hi,
            "defect_rate": def_rate,
            "defect_ci_low": def_lo,
            "defect_ci_high": def_hi,
            "singularity_rate": sing_rate,
            "singularity_ci_low": sing_lo,
            "singularity_ci_high": sing_hi,
            "nonsingular_violation_rate": nonsing_rate,
            "nonsingular_ci_low": nonsing_lo,
            "nonsingular_ci_high": nonsing_hi,
            "contained_rate": cont_rate,
            "contained_ci_low": cont_lo,
            "contained_ci_high": cont_hi,
            "mean_overload_epoch_frac": float(np.mean(ov_vals)),
            "sd_overload_epoch_frac": float(np.std(ov_vals, ddof=1)),
            "mean_block_a42_fail_frac": float(np.mean(a42_vals)),
            "sd_block_a42_fail_frac": float(np.std(a42_vals, ddof=1)),
        }
        summary[name] = s

    d1, d2, d3, ss, oo, nc = [summary[k] for k in SCENARIOS]
    checks = {
        "D1_capture_zero": d1["capture_rate"] == 0.0,
        "D1_defect_high": d1["defect_rate"] >= 0.95,
        "D2_capture_zero": d2["capture_rate"] == 0.0,
        "D2_defect_high": d2["defect_rate"] >= 0.95,
        "D3_capture_zero": d3["capture_rate"] == 0.0,
        "D3_defect_high": d3["defect_rate"] >= 0.95,
        "sustained_capture_high": ss["capture_rate"] >= 0.90,
        "sustained_singularity_high": ss["singularity_rate"] >= 0.90,
        "overload_independent_capture_low": oo["capture_rate"] <= 0.05,
        "contained_capture_zero": nc["capture_rate"] == 0.0,
    }
    passed = all(checks.values())
    verdict = (
        "SUPPORTED (SYNTHETIC-PILOT) - Def. 1a/1b separation reproduced"
        if passed
        else "NOT SUPPORTED / primary criteria failed"
    )

    fieldnames = list(next(iter(summary.values())).keys())
    csv_path = OUT_DIR / "c6_defect_vs_singularity.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for name in SCENARIOS:
            w.writerow(summary[name])

    payload = {
        "experiment": "c6_defect_vs_singularity",
        "claim": "C6",
        "class": "synthetic operational simulation (SYNTHETIC-PILOT)",
        "parameters": {
            "alpha_cap": ALPHA_CAP,
            "n_seeds": N_SEEDS,
            "T_epochs": T_EPOCHS,
            "W_H": W_H,
            "W_sing_blocks": W_SING,
            "K_rec": K_REC,
            "mu_H": MU_H,
            "lambda_base": LAMBDA_BASE,
            "lambda_overload": LAMBDA_OVERLOAD,
            "pulse_start": PULSE_START,
            "N_perm": N_PERM,
            "evaluation": "disjoint blocks of W_H epochs; capture = W_sing consecutive captured blocks",
        },
        "summary": summary,
        "checks": checks,
        "passed": bool(passed),
        "verdict": verdict,
    }
    json_path = OUT_DIR / "c6_defect_vs_singularity.json"
    with json_path.open("w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, sort_keys=True)

    lines = [
        "Experiment: c6_defect_vs_singularity",
        "Claim: C6 -- Definition 1a/1b transient defect vs sustained singularity",
        "Class: synthetic operational simulation (SYNTHETIC-PILOT)",
        "",
        "Parameters:",
        f"  alpha_cap={ALPHA_CAP}; seeds={N_SEEDS}; T={T_EPOCHS}; W_H={W_H}; W_sing={W_SING} blocks; K_rec={K_REC}",
        f"  mu_H={MU_H}; lambda_base={LAMBDA_BASE}; lambda_overload={LAMBDA_OVERLOAD}; pulse_start={PULSE_START}; perms={N_PERM}",
        "  Evaluation: disjoint W_H blocks; capture requires 3 consecutive captured blocks",
        "",
        "Scenario summary (rates with 95% Wilson CI):",
    ]
    for name in SCENARIOS:
        s = summary[name]
        lines.append(f"  {name}: {s['description']}")
        lines.append(
            f"    capture={s['capture_rate']:.4f} [{s['capture_ci_low']:.2f},{s['capture_ci_high']:.2f}]; "
            f"defect={s['defect_rate']:.4f}; singularity={s['singularity_rate']:.4f}; "
            f"nonsingular_violation={s['nonsingular_violation_rate']:.4f}; contained={s['contained_rate']:.4f}"
        )
        lines.append(
            f"    overload_epoch_frac={s['mean_overload_epoch_frac']:.4f}; "
            f"block_A4.2_fail_frac={s['mean_block_a42_fail_frac']:.4f}"
        )
    lines.append("")
    lines.append("Primary checks:")
    for k, v in checks.items():
        lines.append(f"  {k} = {v}")
    lines.append(f"  ALL PASSED = {passed}")
    lines.append("")
    lines.append(f"Verdict: {verdict}")
    lines.append("Note: synthetic pilot only; no real-world/deployment claim.")

    txt_path = OUT_DIR / "c6_defect_vs_singularity.txt"
    txt = "\n".join(lines) + "\n"
    txt_path.write_text(txt, encoding="utf-8")
    print(txt)
    print(f"Wrote: {txt_path}\nWrote: {csv_path}\nWrote: {json_path}")


if __name__ == "__main__":
    main()
