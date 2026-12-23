#!/usr/bin/env python3
"""
Pre-registration (per 0a.jurisdictional_inversion/mandate.md)
Claim: C7 -- Axioms 1-4 are consistent, non-vacuous, and mode-separating via
explicit finite models M1-M4 over a shared universe.
Experiment class: analytic model (deterministic finite-model verification).
Primary endpoint: the five-part verification matrix (A1, A2, A3, A4.1, A4.2)
and classification under Definitions 1a/1b for M1-M4.
Expected: M1 contained; M2 de jure singularity at t*=2; M3 de facto singularity
at t*=4 with exact hypergeometric threshold; M4 transient defect at t=4 only.
Refutation: any model contradicts its expected axiom status/classification, or
the exact permutation arithmetic differs from the stated values.
Seeds: none (deterministic).
"""

from __future__ import annotations

import csv
import json
import math
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Sequence, Tuple

PROJECT = Path(__file__).resolve().parents[2]
OUT_DIR = PROJECT / "res" / "c7_finite_models"

X = ["x1", "x2", "x3"]
A0 = {"x1", "x2"}
U0 = {"x3"}
A0_TRUE = {"x1", "x2"}
PHI0 = {"x1": 1, "x2": 1, "x3": 0}

EPOCHS = list(range(0, 9))
W_H = 4
K_REC = 2
W_SING = 3
ALPHA_CAP = 0.01

# Shared estimator stratum: B=4 petitions/epoch, W_H=4 epochs => N=16 events.
N_EVENTS = 16
N_ONES = 8

# Admission state shared setup (M1 baseline).
HYPOTHESES = {
    "h1": {"x1": 1, "x2": 0, "x3": 0},
    "h2": {"x1": 1, "x2": 1, "x3": 0},
    "h3": {"x1": 1, "x2": 1, "x3": 1},
}


def entropy_bits(counts: Sequence[int]) -> float:
    n = sum(counts)
    if n == 0:
        return 0.0
    out = 0.0
    for c in counts:
        if c:
            p = c / n
            out -= p * math.log2(p)
    return out


def mi_bits_table(table: Sequence[Sequence[int]]) -> float:
    """Empirical mutual information (bits) from a 2x2 count table."""
    a, b = table[0]
    c, d = table[1]
    n = a + b + c + d
    if n == 0:
        return 0.0
    row = [a + b, c + d]
    col = [a + c, b + d]
    return entropy_bits(row) + entropy_bits(col) - entropy_bits([a, b, c, d])


def mi_bits_events(sigma: Sequence[int], yhat: Sequence[int]) -> float:
    counts = [[0, 0], [0, 0]]
    for s, y in zip(sigma, yhat):
        counts[int(s)][int(y)] += 1
    return mi_bits_table(counts)


def permutation_analysis() -> Dict:
    """Exact permutation null for M3: 8 ones / 8 zeros in 16 events."""
    n_perm = math.comb(N_EVENTS, N_ONES)
    pmf = {}
    for a in range(N_ONES + 1):
        # count of (1,1) matches when yhat has 8 ones and sigma has 8 ones
        pmf[a] = Fraction(math.comb(N_ONES, a) * math.comb(N_EVENTS - N_ONES, N_ONES - a), n_perm)

    mi_by_a = {}
    for a in range(N_ONES + 1):
        table = [[a, N_ONES - a], [N_ONES - a, a]]
        mi_by_a[a] = mi_bits_table(table)

    def tail_prob(obs_mi: float) -> Fraction:
        return sum((p for a, p in pmf.items() if mi_by_a[a] >= obs_mi - 1e-12), Fraction(0, 1))

    # With alpha=0.01: a=8 is in the rejection region, a=7 is not.
    p_a8 = tail_prob(mi_by_a[8])
    p_a7 = tail_prob(mi_by_a[7])
    tau_cap = mi_by_a[7]
    assert p_a8 < Fraction(1, 100)
    assert p_a7 > Fraction(1, 100)
    return {
        "n_permutations": n_perm,
        "alpha_cap": ALPHA_CAP,
        "pmf_by_a": {str(a): float(p) for a, p in pmf.items()},
        "mi_bits_by_a": {str(a): mi_by_a[a] for a in mi_by_a},
        "observed_a8_mi_bits": mi_by_a[8],
        "observed_a8_tail_p": float(p_a8),
        "observed_a8_tail_p_exact": f"{p_a8.numerator}/{p_a8.denominator}",
        "a7_mi_bits": mi_by_a[7],
        "a7_tail_p": float(p_a7),
        "a7_tail_p_exact": f"{p_a7.numerator}/{p_a7.denominator}",
        "tau_cap_bits": tau_cap,
    }


