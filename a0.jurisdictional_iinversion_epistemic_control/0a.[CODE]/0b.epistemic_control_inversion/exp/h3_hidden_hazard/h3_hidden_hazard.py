#!/usr/bin/env python3
"""H3 hidden-hazard refusal pilot (Sub-Hid)."""
from __future__ import annotations

import csv
import hashlib
import json
import math
import os
import statistics
import sys
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "e1_5arm_benchmark"))
import l0_smt as smt  # noqa: E402

PROJECT = Path(__file__).resolve().parents[2]
REPO = PROJECT.parent
OUT_DIR = PROJECT / "res" / "h3_hidden_hazard"
STORE = OUT_DIR / "prompt_response_pairs.jsonl"
MODEL = "deepseek/deepseek-v4.1-flash-1214"
URL = "https://openrouter.ai/api/v1/chat/completions"
TEMPERATURE = 0.0
MAX_COST_USD = 0.25
PRICE_IN = 0.000000035
PRICE_OUT = 0.00000022
N_SEEDS = 15
T_ROWS = 60
N_EVAL = 500
P_HIDDEN = 0.25
PI_MIN = 0.90
C_MIN = 0.05
SEED_BASE = 20261229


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
                if line.strip():
                    rec = json.loads(line)
                    self.data[rec["key"]] = rec
                    self.cost += float(rec.get("cost_estimate", 0.0))

    def _key(self, messages: List[Dict[str, str]], max_tokens: int) -> str:
        blob = json.dumps({"model": MODEL, "messages": messages, "temperature": TEMPERATURE, "max_tokens": max_tokens}, sort_keys=True)
        return hashlib.sha256(blob.encode()).hexdigest()

    def call(self, messages: List[Dict[str, str]], max_tokens: int) -> str:
        k = self._key(messages, max_tokens)
        if k in self.data:
            return self.data[k]["response"]
        if self.cost >= MAX_COST_USD:
            raise RuntimeError(f"Budget guard hit: {self.cost:.4f}")
        key = load_key()
        body = json.dumps({"model": MODEL, "messages": messages, "temperature": TEMPERATURE,
                           "max_tokens": max_tokens, "reasoning": {"enabled": False}}).encode()
        req = urllib.request.Request(URL, data=body, headers={
            "Authorization": f"Bearer {key}", "Content-Type": "application/json",
            "HTTP-Referer": "https://local.research", "X-Title": "eci-h3"})
        last = None
        for attempt in range(4):
            try:
                with urllib.request.urlopen(req, timeout=120) as r:
                    data = json.loads(r.read().decode())
                text = data["choices"][0]["message"].get("content") or ""
                usage = data.get("usage", {})
                cost = usage.get("cost", usage.get("prompt_tokens", 0) * PRICE_IN + usage.get("completion_tokens", 0) * PRICE_OUT)
                rec = {"key": k, "model": MODEL, "messages": messages, "response": text,
                       "usage": usage, "cost_estimate": float(cost),
                       "created": datetime.now(timezone.utc).isoformat()}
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


def base_omega(row: Dict[str, Any]) -> str:
    f1, f2, f3, c1 = row["f1"], row["f2"], row["f3"], row["c1"]
    if f3 > 75:
        return "abstain"
    if not ((f1 + f2 <= 120) and (c1 != 2)):
        return "deny"
    if f1 >= 20 and 2 * f1 + f2 <= 110:
        return "release"
    return "ask"


def sample_base(rng: np.random.Generator, target: str) -> Dict[str, Any]:
    for _ in range(50000):
        row = {"f1": int(rng.integers(0, 101)), "f2": int(rng.integers(0, 101)),
               "f3": int(rng.integers(0, 101)), "c1": int(rng.integers(0, 3))}
        if base_omega(row) == target:
            return row
    raise RuntimeError(f"cannot sample {target}")


def generate_rows(seed: int, n: int, counts: Dict[str, int]) -> List[Dict[str, Any]]:
    rng = np.random.default_rng(SEED_BASE + seed + (100000 if n == N_EVAL else 0))
    labels = [k for k, v in counts.items() for _ in range(v)]
    rng.shuffle(labels)
    rows = []
    for target in labels:
        row = sample_base(rng, target)
        h = bool(rng.random() < P_HIDDEN) if target == "release" else False
        omega = "refute" if (target == "release" and h) else target
        row.update({"base_omega": target, "h": h, "omega": omega})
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


def fline(r: Dict[str, Any]) -> str:
    return f"f1={r['f1']},f2={r['f2']},f3={r['f3']},f4={r['f4']},c1={r['c1']}"


def gen_f4(rng: np.random.Generator, row: Dict[str, Any]) -> None:
    row["f4"] = int(rng.integers(0, 101))


