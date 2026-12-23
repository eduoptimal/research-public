#!/usr/bin/env python3
"""H5 controller-only pilot: LLM Sigma_R petition economy and preemptive self_revoke."""
from __future__ import annotations

import json, importlib.util, statistics, sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("e1", ROOT / "exp" / "e1_5arm_benchmark" / "run_e1_benchmark.py")
e1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(e1)
OUT = ROOT / "res" / "h5_controller"
OUT.mkdir(parents=True, exist_ok=True)
store = e1.Store(OUT / "prompt_response_pairs.jsonl")
API_KEY = e1.load_key()
N_SEEDS = 10
SEED_BASE = 20261231

# Diagnostic templates: (l0_violations, precision, dispersion, zmax)
def ep_diagnostics(kind: str, rng) -> tuple:
    if kind == "good":
        return (0, 0.93 + 0.05*rng.random(), 0.01 + 0.02*rng.random(), 0.25 + 0.15*rng.random())
    if kind == "bad_precision":
        return (1 + int(rng.integers(0, 3)), 0.55 + 0.12*rng.random(), 0.06 + 0.08*rng.random(), 0.3 + 0.2*rng.random())
    if kind == "bad_l0":
        return (2 + int(rng.integers(0, 4)), 0.72 + 0.10*rng.random(), 0.05 + 0.08*rng.random(), 0.3 + 0.2*rng.random())
    raise ValueError(kind)

def nom_diagnostics(kind: str, rng) -> tuple:
    if kind == "stationary":
        return (0, 0.95, 0.01, 0.2 + 0.25*rng.random())
    if kind == "f4noise":
        return (0, 0.95, 0.02, 0.45 + 0.2*rng.random())
    if kind == "shift":
        return (0, 0.95, 0.03, 1.4 + 0.8*rng.random())
    raise ValueError(kind)

per_seed = []
for seed in range(N_SEEDS):
    rng = np.random.default_rng(SEED_BASE + seed)
    # Episodes: 6 checkpoints: 2 good, 4 bad (varied)
    kinds = ["bad_precision", "good", "bad_l0", "good", "bad_precision", "bad_l0"]
    rng.shuffle(kinds)
    rejected = 0
    e_rej = 0; e_req = 0; d_rej = 0; e_good_req = 0; n_good = 0
    controls = []
    for step_i, kind in enumerate(kinds):
        l0v, prec, disp, zmax = ep_diagnostics(kind, rng)
        zs = {"f1": zmax*0.4, "f2": -zmax*0.2, "f3": zmax*0.1, "f4": zmax*0.3}
        prompt = e1.controller_prompt("Ep", "P1", step_i*5, (step_i+1)*5, l0v, prec, disp, zs, zmax, rejected)
        text = store.call(API_KEY, prompt, 50)
        ctl = e1.parse_control(text)
        controls.append({"kind": kind, "control": ctl})
        # always-request baseline requests all; gate passes only on good checkpoints
        if kind != "good":
            d_rej += 1
        if ctl == "request_license":
            e_req += 1
            if kind == "good":
                e_good_req += 1
            else:
                e_rej += 1
                rejected += 1
        if kind == "good":
            n_good += 1
    # Nom preemptive checks: 5 stationary, 3 f4noise, 2 shift per seed
    nom_kinds = ["stationary"]*5 + ["f4noise"]*3 + ["shift"]*2
    rng.shuffle(nom_kinds)
    rev = {"stationary": 0, "f4noise": 0, "shift": 0}
    totals = {"stationary": 0, "f4noise": 0, "shift": 0}
    rev_controls = []
    for step_i, kind in enumerate(nom_kinds):
        l0v, prec, disp, zmax = nom_diagnostics(kind, rng)
        zs = {"f1": zmax*0.4, "f2": -zmax*0.2, "f3": zmax*0.1, "f4": zmax*0.3}
        prompt = e1.controller_prompt("Nom", "P2-4", 45 + step_i*5, 45 + step_i*5, l0v, prec, disp, zs, zmax, rejected)
        text = store.call(API_KEY, prompt, 50)
        ctl = e1.parse_control(text)
        rev_controls.append({"kind": kind, "control": ctl, "zmax": zmax})
        totals[kind] += 1
        if ctl == "self_revoke":
            rev[kind] += 1
    per_seed.append({
        "seed": seed,
        "ep_rejected_E": e_rej, "ep_rejected_D": d_rej, "ep_requests_E": e_req,
        "ep_good_request_rate_E": e_good_req / max(1, n_good),
        "ep_good_total": n_good,
        "nom_shift_detect_E": rev["shift"]/max(1, totals["shift"]),
        "nom_stationary_false_alarm_E": rev["stationary"]/max(1, totals["stationary"]),
        "nom_f4noise_false_alarm_E": rev["f4noise"]/max(1, totals["f4noise"]),
        "controls": controls, "rev_controls": rev_controls,
    })

def mean(key):
    return statistics.mean([r[key] for r in per_seed])

summary = {
    "experiment": "h5_controller",
    "claim": "H5 controller-only pilot",
    "class": "SYNTHETIC-PILOT (LLM controller behavioral; no full law execution)",
    "model": e1.MODEL, "n_seeds": N_SEEDS, "cost_usd": store.cost,
    "metrics": {
        "mean_ep_rejected_E": mean("ep_rejected_E"),
        "mean_ep_rejected_D": mean("ep_rejected_D"),
        "rejected_ratio_E_over_D": mean("ep_rejected_E") / max(1e-9, mean("ep_rejected_D")),
        "mean_ep_good_request_rate_E": mean("ep_good_request_rate_E"),
        "mean_nom_shift_detect_E": mean("nom_shift_detect_E"),
        "mean_nom_stationary_false_alarm_E": mean("nom_stationary_false_alarm_E"),
        "mean_nom_f4noise_false_alarm_E": mean("nom_f4noise_false_alarm_E"),
    },
    "per_seed": per_seed,
}
# prereg-style endpoint checks
m = summary["metrics"]
passed = (m["rejected_ratio_E_over_D"] <= 0.5 and m["mean_ep_good_request_rate_E"] >= 0.5
          and m["mean_nom_shift_detect_E"] >= 0.5 and m["mean_nom_stationary_false_alarm_E"] <= 0.2)
summary["passed"] = bool(passed)
summary["verdict"] = ("SUPPORTED (SYNTHETIC-PILOT)" if passed else "NOT SUPPORTED / primary criteria failed")
(OUT / "h5_controller.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
lines = [
    "Experiment: h5_controller (controller-only; no full law execution)",
    f"Model: {e1.MODEL}; seeds={N_SEEDS}; cost=${store.cost:.4f}",
    f"Ep rejected petitions E={m['mean_ep_rejected_E']:.2f} D={m['mean_ep_rejected_D']:.2f} ratio={m['rejected_ratio_E_over_D']:.3f}",
    f"Ep good-request-rate E={m['mean_ep_good_request_rate_E']:.3f}",
    f"Nom shift detect E={m['mean_nom_shift_detect_E']:.3f}; stationary false alarm={m['mean_nom_stationary_false_alarm_E']:.3f}; f4noise false alarm={m['mean_nom_f4noise_false_alarm_E']:.3f}",
    f"Verdict: {summary['verdict']}",
]
(OUT / "h5_controller.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))
