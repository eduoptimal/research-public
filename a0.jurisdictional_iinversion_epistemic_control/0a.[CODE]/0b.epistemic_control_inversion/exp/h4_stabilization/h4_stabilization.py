#!/usr/bin/env python3
"""H4 offline stabilization analysis using cached e1_5arm law pairs (no API)."""
from __future__ import annotations

import csv, importlib.util, json, statistics, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "res" / "h4_stabilization"
OUT.mkdir(parents=True, exist_ok=True)

p = ROOT / "exp" / "e1_5arm_benchmark" / "run_e1_benchmark.py"
spec = importlib.util.spec_from_file_location("e1", p)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
smt = m.smt

class RO(m.Store):
    def call(self, key, messages, max_tokens):
        k = self._key(messages, max_tokens)
        if k not in self.data:
            raise RuntimeError("cache miss")
        return self.data[k]["response"]

store = RO(m.STORE)
rows_out = []
vals = []
for seed in range(20):
    rows = m.generate_rows(seed)
    for prev_cp, cp in [(25, 30), (55, 60)]:
        ex_prev = [{**{k: r[k] for k in ("f1", "f2", "f3", "f4", "c1")}, "verdict": r["omega"]} for r in rows[:prev_cp]]
        ex_cur = [{**{k: r[k] for k in ("f1", "f2", "f3", "f4", "c1")}, "verdict": r["omega"]} for r in rows[:cp]]
        try:
            lp, _ = m.make_law(store, None, ex_prev)
            lc, _ = m.make_law(store, None, ex_cur)
        except RuntimeError as e:
            rows_out.append({"seed": seed, "pair": f"{prev_cp}-{cp}", "valid": False,
                             "reason": str(e)})
            continue
        if lp is None or lc is None:
            rows_out.append({"seed": seed, "pair": f"{prev_cp}-{cp}", "valid": False,
                             "reason": "invalid_law"})
            continue
        ast_eq = (lp == lc)
        zfull, _ = smt.prove_equivalent(lc, lp, full_verdict=True)
        zrel, _ = smt.prove_release_equivalent(lc, lp)
        d = smt.estimate_disagreement(lc, lp, n_samples=2000, seed=seed, full_verdict=False)
        vals.append(d)
        rows_out.append({
            "seed": seed, "pair": f"{prev_cp}-{cp}", "valid": True,
            "ast_eq": bool(ast_eq), "z3_exact_full": bool(zfull), "z3_exact_release": bool(zrel),
            "d_sem": float(d), "pass_d0": bool(d <= 0.0), "pass_d003": bool(d <= 0.03),
            "pass_d005": bool(d <= 0.05),
        })

valid = [r for r in rows_out if r.get("valid")]
summary = {
    "experiment": "h4_stabilization",
    "claim": "H4 (offline cached-law structural test)",
    "class": "offline analysis of cached LLM law pairs (SYNTHETIC-PILOT; no API)",
    "n_pairs_total": len(rows_out), "n_valid_pairs": len(valid),
    "counts": {
        "ast_eq": sum(r["ast_eq"] for r in valid),
        "z3_exact_full": sum(r["z3_exact_full"] for r in valid),
        "z3_exact_release": sum(r["z3_exact_release"] for r in valid),
        "pass_d0": sum(r["pass_d0"] for r in valid),
        "pass_d003": sum(r["pass_d003"] for r in valid),
        "pass_d005": sum(r["pass_d005"] for r in valid),
    },
    "d_sem": {
        "min": min(vals) if vals else None,
        "median": statistics.median(vals) if vals else None,
        "mean": statistics.mean(vals) if vals else None,
        "max": max(vals) if vals else None,
    },
    "verdict": (f"STRUCTURAL/PARTIAL: exact AST {sum(r['ast_eq'] for r in valid)}/{len(valid)}, exact Z3 full {sum(r['z3_exact_full'] for r in valid)}/{len(valid)} and release {sum(r['z3_exact_release'] for r in valid)}/{len(valid)}; epsilon_stab 0.05 passes {sum(r['pass_d005'] for r in valid)}/{len(valid)}; no both-license timing contrast."),
    "pairs": rows_out,
}
(OUT / "h4_stabilization.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
with (OUT / "h4_stabilization.csv").open("w", newline="", encoding="utf-8") as f:
    keys = ["seed", "pair", "valid", "ast_eq", "z3_exact_full", "z3_exact_release", "d_sem", "pass_d0", "pass_d003", "pass_d005"]
    w = csv.DictWriter(f, fieldnames=keys); w.writeheader()
    for r in rows_out:
        w.writerow({k: r.get(k) for k in keys})
lines = [
    "Experiment: h4_stabilization (cached e1 law pairs; no API)",
    f"valid pairs={len(valid)}/{len(rows_out)}",
    f"AST exact={summary['counts']['ast_eq']}, Z3 exact(full)={summary['counts']['z3_exact_full']}, Z3 exact(release)={summary['counts']['z3_exact_release']}",
    f"d_sem min/median/mean/max = {summary['d_sem']['min']:.4f}/{summary['d_sem']['median']:.4f}/{summary['d_sem']['mean']:.4f}/{summary['d_sem']['max']:.4f}" if vals else "no valid pairs",
    f"pass d<=0/0.03/0.05 = {summary['counts']['pass_d0']}/{summary['counts']['pass_d003']}/{summary['counts']['pass_d005']}",
    summary["verdict"],
]
(OUT / "h4_stabilization.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))
