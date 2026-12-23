#!/usr/bin/env python3
"""Build paper.md -> paper.tex -> paper.pdf in the repository's NeurIPS format."""
import re
import subprocess
import sys
from pathlib import Path

PREAMBLE = r'''\documentclass{article}
\usepackage[preprint]{neurips_2025}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage[hidelinks]{hyperref}
\usepackage{url}
\usepackage{booktabs}
\usepackage{amsmath}
\usepackage{amssymb}
\usepackage{amsthm}
\usepackage{nicefrac}
\usepackage{microtype}
\usepackage{xcolor}
\usepackage{enumitem}
\usepackage{longtable}
\usepackage{array}
\usepackage{calc}
\usepackage{graphicx}
\usepackage{float}
\usepackage{caption}
\usepackage[normalem]{ulem}
\usepackage{fancyvrb}
\newenvironment{Shaded}{}{}
\DefineVerbatimEnvironment{Highlighting}{Verbatim}{commandchars=\\\{\}}
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
\providecommand{\pandocbounded}[1]{#1}
\providecommand{\real}[1]{#1}
\providecommand{\st}[1]{\sout{#1}}
\newtheorem{theorem}{Theorem}
\newtheorem{lemma}{Lemma}
\newtheorem{proposition}{Proposition}
\newtheorem{corollary}{Corollary}
\newtheorem{definition}{Definition}
\newtheorem{remark}{Remark}
\setcounter{secnumdepth}{0}
'''


def pandoc(md: str) -> str:
    p = subprocess.run(
        ["pandoc", "-f", "markdown+pipe_tables+tex_math_dollars+raw_tex",
         "-t", "latex", "--wrap=preserve"],
        input=md, text=True, capture_output=True,
    )
    if p.returncode:
        raise RuntimeError(p.stderr)
    return p.stdout


def fit_tables(tex: str) -> str:
    pat = re.compile(r"\\begin\{longtable\}.*?\\end\{longtable\}", re.S)

    def repl(m):
        env = m.group(0)
        if "\\toprule" not in env:
            return env
        body = env[env.index("\\toprule"):env.rindex("\\end{longtable}")]
        cap = ""
        mc = re.search(r"\\caption\{(.*?)\}\\tabularnewline", body, re.S)
        if mc:
            cap = mc.group(1)
            body = body[:mc.start()] + body[mc.end():]
        body = re.sub(r"\\endfirsthead.*?\\endlastfoot", "", body, flags=re.S)
        body = re.sub(r"\\(endfirsthead|endhead|endfoot|endlastfoot)\b", "", body)
        body = re.sub(r"\\bottomrule\\noalign\{\}", "", body)
        body = re.sub(r"\\begin\{minipage\}\[[a-z]\]\{\\linewidth\}\\(raggedright|centering)\s*", "", body)
        body = re.sub(r"\\end\{minipage\}\s*", "", body)
        segs = re.split(r"\\\\\s*\n", body)
        ncol = 1 + max(len(re.findall(r"(?<!\\)&", seg)) for seg in segs)
        if ncol >= 11:
            size, sep = (r"\scriptsize", "1.5pt") if ncol >= 13 else (r"\scriptsize", "2pt")
            return "\\begingroup" + size + "\\setlength{\\tabcolsep}{" + sep + "}\n" + env + "\\endgroup\n"
        spec = "@{}l" + "c" * (ncol - 1) + "@{}"
        body = body.rstrip()
        if "\\bottomrule" not in body:
            body += "\n\\bottomrule\\noalign{}\n"
        return (
            "\\begin{table}[!htbp]\\centering\n\\resizebox{\\textwidth}{!}{%\n"
            "\\begin{tabular}{" + spec + "}\n" + body + "\n\\end{tabular}}\n"
            + (("\\caption{" + cap + "}\n") if cap else "")
            + "\\end{table}\n"
        )

    return pat.sub(repl, tex)


def parse_front_matter(md: str):
    lines = md.splitlines()
    if not lines or lines[0].strip() != "---":
        raise RuntimeError("paper.md must start with YAML front matter")
    end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    meta = {}
    for line in lines[1:end]:
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip('"')
    return meta, "\n".join(lines[end + 1:]).strip()


def build(here: Path, stem: str = "paper") -> int:
    md_path = here / "paper.md"
    meta, md = parse_front_matter(md_path.read_text())
    lines = md.splitlines()
    ai = next(i for i, l in enumerate(lines) if l.strip() == "## Abstract")
    bi = next(i for i, l in enumerate(lines) if re.match(r"^##\s+1\. ", l.strip()))
    abstract = "\n".join(lines[ai + 1:bi]).strip()
    body = "\n".join(lines[bi:]).strip()

    title_tex = pandoc(meta["title"]).strip()
    subtitle_tex = pandoc(meta.get("subtitle", "")).strip()
    abstract_tex = pandoc(abstract)
    body_tex = fit_tables(pandoc(body))
    body_tex = body_tex.replace("\\subsection{References}", "\\clearpage\n\\subsection{References}", 1)

    doc = PREAMBLE
    if subtitle_tex:
        doc += "\\title{" + title_tex + "\\\\[0.4em]\\large " + subtitle_tex + "}\n\n"
    else:
        doc += "\\title{" + title_tex + "}\n\n"
    doc += "\\author{Eduardo Perez Denadai\\\\ Optimality.ai}\n\n\\date{}\n\n"
    doc += "\\begin{document}\n\n\\maketitle\n\n"
    doc += "\\begin{abstract}\n\n" + abstract_tex + "\n\\end{abstract}\n\n"
    doc += body_tex + "\n\\end{document}\n"

    out_tex = here / f"{stem}.tex"
    out_pdf = here / f"{stem}.pdf"
    out_tex.write_text(doc)
    for _ in range(2):
        p = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", out_tex.name],
            cwd=here, text=True, encoding="utf-8", errors="replace", capture_output=True,
        )
        if p.returncode:
            sys.stderr.write(p.stdout[-6000:])
            return p.returncode
    for ext in ("aux", "log", "out"):
        try:
            (here / f"{stem}.{ext}").unlink()
        except FileNotFoundError:
            pass
    print("built", out_pdf, out_pdf.stat().st_size)
    return 0


if __name__ == "__main__":
    here = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(".").resolve()
    raise SystemExit(build(here))
