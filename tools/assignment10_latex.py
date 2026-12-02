#!/usr/bin/env python3
"""LaTeX export using the existing D0/Assignment 9 report design.

The Markdown remains the content source. Generated .tex files are editable;
the main Assignment 10 build regenerates them from the current Markdown.
"""
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit
import hashlib
import os
import re
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]

TITLES = {
    'README.md': ('Final Design Report', 'Assignment 10', 'December 2, 2026'),
    'heiss_notebook.md': ('Design Notebook', 'Assignment 10 - Austin Heiss', 'December 2, 2026'),
    'heiss_team_self_assessment.md': ('Team and Self Assessment', 'Assignment 10 - Confidential Individual Submission', 'December 2, 2026'),
    'Final_Design_Baseline.md': ('Final D0, D1 and D2 Design Baseline', 'Assignment 10 - Design Baseline 1.2', 'December 2, 2026'),
    'Traceability_Matrix.md': ('Requirements, Design and Test Traceability', 'Assignment 10 - Design Baseline 1.2', 'December 2, 2026'),
    'Self_Assessment_Essays.md': ('Public Self-Assessment Essay', 'Assignment 10 - Austin Heiss', 'December 2, 2026'),
    'Professional_Biographies.md': ('Professional Biographies', 'Assignment 10', 'December 2, 2026'),
    'Ethics_Statement.md': ('Ethics and Resident Privacy Statement', 'Reconciled Design Policy', 'December 2, 2026'),
    'Constraints_Essay.md': ('Design Constraints and ABET Concerns', 'Assignment 7 - December 2 Reconciliation', 'December 2, 2026'),
    'User_Stories.md': ('User Stories and Use Cases', 'Assignment 4 - December 2 Reconciliation', 'December 2, 2026'),
    'Current_Scope_Addendum.md': ('Presentation Scope Addendum', 'Assignment 10', 'December 2, 2026'),
    'Week_09_Schema_and_Stack.md': ('Schema and Technology Stack', 'Week 9 - December 2 Reconciliation', 'December 2, 2026'),
}


def clean(value):
    for before, after in [('—', ' - '), ('–', '-'), ('‑', '-'), ('’', "'"),
                          ('‘', "'"), ('“', '"'), ('”', '"'), ('≤', '<='),
                          ('≥', '>='), ('×', 'x'), ('…', '...'), ('\u00a0', ' ')]:
        value = value.replace(before, after)
    return value


def slug(title):
    return re.sub(r'[^\w\- ]', '', title.lower()).replace(' ', '-')


def escape(value):
    mapping = {'\\': r'\textbackslash{}', '&': r'\&', '%': r'\%', '$': r'\$',
               '#': r'\#', '_': r'\_\allowbreak{}', '{': r'\{', '}': r'\}',
               '~': r'\textasciitilde{}', '^': r'\textasciicircum{}'}
    text = ''.join(mapping.get(c, c) for c in clean(value))
    return re.sub(r'(?<=[A-Za-z])\.(?=[A-Za-z])', lambda _: r'.\allowbreak{}', text)


def link_target(target, source):
    if target.startswith(('https://', 'http://', 'mailto:')):
        return target
    parts = urlsplit(target)
    path = (source.parent / unquote(parts.path)).resolve()
    rel = path.relative_to(ROOT).as_posix()
    return ('https://github.com/austinheiss/remote-care-bot/blob/main/'
            + quote(rel, safe='/') + ('#' + parts.fragment if parts.fragment else ''))


def inline(value, source):
    result = []
    for token in re.split(r'(\[[^\]]+\]\([^)]+\)|`[^`]+`|\*\*[^*]+\*\*)', value):
        match = re.fullmatch(r'\[([^\]]+)\]\(([^)]+)\)', token)
        if match:
            label, target = match.groups()
            if target.startswith('#'):
                result.append(r'\hyperlink{' + target[1:] + '}{' + escape(label) + '}')
            else:
                url = link_target(target, source)
                # Hyperref accepts underscores in URL arguments; escape TeX's
                # parameter, comment and alignment characters without adding
                # layout commands inside the actual destination.
                url = url.replace('%', r'\%').replace('#', r'\#').replace('&', r'\&')
                result.append(r'\href{' + url + '}{' + escape(label) + '}')
        elif token.startswith('**') and token.endswith('**'):
            result.append(r'\textbf{' + escape(token[2:-2]) + '}')
        elif token.startswith('`') and token.endswith('`'):
            result.append(r'\texttt{' + escape(token[1:-1]) + '}')
        else:
            result.append(escape(token).replace('/', r'/\allowbreak{}'))
    return ''.join(result)


