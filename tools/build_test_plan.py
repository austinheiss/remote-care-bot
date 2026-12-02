#!/usr/bin/env python3
"""Build the test plan; --from-markdown explicitly synchronizes editable LaTeX."""
from pathlib import Path
import argparse
import hashlib
import os
import re
import shutil
import subprocess
from urllib.parse import quote, unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "Test_Plan.tex"
BUILD = ROOT / "tmp" / "test-plan-build"


def inline(value):
    special = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%",
               "$": r"\$", "#": r"\#", "_": r"\_\allowbreak{}",
               "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}"}
    parts = re.split(r"(\[[^\]]+\]\([^)]+\)|\*\*[^*]+\*\*)", value)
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
            output.append(r"\href{" + target + "}{" + inline(link[1]) + "}")
            continue
        if part.startswith("**") and part.endswith("**"):
            output.append(r"\textbf{" + inline(part[2:-2]) + "}")
            continue
        text = "".join(special.get(c, c) for c in part)
        text = text.replace("<=", r"$\leq$").replace(">=", r"$\geq$")
        text = text.replace("+/-", r"$\pm$").replace(" x ", r" $\times$ ")
        text = text.replace("[ ]", r"$\square$")
        output.append(text)
    return "".join(output)


def table(rows):
    first = rows[0][0]
    configs = {
        "Requirement IDs / component": ([.44, .56], 10),
        "Layer": ([.20, .17, .63], 10),
        "Metric": ([.19, .34, .29, .18], 9),
        "ID": ([.095, .215, .36, .25, .08], 9),
        "Environment": ([.18, .82], 9.6),
        "Milestone": ([.21, .41, .14, .24], 9.5),
    }
    widths, size = configs[first]
    if any(len(row) != len(widths) for row in rows):
        raise ValueError("Unexpected table columns: " + first)
    spec = "@{}" + "".join(
        r">{\RaggedRight\arraybackslash}p{\dimexpr " + str(w)
        + r"\linewidth-2\tabcolsep\relax}" for w in widths) + "@{}"
    header = " & ".join(r"\textbf{" + inline(x) + "}" for x in rows[0])
    lines = [rf"\begingroup\fontsize{{{size}}}{{{size * 1.08:.2f}}}\selectfont",
             r"\renewcommand{\arraystretch}{1.0}", r"\begin{longtable}{" + spec + "}",
             r"\toprule", header + r"\\\midrule\endfirsthead",
             header + r"\\\midrule\endhead", r"\midrule\endfoot\bottomrule\endlastfoot"]
    for index, row in enumerate(rows[1:]):
        end = r"\\*" if index == len(rows) - 2 else r"\\\addlinespace[1pt]"
        lines.append(" & ".join(inline(x) for x in row) + end)
    return "\n".join(lines + [r"\end{longtable}\endgroup"])


def generate():
    markdown = (ROOT / "Test_Plan.md").read_text()
    # Preserve the established font, title-page layout and document metadata.
    preamble = SOURCE.read_text().split(r"\section{", 1)[0]
    preamble = re.sub(r"% Source Markdown SHA256: [^\n]+\n", "", preamble)
    version = re.search(r"\*\*Version ([0-9.]+)", markdown)[1]
    if version == "1.2":
        preamble = preamble.replace("November 29, 2026", "December 2, 2026")
    preamble = re.sub(r"Version [0-9.]+ \| [^\n]*?\\par}",
                      lambda _: "Version " + version + r" | Submission copy | Tests not run\par}",
                      preamble)
    digest = hashlib.sha256(markdown.encode()).hexdigest()
    preamble = "% Source Markdown SHA256: " + digest + "\n" + preamble
    lines = markdown.splitlines()
    body = []
    i = next(i for i, line in enumerate(lines) if line.startswith("## "))
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
        elif line.startswith("## "):
            match = re.fullmatch(r"## (\d+)\. (.+)", line)
            if not match:
                raise ValueError("Unexpected section heading: " + line)
            if int(match[1]) in (3, 4, 5, 7):
                body.append(r"\clearpage")
            body.append(r"\section{" + inline(match[2]) + "}")
            i += 1
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                row = [x.strip() for x in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?", x) for x in row):
                    rows.append(row)
                i += 1
            body.append(table(rows))
        elif line.startswith("<!--"):
            i += 1
        else:
            paragraph = [line]
            i += 1
            while i < len(lines) and lines[i].strip() and not lines[i].startswith(("## ", "|", "<!--")):
                paragraph.append(lines[i].strip())
                i += 1
            if line.startswith("Test cases (continued)"):
                body.append(r"\clearpage")
            body.append(inline(" ".join(paragraph)) + r"\par\smallskip")
    SOURCE.write_text(preamble + "\n".join(body) + "\n\\end{document}\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--from-markdown", action="store_true")
    parser.add_argument("--generate-only", action="store_true")
    args = parser.parse_args()
    if args.generate_only and not args.from_markdown:
        parser.error("--generate-only requires --from-markdown")
    if args.from_markdown:
        generate()
    if args.generate_only:
        return
    BUILD.mkdir(parents=True, exist_ok=True)
    tectonic = os.environ.get("TEST_PLAN_TECTONIC_BIN") or shutil.which("tectonic")
    if tectonic:
        env = os.environ.copy()
        env.setdefault("TECTONIC_CACHE_DIR", str(BUILD / "cache"))
        command = [tectonic, "--keep-logs", "--outdir", str(BUILD)]
        if os.environ.get("TEST_PLAN_TEX_ONLY_CACHED") == "1":
            command.append("--only-cached")
        subprocess.run(command + [str(SOURCE)], cwd=ROOT, env=env, check=True)
    else:
        xelatex = shutil.which("xelatex")
        if not xelatex:
            raise SystemExit("Install Tectonic or XeLaTeX and Times New Roman first.")
        command = [xelatex, "-interaction=nonstopmode", "-halt-on-error",
                   "-output-directory=" + str(BUILD), str(SOURCE)]
        for _ in range(2):
            subprocess.run(command, cwd=ROOT, check=True)
    shutil.copy2(BUILD / "Test_Plan.pdf", ROOT / "Test_Plan.pdf")
    print(ROOT / "Test_Plan.pdf")


if __name__ == "__main__":
    main()
