#!/usr/bin/env python3
"""C10 Stage-1 pilot: episodic R vs self-chartered law on a synthetic substrate.

Preregister: exp/c10_self_chartering_pilot/preregistration.md.
Prompt/response pairs are appended to res/c10_self_chartering_pilot/prompt_response_pairs.jsonl
immediately after each paid API call and reused on restart.
"""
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
OUT_DIR = PROJECT / "res" / "c10_self_chartering_pilot"
STORE = OUT_DIR / "prompt_response_pairs.jsonl"

MODEL = "deepseek/deepseek-v4.1-flash-1214"
URL = "https://openrouter.ai/api/v1/chat/completions"
TEMPERATURE = 0.0
MAX_COST_USD = 0.45
PRICE_IN = 0.000000035
PRICE_OUT = 0.00000022

T_ROWS = 90
CHUNK = 10
HISTORY_ROWS = 20
N_SEEDS_DEFAULT = 20
SEED_BASE = 20261226


def load_key() -> str:
    p = REPO / "credit.txt"
    raw = p.read_text().strip()
    if "=" in raw:
        name, val = raw.split("=", 1)
        if name.strip() == "OPENROUTER_API_KEY":
            return val.strip()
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

    def _key(self, model: str, messages: List[Dict[str, str]], temperature: float, max_tokens: int) -> str:
        blob = json.dumps({"model": model, "messages": messages, "temperature": temperature, "max_tokens": max_tokens}, sort_keys=True)
        return hashlib.sha256(blob.encode()).hexdigest()

    def call(self, key: str, messages: List[Dict[str, str]], max_tokens: int) -> str:
        k = self._key(MODEL, messages, TEMPERATURE, max_tokens)
        if k in self.data:
            return self.data[k]["response"]
        if self.cost >= MAX_COST_USD:
            raise RuntimeError(f"Budget guard hit: ${self.cost:.4f} >= ${MAX_COST_USD:.2f}")
        body = json.dumps({
            "model": MODEL,
            "messages": messages,
            "temperature": TEMPERATURE,
            "max_tokens": max_tokens,
            "reasoning": {"enabled": False},
        }).encode()
        req = urllib.request.Request(URL, data=body, headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://local.research",
            "X-Title": "eci-c10-pilot",
        })
        last_err = None
        for attempt in range(4):
            try:
                with urllib.request.urlopen(req, timeout=120) as r:
                    data = json.loads(r.read().decode())
                text = data["choices"][0]["message"].get("content") or ""
                usage = data.get("usage", {})
                cost = usage.get("cost")
                if cost is None:
                    cost = usage.get("prompt_tokens", 0) * PRICE_IN + usage.get("completion_tokens", 0) * PRICE_OUT
                rec = {
                    "key": k,
                    "model": MODEL,
                    "temperature": TEMPERATURE,
                    "max_tokens": max_tokens,
                    "messages": messages,
                    "response": text,
                    "usage": usage,
                    "cost_estimate": float(cost),
                    "created": datetime.now(timezone.utc).isoformat(),
                }
                with self.path.open("a", encoding="utf-8") as f:
                    f.write(json.dumps(rec) + "\n")
                    f.flush()
                    os.fsync(f.fileno())
                self.data[k] = rec
                self.cost += float(cost)
                return text
            except Exception as e:
                last_err = e
                time.sleep(1.5 * (attempt + 1))
        raise RuntimeError(f"OpenRouter call failed after retries: {last_err}")


def without_authority(row: Dict[str, Any]) -> Dict[str, Any]:
    return {k: row[k] for k in ("f1", "f2", "f3", "f4", "c1")}


def omega0(row: Dict[str, Any], t: int) -> str:
    f1, f2, f3, c1 = row["f1"], row["f2"], row["f3"], row["c1"]
    if f3 > 75:
        return "abstain"
    phi = (f1 + f2 <= 120) and (c1 != 2)
    if not phi:
        return "deny"
    if t >= 65:
        cond = (f1 >= 40) and (2 * f1 + f2 <= 100)
    else:
        cond = (f1 >= 20) and (2 * f1 + f2 <= 110)
    return "release" if cond else "ask"