def table(rows, source, width_fn):
    widths = width_fn(rows)
    if rows[0][0] == 'Milestone' and len(rows[0]) == 3:
        widths = [.26, .14, .60]
    if rows[0][0] == 'Requirement' and len(rows[0]) == 4:
        widths = [.13, .21, .36, .30]
    size = 9.8 if len(widths) < 5 else 9.4
    if any(len(row) != len(widths) for row in rows):
        raise ValueError(f'Invalid table in {source}')
    spec = '@{}' + ''.join(
        r'>{\RaggedRight\arraybackslash}p{\dimexpr ' + str(w)
        + r'\linewidth-2\tabcolsep\relax}' for w in widths) + '@{}'
    header = ' & '.join(r'\textbf{' + inline(c, source) + '}' for c in rows[0]) + r' \\'
    short = len(rows) <= 10
    result = [r'\begingroup', r'\renewcommand{\baselinestretch}{1}',
              rf'\fontsize{{{size}}}{{{size * 1.13:.2f}}}\selectfont',
              r'\setlength{\parskip}{0pt}\setlength{\tabcolsep}{4pt}',
              r'\renewcommand{\arraystretch}{1}']
    if short:
        result += [r'\par\noindent\begin{minipage}{\linewidth}',
                   r'\begin{tabular}{' + spec + '}', r'\toprule', header, r'\midrule']
    else:
        result += [r'\begin{longtable}{' + spec + '}', r'\toprule', header,
                   r'\midrule\endfirsthead', r'\toprule', header,
                   r'\midrule\endhead', r'\midrule\endfoot\bottomrule\endlastfoot']
    for index, row in enumerate(rows[1:]):
        end = r' \\*' if index == len(rows) - 2 else r' \\ \addlinespace[3pt]'
        result.append(' & '.join(inline(c, source) for c in row) + end)
    ending = ([r'\bottomrule\end{tabular}', r'\end{minipage}\par\medskip']
              if short else [r'\end{longtable}'])
    return '\n'.join(result + ending + [r'\endgroup'])


def preamble(source, title, subtitle, date):
    individual = source.name in {'heiss_notebook.md', 'heiss_team_self_assessment.md', 'Self_Assessment_Essays.md'}
    owner = r'\par\vspace{0.14in}{\small Individual author: Austin Heiss\par}' if individual else ''
    note = ('Private peer ratings. Keep this source and PDF out of Git.'
            if source.name == 'heiss_team_self_assessment.md'
            else 'Hardware and full-system tests are still ahead.')
    return _preamble_template(title, subtitle, date, owner, note)


