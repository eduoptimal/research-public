#!/usr/bin/env python3
"""Independent verifier for Paper 70's multi-module Lean distribution."""
import argparse, hashlib, json, os, re, subprocess, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
# Discover the repository's Lake project relative to this bundle; override with --lake-dir.
REPO_ROOT = HERE.parents[1] if HERE.name == 'lean' else HERE.parents[1]
LEAN_DIR = REPO_ROOT / '3.complexity_avg_case' / 'lean_mathlib'
START=re.compile(r"^(theorem|lemma)\s+([A-Za-z0-9_'.]+)")
NEXT=re.compile(r"^(theorem|lemma|def|class|instance|section|end|namespace|open|variable|#|/--|/-!|-)")

def sha(t): return hashlib.sha256(t.encode()).hexdigest()

def declarations(code):
    lines=code.splitlines(); out=[]; i=0
    while i<len(lines):
        m=START.match(lines[i])
        if not m: i+=1; continue
        s=i; j=i+1
        while j<len(lines) and not NEXT.match(lines[j]): j+=1
        e=j-1
        while e>s and lines[e].strip()=="": e-=1
        text="\n".join(lines[s:e+1]); k=text.find(":= by")
        if k==-1: k=text.find(":=")
        stmt=text[:k].rstrip() if k>=0 else text
        proof=text[k:] if k>=0 else ""
        out.append(dict(name=m.group(2),kind=m.group(1),start_line=s+1,end_line=e+1,
                        statement_sha256=sha(stmt),proof_sha256=sha(proof),declaration_sha256=sha(text)))
        i=j
    return out

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--compile",action="store_true")
    ap.add_argument("--lake-dir",default=str(LEAN_DIR)); a=ap.parse_args()
    m=json.loads((HERE/'manifest.json').read_text()); fails=[]
    if sha((HERE/'compile.log').read_text()) != m['compile_log_sha256']: fails.append('compile.log hash')
    if sha((HERE/'extract.log').read_text()) != m['extract_log_sha256']: fails.append('extract.log hash')
    total=0
    for rec in m['files']:
        p=HERE/rec['path']; code=p.read_text()
        if sha(code)!=rec['sha256']: fails.append(f"{rec['path']}: file hash")
        d=declarations(code); total+=len(d)
        if [x['name'] for x in d]!=[x['name'] for x in rec['declarations']]:
            fails.append(f"{rec['path']}: declaration list")
            continue
        for x,y in zip(d,rec['declarations']):
            for k in ('kind','start_line','end_line','statement_sha256','proof_sha256','declaration_sha256'):
                if x[k]!=y[k]: fails.append(f"{rec['path']}:{x['name']}: {k}")
        if a.compile:
            proc=subprocess.run([os.path.expanduser('~/.elan/bin/lake'),'env','lean',str(p.resolve())],
                                cwd=a.lake_dir,capture_output=True,text=True)
            if proc.returncode:
                fails.append(f"{rec['path']}: recompile exit {proc.returncode}")
    print(f"modules: {len(m['files'])}, declarations: {total}")
    if fails:
        print("\nFAIL")
        for f in fails: print(' -',f)
        return 1
    print("\nPASS: file hashes, all declaration input/output hashes, logs"
          + (" and recompilation" if a.compile else ""))
    return 0
if __name__=='__main__': raise SystemExit(main())
