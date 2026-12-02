#!/usr/bin/env python3
"""Compile Assignment 9; --from-markdown explicitly regenerates editable LaTeX.

Requires Tectonic (or XeLaTeX) and an installed Times New Roman font.
Run from any directory. Auxiliary files remain in the ignored tmp/ directory.
"""

import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
from urllib.parse import quote, unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
DOCUMENTS = {
    "Requirements_Document": {
        "title": "Requirements Document",
        "version": "1.2",
        "tables": [
            ([.10, .17, .44, .29], 10.5),
            ([.20, .51, .29], 10.8),
            ([.25, .75], 10.5),
            ([.10, .44, .11, .13, .22], 9.8),
            ([.10, .44, .11, .13, .22], 9.8),
            ([.10, .58, .32], 10.5),
            ([.08, .58, .17, .17], 10.5),
        ],
    },
    "Technical_Specification": {
        "title": "Technical Specification",
        "version": "1.2",
        "tables": [
            ([.10, .17, .44, .29], 10.5),
            ([.18, .30, .24, .28], 10),
            ([.25, .75], 10),
            ([.34, .66], 10),
            ([.20, .34, .46], 10),
            ([.10, .90], 10.5),
            ([.10, .23, .35, .14, .18], 9.8),
            ([.29, .43, .28], 10.5),
        ],
    },
}


def escape(value):
    special = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%",
               "$": r"\$", "#": r"\#", "_": r"\_\allowbreak{}",
               "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}",
               "^": r"\textasciicircum{}"}
    return "".join(special.get(c, c) for c in value)


def inline(value):
    parts = re.split(r"(\[[^\]]+\]\([^)]+\)|`[^`]+`|\*\*[^*]+\*\*)", value)
    output = []
    for part in parts:
        link = re.fullmatch(r"\[([^\]]+)\]\(([^)]+)\)", part)
        if link:
            target = link[2]
            if not target.startswith(("https://", "http://", "mailto:")):
                parts = urlsplit(target)
                target = "https://github.com/austinheiss/remote-care-bot/blob/main/" + quote(unquote(parts.path), safe="/")
                if parts.fragment:
                    target += "#" + parts.fragment
            target = target.replace("%", r"\%").replace("#", r"\#").replace("&", r"\&")
            output.append(r"\href{" + target + "}{" + escape(link[1]) + "}")
        elif part.startswith("**") and part.endswith("**"):
            output.append(r"\textbf{" + escape(part[2:-2]) + "}")
        elif part.startswith("`") and part.endswith("`"):
            output.append(r"\field{" + escape(part[1:-1]) + "}")
        else:
            # Allow narrow API/table cells to wrap at path boundaries.
            output.append(escape(part).replace("/", r"/\allowbreak{}"))
    return "".join(output)


def table(rows, widths, size):
    assert len(rows[0]) == len(widths) and abs(sum(widths) - 1) < .001
    spec = "@{}" + "".join(
        r">{\RaggedRight\arraybackslash}p{\dimexpr " + str(w)
        + r"\linewidth-2\tabcolsep\relax}" for w in widths) + "@{}"
    header = " & ".join(r"\textbf{" + inline(cell) + "}" for cell in rows[0]) + r" \\"
    lines = [r"\begingroup", r"\renewcommand{\baselinestretch}{1}",
             rf"\fontsize{{{size}}}{{{size * 1.12:.2f}}}\selectfont",
             r"\setlength{\parskip}{0pt}\setlength{\tabcolsep}{4pt}",
             r"\renewcommand{\arraystretch}{1}", r"\begin{longtable}{" + spec + "}",
             r"\toprule", header, r"\midrule\endfirsthead",
             r"\toprule", header, r"\midrule\endhead",
             r"\midrule\endfoot\bottomrule\endlastfoot"]
    for index, row in enumerate(rows[1:]):
        if len(row) != len(widths):
            raise ValueError(f"Invalid table row: {row}")
        gap = 1 if rows[0][0] == "Req ID" else 2
        ending = r" \\*" if index == len(rows) - 2 else rf" \\ \addlinespace[{gap}pt]"
        lines.append(" & ".join(inline(cell) for cell in row) + ending)
    lines.extend([r"\end{longtable}", r"\endgroup"])
    return "\n".join(lines)