def _preamble_template(title, subtitle, date, owner, note):
    text = r'''\documentclass[12pt,letterpaper]{article}
\usepackage[margin=0.8in]{geometry}
\usepackage{fontspec}
\IfFileExists{/System/Library/Fonts/Supplemental/Times New Roman.ttf}{%
\setmainfont{Times New Roman}[Path=/System/Library/Fonts/Supplemental/,Extension=.ttf,UprightFont=*,BoldFont=* Bold,ItalicFont=* Italic,BoldItalicFont=* Bold Italic]
\setmonofont{Times New Roman}[Path=/System/Library/Fonts/Supplemental/,Extension=.ttf]
}{\setmainfont{Times New Roman}\setmonofont{Times New Roman}}
\usepackage{graphicx,booktabs,longtable,array,ragged2e,caption,enumitem}
\usepackage[hidelinks,hypertexnames=false]{hyperref}
\hypersetup{pdftitle={In-Home Assistive Robot: @@TITLE@@},pdfauthor={Gavin Lamphier; Liam Patel; Austin Heiss}}
\captionsetup{font=small,labelfont=bf,labelsep=period,skip=8pt,hypcap=false}
\setlength{\parindent}{0pt}\setlength{\parskip}{6pt plus 1pt}
\setlength{\emergencystretch}{4em}\setlength{\tabcolsep}{4pt}
\setlength{\LTpre}{8pt}\setlength{\LTpost}{10pt}
\renewcommand{\baselinestretch}{1.08}
\clubpenalty=10000\widowpenalty=10000\displaywidowpenalty=10000
\setcounter{tocdepth}{1}
\pagestyle{plain}
\begin{document}\pagenumbering{gobble}
\begin{titlepage}\centering\vspace*{1.2in}
{\LARGE\bfseries In-Home Assistive Robot\par}\vspace{0.25in}
{\Large @@TITLE@@\par}\vspace{0.12in}
{\large @@SUBTITLE@@\par}@@OWNER@@
\vspace{0.8in}
\begin{tabular}{ll}Gavin Lamphier & Industrial Design\\[6pt]Liam Patel & Mechanical Engineering\\[6pt]Austin Heiss & Computer Science\end{tabular}
\par\vspace{0.24in}{\small Advisor: Andrea Vance\par}
\par\vspace{0.40in}@@DATE@@\par
\vfill\begin{minipage}{0.84\textwidth}\textbf{Goal.} Our robot lets an older or disabled adult at home take video calls from a family caregiver and, if they want, have the robot follow them from room to room during the call. The robot stops following as soon as it loses track of them or a safety check fails.\end{minipage}
\par\vspace{0.16in}{\small @@NOTE@@\par}
\par\vspace{0.16in}{\small AI helped with wording, document checks and \LaTeX{} formatting.\par}
\vspace*{0.6in}\end{titlepage}\pagenumbering{arabic}
'''
    for key, value in {'TITLE': escape(title), 'SUBTITLE': escape(subtitle),
                       'DATE': escape(date), 'OWNER': owner, 'NOTE': escape(note)}.items():
        text = text.replace('@@' + key + '@@', value)
    return text


