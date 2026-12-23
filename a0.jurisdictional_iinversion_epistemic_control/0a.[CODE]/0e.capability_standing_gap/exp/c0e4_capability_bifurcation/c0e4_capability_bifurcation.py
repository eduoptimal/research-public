#!/usr/bin/env python3
"""
0e Stage 0c — Core–periphery capability bifurcation (zero API; synthetic).

Two-region directed-network PSI with global C_gen and asymmetric C_ver.
Claims: C0e8 — asymmetric verification plus coupling produces a Bifurcated
Globe when Periphery tips while Core holds; high coupling can drag a marginal
Core into Full Inversion.
Class: SYNTHETIC-PILOT; not empirical.
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path
from typing import Dict, List

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "c0e3_capability_network_sweep"))
from c0e3_capability_network_sweep import (
    BETA_LOGIT,
    C_PEN,
    D_L_PRIV,
    GAMMA,
    KAPPA,
    P0,
    X0,
    dc_of,
    p0_eff,
    p_audit_of,
)

PROJECT = Path(__file__).resolve().parents[2]
OUT_DIR = PROJECT / "res" / "c0e4_capability_bifurcation"

N_REG = 30
T_EPOCHS = 30
N_SEEDS = 60
EDGE_P = 0.18
SEED_BASE = 20261222
C_GEN = 0.90
X0_CORE = 0.05
X0_PERIPH = 0.45
OMEGAS = [0.05, 0.20, 0.40, 0.60, 0.80]
C_VER_CORE = [0.70, 0.90]
C_VER_PERIPH = [0.10, 0.90]


def run_two_region(
    c_gen: float,
    c_ver_c: float,
    c_ver_p: float,
    omega: float,
) -> Dict[str, float]:
    dc = dc_of(c_gen)
    pa_c = p_audit_of(c_ver_c)
    pa_p = p_audit_of(c_ver_p)
    core_xs, periph_xs = [], []
    core_maj, periph_maj = [], []
    for s in range(N_SEEDS):
        rng = np.random.default_rng(SEED_BASE + s)
        adj = np.zeros((2 * N_REG, 2 * N_REG), dtype=float)
        for start in (0, N_REG):
            block = (rng.random((N_REG, N_REG)) < EDGE_P).astype(float)
            np.fill_diagonal(block, 0.0)
            for i in range(N_REG):
                if block[i].sum() == 0:
                    block[i, (i + 1) % N_REG] = 1.0
            adj[start:start + N_REG, start:start + N_REG] = block
        state = np.zeros(2 * N_REG, dtype=int)
        kc = int(round(X0_CORE * N_REG))
        kp = int(round(X0_PERIPH * N_REG))
        if kc:
            state[rng.choice(N_REG, size=kc, replace=False)] = 1
        if kp:
            state[N_REG + rng.choice(N_REG, size=kp, replace=False)] = 1
        for _ in range(T_EPOCHS):
            local_x = (adj @ state) / adj.sum(axis=1)
            mean_c = float(np.mean(state[:N_REG]))
            mean_p = float(np.mean(state[N_REG:]))
            eff = np.concatenate(
                [
                    (1.0 - omega) * local_x[:N_REG] + omega * mean_p,
                    (1.0 - omega) * local_x[N_REG:] + omega * mean_c,
                ]
            )
            pa = np.concatenate(
                [np.full(N_REG, pa_c), np.full(N_REG, pa_p)]
            )
            p_det = np.maximum(pa, p0_eff() * ((1.0 - eff) ** KAPPA))
            du = dc + GAMMA * eff - p_det * C_PEN - D_L_PRIV
            revise = rng.random(2 * N_REG) < 0.25
            prob_s = 1.0 / (1.0 + np.exp(-np.clip(BETA_LOGIT * du, -30.0, 30.0)))
            new_state = (rng.random(2 * N_REG) < prob_s).astype(int)
            state = np.where(revise, new_state, state)
        c_end = float(np.mean(state[:N_REG]))
        p_end = float(np.mean(state[N_REG:]))
        core_xs.append(c_end)
        periph_xs.append(p_end)
        core_maj.append(int(c_end >= 0.5))
        periph_maj.append(int(p_end >= 0.5))
    return {
        "core_xT": round(float(np.mean(core_xs)), 4),
        "periph_xT": round(float(np.mean(periph_xs)), 4),
        "core_maj": round(float(np.mean(core_maj)), 4),
        "periph_maj": round(float(np.mean(periph_maj)), 4),
    }


def label_world(core_maj: float, periph_maj: float, core_x: float, periph_x: float) -> str:
    both = core_maj >= 0.80 and periph_maj >= 0.80
    if both:
        return "W4_Full_Inversion"
    if core_maj >= 0.80 or periph_maj >= 0.80:
        return "W3_Bifurcated_Globe"
    if core_x <= 0.2 and periph_x <= 0.2:
        return "W5_Chartered_Abundance"
    if core_x >= 0.5 or periph_x >= 0.5:
        return "W3_Bifurcated_Globe"
    return "W5_Chartered_Abundance"


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    rows: List[Dict[str, object]] = []
    counts: Dict[str, int] = {}
    for c_ver_c in C_VER_CORE:
        for c_ver_p in C_VER_PERIPH:
            for omega in OMEGAS:
                out = run_two_region(C_GEN, c_ver_c, c_ver_p, omega)
                world = label_world(
                    out["core_maj"], out["periph_maj"], out["core_xT"], out["periph_xT"]
                )
                counts[world] = counts.get(world, 0) + 1
                rows.append(
                    {
                        "c_gen": C_GEN,
                        "c_ver_c": c_ver_c,
                        "c_ver_p": c_ver_p,
                        "omega": omega,
                        "p_audit_c": round(p_audit_of(c_ver_c), 4),
                        "p_audit_p": round(p_audit_of(c_ver_p), 4),
                        **out,
                        "world": world,
                    }
                )

    with (OUT_DIR / "bifurcation_grid.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    asym = next(
        r
        for r in rows
        if r["c_ver_c"] == 0.90 and r["c_ver_p"] == 0.10 and r["omega"] == 0.20
    )
    high_coup_marg = next(
        r
        for r in rows
        if r["c_ver_c"] == 0.70 and r["c_ver_p"] == 0.10 and r["omega"] == 0.80
    )
    low_coup_marg = next(
        r
        for r in rows
        if r["c_ver_c"] == 0.70 and r["c_ver_p"] == 0.10 and r["omega"] == 0.05
    )
    summary = {
        "claims": ["C0e8"],
        "class": "SYNTHETIC_PILOT_TWO_REGION",
        "params": {
            "N_REG": N_REG,
            "T": T_EPOCHS,
            "seeds": N_SEEDS,
            "C_gen": C_GEN,
            "C_ver_core": C_VER_CORE,
            "C_ver_periph": C_VER_PERIPH,
            "omegas": OMEGAS,
        },
        "world_counts": counts,
        "asymmetric_core_strong_omega_020": asym,
        "marginal_core_low_coupling": low_coup_marg,
        "marginal_core_high_coupling": high_coup_marg,
    }
    with (OUT_DIR / "summary.json").open("w") as f:
        json.dump(summary, f, indent=2)
    lines = [
        "0e Stage 0c — Core-periphery capability bifurcation (SYNTHETIC-PILOT; no API)",
        f"Two-region network: N_REG={N_REG}, T={T_EPOCHS}, seeds={N_SEEDS}, C_gen={C_GEN}.",
        f"World counts: {json.dumps(counts, sort_keys=True)}",
        f"Core strong C_ver=.90, Periphery weak .10, omega=.20 -> {asym['world']} "
        f"(core xT={asym['core_xT']}, periph xT={asym['periph_xT']})",
        f"Marginal Core C_ver=.70, Periphery .10, omega=.05 -> {low_coup_marg['world']} "
        f"(core xT={low_coup_marg['core_xT']}, periph xT={low_coup_marg['periph_xT']})",
        f"Marginal Core C_ver=.70, Periphery .10, omega=.80 -> {high_coup_marg['world']} "
        f"(core xT={high_coup_marg['core_xT']}, periph xT={high_coup_marg['periph_xT']})",
        "Claim: C0e8 asymmetric verification/coupling bifurcation.",
    ]
    (OUT_DIR / "summary.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
