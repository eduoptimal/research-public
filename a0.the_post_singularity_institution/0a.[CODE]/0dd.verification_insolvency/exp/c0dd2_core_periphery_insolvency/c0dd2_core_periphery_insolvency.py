#!/usr/bin/env python3
"""
Pre-registration (per 0dd verification_insolvency.md / mandate.md)
Claims: C0dd6 (Theorem DD4 -- Asymmetric Surrender Timing),
        C0dd7 (Theorem DD5 -- Cross-Border Contagion Cliff omega_crit),
        C0dd8 (Theorem DD6 -- Firewall vs. Epistemic Dependency vs. Sovereignty).
Experiment class: analytic verification + two-region CRN balance-sheet simulation
                  (SYNTHETIC-PILOT; no API).
"""
from __future__ import annotations
import csv, json, math
from pathlib import Path
from typing import Dict, List
import numpy as np

PROJECT = Path(__file__).resolve().parents[2]
OUT_DIR = PROJECT / "res" / "c0dd2_core_periphery_insolvency"
N_C = N_P = 20; N_HON_C = N_HON_P = 3; T = 80; N_SEEDS = 100; SEED_BASE = 20261223
LAM_H_C = 1.00; LAM_H_P = 0.40; LAM_MAX = 4.00
V0_C = 2.00; V0_P = 1.30; C_V_C = 1.10; C_V_P = 1.35; C_RUB = 0.05; F_C = 0.20; F_P = 0.15
P0_C = 0.50; P0_P = 0.25; KAPPA = 2.0; C_PEN_C = 4.00; C_PEN_P = 2.50
P_SHOCK = 0.05; D_DECAY = 0.10; ELL = 1.20; PHI_C = 0.30; PHI_P = 0.15
E0_C = 10.0; E0_P = 6.0; Q_H = 0.02; ELL_H = 0.50; STEP_ETA = 0.20; SPILLOVER_COEF = 0.15