def generate(source, target, width_fn):
    title, subtitle, date = TITLES[source.name]
    lines = source.read_text().splitlines()
    report = source.name == 'README.md' and source.parent == ROOT
    body = []
    week_open = False
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if not line or line.startswith('# ') or line.startswith('<!--'):
            i += 1
            continue
        if report and line == '## Table of contents':
            body.extend([r'\tableofcontents', r'\clearpage'])
            i += 1
            while i < len(lines) and not lines[i].startswith('## '):
                i += 1
            continue
        if line.startswith('```'):
            body.append(r'\begin{quote}\small\ttfamily')
            i += 1
            while i < len(lines) and not lines[i].strip().startswith('```'):
                body.append(escape(lines[i]) + r'\par')
                i += 1
            body.append(r'\end{quote}')
            i += 1
            continue
        if line.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r':?-+:?', c) for c in cells):
                    rows.append(cells)
                i += 1
            body.append(table(rows, source, width_fn))
            continue
        image = re.fullmatch(r'!\[([^\]]*)\]\(([^)]+)\)', line)
        if image:
            image_path = (source.parent / unquote(image[2])).resolve()
            path = Path(os.path.relpath(image_path, target.parent)).as_posix()
            body.append(r'\begin{center}\begin{minipage}{\linewidth}\centering' + '\n'
                        + r'\includegraphics[width=\linewidth,height=0.55\textheight,keepaspectratio]{'
                        + path + '}\n' + r'\captionof{figure}{' + escape(image[1]) + '}'
                        + '\n' + r'\end{minipage}\end{center}')
            i += 1
            continue
        heading = re.match(r'^(#{2,4}) (.+)', line)
        if heading:
            level = len(heading[1])
            raw_title = heading[2]
            if week_open:
                body.append(r'\end{minipage}\par\medskip')
                week_open = False
            if source.name == 'heiss_notebook.md' and raw_title.startswith(('Week ', 'Total hours')):
                body.append(r'\par\noindent\begin{minipage}{\linewidth}')
                week_open = True
            title = re.sub(r'^\d+\.\s+', '', raw_title)
            if report and level == 2 and re.match(r'(3|4)\. ', raw_title):
                body.append(r'\clearpage')
            if source.name == 'heiss_team_self_assessment.md' and raw_title.startswith('Part C'):
                body.append(r'\clearpage')
            command = 'section' if level == 2 else 'subsection' if level == 3 else 'subsubsection'
            if source.name in {'heiss_notebook.md', 'heiss_team_self_assessment.md'}:
                command += '*'
            body.append(r'\hypertarget{' + slug(raw_title) + '}{}\n'
                        + '\\' + command + '{' + inline(title, source) + '}')
            i += 1
            continue
        if line.startswith('- '):
            body.append(r'\begin{itemize}[leftmargin=1.4em,itemsep=3pt,parsep=0pt]')
            while i < len(lines) and lines[i].strip().startswith('- '):
                body.append(r'\item ' + inline(lines[i].strip()[2:], source))
                i += 1
            body.append(r'\end{itemize}')
            continue
        if re.match(r'^\d+\. ', line):
            body.append(r'\begin{enumerate}[leftmargin=1.8em,itemsep=3pt,parsep=0pt]')
            while i < len(lines) and re.match(r'^\d+\. ', lines[i].strip()):
                body.append(r'\item ' + inline(re.sub(r'^\d+\. ', '', lines[i].strip()), source))
                i += 1
            body.append(r'\end{enumerate}')
            continue
        paragraph = [line[2:] if line.startswith('> ') else line]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r'^(#|\||!\[|<!--|```|- |\d+\. )', lines[i].strip()):
            paragraph.append(lines[i].strip())
            i += 1
        body.append(inline(' '.join(paragraph), source) + '\n')
    if week_open:
        body.append(r'\end{minipage}\par\medskip')
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    target.write_text('% Generated from ' + source.relative_to(ROOT).as_posix()
                      + ' by tools/build_assignment_10.py.\n'
                      + '% Source Markdown SHA256: ' + digest + '\n'
                      + preamble(source, *TITLES[source.name])
                      + '\n\n'.join(body) + '\n\\end{document}\n')


def compile_tex(source, output):
    engine = os.environ.get('ASSIGNMENT_10_TEX_BIN') or shutil.which('tectonic')
    if not engine:
        raise RuntimeError('Tectonic is required for the matching LaTeX report design.')
    build = ROOT / 'tmp' / 'assignment10' / 'latex' / source.stem
    build.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ)
    # Normal builds use the populated local cache; initial setup may opt in
    # to downloading missing public TeX packages through Tectonic.
    env.setdefault('TECTONIC_CACHE_DIR', str(ROOT / 'tmp' / 'tectonic-cache'))
    command = [engine, '--untrusted', '--keep-logs', '--keep-intermediates',
               '--outdir', str(build), str(source)]
    if os.environ.get('ASSIGNMENT_10_TEX_ALLOW_DOWNLOADS') != '1':
        command.insert(2, '--only-cached')
    run = subprocess.run(command, cwd=ROOT, env=env, text=True,
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    (build / 'build-output.txt').write_text(run.stdout)
    if run.returncode:
        raise RuntimeError(source.name + ':\n' + run.stdout[-8000:])
    log = (build / (source.stem + '.log')).read_text(errors='replace')
    warnings = re.findall(r'^.*(?:Overfull \\[hv]box|Missing character|undefined references|destination with the same identifier).*$'
                          , log, re.M)
    if warnings:
        raise RuntimeError(source.name + ': fix LaTeX warnings before delivery:\n' + '\n'.join(warnings))
    shutil.copyfile(build / (source.stem + '.pdf'), output)
    print(output.relative_to(ROOT), flush=True)


def export_latex(source, output, width_fn):
    source = source.resolve()
    output = output.resolve()
    target = output.with_suffix('.tex')
    if source.name not in {'Requirements_Document.md', 'Technical_Specification.md', 'Test_Plan.md'}:
        generate(source, target, width_fn)
    compile_tex(target, output)
