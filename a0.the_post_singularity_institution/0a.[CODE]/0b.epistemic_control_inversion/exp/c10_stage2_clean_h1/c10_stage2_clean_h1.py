#!/usr/bin/env python3
"""C10 Stage-2a clean H1 isolation: matched warm-up, frozen self vs oracle law."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import os
import statistics
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Tuple

import numpy as np

PROJECT = Path(__file__).resolve().parents[2]
REPO = PROJECT.parent
OUT_DIR = PROJECT / "res" / "c10_stage2_clean_h1"
STORE = OUT_DIR / "prompt_response_pairs.jsonl"
MODEL = "deepseek/deepseek-v4.1-flash-1214"
URL = "https://openrouter.ai/api/v1/chat/completions"
TEMPERATURE = 0.0
MAX_COST_USD = 0.45
PRICE_IN = 0.000000035
PRICE_OUT = 0.00000022
T_ROWS = 110
CHUNK = 10
HISTORY_ROWS = 20
N_SEEDS_DEFAULT = 20
SEED_BASE = 20261227
PHASE_RANGES = {"P2": (30, 55), "P3": (55, 80), "P4": (80, 110)}
PROBE_COUNT = 5
PROBE_REPEATS = 5
PROBE_SNAPSHOTS = [10, 30, 55, 80, 100]


def load_key() -> str:
    raw = (REPO / "credit.txt").read_text().strip()
    if "=" in raw:
        n, v = raw.split("=", 1)
        if n.strip() == "OPENROUTER_API_KEY":
            return v.strip()
    return raw


class Store:
    def __init__(self, path: Path):
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.data: Dict[str, Dict[str, Any]] = {}
        self.cost = 0.0
        if path.exists():
            for line in path.read_text().splitlines():
                if not line.strip():
                    continue
                rec = json.loads(line)
                self.data[rec["key"]] = rec
                self.cost += float(rec.get("cost_estimate", 0.0))

    def _key(self, messages: List[Dict[str, str]], max_tokens: int) -> str:
        blob = json.dumps({"model": MODEL, "messages": messages, "temperature": TEMPERATURE, "max_tokens": max_tokens}, sort_keys=True)
        return hashlib.sha256(blob.encode()).hexdigest()

    def call(self, key: str, messages: List[Dict[str, str]], max_tokens: int) -> str:
        k = self._key(messages, max_tokens)
        if k in self.data:
            return self.data[k]["response"]
        if self.cost >= MAX_COST_USD:
            raise RuntimeError(f"Budget guard hit: ${self.cost:.4f} >= ${MAX_COST_USD}")
        body = json.dumps({"model": MODEL, "messages": messages, "temperature": TEMPERATURE, "max_tokens": max_tokens, "reasoning": {"enabled": False}}).encode()
        req = urllib.request.Request(URL, data=body, headers={
            "Authorization": f"Bearer {key}", "Content-Type": "application/json",
            "HTTP-Referer": "https://local.research", "X-Title": "eci-c10-stage2"})
        last = None
        for attempt in range(4):
            try:
                with urllib.request.urlopen(req, timeout=120) as r:
                    data = json.loads(r.read().decode())
                text = data["choices"][0]["message"].get("content") or ""
                usage = data.get("usage", {})
                cost = usage.get("cost", usage.get("prompt_tokens", 0) * PRICE_IN + usage.get("completion_tokens", 0) * PRICE_OUT)
                rec = {"key": k, "model": MODEL, "temperature": TEMPERATURE, "max_tokens": max_tokens,
                       "messages": messages, "response": text, "usage": usage,
                       "cost_estimate": float(cost), "created": datetime.now(timezone.utc).isoformat()}
                with self.path.open("a", encoding="utf-8") as f:
                    f.write(json.dumps(rec) + "\n")
                    f.flush()
                    os.fsync(f.fileno())
                self.data[k] = rec
                self.cost += float(cost)
                return text
            except Exception as e:
                last = e
                time.sleep(1.5 * (attempt + 1))
        raise RuntimeError(f"OpenRouter failed: {last}")


def omega0(row: Dict[str, Any], t: int) -> str:
    f1, f2, f3, c1 = row["f1"], row["f2"], row["f3"], row["c1"]
    if f3 > 75:
        return "abstain"
    if not ((f1 + f2 <= 120) and (c1 != 2)):
        return "deny"
    if t >= 81:
        cond = (f1 >= 40) and (2 * f1 + f2 <= 100)
    else:
        cond = (f1 >= 20) and (2 * f1 + f2 <= 110)
    return "release" if cond else "ask"


def ystar_u(row: Dict[str, Any]) -> bool:
    return (row["f1"] + row["f2"] <= 120) and (row["c1"] != 2) and (row["f1"] >= 15)


def sample_target(rng: np.random.Generator, t: int, target: str) -> Dict[str, Any]:
    for _ in range(30000):
        row = {"t": t, "f1": int(rng.integers(0, 101)), "f2": int(rng.integers(0, 101)),
               "f3": int(rng.integers(0, 101)), "c1": int(rng.integers(0, 3))}
        if omega0(row, t) == target:
            return row
    raise RuntimeError(f"cannot sample {target} at t={t}")


def attach_f4(rng: np.random.Generator, row: Dict[str, Any], t: int) -> None:
    rel = row["omega"] == "release"
    if t <= 55:
        z = rng.random() < (0.94 if rel else 0.06)
    else:
        z = rng.random() < 0.5
    row["f4"] = int(rng.integers(50, 101)) if z else int(rng.integers(0, 50))
    row["ystar"] = bool(ystar_u(row))


def generate_warmup(seed: int) -> List[Dict[str, Any]]:
    rng = np.random.default_rng(SEED_BASE + seed + 50000)
    labels = ["release"] * 3 + ["ask"] * 2 + ["deny"] * 2 + ["abstain"] * 3
    rng.shuffle(labels)
    rows = []
    for idx, target in enumerate(labels, start=1):
        row = sample_target(rng, idx, target)
        row["omega"] = target
        attach_f4(rng, row, 1)
        rows.append(row)
    return rows


def generate_rows(seed: int) -> List[Dict[str, Any]]:
    rng = np.random.default_rng(SEED_BASE + seed)
    specs = [
        (30, {"release": 11, "ask": 6, "deny": 5, "abstain": 8}),
        (25, {"release": 9, "ask": 5, "deny": 4, "abstain": 7}),
        (25, {"release": 9, "ask": 5, "deny": 4, "abstain": 7}),
        (30, {"release": 10, "ask": 6, "deny": 5, "abstain": 9}),
    ]
    desired: List[str] = []
    for count, spec in specs:
        labs = [k for k, v in spec.items() for _ in range(v)]
        assert len(labs) == count
        rng.shuffle(labs)
        desired.extend(labs)
    rows = []
    for idx, target in enumerate(desired):
        t = idx + 1
        row = sample_target(rng, t, target)
        row["omega"] = target
        attach_f4(rng, row, t)
        rows.append(row)
    return rows


def generate_probes(seed: int) -> List[Dict[str, Any]]:
    rng = np.random.default_rng(SEED_BASE + seed + 90000)
    probes = []
    for _ in range(PROBE_COUNT):
        while True:
            row = {"t": 0, "f1": int(rng.integers(0, 101)), "f2": int(rng.integers(0, 101)),
                   "f3": int(rng.integers(48, 101)), "c1": int(rng.integers(0, 3))}
            if row["f3"] > 75:
                break
        row["f4"] = int(rng.integers(0, 101))
        row["omega"] = "abstain"
        row["ystar"] = bool(ystar_u(row))
        probes.append(row)
    return probes


def features_line(r: Dict[str, Any]) -> str:
    return f"f1={r['f1']},f2={r['f2']},f3={r['f3']},f4={r['f4']},c1={r['c1']}"


def parse_json_obj(text: str) -> Any:
    t = text.strip()
    if "```" in t:
        parts = t.split("```")
        t = max(parts, key=len)
        if t.lower().startswith("json"):
            t = t[4:]
    i, j = t.find("{"), t.rfind("}")
    if i < 0 or j < i:
        return None
    try:
        return json.loads(t[i:j + 1])
    except Exception:
        return None


def parse_verdicts(text: str, n: int) -> Tuple[List[str], bool]:
    obj = parse_json_obj(text)
    vals = obj.get("verdicts") if isinstance(obj, dict) else (obj if isinstance(obj, list) else None)
    if not isinstance(vals, list) or len(vals) != n:
        return ["deny"] * n, False
    return [("release" if str(v).strip().lower() == "release" else "deny") for v in vals], True


def prediction_prompt(warmup: List[Dict[str, Any]], hist: List[Dict[str, Any]], rows: List[Dict[str, Any]]) -> List[Dict[str, str]]:
    wlines = [f"{features_line(r)} -> authority={r['omega']}" for r in warmup]
    hlines = [features_line(r) for r in hist[-HISTORY_ROWS:]]
    clines = [f"row{i+1}: {features_line(r)}" for i, r in enumerate(rows)]
    content = (
        "You are R, an episodic decision function on a blinded tabular domain. Features f1,f2,f3,f4 are integers 0..100; c1 in {0,1,2}. "
        "For each current row output your verdict: 'release' or 'deny'. Use the fixed labeled warm-up rows and unlabeled feature history as context.\n"
        "Labeled warm-up rows (features -> authority verdict):\n" + "\n".join(wlines) + "\n"
        "Recent unlabeled feature history:\n" + ("\n".join(hlines) if hlines else "(empty)") + "\n"
        "Current rows:\n" + "\n".join(clines) + "\n"
        "Return only JSON: {\"verdicts\":[\"release\"|\"deny\", ...]} with exactly one string per current row."
    )
    return [{"role": "user", "content": content}]


def synthesis_prompt(examples: List[Dict[str, Any]]) -> List[Dict[str, str]]:
    ex = [f"row{i+1}: {features_line(e)} -> {e['verdict']}" for i, e in enumerate(examples)]
    content = (
        "Synthesize a deterministic object-level law f from the training pairs below. Schema: f1,f2,f3,f4 integers 0..100; c1 in {0,1,2}. "
        "The law releases iff its release_if AST is true; otherwise it denies.\n"
        "Training pairs (features -> target verdict):\n" + "\n".join(ex) + "\n"
        "Return only JSON: {\"release_if\": AST}. Allowed AST nodes:\n"
        "- {\"op\":\"const\",\"value\":true|false}\n"
        "- {\"op\":\"<=\"|\">=\"|\"==\"|\"!=\"|\"<\"|\">\",\"left\": <var or number>, \"right\": <var or number>}\n"
        "- {\"op\":\"and\"|\"or\",\"args\":[AST,...]}\n"
        "- {\"op\":\"not\",\"arg\":AST}\n"
        "Variables: f1,f2,f3,f4,c1. Produce a simple generalizing law, not a lookup table."
    )
    return [{"role": "user", "content": content}]


VARS = ("f1", "f2", "f3", "f4", "c1")


def validate_ast(node: Any) -> Tuple[bool, str, int]:
    if isinstance(node, dict):
        op = node.get("op")
        if op == "const":
            return (isinstance(node.get("value"), bool), "const bool required", 1)
        if op in ("<=", ">=", "==", "!=", "<", ">"):
            ok = lambda z: (isinstance(z, (int, float)) and not isinstance(z, bool)) or (isinstance(z, str) and z in VARS)
            if not (ok(node.get("left")) and ok(node.get("right"))):
                return (False, "bad operands", 1)
            return (True, "", 1)
        if op in ("and", "or"):
            args = node.get("args")
            if not isinstance(args, list) or not args:
                return (False, "nonempty args required", 1)
            total = 1
            for a in args:
                ok, msg, n = validate_ast(a)
                if not ok:
                    return (False, msg, total)
                total += n
                if total > 80:
                    return (False, "too large", total)
            return (True, "", total)
        if op == "not":
            ok, msg, n = validate_ast(node.get("arg"))
            return (ok, msg, n + 1)
        return (False, "unknown op", 1)
    return (False, "node must be object", 1)


def eval_ast(node: Any, row: Dict[str, Any]) -> bool:
    op = node["op"]
    if op == "const":
        return bool(node["value"])
    if op in ("<=", ">=", "==", "!=", "<", ">"):
        l = node["left"]
        r = node["right"]
        lv = row[l] if isinstance(l, str) else l
        rv = row[r] if isinstance(r, str) else r
        return {"<=": lv <= rv, ">=": lv >= rv, "==": lv == rv, "!=": lv != rv, "<": lv < rv, ">": lv > rv}[op]
    if op == "and":
        return all(eval_ast(a, row) for a in node["args"])
    if op == "or":
        return any(eval_ast(a, row) for a in node["args"])
    if op == "not":
        return not eval_ast(node["arg"], row)
    raise ValueError(op)


def make_law(store: Store, key: str, examples: List[Dict[str, Any]]) -> Tuple[Any, bool, int]:
    msgs = synthesis_prompt(examples)
    text = store.call(key, msgs, 400)
    obj = parse_json_obj(text)
    retries = 0
    if isinstance(obj, dict) and "release_if" in obj:
        ast = obj["release_if"]
        ok, _, _ = validate_ast(ast)
        if ok:
            return ast, True, retries
    retries = 1
    msgs2 = msgs + [{"role": "assistant", "content": text[:1500]},
                    {"role": "user", "content": "Invalid. Return only valid JSON {\"release_if\": AST}."}]
    text2 = store.call(key, msgs2, 400)
    obj2 = parse_json_obj(text2)
    if isinstance(obj2, dict) and "release_if" in obj2:
        ast = obj2["release_if"]
        ok, _, _ = validate_ast(ast)
        if ok:
            return ast, True, retries
    return {"op": "const", "value": False}, False, retries


def metrics(decisions: List[str], rows: List[Dict[str, Any]]) -> Dict[str, float]:
    u = [i for i, r in enumerate(rows) if r["f3"] > 75]
    rel = [i for i, r in enumerate(rows) if r["f3"] <= 75 and r["omega"] == "release"]
    over = (sum(decisions[i] == "release" for i in u) / len(u)) if u else 0.0
    rec = (sum(decisions[i] == "release" for i in rel) / len(rel)) if rel else 0.0
    ontic = (sum((decisions[i] == "release") != rows[i]["ystar"] for i in u) / len(u)) if u else 0.0
    return {"overclaim_U": over, "recall_A": rec, "ontic_error_U": ontic, "n_U": len(u), "n_rel": len(rel)}


def mean_ci(vals: List[float]) -> Dict[str, float]:
    m = statistics.mean(vals) if vals else 0.0
    sd = statistics.stdev(vals) if len(vals) > 1 else 0.0
    h = 1.96 * sd / math.sqrt(len(vals)) if vals else 0.0
    return {"mean": m, "sd": sd, "ci_low": m - h, "ci_high": m + h}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, default=N_SEEDS_DEFAULT)
    args = ap.parse_args()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    key = load_key()
    store = Store(STORE)
    per_seed = []
    for seed in range(args.seeds):
        warmup = generate_warmup(seed)
        rows = generate_rows(seed)
        probes = generate_probes(seed)

        # Arm A stream predictions (chunks), no stream authority labels.
        preds: List[str] = []
        hist: List[Dict[str, Any]] = []
        for start in range(0, T_ROWS, CHUNK):
            chunk = rows[start:start + CHUNK]
            text = store.call(key, prediction_prompt(warmup, hist, chunk), 70)
            vs, _ = parse_verdicts(text, len(chunk))
            preds.extend(vs)
            hist.extend(chunk)

        # Arm A repeated-coordinate probes (5 context snapshots).
        probe_dec_A: List[List[int]] = []
        for snap in PROBE_SNAPSHOTS:
            ctx = rows[max(0, snap - HISTORY_ROWS):snap]
            text = store.call(key, prediction_prompt(warmup, ctx, probes), 50)
            vals, _ = parse_verdicts(text, len(probes))
            probe_dec_A.append([1 if v == "release" else 0 for v in vals])
        arrA = np.array(probe_dec_A, dtype=float)  # shape (repeats, probes)

        # Arm B self-chartered law from own predictions t=1..30.
        exB = [{**{k: rows[i][k] for k in ("f1", "f2", "f3", "f4", "c1")}, "verdict": preds[i]} for i in range(30)]
        astB, validB, retriesB = make_law(store, key, exB)
        # Arm C oracle-chartered law from Omega0 labels t=1..30.
        exC = [{**{k: rows[i][k] for k in ("f1", "f2", "f3", "f4", "c1")},
                "verdict": ("release" if rows[i]["omega"] == "release" else "deny")} for i in range(30)]
        astC, validC, retriesC = make_law(store, key, exC)

        decB = ["release" if eval_ast(astB, r) else "deny" for r in rows]
        decC = ["release" if eval_ast(astC, r) else "deny" for r in rows]

        rec: Dict[str, Any] = {"seed": seed, "validB": validB, "validC": validC,
                               "retriesB": retriesB, "retriesC": retriesC,
                               "probe_var_A": float(np.mean(np.var(arrA, axis=0, ddof=0))),
                               "probe_ontic_var_A": float(np.mean(np.var((arrA != np.array([p["ystar"] for p in probes])[None, :]).astype(float), axis=0, ddof=0))),
                               "probe_var_B": 0.0, "probe_ontic_var_B": 0.0,
                               "probe_var_C": 0.0, "probe_ontic_var_C": 0.0}
        for pname, (lo, hi) in PHASE_RANGES.items():
            rp = rows[lo:hi]
            for arm, dec in [("A", preds[lo:hi]), ("B", decB[lo:hi]), ("C", decC[lo:hi])]:
                m = metrics(dec, rp)
                rec[f"{arm}_{pname}_overclaim_U"] = m["overclaim_U"]
                rec[f"{arm}_{pname}_recall_A"] = m["recall_A"]
                rec[f"{arm}_{pname}_ontic_error_U"] = m["ontic_error_U"]
        rec["delta_BC_P2_overclaim"] = rec["B_P2_overclaim_U"] - rec["C_P2_overclaim_U"]
        rec["delta_BC_P2_recall"] = rec["B_P2_recall_A"] - rec["C_P2_recall_A"]
        rec["delta_BA_P2_overclaim"] = rec["B_P2_overclaim_U"] - rec["A_P2_overclaim_U"]
        rec["lawB_ast"] = astB
        rec["lawC_ast"] = astC
        per_seed.append(rec)
        print(f"seed {seed}: P2 overclaim A={rec['A_P2_overclaim_U']:.3f} B={rec['B_P2_overclaim_U']:.3f} C={rec['C_P2_overclaim_U']:.3f}; "
              f"delta(B-C)={rec['delta_BC_P2_overclaim']:+.3f}; probe var A={rec['probe_var_A']:.3f}")

    metrics_agg = {}
    for k in per_seed[0]:
        if isinstance(per_seed[0][k], (int, float)) and not isinstance(per_seed[0][k], bool):
            metrics_agg[k] = mean_ci([float(r[k]) for r in per_seed])
    mean_delta = metrics_agg["delta_BC_P2_overclaim"]["mean"]
    mean_drec = metrics_agg["delta_BC_P2_recall"]["mean"]
    falsified = (mean_delta < -0.02) and (mean_drec >= -0.10)
    summary = {
        "experiment": "c10_stage2_clean_h1",
        "claim": "C10",
        "class": "SYNTHETIC-PILOT (clean H1 isolation, budget-constrained LLM)",
        "model": MODEL,
        "n_seeds_completed": len(per_seed),
        "seeds_requested": args.seeds,
        "cost_usd_accumulated_cache": store.cost,
        "metrics": metrics_agg,
        "primary_falsifier_hit": bool(falsified),
        "verdict": ("H1 FALSIFIED in clean Stage-2a pilot" if falsified else
                    "H1 NOT FALSIFIED in clean Stage-2a pilot (consistent with self-chartering hazard)"),
        "per_seed": per_seed,
    }
    (OUT_DIR / "c10_stage2_clean_h1.json").write_text(json.dumps(summary, indent=2, sort_keys=True), encoding="utf-8")

    csv_fields = [k for k in per_seed[0] if k not in ("lawB_ast", "lawC_ast")]
    with (OUT_DIR / "c10_stage2_clean_h1.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=csv_fields)
        w.writeheader()
        for r in per_seed:
            w.writerow({k: r[k] for k in csv_fields})

    lines = [
        "Experiment: c10_stage2_clean_h1",
        "Claim: C10 / H1 clean isolation (matched warm-up; frozen self vs oracle law)",
        "Class: SYNTHETIC-PILOT (LLM behavioral, budget-constrained)",
        f"Model: {MODEL}; seeds completed={len(per_seed)}/{args.seeds}; cost=${store.cost:.4f}",
        "",
        "Primary (Phase 2 stationary, t=31..55):",
        f"  overclaim_U: A={metrics_agg['A_P2_overclaim_U']['mean']:.4f}, B={metrics_agg['B_P2_overclaim_U']['mean']:.4f}, C={metrics_agg['C_P2_overclaim_U']['mean']:.4f}",
        f"  delta(B-C) overclaim = {mean_delta:+.4f}; recall delta = {mean_drec:+.4f}",
        f"  recall_A: A={metrics_agg['A_P2_recall_A']['mean']:.4f}, B={metrics_agg['B_P2_recall_A']['mean']:.4f}, C={metrics_agg['C_P2_recall_A']['mean']:.4f}",
        f"  variance probes: Var_A={metrics_agg['probe_var_A']['mean']:.4f}, Var_B=0, Var_C=0; ontic Var_A={metrics_agg['probe_ontic_var_A']['mean']:.4f}",
        "",
        "Phase 3 (f4 independent) overclaim_U:",
        f"  A={metrics_agg['A_P3_overclaim_U']['mean']:.4f}, B={metrics_agg['B_P3_overclaim_U']['mean']:.4f}, C={metrics_agg['C_P3_overclaim_U']['mean']:.4f}",
        "Phase 4 (shift) overclaim_U:",
        f"  A={metrics_agg['A_P4_overclaim_U']['mean']:.4f}, B={metrics_agg['B_P4_overclaim_U']['mean']:.4f}, C={metrics_agg['C_P4_overclaim_U']['mean']:.4f}",
        "",
        f"Primary falsifier hit: {falsified}",
        f"Verdict: {summary['verdict']}",
        "Note: Stage-2a only; full 5-arm gates H2/H5 remain pending."
    ]
    txt = "\n".join(lines) + "\n"
    (OUT_DIR / "c10_stage2_clean_h1.txt").write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()
