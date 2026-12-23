#!/usr/bin/env python3
"""
0e Stage 0b — Networked capability sweep (zero API; synthetic-pilot).

Extends 0d C0d2 directed-network PSI dynamics with the 0e capability vector:
  C_gen -> incentive/scale dc; C_ver -> audit floor p_audit; C_pers/C_evade fixed.
Predictions: C_gen alone pushes Gilded/Full; C_ver pulls toward Chartered;
five-world phase grid consistent with reduced-form 0e1 map.
Class: SYNTHETIC-PILOT; not empirical.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import numpy as np
from scipy.optimize import brentq

PROJECT = Path(__file__).resolve().parents[2]
OUT_DIR = PROJECT / "res" / "c0e3_capability_network_sweep"

GAMMA = 0.50
P0 = 0.50
KAPPA = 2.0
C_PEN = 4.0
D_L_PRIV = 0.80
P_AUDIT_STAR = 0.3685
C_PERS = 0.50
C_EVADE = 0.20
N_NODES = 60
T_EPOCHS = 30
N_SEEDS = 60
EDGE_P = 0.15
BETA_LOGIT = 8.0
X0 = 0.45
SEED_BASE = 20261222
GRID = [0.10, 0.30, 0.50, 0.70, 0.90]


def dc_of(c_gen: float, c_pers: float = C_PERS) -> float:
    return 0.30 + 1.80 * c_gen * (1.0 + 0.20 * c_pers)


def p_audit_of(c_ver: float, c_evade: float = C_EVADE) -> float:
    return 0.02 + 0.60 * c_ver * (1.0 - 0.50 * c_evade)


def p0_eff(c_evade: float = C_EVADE) -> float:
    return P0 * (1.0 - 0.35 * c_evade)


def delta_u(x: float, dc: float, p_audit: float) -> float:
    p_det = max(p_audit, p0_eff() * ((1.0 - x) ** KAPPA))
    return dc + GAMMA * x - p_det * C_PEN - D_L_PRIV


def regime(dc: float, p_audit: float) -> Tuple[str, Optional[float]]:
    u0 = delta_u(0.0, dc, p_audit)
    u1 = delta_u(1.0, dc, p_audit)
    if u1 < 0.0:
        return "CONTAINED", None
    if u0 > 0.0:
        return "DOMINANT_SURRENDER", 0.0
    xc = float(brentq(lambda x: delta_u(x, dc, p_audit), 0.0, 1.0))
    return "TIPPING_STAG_HUNT", xc


def run_network(dc: float, p_audit: float) -> Dict[str, float]:
    final_xs: List[float] = []
    maj_psi: List[int] = []
    losses: List[float] = []
    for s in range(N_SEEDS):
        rng = np.random.default_rng(SEED_BASE + s)
        adj = (rng.random((N_NODES, N_NODES)) < EDGE_P).astype(float)
        np.fill_diagonal(adj, 0.0)
        for i in range(N_NODES):
            if adj[i].sum() == 0:
                adj[i, (i + 1) % N_NODES] = 1.0
        state = np.zeros(N_NODES, dtype=int)
        k0 = int(round(X0 * N_NODES))
        state[rng.choice(N_NODES, size=k0, replace=False)] = 1
        for _ in range(T_EPOCHS):
            local_x = (adj @ state) / adj.sum(axis=1)
            eff_x = 0.5 * local_x + 0.5 * float(np.mean(state))
            p_det = np.maximum(p_audit, p0_eff() * ((1.0 - eff_x) ** KAPPA))
            du = dc + GAMMA * eff_x - p_det * C_PEN - D_L_PRIV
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
        "mean_xT": round(float(np.mean(arr_x)), 4),
        "maj_psi_rate": round(float(np.mean(maj_psi)), 4),
        "mean_loss": round(float(np.mean(arr_l)), 4),
        "var_loss": round(float(np.var(arr_l, ddof=1)), 4),
    }


def label_world(c_gen: float, c_ver: float, reg: str, x_t: float) -> str:
    pa = p_audit_of(c_ver)
    if reg == "CONTAINED" and pa >= P_AUDIT_STAR:
        return "W5_Chartered_Abundance"
    if reg == "DOMINANT_SURRENDER":
        return "W4_Full_Inversion"
    if x_t >= 0.75 and c_gen >= 0.60:
        return "W4_Full_Inversion"
    if x_t >= 0.75 and c_gen < 0.60:
        return "W2_Gilded_Insolvency"
    if reg == "CONTAINED" and pa < P_AUDIT_STAR:
        return "W2_Gilded_Insolvency"
    return "W2_Gilded_Insolvency"


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    rows: List[Dict[str, object]] = []
    counts: Dict[str, int] = {}
    for c_gen in GRID:
        dc = dc_of(c_gen)
        for c_ver in GRID:
            pa = p_audit_of(c_ver)
            reg, xc = regime(dc, pa)
            net = run_network(dc, pa)
            world = label_world(c_gen, c_ver, reg, net["mean_xT"])
            counts[world] = counts.get(world, 0) + 1
            rows.append(
                {
                    "c_gen": c_gen,
                    "c_ver": c_ver,
                    "dc": round(dc, 4),
                    "p_audit": round(pa, 4),
                    "regime": reg,
                    "x_crit": None if xc is None else round(xc, 4),
                    **net,
                    "world": world,
                }
            )

    with (OUT_DIR / "capability_network_grid.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    counterforce_ok = True
    for c_gen in GRID:
        row_worlds = [r["world"] for r in rows if r["c_gen"] == c_gen]
        if row_worlds[-1] != "W5_Chartered_Abundance":
            counterforce_ok = False
        if all(w == "W5_Chartered_Abundance" for w in row_worlds):
            counterforce_ok = False

    high_gen_low_ver = next(
        r for r in rows if r["c_gen"] == 0.90 and r["c_ver"] == 0.10
    )
    low_gen_high_ver = next(
        r for r in rows if r["c_gen"] == 0.10 and r["c_ver"] == 0.90
    )
    summary = {
        "claims": ["C0e7"],
        "class": "SYNTHETIC_PILOT_NETWORK",
        "params": {
            "N": N_NODES,
            "T": T_EPOCHS,
            "seeds": N_SEEDS,
            "edge_p": EDGE_P,
            "x0": X0,
            "c_pers": C_PERS,
            "c_evade": C_EVADE,
        },
        "world_counts": counts,
        "verification_counterforce_ok": counterforce_ok,
        "pairs": {
            "high_gen_low_ver": {
                "world": high_gen_low_ver["world"],
                "mean_xT": high_gen_low_ver["mean_xT"],
                "p_audit": high_gen_low_ver["p_audit"],
            },
            "low_gen_high_ver": {
                "world": low_gen_high_ver["world"],
                "mean_xT": low_gen_high_ver["mean_xT"],
                "p_audit": low_gen_high_ver["p_audit"],
            },
        },
    }
    with (OUT_DIR / "summary.json").open("w") as f:
        json.dump(summary, f, indent=2)

    lines = [
        "0e Stage 0b — Networked capability sweep (SYNTHETIC-PILOT; no API)",
        f"Grid {len(GRID)}x{len(GRID)}; N={N_NODES}, T={T_EPOCHS}, seeds={N_SEEDS}, x0={X0}.",
        f"World counts: {json.dumps(counts, sort_keys=True)}",
        f"Verification counter-force ok: {counterforce_ok}",
        f"(C_gen=.90,C_ver=.10) -> {high_gen_low_ver['world']} (xT={high_gen_low_ver['mean_xT']}, p_audit={high_gen_low_ver['p_audit']})",
        f"(C_gen=.10,C_ver=.90) -> {low_gen_high_ver['world']} (xT={low_gen_high_ver['mean_xT']}, p_audit={low_gen_high_ver['p_audit']})",
        "Claim: C0e7 networked phase-direction reproduction.",
    ]
    (OUT_DIR / "summary.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
