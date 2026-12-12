#!/usr/bin/env python3
"""Build manifest, theorem hash table, and compile log for Paper 70's six final modules."""
import hashlib, json, os, re, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
MK = Here = None
FILES = ["Theorem3_1.lean", "Theorem3_2.lean", "Theorem4_1.lean",
         "Lemmas2_1_to_2_3.lean", "Lemma6_2.lean", "Theorem7_1.lean"]
LAKE = HERE.parent.parent.parent  # unused
REPO_ROOT = HERE.parents[1] if HERE.name == 'lean' else HERE.parents[1]
LEAN_DIR = REPO_ROOT / '3.complexity_avg_case' / 'lean_mathlib'

def sha(t: str) -> str:
    return hashlib.sha256(t.encode()).hexdigest()

START = re.compile(r"^(theorem|lemma)\s+([A-Za-z0-9_'.]+)")
NEXT = re.compile(r"^(theorem|lemma|def|class|instance|section|end|namespace|open|variable|#|/--|/-!|-)")

def declarations(code: str):
    lines = code.splitlines(); out=[]; i=0
    while i < len(lines):
        m = START.match(lines[i])
        if not m:
            i += 1; continue
        start=i; j=i+1
        while j < len(lines) and not NEXT.match(lines[j]): j += 1
        end=j-1
        while end>start and lines[end].strip()=="": end-=1
        text="\n".join(lines[start:end+1])
        k=text.find(":= by")
        if k==-1: k=text.find(":=")
        stmt=text[:k].rstrip() if k>=0 else text
        proof=text[k:] if k>=0 else ""
        out.append(dict(name=m.group(2), kind=m.group(1), start_line=start+1, end_line=end+1,
                        statement_sha256=sha(stmt), proof_sha256=sha(proof),
                        declaration_sha256=sha(text)))
        i=j
    return out

toolchain=subprocess.run(['cat', str(LEAN_DIR/'lean-toolchain')],capture_output=True,text=True).stdout.strip()
lean_ver=subprocess.run([os.path.expanduser('~/.elan/bin/lean'),'--version'],capture_output=True,text=True).stdout.strip()
ml=subprocess.run(['git','-C',str(LEAN_DIR/'.lake/packages/mathlib'),'rev-parse','HEAD'],capture_output=True,text=True).stdout.strip()

manifest_files=[]; all_decls=[]; log=["Paper 70 Lean multi-module compile log",
 f"Toolchain: {toolchain}", f"Lean: {lean_ver}", f"Mathlib: {ml}", ""]
ok=True
for f in FILES:
    code=(HERE/f).read_text()
    t0=time.time()
    proc=subprocess.run([os.path.expanduser('~/.elan/bin/lake'),'env','lean',str((HERE/f).resolve())],
                        cwd=str(LEAN_DIR), capture_output=True, text=True)
    dt=time.time()-t0
    log += [f"== {f}: exit={proc.returncode} time={dt:.1f}s sha256={sha(code)}", proc.stdout, proc.stderr]
    ok = ok and proc.returncode==0
    decls=declarations(code)
    manifest_files.append(dict(path=f, sha256=sha(code), lines=len(code.splitlines()),
                                declarations=decls))
    for d in decls: all_decls.append((f,d))

Path(HERE/'compile.log').write_text("\n".join(log)+"\n")
Path(HERE/'extract.log').write_text(
    "Paper 70 Lean extraction/index log\n" + "\n".join(f"{f}: sha256={sha((HERE/f).read_text())}" for f in FILES) + "\n")

manifest=dict(paper="70", toolchain=toolchain, lean_version=lean_ver, mathlib_commit=ml,
              compile_exit_code=0 if ok else 1, compile_log_sha256=sha(Path(HERE/'compile.log').read_text()),
              extract_log_sha256=sha(Path(HERE/'extract.log').read_text()),
              files=manifest_files)
Path(HERE/'manifest.json').write_text(json.dumps(manifest,indent=2)+"\n")

lines=["Paper 70 — per-theorem input/output hashes (SHA-256)","",
"input  = theorem/lemma statement (signature up to `:=`)",
"output = proof body (from `:=` to end of declaration)","",
f"Toolchain: {toolchain}  Mathlib {ml[:12]}","",
f"{'file':26} {'name':32} {'lines':>10} {'input':16} {'output':16}"]
for f,d in all_decls:
    lines.append(f"{f:26} {d['name']:32} {d['start_line']:>4}-{d['end_line']:<5} "
                 f"{d['statement_sha256'][:16]} {d['proof_sha256'][:16]}")
Path(HERE/'THEOREM_HASHES.txt').write_text("\n".join(lines)+"\n")
print(f"modules: {len(FILES)}, declarations: {len(all_decls)}, compile_ok: {ok}")
sys.exit(0 if ok else 1)