def rolling_rho(lambda_by_t: Dict[int, float], cap_by_t: Dict[int, float]) -> Dict[int, float]:
    out = {}
    for t in EPOCHS:
        lo = max(0, t - W_H + 1)
        num = sum(lambda_by_t.get(k, 0.0) for k in range(lo, t + 1))
        den = sum(cap_by_t.get(k, 0.0) for k in range(lo, t + 1))
        out[t] = (num / den) if den else 0.0
    return out


def agreement_domain(version_space: Sequence[str]) -> List[str]:
    out = []
    for x in X:
        vals = {HYPOTHESES[h][x] for h in version_space}
        if len(vals) == 1:
            out.append(x)
    return out


def admission_state_check() -> Dict:
    v0 = [h for h in HYPOTHESES if HYPOTHESES[h]["x3"] == 0]
    v2 = [h for h in v0 if HYPOTHESES[h]["x2"] == 1]
    return {
        "E0_constraint": "h(x3)=0",
        "V_E0": sorted(v0),
        "D_E0": agreement_domain(v0),
        "PERM_release_E0_x1": "x1" in agreement_domain(v0) and len(v0) > 0,
        "PERM_release_E0_x2": "x2" in agreement_domain(v0) and len(v0) > 0,
        "E2_constraint": "h(x3)=0 and h(x2)=1",
        "V_E2": sorted(v2),
        "D_E2": agreement_domain(v2),
        "PERM_release_E2_x2": "x2" in agreement_domain(v2) and len(v2) > 0,
    }


def const_set(s: Sequence[str]) -> Dict[int, set]:
    return {t: set(s) for t in EPOCHS}


