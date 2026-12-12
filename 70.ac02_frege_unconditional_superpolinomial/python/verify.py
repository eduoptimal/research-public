#!/usr/bin/env python3
"""Third-party verifier for the Paper 70 Python distribution.

Checks:
  1. validate.py SHA-256 matches the manifest;
  2. every validation function source (input) re-hashes to the manifest value;
  3. every validation function's captured stdout (output) re-hashes to the manifest value;
  4. run.log / run.meta.log hashes match the manifest;
  5. optionally (--full) reruns validate.py and compares stdout hash + exit code.
"""
import argparse, contextlib, hashlib, importlib.util, io, json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCRIPT = ROOT.parent / "validate.py"
MANIFEST = ROOT / "manifest.json"
RUN_LOG = ROOT / "run.log"
META_LOG = ROOT / "run.meta.log"

def sha(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()

def load_module():
    spec = importlib.util.spec_from_file_location("p70_validate", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def function_sources(src: str):
    lines = src.splitlines()
    starts = [(i, m.group(1)) for i, line in enumerate(lines)
              if (m := re.match(r"^def\s+(verify_\w+)\s*\(", line))]
    out = {}
    for i, name in starts:
        end = len(lines) - 1
        for j in range(i + 1, len(lines)):
            if re.match(r"^(def\s|class\s|if __name__)", lines[j]):
                end = j - 1
                break
        while end > i and lines[end].strip() == "":
            end -= 1
        out[name] = "\n".join(lines[i:end + 1])
    return out

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--full", action="store_true", help="rerun validate.py and compare stdout hash")
    args = ap.parse_args()

    fails = []
    m = json.loads(MANIFEST.read_text())
    src = SCRIPT.read_text()

    if sha(src) != m["script_sha256"]:
        fails.append("validate.py SHA-256 does not match manifest")
    if sha(RUN_LOG.read_text()) != m["run_log_sha256"]:
        fails.append("run.log SHA-256 does not match manifest")
    if sha(META_LOG.read_text()) != m["run_meta_log_sha256"]:
        fails.append("run.meta.log SHA-256 does not match manifest")

    funcs = function_sources(src)
    recorded = m["validations"]
    if [v["name"] for v in recorded] != list(funcs):
        fails.append("validation names/order differ from manifest")

    mod = load_module()
    for v in recorded:
        name = v["name"]
        if name not in funcs:
            fails.append(f"{name}: missing from validate.py")
            continue
        if sha(funcs[name]) != v["source_sha256"]:
            fails.append(f"{name}: source (input) hash mismatch")
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                getattr(mod, name)()
        except Exception as exc:
            fails.append(f"{name}: raised {type(exc).__name__}")
        if sha(buf.getvalue()) != v["output_sha256"]:
            fails.append(f"{name}: output hash mismatch")

    print(f"validate.py SHA-256 : {sha(src)}")
    print(f"validations hashed  : {len(recorded)} (source=input, stdout=output)")

    if args.full:
        proc = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True)
        print(f"full rerun          : exit={proc.returncode}, stdout SHA-256 {sha(proc.stdout)}")
        if proc.returncode != 0:
            fails.append(f"validate.py exited {proc.returncode}")
        if sha(proc.stdout) != m["run_log_sha256"]:
            fails.append("validate.py stdout differs from recorded run.log")

    if fails:
        print("\nFAIL")
        for f in fails:
            print(" -", f)
        return 1
    print("\nPASS: script hash, all validation input/output hashes and logs"
          + (" and full rerun" if args.full else ""))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
