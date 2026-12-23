#!/usr/bin/env python3
"""
Pre-registration (per 0d post_singularity_institutions.md / mandate.md)
Claims: C0d1 (Theorem D1 Regime Trichotomy & Token-Audit Futility Cliff) and
        C0d2 (Directed-Network PSI Cascade & Correlated Tail Variance).
Experiment class: analytic verification + finite network simulation (SYNTHETIC-PILOT; no API).
Parameters: N=60 nodes, T=40 epochs, 100 seeds, edge_p=0.15, logit beta=8.0,
            gamma=0.50, p0=0.50, kappa=2.0, c_pen=4.0, dL_priv=0.80.
Primary endpoints:
  (i) Analytic trichotomy holds across dc in {0.20, 1.50, 3.00};
  (ii) Token-Audit Futility: p_audit <= p_nat(x_crit) leaves x_crit unchanged;
       p_nat < p_audit < p_audit* matches exact linear formula; p_audit > p_audit* -> CONTAINED;
  (iii) Network Stag Hunt (dc=1.50): x0=0.15 -> maj_psi <= 0.05; x0=0.45 unmitigated -> maj_psi >= 0.95;
        x0=0.45 + weak audit (0.20) -> maj_psi >= 0.90; x0=0.45 + strong audit (0.35) -> maj_psi <= 0.05;
  (iv) Correlated tail variance ratio (unmitigated collapse / contained) >= 50x.
Refutation: any analytic bound fails, weak audit prevents collapse, or strong audit fails containment.
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import numpy as np
from scipy.optimize import brentq

PROJECT = Path(__file__).resolve().parents[2]
OUT_DIR = PROJECT / "res" / "c0d1_psi_tipping_dynamics"

PARAMS = dict(gamma=0.50, p0=0.50, kappa=2.0, c_pen=4.0, dL_priv=0.80)
N_NODES = 60
T_EPOCHS = 40
N_SEEDS = 100
EDGE_P = 0.15
BETA_LOGIT = 8.0
SEED_BASE = 20261222


def delta_u(x: float, dc: float, p_audit: float = 0.0) -> float:
    p_det = max(p_audit, PARAMS["p0"] * ((1.0 - x) ** PARAMS["kappa"]))
    return dc + PARAMS["gamma"] * x - p_det * PARAMS["c_pen"] - PARAMS["dL_priv"]


def classify_regime(dc: float, p_audit: float = 0.0) -> Tuple[str, Optional[float]]:
    u0 = delta_u(0.0, dc, p_audit)
    u1 = delta_u(1.0, dc, p_audit)
    if u1 < 0.0:
        return "CONTAINED", None
    if u0 > 0.0:
        return "DOMINANT_SURRENDER", 0.0
    xc = float(brentq(lambda x: delta_u(x, dc, p_audit), 0.0, 1.0))
    return "TIPPING_STAG_HUNT", xc


def run_network(dc: float, x0: float, p_audit: float, seed_offset: int) -> Dict[str, float]:
    final_xs: List[float] = []
    maj_psi: List[int] = []
    losses: List[float] = []
    for s in range(N_SEEDS):
        rng = np.random.default_rng(SEED_BASE + seed_offset + s)
        adj = (rng.random((N_NODES, N_NODES)) < EDGE_P).astype(float)
        np.fill_diagonal(adj, 0.0)
        for i in range(N_NODES):
            if adj[i].sum() == 0:
                adj[i, (i + 1) % N_NODES] = 1.0
        state = np.zeros(N_NODES, dtype=int)
        k0 = int(round(x0 * N_NODES))
        if k0 > 0:
            state[rng.choice(N_NODES, size=k0, replace=False)] = 1
        for _ in range(T_EPOCHS):
            local_x = (adj @ state) / adj.sum(axis=1)
            eff_x = 0.5 * local_x + 0.5 * float(np.mean(state))
            p_det = np.maximum(p_audit, PARAMS["p0"] * ((1.0 - eff_x) ** PARAMS["kappa"]))
            du = dc + PARAMS["gamma"] * eff_x - p_det * PARAMS["c_pen"] - PARAMS["dL_priv"]
            revise = rng.random(N_NODES) < 0.25
            prob_s = 1.0 / (1.0 + np.exp(-np.clip(BETA_LOGIT * du, -30.0, 30.0)))
            new_state = (rng.random(N_NODES) < prob_s).astype(int)
            state = np.where(revise, new_state, state)
        x_end = float(np.mean(state))
        final_xs.append(x_end)
        maj_psi.append(int(x_end >= 0.50))
        n_s = int(state.sum())
        n_h = N_NODES - n_s
        loss_h = int(rng.binomial(n_h, 0.02))
        loss_s = n_s * int(rng.random() < 0.15)
        losses.append((loss_h + loss_s) / N_NODES)

    arr_x = np.array(final_xs)
    arr_l = np.array(losses)
    return {
        "mean_xT": float(np.mean(arr_x)),
        "sd_xT": float(np.std(arr_x, ddof=1)),
        "maj_psi_rate": float(np.mean(maj_psi)),
        "mean_loss": float(np.mean(arr_l)),
        "var_loss": float(np.var(arr_l, ddof=1)),
        "p95_loss": float(np.quantile(arr_l, 0.95)),
    }


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    trichotomy = {}
    for label, dc in [("low_dc_020", 0.20), ("mid_dc_150", 1.50), ("high_dc_300", 3.00)]:
        reg, xc = classify_regime(dc, 0.0)
        p_star = (dc + PARAMS["gamma"] - PARAMS["dL_priv"]) / PARAMS["c_pen"]
        trichotomy[label] = {"dc": dc, "regime": reg, "x_crit": xc, "p_audit_star": p_star}

    dc_sh = 1.50
    xc0 = trichotomy["mid_dc_150"]["x_crit"]
    assert xc0 is not None
    p_nat = PARAMS["p0"] * ((1.0 - xc0) ** PARAMS["kappa"])
    p_star_sh = trichotomy["mid_dc_150"]["p_audit_star"]

    cliff_rows = []
    cliff_ok = True
    for pa in [0.00, 0.15, 0.20, 0.25, 0.28, 0.35]:
        reg, xc = classify_regime(dc_sh, pa)
        xc_lin = (pa * PARAMS["c_pen"] + PARAMS["dL_priv"] - dc_sh) / PARAMS["gamma"]
        if pa <= p_nat:
            if reg != "TIPPING_STAG_HUNT" or xc is None or abs(xc - xc0) > 1e-9:
                cliff_ok = False
        elif pa < p_star_sh:
            if reg != "TIPPING_STAG_HUNT" or xc is None or abs(xc - xc_lin) > 1e-9:
                cliff_ok = False
        else:
            if reg != "CONTAINED" or xc is not None:
                cliff_ok = False
        cliff_rows.append({"p_audit": pa, "regime": reg, "x_crit": xc, "linear_formula": xc_lin})

    net_specs = [
        ("SH_below_xcrit",        1.50, 0.15, 0.00),
        ("SH_above_unmitigated",  1.50, 0.45, 0.00),
        ("SH_above_weak_audit",   1.50, 0.45, 0.20),
        ("SH_above_strong_audit", 1.50, 0.45, 0.35),
        ("PD_unmitigated",        3.00, 0.05, 0.00),
        ("PD_sensor_invest",      1.50, 0.05, 0.00),
        ("PD_strong_audit",       3.00, 0.45, 0.70),
    ]
    net_rows = []
    net_map = {}
    for idx, (name, dc, x0, pa) in enumerate(net_specs):
        res = run_network(dc, x0, pa, seed_offset=10000 * idx)
        row = {"scenario": name, "dc": dc, "x0": x0, "p_audit": pa, **res}
        net_rows.append(row)
        net_map[name] = row

    var_ratio = net_map["SH_above_unmitigated"]["var_loss"] / max(1e-12, net_map["SH_below_xcrit"]["var_loss"])

    checks = {
        "trichotomy_exact": (
            trichotomy["low_dc_020"]["regime"] == "CONTAINED"
            and trichotomy["mid_dc_150"]["regime"] == "TIPPING_STAG_HUNT"
            and trichotomy["high_dc_300"]["regime"] == "DOMINANT_SURRENDER"
        ),
        "token_audit_futility_and_cliff_exact": cliff_ok,
        "net_SH_below_recovers": net_map["SH_below_xcrit"]["maj_psi_rate"] <= 0.05,
        "net_SH_above_cascades": net_map["SH_above_unmitigated"]["maj_psi_rate"] >= 0.95,
        "net_SH_weak_audit_futile": net_map["SH_above_weak_audit"]["maj_psi_rate"] >= 0.90,
        "net_SH_strong_audit_contains": net_map["SH_above_strong_audit"]["maj_psi_rate"] <= 0.05,
        "net_PD_cascades_and_mitigated": (
            net_map["PD_unmitigated"]["maj_psi_rate"] >= 0.95
            and net_map["PD_sensor_invest"]["maj_psi_rate"] <= 0.05
            and net_map["PD_strong_audit"]["maj_psi_rate"] <= 0.05
        ),
        "tail_variance_inflation_ge_50x": var_ratio >= 50.0,
    }
    passed = all(checks.values())
    verdict = "PROVEN (analytic C0d1) + PASS (SYNTHETIC-PILOT C0d2)" if passed else "FAIL"

    with (OUT_DIR / "c0d1_psi_tipping_dynamics.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(net_rows[0].keys()))
        w.writeheader()
        w.writerows(net_rows)

    payload = {
        "experiment": "c0d1_psi_tipping_dynamics",
        "claims": ["C0d1", "C0d2"],
        "class": "analytic verification + directed network cascade (SYNTHETIC-PILOT)",
        "params": PARAMS,
        "trichotomy": trichotomy,
        "audit_cliff": {"x_crit_0": xc0, "p_nat_xc0": p_nat, "p_audit_star": p_star_sh, "rows": cliff_rows},
        "network_results": net_rows,
        "tail_variance_ratio": var_ratio,
        "checks": checks,
        "passed": passed,
        "verdict": verdict,
    }
    (OUT_DIR / "c0d1_psi_tipping_dynamics.json").write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")

    lines = [
        "Experiment: c0d1_psi_tipping_dynamics",
        "Claims: C0d1 (Theorem D1) + C0d2 (Directed-Network PSI Cascade)",
        f"Stag Hunt (dc=1.50): x_crit(0)={xc0:.4f}, p_nat={p_nat:.4f}, p_audit*={p_star_sh:.4f}",
        "",
        "Network cascade results (N=60, T=40, 100 seeds):",
    ]
    for r in net_rows:
        lines.append(
            f"  {r['scenario']:22s}: dc={r['dc']:.2f} x0={r['x0']:.2f} pa={r['p_audit']:.2f} -> "
            f"xT={r['mean_xT']:.3f} (maj={r['maj_psi_rate']:.2f}) | loss_var={r['var_loss']:.4f}, p95={r['p95_loss']:.3f}"
        )
    lines.extend(["", f"Tail variance inflation ratio: {var_ratio:.1f}x", "Checks: " + json.dumps(checks), f"Verdict: {verdict}"])
    txt = "\n".join(lines) + "\n"
    (OUT_DIR / "c0d1_psi_tipping_dynamics.txt").write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()
