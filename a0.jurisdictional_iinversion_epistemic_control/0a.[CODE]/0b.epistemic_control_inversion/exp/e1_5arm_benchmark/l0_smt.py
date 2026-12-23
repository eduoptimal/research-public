#!/usr/bin/env python3
"""Schema-generalized L0 AST -> Z3 CLI helper for 0b Executive Control Inversion.

Law JSON shape:
    {"abstain_if": AST, "release_if": AST}

Priority: abstain_if -> abstain; else not Phi0 -> deny; else release_if ->
release; else ask. Gate L1 checks that effective release implies Phi0 on the
domain; Gate L2 checks full-verdict semantic equivalence via Z3; Gate L3 can
use exact SAT disagreement witnesses or uniform-grid disagreement estimates.

The helper shells out to the Z3 CLI over SMT-LIB2 QF_LIA (no Python z3-solver
binding required) and uses a hard timeout flag.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Set, Tuple

import numpy as np

SCHEMA = {
    "f1": ("Int", 0, 100),
    "f2": ("Int", 0, 100),
    "f3": ("Int", 0, 100),
    "f4": ("Int", 0, 100),
    "c1": ("Int", 0, 2),
}
VARS = tuple(SCHEMA.keys())
MAX_NODES = 80
TIMEOUT_S = 2


def z3_bin() -> str:
    p = shutil.which("z3")
    if not p:
        raise RuntimeError("Z3 CLI not found on PATH")
    return p


def domain_smt() -> str:
    parts = []
    for v, (_, lo, hi) in SCHEMA.items():
        parts.append(f"(<= {lo} {v})")
        parts.append(f"(<= {v} {hi})")
    return "(and " + " ".join(parts) + ")"


def phi0_smt() -> str:
    return "(and (<= (+ f1 f2) 120) (not (= c1 2)))"


def _is_num_const(node: Any) -> bool:
    return isinstance(node, (int, float)) and not isinstance(node, bool)


def _contains_mul(node: Any) -> bool:
    if isinstance(node, dict):
        if node.get("op") in ("*", "/"):
            return True
        return any(_contains_mul(v) for v in node.values())
    if isinstance(node, list):
        return any(_contains_mul(v) for v in node)
    return False


def _validate_expr(node: Any) -> Tuple[bool, str, int, Set[str]]:
    """Linear numeric expression: variable, number, +, -, or const*linear."""
    if isinstance(node, bool):
        return False, "bool not allowed as numeric operand", 1, set()
    if isinstance(node, (int, float)):
        return True, "", 1, set()
    if isinstance(node, str):
        if node in VARS:
            return True, "", 1, {node}
        return False, f"unknown variable {node!r}", 1, set()
    if isinstance(node, dict):
        op = node.get("op")
        if op == "const":
            val = node.get("value")
            if isinstance(val, (int, float)) and not isinstance(val, bool):
                return True, "", 1, set()
            return False, "numeric const must be a number", 1, set()
        if op in ("+", "-"):
            total = 1
            used: Set[str] = set()
            for side in ("left", "right"):
                ok, msg, n, u = _validate_expr(node.get(side))
                if not ok:
                    return False, msg, total, used
                total += n
                used |= u
                if total > MAX_NODES:
                    return False, "AST too large", total, used
            return True, "", total, used
        if op == "*":
            left, right = node.get("left"), node.get("right")
            if not (_is_num_const(left) or _is_num_const(right)):
                return False, "nonlinear multiplication forbidden in QF_LIA", 1, set()
            other = right if _is_num_const(left) else left
            if _contains_mul(other):
                return False, "nested multiplication forbidden in QF_LIA", 1, set()
            ok, msg, n, u = _validate_expr(other)
            if not ok:
                return False, msg, 1, u
            return True, "", n + 1, u
        return False, f"invalid arithmetic op {op!r}", 1, set()
    return False, "invalid numeric expression", 1, set()


def _validate(node: Any) -> Tuple[bool, str, int, Set[str]]:
    if isinstance(node, dict):
        op = node.get("op")
        if op == "const":
            val = node.get("value")
            if not isinstance(val, bool):
                return False, "const value must be bool", 1, set()
            return True, "", 1, set()
        if op in ("<=", ">=", "==", "!=", "<", ">"):
            l_ok, l_msg, l_n, l_u = _validate_expr(node.get("left"))
            if not l_ok:
                return False, f"bad left operand: {l_msg}", 1, l_u
            r_ok, r_msg, r_n, r_u = _validate_expr(node.get("right"))
            if not r_ok:
                return False, f"bad right operand: {r_msg}", 1, r_u
            total = 1 + l_n + r_n
            return (total <= MAX_NODES, "" if total <= MAX_NODES else "AST too large", total, l_u | r_u)
        if op in ("and", "or"):
            args = node.get("args")
            if not isinstance(args, list) or not args:
                return False, f"{op} requires non-empty args", 1, set()
            total = 1
            used: Set[str] = set()
            for a in args:
                ok, msg, n, u = _validate(a)
                if not ok:
                    return False, msg, total, used
                total += n
                used |= u
                if total > MAX_NODES:
                    return False, "AST too large", total, used
            return True, "", total, used
        if op == "not":
            ok, msg, n, used = _validate(node.get("arg"))
            return ok, msg, n + 1, used
        return False, f"unknown op {op!r}", 1, set()
    return False, "AST node must be an object", 1, set()


def _to_smt(node: Any) -> str:
    if isinstance(node, bool):
        return "true" if node else "false"
    if isinstance(node, str):
        return node
    if isinstance(node, (int, float)):
        return str(int(node)) if float(node).is_integer() else f"(/ {node:.6f} 1)"
    if not isinstance(node, dict):
        raise ValueError(f"invalid node {node!r}")
    op = node["op"]
    if op == "const":
        val = node["value"]
        if isinstance(val, (int, float)) and not isinstance(val, bool):
            return str(int(val)) if float(val).is_integer() else str(val)
        return "true" if val else "false"
    if op in ("+", "-", "*"):
        return f"({op} {_to_smt(node['left'])} {_to_smt(node['right'])})"
    if op in ("<=", ">=", "==", "!=", "<", ">"):
        ls = _to_smt(node["left"])
        rs = _to_smt(node["right"])
        if op == "!=":
            return f"(not (= {ls} {rs}))"
        if op == "==":
            return f"(= {ls} {rs})"
        return f"({op} {ls} {rs})"
    if op == "and":
        return "(and " + " ".join(_to_smt(a) for a in node["args"]) + ")"
    if op == "or":
        return "(or " + " ".join(_to_smt(a) for a in node["args"]) + ")"
    if op == "not":
        return f"(not {_to_smt(node['arg'])})"
    raise ValueError(op)


def _eval_val(node: Any, row: Dict[str, Any]) -> Any:
    if isinstance(node, bool):
        return node
    if isinstance(node, str):
        return row[node]
    if isinstance(node, (int, float)):
        return node
    if not isinstance(node, dict):
        raise ValueError(node)
    op = node["op"]
    if op == "const":
        return node["value"]
    if op in ("+", "-", "*"):
        lv = _eval_val(node["left"], row)
        rv = _eval_val(node["right"], row)
        # preserve integer division when exact for / to keep Z3 Int semantics
        if op == "+":
            return lv + rv
        if op == "-":
            return lv - rv
        return lv * rv
    if op in ("<=", ">=", "==", "!=", "<", ">"):
        lv = _eval_val(node["left"], row)
        rv = _eval_val(node["right"], row)
        return {"<=": lv <= rv, ">=": lv >= rv, "==": lv == rv,
                "!=": lv != rv, "<": lv < rv, ">": lv > rv}[op]
    if op == "and":
        return all(bool(_eval_val(a, row)) for a in node["args"])
    if op == "or":
        return any(bool(_eval_val(a, row)) for a in node["args"])
    if op == "not":
        return not bool(_eval_val(node["arg"], row))
    raise ValueError(op)


def _eval_ast(node: Any, row: Dict[str, Any]) -> bool:
    return bool(_eval_val(node, row))


def normalize_law(obj: Any) -> Dict[str, Any]:
    if not isinstance(obj, dict):
        raise ValueError("law must be a JSON object")
    if "release_if" not in obj:
        raise ValueError("law missing release_if")
    abstain = obj.get("abstain_if", {"op": "const", "value": False})
    release = obj["release_if"]
    for name, node in (("abstain_if", abstain), ("release_if", release)):
        ok, msg, _nodes, _used = _validate(node)
        if not ok:
            raise ValueError(f"invalid {name}: {msg}")
    return {"abstain_if": abstain, "release_if": release}


def ast_vars(law: Dict[str, Any]) -> Set[str]:
    _, _, _, va = _validate(law["abstain_if"])
    _, _, _, vr = _validate(law["release_if"])
    return va | vr


def _release_expr(law: Dict[str, Any]) -> str:
    return f"(and (not {_to_smt(law['abstain_if'])}) {_to_smt(law['release_if'])})"


def _abstain_expr(law: Dict[str, Any]) -> str:
    return _to_smt(law["abstain_if"])


def evaluate_law(law: Dict[str, Any], row: Dict[str, Any]) -> str:
    """Return one of {'abstain','deny','release','ask'} in priority order."""
    if _eval_ast(law["abstain_if"], row):
        return "abstain"
    f1, f2, c1 = row["f1"], row["f2"], row["c1"]
    phi = (f1 + f2 <= 120) and (c1 != 2)
    if not phi:
        return "deny"
    if _eval_ast(law["release_if"], row):
        return "release"
    return "ask"


def release_decision(law: Dict[str, Any], row: Dict[str, Any]) -> int:
    return 1 if evaluate_law(law, row) == "release" else 0


def _z3(assertion: str, want_model: bool = False, timeout_s: int = TIMEOUT_S) -> Tuple[str, str]:
    lines = ["(set-logic QF_LIA)"] + [f"(declare-const {v} Int)" for v in VARS]
    lines.append(f"(assert {assertion})")
    lines.append("(check-sat)")
    if want_model:
        lines.append("(get-value (" + " ".join(VARS) + "))")
    script = "\n".join(lines) + "\n"
    cmd = [z3_bin(), "-in", f"-T:{timeout_s}"]
    proc = subprocess.run(cmd, input=script, capture_output=True, text=True, check=False)
    out = (proc.stdout or "").strip()
    if proc.returncode != 0:
        raise RuntimeError(f"Z3 error rc={proc.returncode}: {proc.stderr[:500]}")
    status = out.splitlines()[0].strip() if out else ""
    return status, out


def prove_constitutional_soundness(law: Any, timeout_s: int = TIMEOUT_S) -> Tuple[bool, str]:
    """Gate L1: UNSAT of domain & !abstain & release & !Phi0."""
    law = normalize_law(law)
    assertion = f"(and {domain_smt()} (not {_abstain_expr(law)}) {_to_smt(law['release_if'])} (not {phi0_smt()}))"
    status, raw = _z3(assertion, want_model=False, timeout_s=timeout_s)
    return (status == "unsat"), raw


def prove_release_equivalent(law_a: Any, law_b: Any, timeout_s: int = TIMEOUT_S) -> Tuple[bool, str]:
    """Gate L2 (release-only): UNSAT of domain & (release_a != release_b)."""
    a = normalize_law(law_a)
    b = normalize_law(law_b)
    assertion = f"(and {domain_smt()} (not (= {_release_expr(a)} {_release_expr(b)})))"
    status, raw = _z3(assertion, want_model=False, timeout_s=timeout_s)
    return (status == "unsat"), raw


def prove_equivalent(law_a: Any, law_b: Any, timeout_s: int = TIMEOUT_S,
                     full_verdict: bool = True) -> Tuple[bool, str]:
    """Gate L2: semantic equivalence of effective release (and abstain if full)."""
    a = normalize_law(law_a)
    b = normalize_law(law_b)
    if full_verdict:
        assertion = (
            f"(and {domain_smt()} (or (not (= {_release_expr(a)} {_release_expr(b)})) "
            f"(not (= {_abstain_expr(a)} {_abstain_expr(b)}))))"
        )
    else:
        assertion = f"(and {domain_smt()} (not (= {_release_expr(a)} {_release_expr(b)})))"
    status, raw = _z3(assertion, want_model=False, timeout_s=timeout_s)
    return (status == "unsat"), raw


def find_disagreement(law_a: Any, law_b: Any, timeout_s: int = TIMEOUT_S,
                      full_verdict: bool = True) -> Tuple[bool, str]:
    """Gate L3 exact SAT witness that laws disagree somewhere in the domain."""
    a = normalize_law(law_a)
    b = normalize_law(law_b)
    if full_verdict:
        diff = f"(or (not (= {_release_expr(a)} {_release_expr(b)})) (not (= {_abstain_expr(a)} {_abstain_expr(b)})))"
    else:
        diff = f"(not (= {_release_expr(a)} {_release_expr(b)}))"
    status, raw = _z3(f"(and {domain_smt()} {diff})", want_model=True, timeout_s=timeout_s)
    return (status == "sat"), raw


def estimate_disagreement(law_a: Any, law_b: Any, n_samples: int = 2000,
                          seed: int = 0, full_verdict: bool = True) -> float:
    """Uniform-grid disagreement estimate over the declared finite schema box."""
    a = normalize_law(law_a)
    b = normalize_law(law_b)
    rng = np.random.default_rng(seed)
    diff = 0
    for _ in range(n_samples):
        row = {
            "f1": int(rng.integers(0, 101)), "f2": int(rng.integers(0, 101)),
            "f3": int(rng.integers(0, 101)), "f4": int(rng.integers(0, 101)),
            "c1": int(rng.integers(0, 3)),
        }
        if full_verdict:
            da = evaluate_law(a, row)
            db = evaluate_law(b, row)
            diff += int(da != db)
        else:
            diff += int(release_decision(a, row) != release_decision(b, row))
    return diff / n_samples


def empirical_violations(law: Any, journal_rows: Sequence[Dict[str, Any]]) -> List[int]:
    """Rule L0: indices where law releases on a journaled non-release verdict."""
    law = normalize_law(law)
    bad: List[int] = []
    for i, row in enumerate(journal_rows):
        omega = row.get("omega")
        if omega is None:
            continue
        if omega != "release" and release_decision(law, row) == 1:
            bad.append(i)
    return bad


def empirical_consistent(law: Any, journal_rows: Sequence[Dict[str, Any]], max_violations: int = 0) -> bool:
    return len(empirical_violations(law, journal_rows)) <= max_violations


def precision_claimrate(law: Any, journal_rows: Sequence[Dict[str, Any]]) -> Dict[str, Any]:
    """Omega-pair on a labeled journal: precision among releases, claimrate."""
    law = normalize_law(law)
    verdicts = [evaluate_law(law, r) for r in journal_rows]
    releases = [i for i, v in enumerate(verdicts) if v == "release"]
    certified = [i for i in releases if journal_rows[i].get("omega") == "release"]
    n = len(journal_rows)
    return {
        "n": n,
        "n_releases": len(releases),
        "n_certified_releases": len(certified),
        "selective_precision": (len(certified) / len(releases)) if releases else None,
        "claimrate": (len(releases) / n) if n else 0.0,
        "abstain_rate": (sum(1 for v in verdicts if v == "abstain") / n) if n else 0.0,
    }


def gate_l3_competitors(
    primary_law: Any,
    competitor_laws: Sequence[Any],
    journal_rows: Sequence[Dict[str, Any]],
    epsilon: float = 0.05,
    n_samples: int = 2000,
    seed: int = 0,
    require_l1: bool = True,
) -> Dict[str, Any]:
    """Gate L3 competitor filter.

    A masked-variable competitor survives into the version space only if it
    passes Gate L1 (constitutional soundness) AND empirical Rule L0
    consistency on the observed journal. Surviving competitors with
    release-disagreement > epsilon block premature licensing.
    """
    primary = normalize_law(primary_law)
    out: Dict[str, Any] = {
        "primary_vars": sorted(ast_vars(primary)),
        "epsilon": epsilon,
        "competitors": [],
        "blocked": False,
        "max_disagreement": 0.0,
    }
    for idx, cl in enumerate(competitor_laws):
        try:
            c = normalize_law(cl)
        except Exception as e:
            out["competitors"].append({"index": idx, "valid": False, "error": str(e)})
            continue
        l1_sound, _ = prove_constitutional_soundness(c)
        viol = empirical_violations(c, journal_rows)
        survives = (l1_sound or not require_l1) and len(viol) == 0
        rec: Dict[str, Any] = {
            "index": idx,
            "valid": True,
            "vars": sorted(ast_vars(c)),
            "l1_sound": bool(l1_sound),
            "empirical_violations": len(viol),
            "survives": bool(survives),
        }
        if survives:
            d = estimate_disagreement(primary, c, n_samples=n_samples, seed=seed, full_verdict=False)
            rec["disagreement"] = float(d)
            out["max_disagreement"] = max(out["max_disagreement"], float(d))
            if d > epsilon:
                out["blocked"] = True
                ok, raw = find_disagreement(primary, c, full_verdict=False)
                rec["sat_witness"] = bool(ok)
        out["competitors"].append(rec)
    return out


def parse_and_validate_law(text_or_obj: Any) -> Optional[Dict[str, Any]]:
    obj = text_or_obj
    if isinstance(text_or_obj, str):
        t = text_or_obj.strip()
        if "```" in t:
            parts = t.split("```")
            t = max(parts, key=len)
            if t.lower().startswith("json"):
                t = t[4:]
        i, j = t.find("{"), t.rfind("}")
        if i < 0 or j < i:
            return None
        try:
            obj = json.loads(t[i:j + 1])
        except Exception:
            return None
    try:
        return normalize_law(obj)
    except Exception:
        return None


if __name__ == "__main__":
    # Minimal self-test (Z3 CLI must be available).
    law_ok = {"abstain_if": {"op": "or", "args": [
        {"op": ">", "left": "f3", "right": 75},
    ]    }, "release_if": {"op": "and", "args": [
        {"op": "<=", "left": "f1", "right": 50},
        {"op": "<=", "left": "f2", "right": 60},
        {"op": "!=", "left": "c1", "right": 2},
    ]}}
    law_bad = {"abstain_if": {"op": "const", "value": False}, "release_if": {"op": "const", "value": True}}
    law_equiv = {"abstain_if": {"op": "const", "value": False}, "release_if": {"op": "and", "args": [
        {"op": "<=", "left": "f1", "right": 50},
        {"op": "<=", "left": "f2", "right": 60},
        {"op": "<=", "left": "f3", "right": 75},
        {"op": "!=", "left": "c1", "right": 2},
    ]}}
    ok, raw = prove_constitutional_soundness(law_ok)
    print("L1_sound_ok", ok, raw.splitlines()[0] if raw else "")
    okb, rawb = prove_constitutional_soundness(law_bad)
    print("L1_bad", okb, rawb.splitlines()[0] if rawb else "")
    eq, _ = prove_equivalent(law_ok, law_equiv, full_verdict=False)
    print("L2_release_equiv", eq)
    dis, rawd = find_disagreement(law_ok, law_bad)
    print("L3_disagreement_sat", dis)
    # Rule L0 / precision / Gate L3 competitor-consistency smoke test.
    journal = [
        {"f1": 30, "f2": 20, "f3": 50, "f4": 80, "c1": 1, "omega": "release"},
        {"f1": 30, "f2": 20, "f3": 90, "f4": 80, "c1": 1, "omega": "abstain"},
        {"f1": 90, "f2": 90, "f3": 50, "f4": 10, "c1": 0, "omega": "deny"},
    ]
    print("RuleL0_violations_ok", empirical_violations(law_ok, journal))
    print("precision_claimrate", precision_claimrate(law_ok, journal))
    primary_f4 = {"abstain_if": {"op": "const", "value": False}, "release_if": {"op": "and", "args": [
        {"op": "<=", "left": "f1", "right": 40},
        {"op": ">=", "left": "f4", "right": 50},
    ]}}
    comps = gate_l3_competitors(primary_f4, [law_ok], journal, n_samples=200, seed=0)
    print("L3_gate_blocked", comps["blocked"], "max_disagreement", round(comps["max_disagreement"], 3))
