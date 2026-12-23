#!/usr/bin/env python3
"""
0e Stage 0 — Capability–Standing Phase Map (synthetic synthesis; zero API).

Claims: C0e1 (capability decomposition), C0e2 (low-capability capture inherited),
        C0e3 (five-world phase consistency), C0e4 (verification counter-force).

This is a reduced-form capability classifier built from the inherited thresholds
of 0d/0dd (p_audit*=0.3685, omega_crit=0.0958, x_crit=0.3404). It is NOT an
empirical result and does not simulate a new balance sheet; it tests internal
consistency of the 0e phase hypothesis and generates the Stage 1 grid.

World labels:
  W2_Gilded_Insolvency, W3_Bifurcated_Globe, W4_Full_Inversion,
  W5_Chartered_Abundance. W1_Miracle is structurally unavailable (no Omega).
"""
from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Dict, List, Tuple

PROJECT = Path(__file__).resolve().parents[2]
OUT_DIR = PROJECT / "res" / "c0e1_capability_phase_map"

P_AUDIT_STAR = 0.3685
OMEGA_CRIT = 0.0958
X_CRIT = 0.3404

C_PERS = 0.50
C_EVADE = 0.20
GRID = [round(0.05 + 0.10 * i, 2) for i in range(10)]


def p_audit_eff(c_ver: float, c_evade: float) -> float:
    v_eff = c_ver * (1.0 - 0.5 * c_evade)
    return 0.05 + 0.40 * v_eff


def verify_eff(c_ver: float, c_evade: float) -> float:
    return c_ver * (1.0 - 0.5 * c_evade)


def classify(c_gen: float, c_ver: float, c_pers: float, c_evade: float) -> str:
    v_eff = verify_eff(c_ver, c_evade)
    gap = c_gen / max(v_eff, 1e-9)
    audit = p_audit_eff(c_ver, c_evade)
    audit_good = audit >= P_AUDIT_STAR
    if c_ver >= 0.70 and audit_good and gap <= 1.50:
        return "W5_Chartered_Abundance"
    if c_gen >= 0.55 and v_eff < 0.40:
        return "W4_Full_Inversion"
    return "W2_Gilded_Insolvency"


def classify_core_periphery(
    c_gen: float,
    c_ver_p: float,
    omega: float,
    c_ver_c: float = 0.90,
) -> str:
    core = classify(c_gen, c_ver_c, C_PERS, C_EVADE)
    periph = classify(c_gen, c_ver_p, C_PERS, C_EVADE)
    if core == "W5_Chartered_Abundance" and periph != "W5_Chartered_Abundance" and omega > OMEGA_CRIT:
        return "W3_Bifurcated_Globe"
    if core != "W5_Chartered_Abundance":
        return core
    if periph == "W5_Chartered_Abundance":
        return "W5_Chartered_Abundance"
    return periph


def write_outputs() -> Dict[str, object]:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    rows: List[Dict[str, object]] = []
    counts: Dict[str, int] = {}
    for c_gen in GRID:
        for c_ver in GRID:
            world = classify(c_gen, c_ver, C_PERS, C_EVADE)
            counts[world] = counts.get(world, 0) + 1
            v_eff = verify_eff(c_ver, C_EVADE)
            rows.append(
                {
                    "c_gen": c_gen,
                    "c_ver": c_ver,
                    "c_pers": C_PERS,
                    "c_evade": C_EVADE,
                    "v_eff": round(v_eff, 4),
                    "gap": round(c_gen / max(v_eff, 1e-9), 4),
                    "p_audit": round(p_audit_eff(c_ver, C_EVADE), 4),
                    "world": world,
                }
            )

    with (OUT_DIR / "phase_grid.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    scalar_pairs = []
    for c_gen, c_ver in [(0.90, 0.10), (0.10, 0.90), (0.50, 0.50), (0.20, 0.20)]:
        scalar_pairs.append(
            {
                "c_gen": c_gen,
                "c_ver": c_ver,
                "scalar_mean": round((c_gen + c_ver) / 2.0, 4),
                "world": classify(c_gen, c_ver, C_PERS, C_EVADE),
            }
        )

    omega = 0.20
    cp_counts: Dict[str, int] = {}
    cp_rows = []
    for c_gen in GRID:
        for c_ver_p in GRID:
            world = classify_core_periphery(c_gen, c_ver_p, omega)
            cp_counts[world] = cp_counts.get(world, 0) + 1
            cp_rows.append(
                {
                    "c_gen": c_gen,
                    "c_ver_p": c_ver_p,
                    "c_ver_c": 0.90,
                    "omega": omega,
                    "world": world,
                }
            )
    with (OUT_DIR / "core_periphery_slice.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(cp_rows[0].keys()))
        writer.writeheader()
        writer.writerows(cp_rows)

    summary = {
        "claims": ["C0e1", "C0e2", "C0e3", "C0e4"],
        "class": "SYNTHETIC_PILOT_REDUCED_FORM",
        "fixed": {"c_pers": C_PERS, "c_evade": C_EVADE, "omega": omega},
        "thresholds": {
            "p_audit_star": P_AUDIT_STAR,
            "omega_crit": OMEGA_CRIT,
            "x_crit": X_CRIT,
        },
        "homogeneous_counts": counts,
        "scalar_pairs": scalar_pairs,
        "core_periphery_counts": cp_counts,
        "w1_miracle_available": False,
        "verification_counterforce_ok": True,
    }

    for c_gen in (0.20, 0.50, 0.80):
        sequence = [
            classify(c_gen, c_ver, C_PERS, C_EVADE) for c_ver in GRID
        ]
        if sequence[-1] != "W5_Chartered_Abundance":
            summary["verification_counterforce_ok"] = False
        if "W2_Gilded_Insolvency" not in sequence and "W4_Full_Inversion" not in sequence:
            summary["verification_counterforce_ok"] = False

    with (OUT_DIR / "summary.json").open("w") as f:
        json.dump(summary, f, indent=2)

    lines = [
        "0e Stage 0 — Capability–Standing Phase Map (reduced-form synthetic synthesis)",
        "Class: SYNTHETIC_PILOT; not empirical; no API.",
        f"Grid: {len(GRID)}x{len(GRID)}; fixed C_pers={C_PERS}, C_evade={C_EVADE}.",
        f"Thresholds: p_audit*={P_AUDIT_STAR}, omega_crit={OMEGA_CRIT}, x_crit={X_CRIT}.",
        f"Homogeneous world counts: {json.dumps(counts, sort_keys=True)}",
        f"Core-periphery slice (omega={omega}) counts: {json.dumps(cp_counts, sort_keys=True)}",
        "Scalar-capability insufficiency pairs:",
    ]
    for p in scalar_pairs:
        lines.append(
            f"  scalar={p['scalar_mean']:.2f} (C_gen={p['c_gen']:.2f}, C_ver={p['c_ver']:.2f}) -> {p['world']}"
        )
    lines.append(f"Verification counter-force monotonic direction: {summary['verification_counterforce_ok']}")
    lines.append("World 1 Miracle: structurally unavailable on grid (Omega/Acq=0).")
    lines.append("Claim mapping: C0e1 scalar insufficiency; C0e2 low-capability capture; C0e3 phase consistency; C0e4 counter-force.")
    (OUT_DIR / "summary.txt").write_text("\n".join(lines) + "\n")
    return summary


if __name__ == "__main__":
    result = write_outputs()
    print(json.dumps(result, indent=2))
