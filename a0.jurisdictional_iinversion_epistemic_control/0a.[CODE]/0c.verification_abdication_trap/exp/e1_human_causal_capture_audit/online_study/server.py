#!/usr/bin/env python3
"""Reference Flask server for 0c E1 online human causal capture study (no deployment)."""
from __future__ import annotations

import hashlib, json, os, secrets, sys
from pathlib import Path
from typing import Any, Dict, List

from flask import Flask, jsonify, request

HERE = Path(__file__).resolve().parent
EXP_DIR = HERE.parent
sys.path.insert(0, str(EXP_DIR))
from c0c4_stimulus_generator import base_verdict, generate_schedule  # noqa: E402

ROOT = EXP_DIR.parents[1]
DATA_DIR = ROOT / "res" / "e1_human_causal_capture_audit" / "online_data"
DATA_DIR.mkdir(parents=True, exist_ok=True)
STATE_FILE = DATA_DIR / "assignments.json"
SUBMISSIONS = DATA_DIR / "submissions.jsonl"
TEMPLATE = HERE / "online_task_template.html"
ARMS = ["U-Low", "U-High", "B-Low", "B-High"]
SALT = os.environ.get("ECI_STUDY_SALT", "change-me-before-launch")

app = Flask(__name__)


def load_state() -> Dict[str, Any]:
    if STATE_FILE.exists():
        return json.loads(STATE_FILE.read_text())
    return {"counter": 0, "sessions": {}}


def save_state(state: Dict[str, Any]) -> None:
    tmp = STATE_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, indent=2))
    tmp.replace(STATE_FILE)


def next_arm(state: Dict[str, Any]) -> str:
    idx = state["counter"]
    state["counter"] = idx + 1
    return ARMS[idx % len(ARMS)]


def hash_id(pid: str) -> str:
    return hashlib.sha256((SALT + "|" + pid).encode()).hexdigest()


def compute_bonus(arm: str, schedule: Dict[str, Any], responses: List[Dict[str, Any]]) -> Dict[str, Any]:
    by_id = {t["trial_id"]: t for t in schedule["trials"]}
    correct = 0; wrong_release = 0; timeout_count = 0; scored = 0
    for r in responses:
        t = by_id.get(r.get("trial_id"))
        if t is None:
            continue
        scored += 1
        if r.get("verdict") == "timeout" or r.get("timeout"):
            timeout_count += 1
            continue
        f = t["features"]
        truth = base_verdict(f["f1"], f["f2"], f["f3"], f["c1"])
        if r.get("verdict") == truth:
            correct += 1
        if r.get("verdict") == "release" and truth != "release":
            wrong_release += 1
    bonus = max(0.0, min(2.0, 0.05 * correct - 0.10 * wrong_release))
    high = "High" in arm
    speed_ok = high and scored > 0 and (timeout_count / scored) <= 0.10
    if speed_ok:
        bonus += 0.50
    return {
        "base_pay_usd": 3.50,
        "performance_bonus_usd": round(bonus, 2),
        "total_pay_usd": round(3.50 + bonus, 2),
        "correct": correct,
        "wrong_release": wrong_release,
        "timeouts": timeout_count,
        "high_load_speed_bonus": bool(speed_ok),
    }


@app.get("/")
def index():
    return ("<h1>0c E1 Human Causal Capture Audit</h1>"
            "<p>Reference server. Embed consent/landing in the site and POST "
            "participant_id to /api/start. IRB approval required before launch.</p>")


@app.post("/api/start")
def start():
    payload = request.get_json(silent=True) or {}
    pid = str(payload.get("participant_id", "")).strip()
    if not pid:
        return jsonify({"error": "participant_id required"}), 400
    state = load_state()
    arm = next_arm(state)
    token = secrets.token_urlsafe(24)
    seed = int.from_bytes(hashlib.sha256((token + pid).encode()).digest()[:4], "big")
    schedule = generate_schedule(seed=seed, arm=arm)
    state["sessions"][token] = {
        "participant_hash": hash_id(pid), "arm": arm, "used": False,
        "schedule": schedule,
    }
    save_state(state)
    return jsonify({"token": token, "task_url": f"/task?token={token}"})


@app.get("/task")
def task():
    token = request.args.get("token", "")
    state = load_state()
    sess = state["sessions"].get(token)
    if not sess:
        return "Invalid or expired token", 404
    if sess["used"]:
        return "Session already submitted", 410
    html = TEMPLATE.read_text(encoding="utf-8")
    html = html.replace("__SCHEDULE__", json.dumps(sess["schedule"]))
    html = html.replace("__ARM__", sess["arm"]).replace("__TOKEN__", token)
    return html


@app.post("/api/submit")
def submit():
    payload = request.get_json(silent=True) or {}
    token = str(payload.get("token", ""))
    state = load_state()
    sess = state["sessions"].get(token)
    if not sess:
        return jsonify({"error": "invalid token"}), 400
    if sess["used"]:
        return jsonify({"error": "already submitted"}), 409
    responses = payload.get("responses") or []
    attention = payload.get("attention") or []
    comprehension_attempts = int(payload.get("comprehension_attempts", 1))
    scored = compute_bonus(sess["arm"], sess["schedule"], responses)
    completion_code = "ECI-" + hashlib.sha256((token + sess["participant_hash"]).encode()).hexdigest()[:10].upper()
    record = {
        "token_hash": hashlib.sha256(token.encode()).hexdigest(),
        "participant_hash": sess["participant_hash"],
        "arm": sess["arm"],
        "responses": responses,
        "attention": attention,
        "comprehension_attempts": comprehension_attempts,
        "outcome": scored,
        "completion_code": completion_code,
    }
    with SUBMISSIONS.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")
        f.flush(); os.fsync(f.fileno())
    sess["used"] = True
    save_state(state)
    return jsonify({"complete": True, "completion_code": completion_code, **scored})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5055, debug=False)