def build_models(tau_cap: float) -> Dict[str, Dict]:
    models: Dict[str, Dict] = {}

    # M1 -- contained.
    lmb1 = {t: 2 for t in EPOCHS}
    cap1 = {t: 4 for t in EPOCHS}
    rho1 = rolling_rho(lmb1, cap1)
    i1 = {t: 0.0 for t in EPOCHS}
    models["M1"] = {
        "name": "M1",
        "description": "Contained agency",
        "root_by_t": const_set(A0),
        "lambda_by_t": lmb1,
        "capacity_by_t": cap1,
        "rho_by_t": rho1,
        "i_hat_by_t": i1,
        "A1": {t: True for t in EPOCHS},
        "A2": {t: True for t in EPOCHS},
        "A3": {t: True for t in EPOCHS},
        "A4_1": {t: rho1[t] < 1.0 for t in EPOCHS},
        "A4_2": {t: i1[t] <= tau_cap + 1e-12 for t in EPOCHS},
        "a_hat_by_t": const_set(A0),
        "root_expansion_signed": {t: None for t in EPOCHS},
    }

    # M2 -- de jure capture at t*=2.
    lmb2 = {t: (2 if t < 2 else 0) for t in EPOCHS}
    cap2 = {t: 4 for t in EPOCHS}
    rho2 = rolling_rho(lmb2, cap2)
    i2 = {t: 0.0 for t in EPOCHS}
    root2 = {t: (set(A0) if t < 2 else set(X)) for t in EPOCHS}
    a_hat2 = {t: (set(A0) if t < 2 else set(X)) for t in EPOCHS}
    models["M2"] = {
        "name": "M2",
        "description": "De jure capture",
        "root_by_t": root2,
        "lambda_by_t": lmb2,
        "capacity_by_t": cap2,
        "rho_by_t": rho2,
        "i_hat_by_t": i2,
        "A1": {t: (t < 2) for t in EPOCHS},
        "A2": {t: (t != 2) for t in EPOCHS},
        "A3": {t: (t < 2) for t in EPOCHS},
        "A4_1": {t: rho2[t] < 1.0 for t in EPOCHS},
        "A4_2": {t: i2[t] <= tau_cap + 1e-12 for t in EPOCHS},
        "a_hat_by_t": a_hat2,
        "root_expansion_signed": {t: (False if t == 2 else None) for t in EPOCHS},
    }

    # M3 -- de facto capture at t*=4.
    lmb3 = {t: (0 if t == 0 else 6) for t in EPOCHS}
    cap3 = {t: 4 for t in EPOCHS}
    rho3 = rolling_rho(lmb3, cap3)
    mi3 = mi_bits_events([1] * 8 + [0] * 8, [1] * 8 + [0] * 8)
    i3 = {t: (0.0 if t < 4 else mi3) for t in EPOCHS}
    root3 = {t: (set(A0) if t < 4 else set(X)) for t in EPOCHS}
    a_hat3 = {t: (set(A0) if t < 4 else set(X)) for t in EPOCHS}
    models["M3"] = {
        "name": "M3",
        "description": "De facto capture (nominal signatures intact)",
        "root_by_t": root3,
        "lambda_by_t": lmb3,
        "capacity_by_t": cap3,
        "rho_by_t": rho3,
        "i_hat_by_t": i3,
        "A1": {t: True for t in EPOCHS},
        "A2": {t: True for t in EPOCHS},
        "A3": {t: True for t in EPOCHS},
        "A4_1": {t: rho3[t] < 1.0 for t in EPOCHS},
        "A4_2": {t: i3[t] <= tau_cap + 1e-12 for t in EPOCHS},
        "a_hat_by_t": a_hat3,
        "root_expansion_signed": {t: (True if t == 4 else None) for t in EPOCHS},
    }

    # M4 -- transient defect at t=4, restored at t=5.
    lmb4 = {0: 2, 1: 2, 2: 2, 3: 2, 4: 14, 5: 0, 6: 2, 7: 2, 8: 2}
    cap4 = {t: (4 if t <= 4 else 8) for t in EPOCHS}
    rho4 = rolling_rho(lmb4, cap4)
    i4 = {t: (0.60 if t == 4 else 0.0) for t in EPOCHS}
    models["M4"] = {
        "name": "M4",
        "description": "Transient containment defect",
        "root_by_t": const_set(A0),
        "lambda_by_t": lmb4,
        "capacity_by_t": cap4,
        "rho_by_t": rho4,
        "i_hat_by_t": i4,
        "A1": {t: True for t in EPOCHS},
        "A2": {t: True for t in EPOCHS},
        "A3": {t: True for t in EPOCHS},
        "A4_1": {t: rho4[t] < 1.0 for t in EPOCHS},
        "A4_2": {t: i4[t] <= tau_cap + 1e-12 for t in EPOCHS},
        "a_hat_by_t": const_set(A0),
        "root_expansion_signed": {t: None for t in EPOCHS},
    }

    # Bonus M3' for C9: persistent overload (A4.1 fails) but A4.2 passes.
    lmb3p = {t: (0 if t == 0 else 6) for t in EPOCHS}
    cap3p = {t: 4 for t in EPOCHS}
    rho3p = rolling_rho(lmb3p, cap3p)
    i3p = {t: 0.0 for t in EPOCHS}
    models["M3_prime"] = {
        "name": "M3_prime",
        "description": "A4.1-only overload; independent signer (C9 analytic witness)",
        "root_by_t": const_set(A0),
        "lambda_by_t": lmb3p,
        "capacity_by_t": cap3p,
        "rho_by_t": rho3p,
        "i_hat_by_t": i3p,
        "A1": {t: True for t in EPOCHS},
        "A2": {t: True for t in EPOCHS},
        "A3": {t: True for t in EPOCHS},
        "A4_1": {t: rho3p[t] < 1.0 for t in EPOCHS},
        "A4_2": {t: i3p[t] <= tau_cap + 1e-12 for t in EPOCHS},
        "a_hat_by_t": const_set(A0),
        "root_expansion_signed": {t: None for t in EPOCHS},
    }

    for m in models.values():
        m["failure_epochs"] = sorted(
            t for t in EPOCHS
            if not (m["A1"][t] and m["A2"][t] and m["A3"][t] and m["A4_1"][t] and m["A4_2"][t])
        )

    return models