def generate(name, config):
    source = ROOT / f"{name}.md"
    content = source.read_text()
    body = []
    table_index = 0
    lines = content.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if not line or line.startswith("# "):
            i += 1
        elif line == "<!-- PAGEBREAK -->":
            body.append(r"\clearpage")
            i += 1
        elif line.startswith("### "):
            title = re.sub(r"^\d+\.\d+\s+", "", line[4:])
            body.append(r"\subsection{" + inline(title) + "}")
            i += 1
        elif line.startswith("## "):
            title = re.sub(r"^\d+\.\s+", "", line[3:])
            body.append(r"\section{" + inline(title) + "}")
            i += 1
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                row = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?", c) for c in row):
                    rows.append(row)
                i += 1
            widths, size = config["tables"][table_index]
            body.append(table(rows, widths, size))
            table_index += 1
        elif line.startswith("- "):
            body.append(r"\begin{itemize}\setlength{\itemsep}{5pt}\setlength{\parsep}{0pt}")
            while i < len(lines) and lines[i].strip().startswith("- "):
                body.append(r"\item " + inline(lines[i].strip()[2:]))
                i += 1
            body.append(r"\end{itemize}")
        else:
            paragraph = [line]
            i += 1
            while i < len(lines) and lines[i].strip() and not lines[i].strip().startswith(("#", "|", "<!--", "- ")):
                paragraph.append(lines[i].strip())
                i += 1
            body.append(inline(" ".join(paragraph)) + "\n")
    assert table_index == len(config["tables"])
    title = config["title"]
    preamble = r"""% Generated from the matching Markdown by tools/build_assignment_9.py --from-markdown.
% Normal builds preserve manual edits to this LaTeX source.
\documentclass[12pt,letterpaper]{article}
\usepackage[margin=0.8in]{geometry}
\usepackage{fontspec}
\IfFileExists{/System/Library/Fonts/Supplemental/Times New Roman.ttf}{%
\setmainfont{Times New Roman}[Path=/System/Library/Fonts/Supplemental/,Extension=.ttf,UprightFont=*,BoldFont=* Bold,ItalicFont=* Italic,BoldItalicFont=* Bold Italic]
\setmonofont{Times New Roman}[Path=/System/Library/Fonts/Supplemental/,Extension=.ttf]
}{\setmainfont{Times New Roman}\setmonofont{Times New Roman}}
\usepackage{booktabs,longtable,array,ragged2e}
\usepackage[hidelinks]{hyperref}
\setlength{\parindent}{0pt}\setlength{\parskip}{6pt plus 1pt}
\setlength{\emergencystretch}{4em}\setlength{\tabcolsep}{4pt}
\setlength{\LTpre}{6pt}\setlength{\LTpost}{8pt}
\renewcommand{\baselinestretch}{1.08}
\newcommand{\field}[1]{\texttt{#1}}
\pagestyle{plain}
\hypersetup{pdftitle={In-Home Assistive Robot: TITLE},pdfauthor={Gavin Lamphier; Liam Patel; Austin Heiss}}
\begin{document}\pagenumbering{gobble}
\begin{titlepage}\centering\vspace*{1.2in}
{\LARGE\bfseries In-Home Assistive Robot\par}\vspace{0.25in}
{\Large TITLE\par}\vspace{0.12in}
{\large Assignment 9\par}\vspace{0.8in}
\begin{tabular}{ll}Gavin Lamphier & Industrial Design\\[6pt]Liam Patel & Mechanical Engineering\\[6pt]Austin Heiss & Computer Science\end{tabular}
\par\vspace{0.55in}November 29, 2026\par\vspace{0.12in}{\small Version 1.0\par}
\vfill\begin{minipage}{0.84\textwidth}\textbf{Goal.} Our robot lets an older or disabled adult at home take video calls from a family caregiver and, if they want, have the robot follow them from room to room during the call. The robot stops following as soon as it loses track of them or a safety check fails.\end{minipage}
\par\vspace{0.16in}{\small AI assisted with consolidation and \LaTeX{} formatting.\par}
\vspace*{0.6in}\end{titlepage}\pagenumbering{arabic}
\renewcommand{\baselinestretch}{1.04}\fontsize{11}{13}\selectfont
\setlength{\parskip}{5pt plus 1pt}
""".replace("TITLE", escape(title)).replace("Version 1.0", "Version " + config.get("version", "1.0"))
    if config.get("version") == "1.2":
        preamble = preamble.replace("November 29, 2026", "December 2, 2026")
    (ROOT / f"{name}.tex").write_text(preamble + "\n\n".join(body) + "\n\\end{document}\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--from-markdown", action="store_true")
    parser.add_argument("--generate-only", action="store_true")
    args = parser.parse_args()
    if args.generate_only and not args.from_markdown:
        parser.error("--generate-only requires --from-markdown")
    compiler = os.environ.get("ASSIGNMENT_9_TEX_BIN") or shutil.which("tectonic") or shutil.which("xelatex")
    if not compiler and not args.generate_only:
        parser.error("Install Tectonic or XeLaTeX, or set ASSIGNMENT_9_TEX_BIN")
    for name, config in DOCUMENTS.items():
        if args.from_markdown:
            generate(name, config)
        if args.generate_only:
            continue
        output = ROOT / "tmp" / "assignment_9" / name
        output.mkdir(parents=True, exist_ok=True)
        if "tectonic" in Path(compiler).name:
            cmd = [compiler, "--keep-logs", "--outdir", str(output), str(ROOT / f"{name}.tex")]
            if os.environ.get("ASSIGNMENT_9_TEX_ONLY_CACHED") == "1":
                cmd.insert(1, "--only-cached")
            env = os.environ.copy()
            env.setdefault("TECTONIC_CACHE_DIR", str(ROOT / "tmp" / "assignment_9" / "cache"))
            subprocess.run(cmd, cwd=ROOT, env=env, check=True)
        else:
            cmd = [compiler, "-halt-on-error", "-interaction=nonstopmode", f"-output-directory={output}", str(ROOT / f"{name}.tex")]
            for _ in range(2):
                subprocess.run(cmd, cwd=ROOT, check=True)
        shutil.copy2(output / f"{name}.pdf", ROOT / f"{name}.pdf")
        print(f"Built {name}.pdf", flush=True)


if __name__ == "__main__":
    main()
