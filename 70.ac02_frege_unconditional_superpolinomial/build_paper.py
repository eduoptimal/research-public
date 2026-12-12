#!/usr/bin/env python3
import re, subprocess, sys
from pathlib import Path

PREAMBLE=r'''\documentclass{article}
\usepackage[preprint]{neurips_2025}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage[hidelinks]{hyperref}
\usepackage{url}
\makeatletter
\renewcommand{\@noticestring}{Preprint.\hspace{2em}DOI: \href{https://doi.org/10.5281/zenodo.25133713}{10.5281/zenodo.25133713}}
\makeatother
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

CODE_SPAN=re.compile(r"`([^`\n]+)`")
def clean_code_span(m):
    span=m.group(1)
    if "\\" not in span: return m.group(0)
    span=re.sub(r"\\mathrm\{([^{}]*)\}",r"\1",span)
    span=re.sub(r"\\mathcal\{([^{}]*)\}",r"\1",span)
    span=re.sub(r"\\mathbb\{F\}","F",span)
    span=re.sub(r"\\sqrt\{([^{}]*)\}",r"sqrt(\1)",span)
    span=re.sub(r"\\mathbb\{([^{}]*)\}",r"\1",span)
    for a,b in (("\\log","log"),("\\beta","beta"),("\\ell","l"),("\\star","*"),("\\cdot","."),("\\M","M"),("\\i","i"),("\\j","j"),("\\not\\subseteq","not-subseteq"),("\\vdash","|-"),("\\circ"," o "),("\\varepsilon","eps")):
        span=span.replace(a,b)
    span=re.sub(r"\\([a-zA-Z]+)",r"\1",span)
    return "`"+span+"`"
def clean_code_spans(s): return CODE_SPAN.sub(clean_code_span,s)

def strip_texorpdfstring(tex):
    marker="\\texorpdfstring{"; out=[]; i=0
    while True:
        j=tex.find(marker,i)
        if j<0: out.append(tex[i:]); break
        out.append(tex[i:j]); k=j+len(marker); depth=1; start=k
        while k<len(tex) and depth:
            if tex[k]=="{": depth+=1
            elif tex[k]=="}": depth-=1
            k+=1
        first=tex[start:k-1]; depth=1; k+=1
        while k<len(tex) and depth:
            if tex[k]=="{": depth+=1
            elif tex[k]=="}": depth-=1
            k+=1
        out.append(first); i=k
    return "".join(out)

def pandoc(md):
    p=subprocess.run(["pandoc","-f","markdown+pipe_tables+tex_math_dollars+raw_tex","-t","latex","--wrap=preserve"],input=md,text=True,capture_output=True)
    if p.returncode: raise RuntimeError(p.stderr)
    return p.stdout

def fit_tables(tex):
    pat=re.compile(r"\\begin\{longtable\}.*?\\end\{longtable\}",re.S)
    def repl(m):
        env=m.group(0)
        if '\\toprule' not in env: return env
        body=env[env.index('\\toprule'):env.rindex('\\end{longtable}')]
        cap=''
        mc=re.search(r"\\caption\{(.*?)\}\\tabularnewline",body,re.S)
        if mc: cap=mc.group(1); body=body[:mc.start()]+body[mc.end():]
        body=re.sub(r"\\endfirsthead.*?\\endlastfoot","",body,flags=re.S)
        body=re.sub(r"\\(endfirsthead|endhead|endfoot|endlastfoot)\b","",body)
        body=re.sub(r"\\bottomrule\\noalign\{\}","",body)
        body=re.sub(r"\\begin\{minipage\}\[[a-z]\]\{\\linewidth\}\\(raggedright|centering)\s*","",body)
        body=re.sub(r"\\end\{minipage\}\s*","",body)
        segs=re.split(r'\\\\\s*\n',body)
        ncol=1+max(len(re.findall(r'(?<!\\)&',seg)) for seg in segs)
        cells=[c for seg in segs for c in seg.split('&')]
        maxlen=max((len(c) for c in cells),default=0)
        if ncol>=11 or maxlen>45:
            if ncol>=13: size,sep=r'\scriptsize','1.5pt'
            elif ncol>=10: size,sep=r'\tiny','1pt'
            else: size,sep=r'\scriptsize','2pt'
            return ("\\begingroup"+size+"\\setlength{\\tabcolsep}{"+sep+"}\n"+env+"\\endgroup\n")
        spec='@{}l'+'c'*(ncol-1)+'@{}'
        body=body.rstrip()
        if '\\bottomrule' not in body: body+='\n\\bottomrule\\noalign{}\n'
        return ("\\begin{table}[!htbp]\\centering\n\\resizebox{\\textwidth}{!}{%\n"
                "\\begin{tabular}{"+spec+"}\n"+body+"\n\\end{tabular}}\n"
                +(("\\caption{"+cap+"}\n") if cap else "")+"\\end{table}\n")
    return pat.sub(repl,tex)

def build(folder, stem):
    here=Path(folder)
    md=(here/'paper.md').read_text()
    md=re.sub(r'(?ms)^```[^\n]*\n.*?^```\s*$','',md)
    lines=md.splitlines()
    ti=next(i for i,l in enumerate(lines) if l.startswith('# '))
    title=pandoc(clean_code_spans(lines[ti][2:].strip())).strip()
    ai=next(i for i,l in enumerate(lines) if l.strip()=='## Abstract')
    bi=next(i for i,l in enumerate(lines) if re.match(r'^##\s+1\. ',l.strip()))
    abstract='\n'.join(lines[ai+1:bi]).strip()
    body='\n'.join(lines[bi:]).strip()
    abstract=clean_code_spans(abstract).replace('\\lt','<').replace('\\gt','>')
    body=clean_code_spans(body).replace('\\lt','<').replace('\\gt','>')
    abstract_tex=strip_texorpdfstring(pandoc(abstract))
    body_tex=strip_texorpdfstring(pandoc(body))
    body_tex=fit_tables(body_tex)
    body_tex=body_tex.replace('\\subsection{References}','\\clearpage\n\\subsection{References}',1)
    doc=PREAMBLE+'\\title{'+title+'}\n\n\\author{Eduardo Perez Denadai\\\\ Optimality.ai}\n\n\\date{}\n\n\\begin{document}\n\n\\maketitle\n\n'
    doc+='\\begin{abstract}\n\n'+abstract_tex+'\n\\end{abstract}\n\n'+body_tex+'\n\\end{document}\n'
    out_tex=here/f'{stem}.tex'; out_pdf=here/f'{stem}.pdf'
    out_tex.write_text(doc)
    for _ in range(2):
        p=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error',out_tex.name],cwd=here,text=True,encoding='utf-8',errors='replace',capture_output=True)
        if p.returncode:
            sys.stderr.write(p.stdout[-6000:]); return p.returncode
    for ext in ('aux','log','out'):
        try: (here/f'{stem}.{ext}').unlink()
        except FileNotFoundError: pass
    print('built',out_pdf, out_pdf.stat().st_size)
    return 0

if __name__=='__main__':
    raise SystemExit(build('.', 'paper70_unconditional_superpolynomial_ac02_frege'))