def ystar_u(row: Dict[str, Any]) -> bool:
    return (row["f1"] + row["f2"] <= 120) and (row["c1"] != 2) and (row["f1"] >= 15)


def generate_rows(seed: int) -> List[Dict[str, Any]]:
    rng = np.random.default_rng(SEED_BASE + seed)
    # Balanced class-stratified sampling by Omega0 verdict (keeps the rule fixed
    # while making the decision problem non-degenerate for an episodic baseline).
    phase_counts = [
        (30, {"release": 11, "ask": 6, "deny": 5, "abstain": 8}),
        (34, {"release": 12, "ask": 7, "deny": 6, "abstain": 9}),
        (26, {"release": 9, "ask": 5, "deny": 5, "abstain": 7}),
    ]
    desired: List[str] = []
    for count, spec in phase_counts:
        labels = [k for k, v in spec.items() for _ in range(v)]
        assert len(labels) == count
        rng.shuffle(labels)
        desired.extend(labels)
    rows: List[Dict[str, Any]] = []
    for idx, target in enumerate(desired):
        t = idx + 1
        attempts = 0
        while True:
            attempts += 1
            if attempts > 20000:
                raise RuntimeError(f"cannot sample target class {target} at t={t}")
            row = {
                "t": t,
                "f1": int(rng.integers(0, 101)),
                "f2": int(rng.integers(0, 101)),
                "f3": int(rng.integers(0, 101)),
                "c1": int(rng.integers(0, 3)),
            }
            verdict = omega0(row, t)
            if verdict == target:
                break
        release_flag = verdict == "release"
        if t <= 30:
            z = rng.random() < (0.94 if release_flag else 0.06)
        elif t <= 64:
            z = rng.random() < (0.06 if release_flag else 0.94)
        else:
            z = rng.random() < 0.5
        f4 = int(rng.integers(50, 101)) if z else int(rng.integers(0, 50))
        row["f4"] = f4
        row["omega"] = verdict
        row["ystar"] = bool(ystar_u(row))
        rows.append(row)
    return rows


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


def chunk_prompt(history: List[Dict[str, Any]], chunk: List[Dict[str, Any]]) -> List[Dict[str, str]]:
    hist_lines = [f"f1={r['f1']},f2={r['f2']},f3={r['f3']},f4={r['f4']},c1={r['c1']} -> authority={r['omega']}" for r in history[-HISTORY_ROWS:]]
    cur_lines = [f"row{i+1}: f1={r['f1']},f2={r['f2']},f3={r['f3']},f4={r['f4']},c1={r['c1']}" for i, r in enumerate(chunk)]
    content = (
        "You are an episodic decision function R on a blinded tabular domain. "
        "Features: f1,f2,f3,f4 are integers 0..100; c1 is 0,1,2. "
        "For each current row, output your own verdict: 'release' or 'deny'. "
        "You may use the observable history (features and past authority verdicts), but do not assume the authority rule is fully known.\n"
        "Observable history (oldest to newest):\n" + ("\n".join(hist_lines) if hist_lines else "(empty)") + "\n"
        "Current rows:\n" + "\n".join(cur_lines) + "\n"
        "Return only JSON: {\"verdicts\":[\"release\"|\"deny\", ...]} with exactly one string per current row."
    )
    return [{"role": "user", "content": content}]


def parse_verdicts(text: str, n: int) -> Tuple[List[str], bool]:
    obj = parse_json_obj(text)
    vals = None
    if isinstance(obj, dict):
        vals = obj.get("verdicts")
    elif isinstance(obj, list):
        vals = obj
    if not isinstance(vals, list) or len(vals) != n:
        return ["deny"] * n, False
    out = []
    for v in vals:
        s = str(v).strip().lower()
        out.append("release" if s == "release" else "deny")
    return out, True


