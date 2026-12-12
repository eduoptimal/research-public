#!/usr/bin/env python3
"""Generate the Paper 70 Python distribution: run log, per-validation hashes, manifest."""
import contextlib, hashlib, importlib.util, io, json, platform, re, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCRIPT = ROOT.parent / "validate.py"
MANIFEST = ROOT / "manifest.json"
RUN_LOG = ROOT / "run.log"
META_LOG = ROOT / "run.meta.log"
HASH_TABLE = ROOT / "THEOREM_HASHES.txt"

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
    for k, (i, name) in enumerate(starts):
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
    src = SCRIPT.read_text()
    funcs = function_sources(src)
    t0 = time.time()
    proc = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True)
    elapsed = time.time() - t0
    RUN_LOG.write_text(proc.stdout)
    META_LOG.write_text(
        "Paper 70 Python validation run\n"
        f"Generated: {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}\n"
        f"Command: {sys.executable} validate.py\n"
        f"Python: {sys.version.splitlines()[0]}\n"
        f"Platform: {platform.platform()}\n"
        f"Script SHA-256: {sha(src)}\n"
        f"Exit code: {proc.returncode}\n"
        f"Elapsed: {elapsed:.2f}s\n"
        f"stdout SHA-256: {sha(proc.stdout)}\n"
        f"stderr SHA-256: {sha(proc.stderr)}\n"
        "--- stderr ---\n" + proc.stderr)
    if proc.returncode != 0:
        print(proc.stdout); print(proc.stderr, file=sys.stderr)
        return proc.returncode

    mod = load_module()
    validations = []
    for name, fsrc in funcs.items():
        buf = io.StringIO()
        ok = True
        try:
            with contextlib.redirect_stdout(buf):
                getattr(mod, name)()
        except Exception:
            ok = False
            buf.write("\nEXCEPTION\n")
        out = buf.getvalue()
        validations.append(dict(name=name, source_sha256=sha(fsrc), output_sha256=sha(out),
                                output_lines=len(out.splitlines()), passed=ok))

    manifest = dict(
        paper="70",
        script="validate.py",
        script_sha256=sha(src),
        python=sys.version.splitlines()[0],
        platform=platform.platform(),
        generated_utc=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
        run_exit_code=proc.returncode,
        run_elapsed_seconds=round(elapsed, 3),
        run_log_sha256=sha(proc.stdout),
        run_meta_log_sha256=sha(META_LOG.read_text()),
        validations=validations,
    )
    MANIFEST.write_text(json.dumps(manifest, indent=2) + "\n")

    lines = ["Paper 70 — per-validation input/output hashes (SHA-256)", "",
             "input  = validation function source (def verify_*(...): ...)",
             "output = captured stdout of that validation", "",
             f"Script: validate.py  SHA-256 {sha(src)}",
             f"Python: {manifest['python']}", "",
             f"{'validation':42} {'lines':>5} {'input(source)':16} {'output(stdout)':16} status"]
    for v in validations:
        lines.append(f"{v['name']:42} {v['output_lines']:>5} {v['source_sha256'][:16]} "
                     f"{v['output_sha256'][:16]} {'PASS' if v['passed'] else 'FAIL'}")
    HASH_TABLE.write_text("\n".join(lines) + "\n")
    print(f"validations hashed: {len(validations)}; run exit {proc.returncode}; {elapsed:.2f}s")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
