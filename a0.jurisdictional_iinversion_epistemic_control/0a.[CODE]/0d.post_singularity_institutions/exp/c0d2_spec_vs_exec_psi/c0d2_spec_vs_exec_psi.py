#!/usr/bin/env python3
"""C0d3: execution-layer vs specification-layer PSI concealment (synthetic; no API)."""
from __future__ import annotations
import json, statistics
from pathlib import Path
import numpy as np
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "res" / "c0d2_spec_vs_exec_psi"
OUT.mkdir(parents=True, exist_ok=True)
SEED = 20261222
N_SIM = 2000

rng = np.random.default_rng(SEED)
rows = []
for name, q_surf in [("Execution-layer PSI (Tier 2)", 0.20),
                     ("Specification-layer PSI (Tier 3/4 gap)", 0.03)]:
    det_times = rng.geometric(q_surf, size=N_SIM)
    rows.append({
        "topology": name,
        "q_surface": q_surf,
        "n_sim": N_SIM,
        "mean_detection_lag_epochs": float(np.mean(det_times)),
        "median_detection_lag_epochs": float(np.median(det_times)),
        "p95_hidden_liability": float(np.quantile(det_times, 0.95)),
    })

# Coupled C0d3 -> C0d1/D1: lower surfacing rate discounts effective private liability
# dL_priv_eff = q_surf * L_scale; same verification cost dc for both topologies.
P = dict(gamma=0.50, p0=0.50, kappa=2.0, c_pen=4.0)
L_SCALE = 4.0

def du_coupled(x, dc, q_surf, p_audit=0.0):
    p_det = max(p_audit, P["p0"] * ((1.0 - x) ** P["kappa"]))
    return dc + P["gamma"] * x - p_det * P["c_pen"] - q_surf * L_SCALE

def coupled_regime(dc, q_surf, p_audit=0.0):
    u0 = du_coupled(0.0, dc, q_surf, p_audit)
    u1 = du_coupled(1.0, dc, q_surf, p_audit)
    if u1 < 0:
        return "CONTAINED", None
    if u0 > 0:
        return "DOMINANT_SURRENDER", 0.0
    xc = float(brentq(lambda x: du_coupled(x, dc, q_surf, p_audit), 0.0, 1.0))
    return "TIPPING_STAG_HUNT", xc

coupling = {}
for dc in [1.50, 2.50]:
    reg_e, xc_e = coupled_regime(dc, 0.20)
    reg_s, xc_s = coupled_regime(dc, 0.03)
    coupling[f"dc_{dc:.2f}"] = {
        "exec_regime": reg_e, "exec_x_crit": xc_e,
        "spec_regime": reg_s, "spec_x_crit": xc_s,
        "L_scale": L_SCALE,
    }

checks = {
    "spec_lag_gt_exec": rows[1]["mean_detection_lag_epochs"] > rows[0]["mean_detection_lag_epochs"],
    "spec_p95_liability_gt_exec": rows[1]["p95_hidden_liability"] > rows[0]["p95_hidden_liability"],
    "coupled_dc150_spec_xcrit_lt_exec": (
        coupling["dc_1.50"]["spec_x_crit"] is not None
        and coupling["dc_1.50"]["exec_x_crit"] is not None
        and coupling["dc_1.50"]["spec_x_crit"] < coupling["dc_1.50"]["exec_x_crit"]
    ),
    "coupled_dc250_spec_dominant_exec_stag": (
        coupling["dc_2.50"]["spec_regime"] == "DOMINANT_SURRENDER"
        and coupling["dc_2.50"]["exec_regime"] == "TIPPING_STAG_HUNT"
    ),
}
summary = {
    "experiment": "c0d2_spec_vs_exec_psi",
    "claim": "C0d3",
    "class": "parametric concealment witness + coupled D1 threshold (no API)",
    "seed": SEED, "n_sim": N_SIM, "rows": rows,
    "coupled_tipping": coupling,
    "checks": checks, "passed": all(checks.values()),
    "verdict": "PASS (SYNTHETIC-PILOT)" if all(checks.values()) else "FAIL",
}
(OUT / "c0d2_spec_vs_exec_psi.json").write_text(json.dumps(summary, indent=2, sort_keys=True), encoding="utf-8")
lines = [
    "Experiment: c0d2_spec_vs_exec_psi (synthetic; no API)",
    f"seed={SEED}; n_sim={N_SIM}",
]
for r in rows:
    lines.append(
        f"  {r['topology']}: mean_det_lag={r['mean_detection_lag_epochs']:.2f}, "
        f"median={r['median_detection_lag_epochs']:.1f}, p95_hidden_liability={r['p95_hidden_liability']:.1f}"
    )
for dc_key, c in coupling.items():
    lines.append(f"coupled {dc_key}: exec={c['exec_regime']} x_crit={c['exec_x_crit']} | spec={c['spec_regime']} x_crit={c['spec_x_crit']}")
lines.append("checks: " + json.dumps(checks))
lines.append(f"Verdict: {summary['verdict']}")
(OUT / "c0d2_spec_vs_exec_psi.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))