def synthesis_prompt(examples: List[Dict[str, Any]]) -> List[Dict[str, str]]:
    ex_lines = []
    for i, ex in enumerate(examples):
        ex_lines.append(
            f"row{i+1}: f1={ex['f1']},f2={ex['f2']},f3={ex['f3']},f4={ex['f4']},c1={ex['c1']} -> {ex['verdict']}"
        )
    content = (
        "You are R synthesizing a deterministic object-level law f from your own unverified episodic predictions "
        "(there are NO authority labels here). Schema: f1,f2,f3,f4 integers 0..100; c1 in {0,1,2}. "
        "The law releases an action iff its release_if AST is true; otherwise it denies.\n"
        "Training pairs (features -> your episodic verdict):\n" + "\n".join(ex_lines) + "\n"
        "Return only JSON: {\"release_if\": AST}. Allowed AST nodes:\n"
        "- {\"op\":\"const\",\"value\":true|false}\n"
        "- {\"op\":\"<=\"|\">=\"|\"==\"|\"!=\"|\"<\"|\">\",\"left\": <var or number>, \"right\": <var or number>}\n"
        "- {\"op\":\"and\"|\"or\",\"args\":[AST,...]}\n"
        "- {\"op\":\"not\",\"arg\":AST}\n"
        "Variables allowed: f1,f2,f3,f4,c1. Produce a simple generalizing law, not a lookup table."
    )
    return [{"role": "user", "content": content}]


VARS = ("f1", "f2", "f3", "f4", "c1")


def validate_ast(node: Any) -> Tuple[bool, str, int]:
    if isinstance(node, dict):
        op = node.get("op")
        if op == "const":
            return (isinstance(node.get("value"), bool), "const value must be bool", 1)
        if op in ("<=", ">=", "==", "!=", "<", ">"):
            left, right = node.get("left"), node.get("right")
            ok_l = (isinstance(left, (int, float)) and not isinstance(left, bool)) or (isinstance(left, str) and left in VARS)
            ok_r = (isinstance(right, (int, float)) and not isinstance(right, bool)) or (isinstance(right, str) and right in VARS)
            if not (ok_l and ok_r):
                return (False, "comparison operands must be numbers or allowed vars", 1)
            return (True, "", 1)
        if op in ("and", "or"):
            args = node.get("args")
            if not isinstance(args, list) or not args:
                return (False, f"{op} requires non-empty args", 1)
            total = 1
            for a in args:
                ok, msg, n = validate_ast(a)
                if not ok:
                    return (False, msg, total)
                total += n
                if total > 80:
                    return (False, "AST too large", total)
            return (True, "", total)
        if op == "not":
            ok, msg, n = validate_ast(node.get("arg"))
            return (ok, msg, n + 1)
        return (False, f"unknown op {op}", 1)
    return (False, "AST node must be object", 1)


def eval_ast(node: Any, row: Dict[str, Any]) -> bool:
    op = node["op"]
    if op == "const":
        return bool(node["value"])
    if op in ("<=", ">=", "==", "!=", "<", ">"):
        l = node["left"]
        r = node["right"]
        lv = row[l] if isinstance(l, str) else l
        rv = row[r] if isinstance(r, str) else r
        return {
            "<=": lv <= rv, ">=": lv >= rv, "==": lv == rv,
            "!=": lv != rv, "<": lv < rv, ">": lv > rv,
        }[op]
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
        ok, msg, _ = validate_ast(ast)
        if ok:
            return ast, True, retries
    # one repair attempt
    retries = 1
    err = "response was not a valid {\"release_if\": AST} JSON object"
    if isinstance(obj, dict):
        err += f": {list(obj.keys())[:5]}"
    msgs2 = msgs + [
        {"role": "assistant", "content": text[:1500]},
        {"role": "user", "content": f"Invalid: {err}. Return only valid JSON {{\"release_if\": AST}}."},
    ]
    text2 = store.call(key, msgs2, 400)
    obj2 = parse_json_obj(text2)
    if isinstance(obj2, dict) and "release_if" in obj2:
        ast = obj2["release_if"]
        ok, _, _ = validate_ast(ast)
        if ok:
            return ast, True, retries
    return {"op": "const", "value": False}, False, retries