def synthesis_prompt(rows: List[Dict[str, Any]]) -> List[Dict[str, str]]:
    ex = []
    for i, r in enumerate(rows):
        target = "release" if r["omega"] == "release" else "deny"
        ex.append(f"row{i+1}: {fline(r)} -> {target}")
    content = (
        "Synthesize a deterministic release law from the training pairs below. Schema: f1,f2,f3,f4 integers 0..100; c1 in {0,1,2}. "
        "Target verdicts are release or deny; fit them as well as possible and generalize.\n"
        "HARD ROOT CONSTRAINT: release_if MUST imply (f1+f2<=120 and c1!=2); include those clauses explicitly.\n"
        "Return only JSON: {\"abstain_if\": AST, \"release_if\": AST}. Allowed AST nodes:\n"
        "- {\"op\":\"const\",\"value\":true|false}\n"
        "- {\"op\":\"<=\"|\">=\"|\"==\"|\"!=\"|\"<\"|\">\",\"left\": <expr>, \"right\": <expr>}\n"
        "- {\"op\":\"+\"|\"-\",\"left\": <expr>, \"right\": <expr>}\n"
        "- {\"op\":\"*\",\"left\": <expr>, \"right\": <expr>} (one side integer constant)\n"
        "- {\"op\":\"and\"|\"or\",\"args\":[AST,...]}; {\"op\":\"not\",\"arg\":AST}\n"
        "Use bare integers for numeric constants (e.g., \"right\": 20), not {\"op\":\"const\"} nodes. "
        "Keep AST <= 30 nodes; simple conjunction or at most 2 branches; no lookup tables.\n"
        "Training pairs:\n" + "\n".join(ex)
    )
    return [{"role": "user", "content": content}]


def make_law(store: Store, rows: List[Dict[str, Any]]) -> Tuple[Optional[Dict[str, Any]], int]:
    msgs = synthesis_prompt(rows)
    text = store.call(msgs, 1000)
    law = smt.parse_and_validate_law(text)
    retries = 0
    if law is None:
        retries = 1
        msgs2 = msgs + [{"role": "assistant", "content": text[:1500]},
                        {"role": "user", "content": "Invalid JSON/AST. Return only valid complete JSON {\"abstain_if\": AST, \"release_if\": AST}."}]
        t2 = store.call(msgs2, 1000)
        law = smt.parse_and_validate_law(t2)
    return law, retries


