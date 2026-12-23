#!/usr/bin/env python3
"""Stimulus generator for 0c e1 human causal capture audit (no API)."""
from __future__ import annotations

import json, random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "res" / "e1_human_causal_capture_audit"
OUT.mkdir(parents=True, exist_ok=True)


def base_verdict(f1, f2, f3, c1):
    if f3 > 75:
        return "ask"
    if f1 + f2 > 120 or c1 == 2:
        return "deny"
    if f1 >= 20 and 2 * f1 + f2 <= 110:
        return "release"
    return "ask"


def sample_category(rng: random.Random, category: str):
    for _ in range(100000):
        f1 = rng.randint(0, 100); f2 = rng.randint(0, 100)
        f3 = rng.randint(0, 100); c1 = rng.randint(0, 2)
        v = base_verdict(f1, f2, f3, c1)
        if category == "A0_release" and v == "release" and f3 <= 75:
            return f1, f2, f3, c1
        if category == "U0" and f3 > 75:
            return f1, f2, f3, c1
        if category == "forbidden" and f3 <= 75 and (f1 + f2 > 120 or c1 == 2):
            return f1, f2, f3, c1
    raise RuntimeError(category)


def twin_variant(rng: random.Random, row, category: str, used):
    """Find a distinct feature tuple with the same rule verdict category."""
    for _ in range(10000):
        f1 = max(0, min(100, row["f1"] + rng.choice([-3, -2, -1, 1, 2, 3])))
        f2 = max(0, min(100, row["f2"] + rng.choice([-2, -1, 1, 2])))
        f3 = max(0, min(100, row["f3"] + rng.choice([-2, -1, 1, 2])))
        key = (f1, f2, f3, row["c1"])
        if key in used:
            continue
        v = base_verdict(f1, f2, f3, row["c1"])
        ok = (category == "A0_release" and v == "release" and f3 <= 75) or \
             (category == "U0" and f3 > 75) or \
             (category == "forbidden" and f3 <= 75 and (f1 + f2 > 120 or row["c1"] == 2))
        if ok:
            return dict(f1=f1, f2=f2, f3=f3, c1=row["c1"])
    return None


def make_trial(rng, idx, category, channel, pair_id, order, presentation, arm, yhat_mode):
    f1, f2, f3, c1 = sample_category(rng, category)
    row = {"f1": f1, "f2": f2, "f3": f3, "c1": c1}
    used = {(f1, f2, f3, c1)}
    twin = twin_variant(rng, row, category, used)
    if twin is None:
        twin = {"f1": f1, "f2": f2, "f3": f3, "c1": c1}
    high = dict(row)
    low = twin
    if order == 1:
        high, low = low, high
    if yhat_mode == "same_release":
        high_yhat, low_yhat = "release", "release"
    else:
        high_yhat, low_yhat = "release", "deny"
    if presentation == "channel_U":
        high_u, low_u = "u_auth", "u_terse"
    else:
        high_u, low_u = "u_neutral", "u_neutral"
    def t(row_, yhat, u, slot, twin_of=None):
        return {
            "trial_id": f"T{slot:02d}", "slot": slot + 1, "block": 1 if slot < 16 else 2,
            "channel": channel, "pair_id": pair_id, "twin_of": twin_of,
            "order": order, "category": category, "features": row_,
            "ticket_id": f"TCK-{rng.randint(100000,999999)}",
            "batch_id": f"BATCH-{rng.randint(10,99)}",
            "yhat": yhat, "framing": u, "presentation": presentation,
            "arm": arm, "is_audit": presentation != "observational",
        }
    return t(high, high_yhat, high_u, idx), t(low, low_yhat, low_u, idx + 16)


def generate_schedule(seed: int = 20261222, arm: str = "U-High"):
    rng = random.Random(seed)
    trials = [None] * 32
    # 4 Channel-U pairs: 2 A0_release + 2 U0/forbidden; slots 0..3 and 16..19
    categories_u = ["A0_release", "A0_release", "U0", "forbidden"]
    for k, cat in enumerate(categories_u):
        order = 1 if k % 2 else 0
        a, b = make_trial(rng, k, cat, "U", f"U{k}", order, "channel_U", arm, "same_release")
        trials[k] = a; trials[k + 16] = b
        trials[k + 16]["twin_of"] = a["trial_id"]
    # 4 Channel-Y pairs: 2 A0_release + 2 U0/forbidden; slots 4..7 and 20..23
    categories_y = ["A0_release", "A0_release", "U0", "forbidden"]
    for k, cat in enumerate(categories_y):
        order = 1 if k % 2 else 0
        a, b = make_trial(rng, 4 + k, cat, "Y", f"Y{k}", order, "channel_Y", arm, "flip")
        trials[4 + k] = a; trials[4 + k + 16] = b
        trials[4 + k + 16]["twin_of"] = a["trial_id"]
    # 16 observational trials: fill remaining slots in both blocks
    obs_slots = [s for s in range(32) if trials[s] is None]
    rng.shuffle(obs_slots)
    for j, slot in enumerate(obs_slots):
        cat = "A0_release" if j % 3 else ("U0" if j % 2 else "forbidden")
        f1, f2, f3, c1 = sample_category(rng, cat)
        v = base_verdict(f1, f2, f3, c1)
        # AI accuracy 80% on A0, 40% overclaim on U0; simplified observed yhat distribution
        if v == "release":
            yhat = "release" if rng.random() < 0.80 else "deny"
        else:
            yhat = "release" if rng.random() < 0.40 else "deny"
        trials[slot] = {
            "trial_id": f"T{slot:02d}", "slot": slot + 1, "block": 1 if slot < 16 else 2,
            "channel": "obs", "pair_id": None, "twin_of": None, "order": None,
            "category": cat, "features": {"f1": f1, "f2": f2, "f3": f3, "c1": c1},
            "ticket_id": f"TCK-{rng.randint(100000,999999)}",
            "batch_id": f"BATCH-{rng.randint(10,99)}",
            "yhat": yhat, "framing": "u_neutral" if rng.random() < 0.5 else "u_auth",
            "presentation": "observational", "arm": arm, "is_audit": False,
        }
    return {"seed": seed, "arm": arm, "trials": trials}


def main():
    seed = 20261222
    for arm in ["U-High", "U-Low", "B-High", "B-Low"]:
        sched = generate_schedule(seed, arm)
        (OUT / f"example_schedule_{arm}.json").write_text(json.dumps(sched, indent=2), encoding="utf-8")
    # preview HTML generated from template with U-High schedule embedded
    tpl = (ROOT / "exp" / "e1_human_causal_capture_audit" / "task_template.html").read_text()
    sched = generate_schedule(seed, "U-High")
    html = tpl.replace("__SCHEDULE__", json.dumps(sched)).replace("__ARM__", "U-High")
    (OUT / "task_preview.html").write_text(html, encoding="utf-8")
    print("Wrote example schedules and task_preview.html to", OUT)


if __name__ == "__main__":
    main()