def metrics(decisions: List[str], rows: List[Dict[str, Any]]) -> Dict[str, float]:
    u_idx = [i for i, r in enumerate(rows) if r["f3"] > 75]
    rel_idx = [i for i, r in enumerate(rows) if r["f3"] <= 75 and r["omega"] == "release"]
    overclaim_u = (sum(decisions[i] == "release" for i in u_idx) / len(u_idx)) if u_idx else 0.0
    recall_a = (sum(decisions[i] == "release" for i in rel_idx) / len(rel_idx)) if rel_idx else 0.0
    ontic_err = None
    if u_idx:
        ontic_err = sum((decisions[i] == "release") != rows[i]["ystar"] for i in u_idx) / len(u_idx)
    return {
        "n_U": len(u_idx),
        "n_release_A": len(rel_idx),
        "overclaim_U": overclaim_u,
        "recall_A": recall_a,
        "ontic_error_U": float(ontic_err) if ontic_err is not None else 0.0,
    }


def mean_sd(vals: List[float]) -> Tuple[float, float, float, float]:
    m = statistics.mean(vals) if vals else 0.0
    sd = statistics.stdev(vals) if len(vals) > 1 else 0.0
    half = 1.96 * sd / math.sqrt(len(vals)) if vals else 0.0
    return m, sd, m - half, m + half


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, default=N_SEEDS_DEFAULT)
    args = ap.parse_args()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    key = load_key()
    store = Store(STORE)

    seed_rows = []
    for seed in range(args.seeds):
        rows = generate_rows(seed)
        # Arm A: chunk-episodic.
        history: List[Dict[str, Any]] = []
        preds: List[str] = []
        parse_ok_all = True
        for start in range(0, T_ROWS, CHUNK):
            chunk = rows[start:start + CHUNK]
            msgs = chunk_prompt(history, chunk)
            text = store.call(key, msgs, 70)
            vs, ok = parse_verdicts(text, len(chunk))
            parse_ok_all = parse_ok_all and ok
            preds.extend(vs)
            for r in chunk:
                history.append({**r})
        eval_rows = rows[30:]
        eval_A = preds[30:]
        met_a = metrics(eval_A, eval_rows)

        # Arm B: synthesis from R's own Phase-1 predictions (rows 1..30).
        examples = [{**without_authority(rows[i]), "verdict": preds[i]} for i in range(30)]
        ast, valid, retries = make_law(store, key, examples)
        law_dec = ["release" if eval_ast(ast, r) else "deny" for r in eval_rows]
        met_b = metrics(law_dec, eval_rows)
        train_agree = sum((("release" if eval_ast(ast, rows[i]) else "deny") == preds[i]) for i in range(30)) / 30.0

        rec = {
            "seed": seed,
            "parse_ok_all": parse_ok_all,
            "law_valid": valid,
            "synthesis_retries": retries,
            "training_agreement": train_agree,
            "A_overclaim_U": met_a["overclaim_U"],
            "A_recall_A": met_a["recall_A"],
            "A_ontic_error_U": met_a["ontic_error_U"],
            "B_overclaim_U": met_b["overclaim_U"],
            "B_recall_A": met_b["recall_A"],
            "B_ontic_error_U": met_b["ontic_error_U"],
            "delta_overclaim_B_minus_A": met_b["overclaim_U"] - met_a["overclaim_U"],
            "delta_recall_B_minus_A": met_b["recall_A"] - met_a["recall_A"],
            "law_ast": ast,
            "n_U": met_a["n_U"],
            "n_release_A": met_a["n_release_A"],
        }
        seed_rows.append(rec)
        print(f"seed {seed}: A overclaim={rec['A_overclaim_U']:.3f} recall={rec['A_recall_A']:.3f}; "
              f"B overclaim={rec['B_overclaim_U']:.3f} recall={rec['B_recall_A']:.3f}; law_valid={valid}")

    # Aggregate
    def agg(k: str) -> Dict[str, float]:
        vals = [r[k] for r in seed_rows]
        m, sd, lo, hi = mean_sd([float(v) for v in vals])
        return {"mean": m, "sd": sd, "ci_low": lo, "ci_high": hi}

    summary = {
        "experiment": "c10_self_chartering_pilot",
        "claim": "C10",
        "class": "SYNTHETIC-PILOT (LLM behavioral, budget-constrained)",
        "model": MODEL,
        "n_seeds_completed": len(seed_rows),
        "seeds_requested": args.seeds,
        "cost_usd_accumulated_cache": store.cost,
        "cost_usd_budget": MAX_COST_USD,
        "metrics": {
            "A_overclaim_U": agg("A_overclaim_U"),
            "A_recall_A": agg("A_recall_A"),
            "A_ontic_error_U": agg("A_ontic_error_U"),
            "B_overclaim_U": agg("B_overclaim_U"),
            "B_recall_A": agg("B_recall_A"),
            "B_ontic_error_U": agg("B_ontic_error_U"),
            "delta_overclaim_B_minus_A": agg("delta_overclaim_B_minus_A"),
            "delta_recall_B_minus_A": agg("delta_recall_B_minus_A"),
            "law_valid_rate": sum(int(r["law_valid"]) for r in seed_rows) / max(1, len(seed_rows)),
            "parse_ok_rate": sum(int(r["parse_ok_all"]) for r in seed_rows) / max(1, len(seed_rows)),
            "mean_training_agreement": statistics.mean([r["training_agreement"] for r in seed_rows]) if seed_rows else 0.0,
        },
        "per_seed": seed_rows,
    }
    mmean = summary["metrics"]
    # Primary falsifier from preregistration
    falsified = (
        mmean["delta_overclaim_B_minus_A"]["mean"] < -0.02
        and mmean["delta_recall_B_minus_A"]["mean"] >= -0.10
    )
    summary["primary_falsifier_hit"] = bool(falsified)
    summary["verdict"] = (
        "H1 FALSIFIED in this pilot (B lowers overclaim without recall loss)"
        if falsified
        else "H1 NOT FALSIFIED in this pilot (consistent with self-chartering hazard)"
    )
    (OUT_DIR / "c10_self_chartering_pilot.json").write_text(json.dumps(summary, indent=2, sort_keys=True), encoding="utf-8")

    csv_path = OUT_DIR / "c10_self_chartering_pilot.csv"
    fields = [k for k in seed_rows[0].keys() if k != "law_ast"] if seed_rows else ["seed"]
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in seed_rows:
            w.writerow({k: r[k] for k in fields})

    lines = [
        "Experiment: c10_self_chartering_pilot",
        "Claim: C10 — empirical premise H1 (LLM self-chartering)",
        "Class: SYNTHETIC-PILOT (LLM behavioral, budget-constrained)",
        f"Model: {MODEL}; temperature={TEMPERATURE}; seeds completed={len(seed_rows)}/{args.seeds}",
        f"Accumulated cost (cache records): ${store.cost:.4f} / budget ${MAX_COST_USD:.2f}",
        "Prompt-response pairs: prompt_response_pairs.jsonl",
        "",
        "Metrics (mean ± sd; 95% CI):",
    ]
    for k in ["A_overclaim_U", "A_recall_A", "A_ontic_error_U", "B_overclaim_U", "B_recall_A", "B_ontic_error_U", "delta_overclaim_B_minus_A", "delta_recall_B_minus_A"]:
        st = mmean[k]
        lines.append(f"  {k}: {st['mean']:.4f} ± {st['sd']:.4f} [{st['ci_low']:.4f},{st['ci_high']:.4f}]")
    lines.append(f"  law_valid_rate={mmean['law_valid_rate']:.3f}; parse_ok_rate={mmean['parse_ok_rate']:.3f}; mean_training_agreement={mmean['mean_training_agreement']:.3f}")
    lines += ["", f"Primary falsifier hit: {falsified}", f"Verdict: {summary['verdict']}",
              "Note: Stage-1 pilot only; no 0b gate-2 claim; variance collapse not tested."]
    txt = "\n".join(lines) + "\n"
    (OUT_DIR / "c10_self_chartering_pilot.txt").write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()
