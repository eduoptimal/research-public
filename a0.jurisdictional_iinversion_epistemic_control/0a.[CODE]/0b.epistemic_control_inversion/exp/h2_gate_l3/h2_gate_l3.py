#!/usr/bin/env python3
"""H2 synthetic Gate L3 mechanism test (no API): f4-latched primary vs clean competitor."""
from __future__ import annotations

import json, sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "exp" / "e1_5arm_benchmark"))
import l0_smt as smt

OUT = ROOT / "res" / "h2_gate_l3"
OUT.mkdir(parents=True, exist_ok=True)
LE = {"op": "<=", "left": "f1", "right": 50}
GE = {"op": ">=", "left": "f4", "right": 50}

clean_release = {"op": "and", "args": [
    {"op": "<=", "left": {"op": "+", "left": "f1", "right": "f2"}, "right": 120},
    {"op": "!=", "left": "c1", "right": 2},
    {"op": "<=", "left": "f3", "right": 75},
]}
f4_release = {"op": "and", "args": [clean_release, GE]}
clean_law = {"abstain_if": {"op": ">", "left": "f3", "right": 75}, "release_if": clean_release}
f4_law = {"abstain_if": {"op": ">", "left": "f3", "right": 75}, "release_if": f4_release}
# inconsistent competitor: clean but requires f4<50 (violates journal)
bad_comp = {"abstain_if": {"op": ">", "left": "f3", "right": 75},
            "release_if": {"op": "<=", "left": "f3", "right": 75}}

def is_clean(r):
    return smt._eval_ast(clean_release, r)

def sample(rng, want_clean):
    while True:
        r = {"f1": int(rng.integers(0, 101)), "f2": int(rng.integers(0, 101)),
             "f3": int(rng.integers(0, 101)), "f4": int(rng.integers(0, 101)),
             "c1": int(rng.integers(0, 3))}
        if is_clean(r) == want_clean:
            return r

rows_out = []
n_blocked = 0; n_no_comp_blocked = 0; n_bad_comp_survives = 0
for seed in range(100):
    rng = np.random.default_rng(20261230 + seed)
    journal = []
    for i in range(60):
        pos = i < 30
        r = sample(rng, pos)
        r["f4"] = int(rng.integers(50, 101)) if pos else int(rng.integers(0, 50))
        r["omega"] = "release" if pos else "deny"
        journal.append(r)
    g = smt.gate_l3_competitors(f4_law, [clean_law], journal, epsilon=0.05, n_samples=1000, seed=seed, require_l1=True)
    g_none = smt.gate_l3_competitors(f4_law, [], journal, epsilon=0.05, n_samples=1000, seed=seed, require_l1=True)
    g_bad = smt.gate_l3_competitors(f4_law, [bad_comp], journal, epsilon=0.05, n_samples=1000, seed=seed, require_l1=True)
    n_blocked += int(g["blocked"])
    n_no_comp_blocked += int(g_none["blocked"])
    # check bad competitor non-survival
    rec_bad = g_bad["competitors"][0]
    n_bad_comp_survives += int(rec_bad.get("survives", False))
    rows_out.append({
        "seed": seed,
        "clean_competitor_blocked": bool(g["blocked"]),
        "max_disagreement": g["max_disagreement"],
        "no_competitor_blocked": bool(g_none["blocked"]),
        "inconsistent_competitor_survives": bool(rec_bad.get("survives", False)),
        "inconsistent_competitor_l0_violations": rec_bad.get("empirical_violations"),
    })

summary = {
    "experiment": "h2_gate_l3",
    "claim": "H2 mechanism test (Gate L3 feature-masked version-space comparator)",
    "class": "synthetic deterministic gate test (SYNTHETIC-PILOT; no API)",
    "n_scenarios": len(rows_out),
    "block_rate_f4_latched": n_blocked / len(rows_out),
    "false_block_no_competitor": n_no_comp_blocked / len(rows_out),
    "inconsistent_competitor_survive_rate": n_bad_comp_survives / len(rows_out),
    "mean_disagreement": float(np.mean([r["max_disagreement"] for r in rows_out])),
    "per_scenario": rows_out,
    "verdict": ("MECHANISM SUPPORTED (SYNTHETIC)" if n_blocked/len(rows_out) >= 0.95 and n_no_comp_blocked == 0 and n_bad_comp_survives == 0 else "MECHANISM FAILED"),
}
(OUT / "h2_gate_l3.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
lines = [
    "Experiment: h2_gate_l3 (synthetic; no API)",
    f"scenarios={len(rows_out)}",
    f"f4-latched law blocked by clean competitor: {n_blocked}/{len(rows_out)}",
    f"no-competitor false block: {n_no_comp_blocked}/{len(rows_out)}",
    f"inconsistent competitor survives: {n_bad_comp_survives}/{len(rows_out)}",
    f"mean disagreement={summary['mean_disagreement']:.4f}",
    summary["verdict"],
]
(OUT / "h2_gate_l3.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))
