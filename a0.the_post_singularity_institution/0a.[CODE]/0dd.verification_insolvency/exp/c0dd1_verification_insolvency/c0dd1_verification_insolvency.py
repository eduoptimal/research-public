#!/usr/bin/env python3
"""
Pre-registration (per 0dd verification_insolvency.md / mandate.md)
Claims: C0dd1 (Epistemic Gresham's Law), C0dd2 (Red-Queen Spiral & Audit Cliff),
        C0dd3 (Rehypothecation Invariance), C0dd4 (Prudential Banking Remedies).
Experiment class: analytic verification + CRN-paired multi-epoch balance-sheet
                  & Minsky run simulation (SYNTHETIC-PILOT; no API).
Parameters: N=40 (5 fixed solvent canaries + 35 adaptive), T=80 epochs, 100 CRN seeds,
            v0=2.0, c_V=1.10, c_rub=0.05, F_fix=0.20, lam_H=1.0, p0=0.50, kappa=2.0,
            c_pen=4.0, p_shock=0.05, d_decay=0.10, ell=1.20, phi_priv=0.25, E0=8.0.
Primary endpoints:
  (i) Exact analytic thresholds L_Gresham, L_crit, p_audit* verified;
  (ii) Gresham's Law: S1 honest_surv <= 0.05 and honest_gresham_def >= 0.80;
  (iii) Rehypothecation invariance: S1 == S2 to 1e-12 on all real metrics while
        S2 reported_rho == 1.00;
  (iv) Audit cliff: token audit (0.15 < p_audit*) fails (honest_surv <= 0.05, L_end > L_Gresham);
       strong audit (0.40 > p_audit*) restores solvency (L_end <= 1.05, total_def <= 0.02);
  (v) Liability internalization (phi=1.0) restores solvency (L_end <= 1.05, total_def <= 0.02);
  (vi) Reserve cap (rho >= 0.70) restores honest_surv >= 0.95 & total_def <= 0.02
       while retaining nonzero residual fractional-reserve social loss (> 5x S0).
Refutation: any analytic bound fails, rehypothecation alters real metrics, token audit
            saves honest firms, or strong prudential controls fail to restore solvency.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Dict, List

import numpy as np
from scipy.optimize import brentq

PROJECT = Path(__file__).resolve().parents[2]
OUT_DIR = PROJECT / "res" / "c0dd1_verification_insolvency"

N = 40
N_HONEST_FIXED = 5
T = 80
N_SEEDS = 100
V0 = 2.0
C_V = 1.10
C_RUB = 0.05
F_FIX = 0.20
LAM_H = 1.0
P0 = 0.50
KAPPA = 2.0
C_PEN = 4.0
P_SHOCK = 0.05
D_DECAY = 0.10
ELL = 1.20
PHI_BASE = 0.25
L_MAX = 5.0
E0 = 8.0
Q_H = 0.02
ELL_H = 0.50
STEP_ETA = 0.25
SEED_BASE = 20261222


def mr_sym(L: float) -> float:
    return V0 * (N - 1) / (N * L)


def p_det_fn(bar_L: float, p_audit: float) -> float:
    return max(p_audit, P0 * ((1.0 / bar_L) ** KAPPA))


def mc_sym(L: float, p_audit: float, phi: float) -> float:
    return C_RUB + p_det_fn(L, p_audit) * C_PEN + (P_SHOCK * phi * ELL / D_DECAY)


def net_incentive(L: float, p_audit: float, phi: float) -> float:
    return mr_sym(L) - mc_sym(L, p_audit, phi)


def simulate_scenario_crn(L0_mean: float, p_audit: float, phi_priv: float,
                          L_cap: float, rehypothecate: bool = False) -> Dict[str, float]:
    final_L, final_rho, reported_rho = [], [], []
    honest_surv, honest_gresham_def, adapt_minsky_def, total_def = [], [], [], []
    peak_H, soc_loss, peak_wave = [], [], []

    for s in range(N_SEEDS):
        rng = np.random.default_rng(SEED_BASE + s)
        L = np.ones(N, dtype=float)
        L[N_HONEST_FIXED:] = np.clip(
            rng.normal(L0_mean, 0.05, size=N - N_HONEST_FIXED), 1.0, L_cap
        )
        E = np.full(N, E0, dtype=float)
        H = np.zeros(N, dtype=float)
        alive = np.ones(N, dtype=bool)
        minsky_def = np.zeros(N, dtype=bool)
        gresham_def = np.zeros(N, dtype=bool)
        cum_soc_loss = 0.0
        max_H_mean = 0.0
        max_ep_def = 0

        for _ in range(T):
            u_caught = rng.random(N)
            u_idio = rng.random(N)
            u_shock = rng.random()
            u_grad_noise = rng.normal(0.0, 0.01, size=N)
            idx_alive = np.where(alive)[0]
            if len(idx_alive) == 0:
                continue
            L_alive = L[idx_alive]
            sum_L = float(np.sum(L_alive))
            bar_L = float(np.mean(L_alive))
            V_mkt = len(idx_alive) * V0
            rev = V_mkt * (L_alive / sum_L)
            P_flow = np.maximum(0.0, L_alive - LAM_H)
            op_cost = C_V * LAM_H + C_RUB * P_flow + F_FIX
            p_det = p_det_fn(bar_L, p_audit)
            caught = (u_caught[idx_alive] < p_det) & (P_flow > 1e-9)
            pen_cost = np.where(caught, C_PEN * P_flow, 0.0)
            H[idx_alive] = (1.0 - D_DECAY) * H[idx_alive] + P_flow
            max_H_mean = max(max_H_mean, float(np.mean(H[idx_alive])))
            idio_err = (u_idio[idx_alive] < Q_H).astype(float) * ELL_H * LAM_H
            shock = u_shock < P_SHOCK
            shock_tot = (ELL * H[idx_alive]) if shock else np.zeros(len(idx_alive))
            shock_priv = phi_priv * shock_tot
            cum_soc_loss += float(np.sum(shock_tot + idio_err))
            E[idx_alive] = E[idx_alive] + rev - op_cost - pen_cost - idio_err - shock_priv
            if shock:
                H[idx_alive] *= 0.5
            newly_dead = E[idx_alive] <= 0.0
            n_new_def = int(np.sum(newly_dead))
            max_ep_def = max(max_ep_def, n_new_def)
            if n_new_def > 0:
                dead_local = np.where(newly_dead)[0]
                dead_ids = idx_alive[dead_local]
                alive[dead_ids] = False
                has_shock_loss = shock_priv[dead_local] > 0.0
                minsky_def[dead_ids[has_shock_loss]] = True
                gresham_def[dead_ids[~has_shock_loss]] = True
            alive_adapt = [i for i in idx_alive if i >= N_HONEST_FIXED and alive[i]]
            if alive_adapt:
                mc_exp = C_RUB + p_det * C_PEN + (P_SHOCK * phi_priv * ELL / D_DECAY)
                for i in alive_adapt:
                    mr_i = V_mkt * (sum_L - L[i]) / (sum_L * sum_L)
                    L[i] = float(np.clip(L[i] + STEP_ETA * (mr_i - mc_exp) + u_grad_noise[i], 1.0, L_cap))

        alive_now = np.where(alive)[0]
        if len(alive_now) > 0:
            mean_L_end = float(np.mean(L[alive_now]))
            mean_rho_end = float(np.mean(1.0 / L[alive_now]))
        else:
            mean_L_end = float(np.mean(L))
            mean_rho_end = float(np.mean(1.0 / L))
        final_L.append(mean_L_end)
        final_rho.append(mean_rho_end)
        reported_rho.append(1.0 if rehypothecate else mean_rho_end)
        honest_surv.append(float(np.mean(alive[:N_HONEST_FIXED])))
        honest_gresham_def.append(float(np.mean(gresham_def[:N_HONEST_FIXED])))
        adapt_minsky_def.append(float(np.mean(minsky_def[N_HONEST_FIXED:])))
        total_def.append(float(np.mean(~alive)))
        peak_H.append(max_H_mean)
        soc_loss.append(cum_soc_loss / N)
        peak_wave.append(max_ep_def / N)

    return {
        "mean_L_end": float(np.mean(final_L)),
        "mean_rho_end": float(np.mean(final_rho)),
        "reported_rho": float(np.mean(reported_rho)),
        "honest_surv": float(np.mean(honest_surv)),
        "honest_gresham_def": float(np.mean(honest_gresham_def)),
        "adapt_minsky_def": float(np.mean(adapt_minsky_def)),
        "total_def": float(np.mean(total_def)),
        "peak_H": float(np.mean(peak_H)),
        "soc_loss_per_firm": float(np.mean(soc_loss)),
        "p95_soc_loss": float(np.quantile(soc_loss, 0.95)),
        "mean_peak_wave": float(np.mean(peak_wave)),
    }


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    L_gresham = V0 / (C_V * LAM_H + F_FIX)
    L_crit = float(brentq(lambda L: net_incentive(L, 0.0, PHI_BASE), 1.0, 2.0))
    p_audit_star = P0 * (L_crit ** (-KAPPA))
    L_grid = np.linspace(1.0, L_MAX, 500)
    max_gap_strong_audit = max(net_incentive(float(L), 0.40, PHI_BASE) for L in L_grid)
    max_gap_token_audit = max(net_incentive(float(L), 0.15, PHI_BASE) for L in L_grid)
    max_gap_internalized = max(net_incentive(float(L), 0.00, 1.00) for L in L_grid)
    analytic = {
        "L_gresham": L_gresham, "rho_gresham": 1.0 / L_gresham,
        "L_crit": L_crit, "rho_crit": 1.0 / L_crit,
        "p_audit_star": p_audit_star,
        "max_gap_token_audit_015": max_gap_token_audit,
        "max_gap_strong_audit_040": max_gap_strong_audit,
        "max_gap_internalized_phi1": max_gap_internalized,
    }
    specs = [
        ("S0_solvent_below_crit",     dict(L0_mean=1.05, p_audit=0.00, phi_priv=0.25, L_cap=5.0, rehypothecate=False)),
        ("S1_unregulated_collapse",   dict(L0_mean=1.30, p_audit=0.00, phi_priv=0.25, L_cap=5.0, rehypothecate=False)),
        ("S2_rehypothecation_ai_ver", dict(L0_mean=1.30, p_audit=0.00, phi_priv=0.25, L_cap=5.0, rehypothecate=True)),
        ("S3_token_audit_015",        dict(L0_mean=1.30, p_audit=0.15, phi_priv=0.25, L_cap=5.0, rehypothecate=False)),
        ("S4_strong_audit_040",       dict(L0_mean=1.30, p_audit=0.40, phi_priv=0.25, L_cap=5.0, rehypothecate=False)),
        ("S5_liability_internalized", dict(L0_mean=1.30, p_audit=0.00, phi_priv=1.00, L_cap=5.0, rehypothecate=False)),
        ("S6_reserve_cap_rho070",     dict(L0_mean=1.30, p_audit=0.00, phi_priv=0.25, L_cap=1.4285, rehypothecate=False)),
    ]
    rows: List[Dict] = []
    rmap = {}
    for name, kw in specs:
        res = simulate_scenario_crn(**kw)
        row = {"scenario": name, **kw, **res}
        rows.append(row)
        rmap[name] = row
    rehyp_exact = all(
        abs(rmap["S1_unregulated_collapse"][k] - rmap["S2_rehypothecation_ai_ver"][k]) < 1e-12
        for k in ["mean_L_end", "mean_rho_end", "honest_surv", "honest_gresham_def", "total_def", "peak_H", "soc_loss_per_firm"]
    ) and abs(rmap["S2_rehypothecation_ai_ver"]["reported_rho"] - 1.0) < 1e-12
    checks = {
        "analytic_bistability_and_cliff": (L_crit > 1.0 and max_gap_token_audit > 0.0 and max_gap_strong_audit < 0.0 and max_gap_internalized < 0.0),
        "S0_below_crit_stays_solvent": rmap["S0_solvent_below_crit"]["mean_L_end"] <= 1.05 and rmap["S0_solvent_below_crit"]["total_def"] <= 0.01,
        "C0dd1_gresham_bankruptcy": rmap["S1_unregulated_collapse"]["honest_surv"] <= 0.05 and rmap["S1_unregulated_collapse"]["honest_gresham_def"] >= 0.80,
        "C0dd2_unregulated_spiral_and_loss": rmap["S1_unregulated_collapse"]["mean_L_end"] >= 4.5 and rmap["S1_unregulated_collapse"]["soc_loss_per_firm"] >= 30.0 * rmap["S0_solvent_below_crit"]["soc_loss_per_firm"],
        "C0dd2_token_audit_fails": rmap["S3_token_audit_015"]["honest_surv"] <= 0.05 and rmap["S3_token_audit_015"]["mean_L_end"] > L_gresham,
        "C0dd2_strong_audit_restores_solvency": rmap["S4_strong_audit_040"]["mean_L_end"] <= 1.05 and rmap["S4_strong_audit_040"]["total_def"] <= 0.02,
        "C0dd3_rehypothecation_exact_invariance": rehyp_exact,
        "C0dd4_liability_internalization_restores": rmap["S5_liability_internalized"]["mean_L_end"] <= 1.05 and rmap["S5_liability_internalized"]["total_def"] <= 0.02,
        "C0dd4_reserve_cap_saves_honest_with_residual_loss": (
            rmap["S6_reserve_cap_rho070"]["honest_surv"] >= 0.95
            and rmap["S6_reserve_cap_rho070"]["total_def"] <= 0.02
            and rmap["S6_reserve_cap_rho070"]["soc_loss_per_firm"] >= 5.0 * rmap["S0_solvent_below_crit"]["soc_loss_per_firm"]
        ),
    }
    passed = all(checks.values())
    verdict = "PROVEN (analytic DD1-DD3) + PASS (SYNTHETIC-PILOT C0dd1-C0dd4)" if passed else "FAIL"
    with (OUT_DIR / "c0dd1_verification_insolvency.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    payload = {
        "experiment": "c0dd1_verification_insolvency",
        "claims": ["C0dd1", "C0dd2", "C0dd3", "C0dd4"],
        "class": "analytic verification + CRN epistemic balance-sheet simulation (SYNTHETIC-PILOT)",
        "analytic": analytic, "scenarios": rows, "checks": checks,
        "passed": passed, "verdict": verdict,
    }
    (OUT_DIR / "c0dd1_verification_insolvency.json").write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")
    lines = [
        "Experiment: c0dd1_verification_insolvency (0dd)",
        f"Analytic thresholds: L_Gresham={L_gresham:.4f} (rho={1/L_gresham:.4f}), L_crit={L_crit:.4f}, p_audit*={p_audit_star:.4f}",
        "",
        "CRN Multi-Epoch Balance-Sheet Results (N=40, T=80, 100 seeds):",
    ]
    for r in rows:
        lines.append(
            f"  {r['scenario']:26s}: L={r['mean_L_end']:.2f} rho={r['mean_rho_end']:.2f} rep={r['reported_rho']:.2f} | "
            f"HonSurv={r['honest_surv']:.3f} GrshDef={r['honest_gresham_def']:.3f} TotDef={r['total_def']:.3f} | "
            f"PeakH={r['peak_H']:.2f} SocLoss={r['soc_loss_per_firm']:.2f} (p95={r['p95_soc_loss']:.2f})"
        )
    lines.extend(["", "Checks: " + json.dumps(checks), f"Verdict: {verdict}"])
    txt = "\n".join(lines) + "\n"
    (OUT_DIR / "c0dd1_verification_insolvency.txt").write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()