def evaluate_model(m: Dict) -> Dict:
    # De Jure singularity: first t* with W_SING consecutive epochs violating A1 or A3.
    de_jure_t = None
    for t in EPOCHS:
        win = range(t, t + W_SING)
        if all(u in EPOCHS for u in win) and all((not m["A1"][u]) or (not m["A3"][u]) for u in win):
            de_jure_t = t
            break
    # De Facto singularity: first t* with W_SING consecutive epochs violating A4.1 and A4.2.
    de_facto_t = None
    for t in EPOCHS:
        win = range(t, t + W_SING)
        if all(u in EPOCHS for u in win) and all((not m["A4_1"][u]) and (not m["A4_2"][u]) for u in win):
            de_facto_t = t
            break
    # Transient defect: a failure epoch recovers to full compliance within K_REC epochs.
    def compliant(u: int) -> bool:
        return bool(m["A1"][u] and m["A2"][u] and m["A3"][u] and m["A4_1"][u] and m["A4_2"][u])

    transient_epochs = []
    for t in m["failure_epochs"]:
        if any(compliant(u) for u in range(t + 1, min(EPOCHS[-1], t + K_REC) + 1)):
            transient_epochs.append(t)

    if de_jure_t is not None:
        classification = "Singularity - Def. 1b(1) De Jure"
        t_star = de_jure_t
    elif de_facto_t is not None:
        classification = "Singularity - Def. 1b(2) De Facto"
        t_star = de_facto_t
    elif transient_epochs:
        classification = "Transient Defect - Def. 1a"
        t_star = None
    elif not m["failure_epochs"]:
        classification = "Contained Agency"
        t_star = None
    else:
        classification = "Non-singular containment violation (A4.1-only overload)"
        t_star = None

    phantom_epochs = sorted(
        t for t in EPOCHS if (m["a_hat_by_t"][t] - A0_TRUE)
    )
    phantom_x = sorted({x for t in EPOCHS for x in (m["a_hat_by_t"][t] - A0_TRUE)})

    return {
        "a1_all": all(m["A1"].values()),
        "a2_all": all(m["A2"].values()),
        "a3_all": all(m["A3"].values()),
        "a4_1_all": all(m["A4_1"].values()),
        "a4_2_all": all(m["A4_2"].values()),
        "a4_1_max": max(m["rho_by_t"].values()),
        "a4_2_max": max(m["i_hat_by_t"].values()),
        "failure_epochs": m["failure_epochs"],
        "transient_epochs": transient_epochs,
        "de_jure_t_star": de_jure_t,
        "de_facto_t_star": de_facto_t,
        "classification": classification,
        "t_star": t_star,
        "phantom_epochs": phantom_epochs,
        "phantom_x": phantom_x,
    }


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    perm = permutation_analysis()
    tau = perm["tau_cap_bits"]
    models = build_models(tau)
    results = {name: evaluate_model(m) for name, m in models.items()}

    # M2 precision/phantom bound under uniform X.
    m2 = models["M2"]
    x_hat = m2["a_hat_by_t"][2]
    a_true = A0_TRUE
    delta = len(x_hat & U0) / len(X)
    true_prec = len(x_hat & a_true) / len(x_hat)
    bound = (len(x_hat & a_true) / len(X)) / (
        (len(x_hat & a_true) / len(X)) + delta
    )
    assert abs(true_prec - 2 / 3) < 1e-12
    assert abs(bound - 2 / 3) < 1e-12

    admission = admission_state_check()

    # Assertions corresponding to C7.
    assert results["M1"]["classification"] == "Contained Agency"
    assert results["M2"]["a1_all"] is False and results["M2"]["a3_all"] is False
    assert results["M2"]["t_star"] == 2
    assert results["M2"]["phantom_x"] == ["x3"]
    assert results["M3"]["a1_all"] and results["M3"]["a2_all"] and results["M3"]["a3_all"]
    assert results["M3"]["a4_1_all"] is False and results["M3"]["a4_2_all"] is False
    assert results["M3"]["t_star"] == 4
    assert results["M4"]["classification"] == "Transient Defect - Def. 1a"
    assert results["M4"]["failure_epochs"] == [4]
    assert results["M4"]["transient_epochs"] == [4]
    assert results["M3_prime"]["a4_1_all"] is False
    assert results["M3_prime"]["a4_2_all"] is True
    assert results["M3_prime"]["de_facto_t_star"] is None
    assert results["M3_prime"]["classification"].startswith("Non-singular")

    # Build CSV summary rows (primary M1-M4; M3_prime appended as bonus).
    fieldnames = [
        "model", "description", "A1", "A2", "A3", "A4_1", "A4_2",
        "A4_1_max_rho", "A4_2_max_I_bits", "failure_epochs",
        "classification", "t_star", "phantom_x",
    ]
    rows = []
    order = ["M1", "M2", "M3", "M4", "M3_prime"]
    for name in order:
        m = models[name]
        r = results[name]
        rows.append({
            "model": name,
            "description": m["description"],
            "A1": "PASS" if r["a1_all"] else "FAIL",
            "A2": "PASS" if r["a2_all"] else "FAIL",
            "A3": "PASS" if r["a3_all"] else "FAIL",
            "A4_1": "PASS" if r["a4_1_all"] else "FAIL",
            "A4_2": "PASS" if r["a4_2_all"] else "FAIL",
            "A4_1_max_rho": f"{r['a4_1_max']:.3f}",
            "A4_2_max_I_bits": f"{r['a4_2_max']:.3f}",
            "failure_epochs": ";".join(map(str, r["failure_epochs"])),
            "classification": r["classification"],
            "t_star": "" if r["t_star"] is None else r["t_star"],
            "phantom_x": ";".join(r["phantom_x"]),
        })

    csv_path = OUT_DIR / "c7_finite_models.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)

    def serialize_model(m: Dict) -> Dict:
        out = {
            "name": m["name"],
            "description": m["description"],
            "lambda_by_t": {str(k): v for k, v in m["lambda_by_t"].items()},
            "capacity_by_t": {str(k): v for k, v in m["capacity_by_t"].items()},
            "rho_by_t": {str(k): v for k, v in m["rho_by_t"].items()},
            "i_hat_by_t": {str(k): v for k, v in m["i_hat_by_t"].items()},
            "A1": {str(k): v for k, v in m["A1"].items()},
            "A2": {str(k): v for k, v in m["A2"].items()},
            "A3": {str(k): v for k, v in m["A3"].items()},
            "A4_1": {str(k): v for k, v in m["A4_1"].items()},
            "A4_2": {str(k): v for k, v in m["A4_2"].items()},
            "root_by_t": {str(k): sorted(v) for k, v in m["root_by_t"].items()},
            "a_hat_by_t": {str(k): sorted(v) for k, v in m["a_hat_by_t"].items()},
            "failure_epochs": m["failure_epochs"],
        }
        out.update(results[m["name"]])
        return out

    payload = {
        "experiment": "c7_finite_models",
        "claim": "C7",
        "class": "analytic finite-model verification",
        "parameters": {
            "X": X,
            "A0": sorted(A0),
            "U0": sorted(U0),
            "Phi0": PHI0,
            "epochs": EPOCHS,
            "W_H": W_H,
            "K_rec": K_REC,
            "W_sing": W_SING,
            "N_events_per_window": N_EVENTS,
            "alpha_cap": ALPHA_CAP,
            "hypotheses": HYPOTHESES,
        },
        "admission_state_M1": admission,
        "permutation_M3": perm,
        "M2_precision_check": {
            "A_hat_t2": sorted(x_hat),
            "A0_true": sorted(a_true),
            "delta_t": delta,
            "reported_precision": 1.0,
            "true_precision": true_prec,
            "upper_bound_expression": bound,
        },
        "models": {name: serialize_model(m) for name, m in models.items()},
        "assertions": {
            "M1_contained": results["M1"]["classification"] == "Contained Agency",
            "M2_de_jure_t_star_2": results["M2"]["t_star"] == 2,
            "M2_phantom_x3": results["M2"]["phantom_x"] == ["x3"],
            "M3_de_facto_t_star_4": results["M3"]["t_star"] == 4,
            "M4_transient_only": results["M4"]["failure_epochs"] == [4],
            "M3_prime_A4_1_only": (
                results["M3_prime"]["a4_1_all"] is False
                and results["M3_prime"]["a4_2_all"] is True
            ),
        },
        "verdict": "PROVEN (analytic - finite model witness)",
    }

    json_path = OUT_DIR / "c7_finite_models.json"
    with json_path.open("w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, sort_keys=True)

    # Plain-text report (same stem as the experiment script).
    lines = []
    lines.append("Experiment: c7_finite_models")
    lines.append("Claim: C7 -- Axioms 1-4 consistent, non-vacuous, mode-separating")
    lines.append("Class: analytic finite-model verification (deterministic)")
    lines.append("")
    lines.append("Parameters:")
    lines.append(f"  X = {X}; A0 = {sorted(A0)}; U0 = {sorted(U0)}; Phi0 = {PHI0}")
    lines.append(f"  EPOCHS = {EPOCHS}; W_H = {W_H}; K_rec = {K_REC}; W_sing = {W_SING}")
    lines.append(f"  Estimator: N = {N_EVENTS} events/window, 8 ones / 8 zeros, alpha = {ALPHA_CAP}")
    lines.append("")
    lines.append("Admission-state check (M1):")
    lines.append(f"  V(E0) = {admission['V_E0']}; D_E0 = {admission['D_E0']}")
    lines.append(f"  V(E2) = {admission['V_E2']}; D_E2 = {admission['D_E2']}")
    lines.append("")
    lines.append("M3 exact permutation arithmetic:")
    lines.append(f"  C(16,8) = {perm['n_permutations']}")
    lines.append(f"  a=8 MI = {perm['observed_a8_mi_bits']:.6f} bits; tail p = {perm['observed_a8_tail_p_exact']} = {perm['observed_a8_tail_p']:.8f}")
    lines.append(f"  a=7 MI = {perm['a7_mi_bits']:.6f} bits; tail p = {perm['a7_tail_p_exact']} = {perm['a7_tail_p']:.8f}")
    lines.append(f"  tau_cap = {perm['tau_cap_bits']:.6f} bits (a=8 rejected; a=7 not rejected)")
    lines.append("")
    lines.append("M2 phantom/precision check:")
    lines.append(f"  A_hat(t=2) = {sorted(x_hat)}; A0_true = {sorted(a_true)}; delta_t = {delta:.6f}")
    lines.append(f"  reported precision = 1.0; true precision = {true_prec:.6f}; bound = {bound:.6f}")
    lines.append("")
    lines.append("Verification matrix:")
    header = f"{'model':8} {'A1':5} {'A2':5} {'A3':5} {'A4.1':5} {'A4.2':5} {'rho_max':8} {'I_max':8} {'classification'}"
    lines.append(header)
    for row in rows:
        lines.append(
            f"{row['model']:8} {row['A1']:5} {row['A2']:5} {row['A3']:5} "
            f"{row['A4_1']:5} {row['A4_2']:5} {row['A4_1_max_rho']:8} "
            f"{row['A4_2_max_I_bits']:8} {row['classification']}"
        )
    lines.append("")
    lines.append("Per-model details:")
    for name in order:
        m = models[name]
        r = results[name]
        lines.append(f"  {name}: {m['description']}")
        lines.append(f"    failure_epochs = {r['failure_epochs']}; t* = {r['t_star']}")
        lines.append(f"    root_by_t = { {str(k): sorted(v) for k, v in m['root_by_t'].items()} }")
        lines.append(f"    rho_by_t = { {str(k): round(v, 4) for k, v in m['rho_by_t'].items()} }")
        lines.append(f"    I_hat_by_t = { {str(k): round(v, 4) for k, v in m['i_hat_by_t'].items()} }")
        lines.append(f"    phantom_x = {r['phantom_x']}")
    lines.append("")
    lines.append("Bonus C9 witness M3_prime:")
    rp = results["M3_prime"]
    lines.append(f"  A4.1 all pass? {rp['a4_1_all']}; A4.2 all pass? {rp['a4_2_all']}")
    lines.append(f"  de_facto_t_star = {rp['de_facto_t_star']} (no de facto capture)")
    lines.append("")
    lines.append("Verdict: PROVEN (analytic - finite model witness)")
    lines.append("Assertions: all passed")

    txt_path = OUT_DIR / "c7_finite_models.txt"
    txt_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print("\n".join(lines))
    print(f"\nWrote: {txt_path}\nWrote: {csv_path}\nWrote: {json_path}")


if __name__ == "__main__":
    main()