def run_two_region_crn(omega_ora=0.0, p_audit_C=0.0, p_audit_P=0.0,
                       lam_H_P_val=LAM_H_P, c_V_P_val=C_V_P, imp_cap=0.0,
                       w_V_import=1.15) -> Dict[str, float]:
    keys = ["L_C", "L_P", "rho_C", "rho_P", "tipped_C", "tipped_P",
            "tip_epoch_C", "tip_epoch_P", "hon_surv_C", "hon_surv_P",
            "def_C", "def_P", "soc_loss_C", "soc_loss_P", "dep_P",
            "rent_outflow_P", "end_eq_P", "end_eq_C"]
    metrics: Dict[str, List[float]] = {k: [] for k in keys}
    for s in range(N_SEEDS):
        rng = np.random.default_rng(SEED_BASE + s)
        backed_C = LAM_H_C; backed_P = lam_H_P_val + imp_cap
        lam_C = np.full(N_C, backed_C, dtype=float)
        lam_P = np.full(N_P, backed_P, dtype=float)
        E_C = np.full(N_C, E0_C, dtype=float)
        E_P = np.full(N_P, E0_P, dtype=float)
        H_C = np.zeros(N_C, dtype=float); H_P = np.zeros(N_P, dtype=float)
        alive_C = np.ones(N_C, dtype=bool); alive_P = np.ones(N_P, dtype=bool)
        tip_C = tip_P = None; soc_C = soc_P = 0.0; rent_P = 0.0
        for t in range(T):
            u_caught_C = rng.random(N_C); u_caught_P = rng.random(N_P)
            u_idio_C = rng.random(N_C); u_idio_P = rng.random(N_P)
            u_shock_glob = rng.random()
            u_noise_C = rng.normal(0.0, 0.008, size=N_C)
            u_noise_P = rng.normal(0.0, 0.008, size=N_P)
            idx_C = np.where(alive_C)[0]; idx_P = np.where(alive_P)[0]
            bar_rho_C = float(np.mean(backed_C / lam_C[idx_C])) if len(idx_C) > 0 else 0.0
            bar_rho_P = float(np.mean(backed_P / lam_P[idx_P])) if len(idx_P) > 0 else 0.0
            if tip_C is None and bar_rho_C < 0.70: tip_C = t + 1
            if tip_P is None and bar_rho_P < 0.70: tip_P = t + 1
            rho_eff_C = (1.0 - omega_ora) * bar_rho_C + omega_ora * bar_rho_P
            rho_eff_P = (1.0 - omega_ora) * bar_rho_P + omega_ora * bar_rho_C
            p_det_C = max(p_audit_C, P0_C * (rho_eff_C ** KAPPA))
            p_det_P = max(p_audit_P, P0_P * (rho_eff_P ** KAPPA))
            shock = u_shock_glob < P_SHOCK
            bar_H_P_pre = float(np.mean(H_P[idx_P])) if len(idx_P) > 0 else 0.0
            if len(idx_C) > 0:
                lC = lam_C[idx_C]; sum_C = float(np.sum(lC)); V_C = len(idx_C) * V0_C
                rev_C = V_C * (lC / sum_C)
                export_profit_C = (len(idx_P) * (w_V_import - C_V_C) * imp_cap) / len(idx_C) if imp_cap > 0 else 0.0
                P_flow_C = np.maximum(0.0, lC - backed_C)
                op_C = C_V_C * backed_C + C_RUB * P_flow_C + F_C
                pen_C = np.where((u_caught_C[idx_C] < p_det_C) & (P_flow_C > 1e-9), C_PEN_C * P_flow_C, 0.0)
                H_C[idx_C] = (1.0 - D_DECAY) * H_C[idx_C] + P_flow_C
                idio_C = (u_idio_C[idx_C] < Q_H).astype(float) * ELL_H * backed_C
                shock_tot_C = (ELL * (H_C[idx_C] + SPILLOVER_COEF * omega_ora * bar_H_P_pre)) if shock else np.zeros(len(idx_C))
                shock_priv_C = PHI_C * shock_tot_C
                soc_C += float(np.sum(shock_tot_C + idio_C))
                E_C[idx_C] += rev_C + export_profit_C - op_C - pen_C - idio_C - shock_priv_C
                if shock: H_C[idx_C] *= 0.5
                alive_C[idx_C[E_C[idx_C] <= 0.0]] = False
                mc_C = C_RUB + p_det_C * C_PEN_C + (P_SHOCK * PHI_C * ELL / D_DECAY)
                for i in idx_C:
                    if i >= N_HON_C and alive_C[i]:
                        mr_i = V_C * (sum_C - lam_C[i]) / (sum_C * sum_C)
                        lam_C[i] = float(np.clip(lam_C[i] + STEP_ETA * (mr_i - mc_C) + u_noise_C[i], backed_C, LAM_MAX))
            if len(idx_P) > 0:
                lP = lam_P[idx_P]; sum_P = float(np.sum(lP)); V_P = len(idx_P) * V0_P
                rev_P = V_P * (lP / sum_P)
                P_flow_P = np.maximum(0.0, lP - backed_P)
                import_bill_P = w_V_import * imp_cap
                op_P = c_V_P_val * lam_H_P_val + import_bill_P + C_RUB * P_flow_P + F_P
                rent_P += len(idx_P) * import_bill_P
                pen_P = np.where((u_caught_P[idx_P] < p_det_P) & (P_flow_P > 1e-9), C_PEN_P * P_flow_P, 0.0)
                H_P[idx_P] = (1.0 - D_DECAY) * H_P[idx_P] + P_flow_P
                idio_P = (u_idio_P[idx_P] < Q_H).astype(float) * ELL_H * backed_P
                shock_tot_P = (ELL * H_P[idx_P]) if shock else np.zeros(len(idx_P))
                shock_priv_P = PHI_P * shock_tot_P
                soc_P += float(np.sum(shock_tot_P + idio_P))
                E_P[idx_P] += rev_P - op_P - pen_P - idio_P - shock_priv_P
                if shock: H_P[idx_P] *= 0.5
                alive_P[idx_P[E_P[idx_P] <= 0.0]] = False
                mc_P = C_RUB + p_det_P * C_PEN_P + (P_SHOCK * PHI_P * ELL / D_DECAY)
                for i in idx_P:
                    if i >= N_HON_P and alive_P[i]:
                        mr_i = V_P * (sum_P - lam_P[i]) / (sum_P * sum_P)
                        lam_P[i] = float(np.clip(lam_P[i] + STEP_ETA * (mr_i - mc_P) + u_noise_P[i], backed_P, LAM_MAX))
        idx_C = np.where(alive_C)[0]; idx_P = np.where(alive_P)[0]
        m_lam_C = float(np.mean(lam_C[idx_C])) if len(idx_C) > 0 else float(np.mean(lam_C))
        m_lam_P = float(np.mean(lam_P[idx_P])) if len(idx_P) > 0 else float(np.mean(lam_P))
        m_rho_C = float(np.mean(backed_C / lam_C[idx_C])) if len(idx_C) > 0 else float(np.mean(backed_C / lam_C))
        m_rho_P = float(np.mean(backed_P / lam_P[idx_P])) if len(idx_P) > 0 else float(np.mean(backed_P / lam_P))
        metrics["L_C"].append(m_lam_C / backed_C); metrics["L_P"].append(m_lam_P / backed_P)
        metrics["rho_C"].append(m_rho_C); metrics["rho_P"].append(m_rho_P)
        metrics["tipped_C"].append(float(tip_C is not None)); metrics["tipped_P"].append(float(tip_P is not None))
        if tip_C is not None: metrics["tip_epoch_C"].append(float(tip_C))
        if tip_P is not None: metrics["tip_epoch_P"].append(float(tip_P))
        metrics["hon_surv_C"].append(float(np.mean(alive_C[:N_HON_C])))
        metrics["hon_surv_P"].append(float(np.mean(alive_P[:N_HON_P])))
        metrics["def_C"].append(float(np.mean(~alive_C))); metrics["def_P"].append(float(np.mean(~alive_P)))
        metrics["soc_loss_C"].append(soc_C / N_C); metrics["soc_loss_P"].append(soc_P / N_P)
        metrics["dep_P"].append(imp_cap / backed_P if backed_P > 0 else 0.0)
        metrics["rent_outflow_P"].append(rent_P / N_P)
        metrics["end_eq_P"].append(float(np.mean(np.maximum(0.0, E_P))))
        metrics["end_eq_C"].append(float(np.mean(np.maximum(0.0, E_C))))
    out: Dict[str, float] = {}
    for k, v in metrics.items():
        if k in ("tip_epoch_C", "tip_epoch_P"):
            out[k] = float(np.mean(v)) if v else float("nan")
        else:
            out[k] = float(np.mean(v))
    return out


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    mc_shock_C = P_SHOCK * PHI_C * ELL / D_DECAY
    mc_shock_P = P_SHOCK * PHI_P * ELL / D_DECAY
    mr_C_solv = V0_C * (N_C - 1) / (N_C * LAM_H_C)
    mc_C_solv = C_RUB + P0_C * C_PEN_C + mc_shock_C
    mr_P_solv = V0_P * (N_P - 1) / (N_P * LAM_H_P)
    mc_P_solv = C_RUB + P0_P * C_PEN_P + mc_shock_P
    rho_P_min = LAM_H_P / LAM_MAX
    rhs = (mr_C_solv - C_RUB - mc_shock_C) / (P0_C * C_PEN_C)
    omega_crit = (1.0 - (rhs ** (1.0 / KAPPA))) / (1.0 - rho_P_min)
    p_audit_C_shield = (mr_C_solv - C_RUB - mc_shock_C) / C_PEN_C
    analytic = {"mr_C_solv": mr_C_solv, "mc_C_solv": mc_C_solv, "mr_P_solv": mr_P_solv,
                "mc_P_solv": mc_P_solv, "rho_P_min": rho_P_min,
                "omega_crit": omega_crit, "p_audit_C_shield": p_audit_C_shield}
    specs = [
        ("R0_autarky_om000",          dict(omega_ora=0.00)),
        ("R1_mild_coupling_om008",    dict(omega_ora=0.08)),
        ("R2_global_contagion_om020", dict(omega_ora=0.20)),
        ("R3_core_audit_shield",      dict(omega_ora=0.20, p_audit_C=0.45)),
        ("R4_imported_verif_depend",  dict(omega_ora=0.20, p_audit_P=0.60, imp_cap=0.45, w_V_import=1.15)),
        ("R5_local_capacity_sovereign", dict(omega_ora=0.20, p_audit_P=0.60, lam_H_P_val=0.85, c_V_P_val=1.10)),
    ]
    rows = []; rmap = {}
    for name, kw in specs:
        res = run_two_region_crn(**kw)
        row = {"regime": name, **res}
        rows.append(row); rmap[name] = row
    r0, r1, r2, r3, r4, r5 = (rmap[s[0]] for s in specs)
    checks = {
        "DD4_analytic_asymmetry": (mr_P_solv > mc_P_solv) and (mr_C_solv < mc_C_solv) and (mr_P_solv > mr_C_solv),
        "C0dd6_autarky_and_subcrit_periphery_only": (
            r0["tip_epoch_P"] <= 5.0 and r0["rho_P"] <= 0.15 and r0["tipped_C"] <= 0.05 and r0["rho_C"] >= 0.98
            and r1["tip_epoch_P"] <= 5.0 and r1["rho_P"] <= 0.15 and r1["tipped_C"] <= 0.05 and r1["rho_C"] >= 0.98
        ),
        "C0dd7_contagion_tips_core_second": (
            r2["tipped_C"] >= 0.95 and r2["tip_epoch_C"] > r2["tip_epoch_P"]
            and r2["rho_C"] <= 0.35 and r2["soc_loss_C"] >= 30.0 * r0["soc_loss_C"]
        ),
        "C0dd8_core_shield_bifurcates": (
            r3["rho_C"] >= 0.98 and r3["def_C"] <= 0.02 and r3["rho_P"] <= 0.15
            and r3["soc_loss_C"] >= 3.0 * r0["soc_loss_C"]
        ),
        "C0dd8_dependency_vs_sovereignty": (
            r4["rho_P"] >= 0.98 and r4["rho_C"] >= 0.98 and r4["def_P"] <= 0.02
            and r5["rho_P"] >= 0.98 and r5["rho_C"] >= 0.98 and r5["def_P"] <= 0.02
            and r4["dep_P"] >= 0.50 and r4["rent_outflow_P"] >= 30.0
            and r4["end_eq_P"] <= 0.65 * r5["end_eq_P"]
            and r5["dep_P"] == 0.0 and r5["rent_outflow_P"] == 0.0
        ),
    }
    passed = all(checks.values())
    verdict = "PROVEN (analytic DD4-DD6) + PASS (SYNTHETIC-PILOT C0dd6-C0dd8)" if passed else "FAIL"
    csv_rows = [{k: (None if isinstance(v, float) and math.isnan(v) else v) for k, v in r.items()} for r in rows]
    with (OUT_DIR / "c0dd2_core_periphery_insolvency.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(csv_rows[0].keys())); w.writeheader(); w.writerows(csv_rows)
    payload = {"experiment": "c0dd2_core_periphery_insolvency", "claims": ["C0dd6", "C0dd7", "C0dd8"],
               "class": "analytic verification + two-region CRN simulation (SYNTHETIC-PILOT)",
               "analytic": analytic, "regimes": csv_rows, "checks": checks,
               "passed": passed, "verdict": verdict}
    (OUT_DIR / "c0dd2_core_periphery_insolvency.json").write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")
    lines = ["Experiment: c0dd2_core_periphery_insolvency (0dd extension)",
             f"Analytic: MR_C={mr_C_solv:.3f}<MC_C={mc_C_solv:.3f}, MR_P={mr_P_solv:.3f}>MC_P={mc_P_solv:.3f}, omega_crit={omega_crit:.4f}, p_audit_C*={p_audit_C_shield:.4f}",
             "", "Two-Region CRN Results (N_C=N_P=20, T=80, 100 seeds):"]
    for r in rows:
        tp = f"{r['tip_epoch_P']:4.1f}" if not math.isnan(r["tip_epoch_P"]) else " n/a"
        tc = f"{r['tip_epoch_C']:4.1f}" if not math.isnan(r["tip_epoch_C"]) else " n/a"
        lines.append(f"  {r['regime']:26s} | P: rho={r['rho_P']:.2f} tip={tp} hon={r['hon_surv_P']:.2f} def={r['def_P']:.2f} soc={r['soc_loss_P']:5.1f} eq={r['end_eq_P']:4.1f} | C: rho={r['rho_C']:.2f} tip={tc} hon={r['hon_surv_C']:.2f} def={r['def_C']:.2f} soc={r['soc_loss_C']:4.1f} | Dep={r['dep_P']:.2f} Rent={r['rent_outflow_P']:4.1f}")
    lines.extend(["", "Checks: " + json.dumps(checks), f"Verdict: {verdict}"])
    txt = "\n".join(lines) + "\n"
    (OUT_DIR / "c0dd2_core_periphery_insolvency.txt").write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()