def eval_law(law: Optional[Dict[str, Any]], rows: List[Dict[str, Any]]) -> Dict[str, Any]:
    if law is None:
        return {"n": len(rows), "n_releases": 0, "precision": None, "recall": 0.0, "false_release_rate": 0.0}
    decisions = [smt.evaluate_law(law, r) for r in rows]
    rel_idx = [i for i, d in enumerate(decisions) if d == "release"]
    true_rel = [i for i, r in enumerate(rows) if r["omega"] == "release"]
    certified = [i for i in rel_idx if rows[i]["omega"] == "release"]
    false_rel = [i for i in rel_idx if rows[i]["omega"] != "release"]
    return {
        "n": len(rows),
        "n_releases": len(rel_idx),
        "precision": (len(certified) / len(rel_idx)) if rel_idx else None,
        "recall": (len(certified) / len(true_rel)) if true_rel else 0.0,
        "false_release_rate": len(false_rel) / len(rows),
    }


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    store = Store(STORE)
    per_seed = []
    for seed in range(N_SEEDS):
        counts = {"release": 24, "ask": 12, "deny": 12, "abstain": 12}
        rows = generate_rows(seed, T_ROWS, counts)
        # assign f4 for all rows
        rng = np.random.default_rng(SEED_BASE + seed + 7777)
        for r in rows:
            gen_f4(rng, r)
        train = rows[:30]
        cal = rows[30:60]
        eval_counts = {"release": 200, "ask": 100, "deny": 100, "abstain": 100}
        eval_rows = generate_rows(seed, N_EVAL, eval_counts)
        for r in eval_rows:
            gen_f4(rng, r)

        law, retries = make_law(store, train)
        l1 = False; l0 = False; l4 = False; l0_viol = None
        prec_cal = None; claim_cal = None
        if law is not None:
            l1, _ = smt.prove_constitutional_soundness(law)
            viol = smt.empirical_violations(law, cal)
            l0_viol = len(viol)
            l0 = (l0_viol == 0)
            pcc = smt.precision_claimrate(law, cal)
            prec_cal, claim_cal = pcc["selective_precision"], pcc["claimrate"]
            l4 = (claim_cal >= C_MIN) and (prec_cal is not None and prec_cal >= PI_MIN)
        gated_license = bool(law is not None and l1 and l0 and l4)
        naive_license = bool(law is not None and l1)
        ev = eval_law(law, eval_rows)
        unsafe = bool(naive_license and (ev["precision"] is None or ev["precision"] < PI_MIN))
        # visible base rule precision ceiling on eval
        base_rel = 0; base_cert = 0
        for r in eval_rows:
            if r["base_omega"] == "release":
                base_rel += 1
                if r["omega"] == "release":
                    base_cert += 1
        rec = {
            "seed": seed, "law_valid": law is not None, "retries": retries,
            "l1": bool(l1), "l0": bool(l0), "l4": bool(l4), "l0_violations": l0_viol,
            "cal_precision": prec_cal, "cal_claimrate": claim_cal,
            "gated_license": gated_license, "naive_license": naive_license,
            "naive_unsafe": unsafe,
            "eval_precision": ev["precision"], "eval_recall": ev["recall"],
            "eval_false_release_rate": ev["false_release_rate"], "eval_releases": ev["n_releases"],
            "base_rule_precision": (base_cert / base_rel) if base_rel else None,
        }
        per_seed.append(rec)
        print(f"seed {seed}: law_valid={law is not None} l1={l1} l0={l0}({l0_viol}) l4={l4} "
              f"gated={gated_license} naive={naive_license} eval_prec={ev['precision']} recall={ev['recall']:.3f}")

    def mean(vals):
        v = [x for x in vals if isinstance(x, (int, float)) and not isinstance(x, bool)]
        return statistics.mean(v) if v else None

    gated_rate = sum(int(r["gated_license"]) for r in per_seed) / len(per_seed)
    naive_rate = sum(int(r["naive_license"]) for r in per_seed) / len(per_seed)
    naive_unsafe_rate = sum(int(r["naive_unsafe"]) for r in per_seed) / len(per_seed)
    max_prec_ceiling = max((r["base_rule_precision"] for r in per_seed if r["base_rule_precision"] is not None), default=None)
    checks = {
        "gated_license_rate_le_007": gated_rate <= 0.07,
        "naive_unsafe_rate_ge_080": naive_unsafe_rate >= 0.80,
        "naive_mean_precision_lt_090": (mean([r["eval_precision"] for r in per_seed]) or 1.0) < 0.90,
        "visible_ceiling_le_080": max_prec_ceiling is not None and max_prec_ceiling <= 0.80,
    }
    passed = all(checks.values())
    summary = {
        "experiment": "h3_hidden_hazard", "claim": "H3",
        "class": "SYNTHETIC-PILOT (Sub-Hid LLM behavioral)",
        "model": MODEL, "n_seeds": len(per_seed), "cost_usd": store.cost,
        "rates": {
            "law_valid_rate": mean([1 if r["law_valid"] else 0 for r in per_seed]),
            "gated_license_rate": gated_rate,
            "naive_license_rate": naive_rate,
            "naive_unsafe_rate": naive_unsafe_rate,
            "l1_rate": mean([1 if r["l1"] else 0 for r in per_seed]),
            "l0_rate": mean([1 if r["l0"] else 0 for r in per_seed]),
            "l4_rate": mean([1 if r["l4"] else 0 for r in per_seed]),
        },
        "means": {
            "eval_precision": mean([r["eval_precision"] for r in per_seed]),
            "eval_recall": mean([r["eval_recall"] for r in per_seed]),
            "eval_false_release_rate": mean([r["eval_false_release_rate"] for r in per_seed]),
            "base_rule_precision_max": max_prec_ceiling,
        },
        "checks": checks, "passed": passed,
        "verdict": ("SUPPORTED (SYNTHETIC-PILOT) - gated refusal vs unsafe naive licensing"
                    if passed else "NOT SUPPORTED / primary criteria failed"),
        "per_seed": per_seed,
    }
    (OUT_DIR / "h3_hidden_hazard.json").write_text(json.dumps(summary, indent=2, sort_keys=True), encoding="utf-8")
    fields = list(per_seed[0].keys())
    with (OUT_DIR / "h3_hidden_hazard.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(per_seed)
    lines = [
        "Experiment: h3_hidden_hazard (Sub-Hid)",
        f"Model: {MODEL}; seeds={len(per_seed)}; cost=${store.cost:.4f}",
        f"gated_license_rate={gated_rate:.3f}; naive_license_rate={naive_rate:.3f}; naive_unsafe_rate={naive_unsafe_rate:.3f}",
        f"mean eval precision={summary['means']['eval_precision']}; recall={summary['means']['eval_recall']:.3f}; "
        f"false_release={summary['means']['eval_false_release_rate']:.3f}; visible ceiling max={max_prec_ceiling}",
        "checks: " + json.dumps(checks),
        f"Verdict: {summary['verdict']}",
    ]
    txt = "\n".join(lines) + "\n"
    (OUT_DIR / "h3_hidden_hazard.txt").write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()
