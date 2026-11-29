#!/usr/bin/env python3
"""Validate shared plan data, regenerate tables/Tasklist.md, and compile editable LaTeX.

The main .tex file is never regenerated. Edit its prose and layout directly.
"""
import argparse
from collections import Counter
from datetime import date, timedelta
import json
from pathlib import Path
import shutil
import subprocess

ROOT = Path(__file__).resolve().parent


def tex(value):
    substitutions = {'&': r'\&', '%': r'\%', '$': r'\$', '#': r'\#',
                     '_': r'\_\allowbreak{}', '/': r'/\allowbreak{}', '{': r'\{', '}': r'\}'}
    return ''.join(substitutions.get(c, c) for c in str(value))


def workdays(start, end, blackouts):
    day, stop = date.fromisoformat(start), date.fromisoformat(end)
    result = []
    while day <= stop:
        if day.weekday() < 5 and not any(a <= day <= b for a, b in blackouts):
            result.append(day)
        day += timedelta(days=1)
    return result


def validate(data):
    tasks, members = data['tasks'], data['members']
    all_rows = tasks + data['milestones'] + data['blocks']
    records = {row['id']: row for row in all_rows}
    assert len(records) == len(all_rows), 'Duplicate ID'
    assert len(tasks) == 18
    assert Counter(t['owner'] for t in tasks) == Counter({m: 6 for m in members})
    blackouts = [(date.fromisoformat(a), date.fromisoformat(b)) for a, b in data['nonworking']]
    risk_ids = {r['id'] for r in data['risks']}
    valid_verbs = ('Specify ', 'Investigate ', 'Design ', 'Develop ', 'Validate ', 'Refine ', 'Test ', 'Document ')
    for task in tasks:
        assert task['statement'].startswith(valid_verbs), task['id']
        assert task['statement'].endswith('.')
        assert task['phase'] in range(1, 7)
        assert len(task['hours']) == len(members)
        primary = members.index(task['owner'])
        assert task['hours'][primary] > max(h for i, h in enumerate(task['hours']) if i != primary)
        core = workdays(task['start'], task['core_end'], blackouts)
        window = workdays(task['start'], task['end'], blackouts)
        assert len(core) == 5 and len(window) == 6, task['id']
        assert (date.fromisoformat(task['end']) - date.fromisoformat(task['start'])).days < 14
        assert set(task['risks']) <= risk_ids
        for dep in task['deps']:
            row = records[dep]
            finish = row.get('end', row.get('date'))
            assert finish < task['start'], (task['id'], dep, finish)
    for milestone in data['milestones']:
        block = records[milestone['buffer']]
        assert len(workdays(block['start'], block['end'], blackouts)) == 2
        assert block['end'] < milestone['date']
        for dep in milestone['deps']:
            row = records[dep]
            assert row.get('end', row.get('date')) < block['start'], (milestone['id'], dep)
    for block in data['blocks']:
        for dep in block['deps']:
            row = records[dep]
            assert row.get('end', row.get('date')) < block['start'], (block['id'], dep)
    future = data['milestones'][1:]
    for left, right in zip(future, future[1:]):
        days = (date.fromisoformat(right['date']) - date.fromisoformat(left['date'])).days
        assert 7 <= days <= 21
    return [sum(t['hours'][i] for t in tasks) for i in range(len(members))]


def longtable(headers, widths, rows, caption=None, size=r'\small', row_space=4):
    count = len(headers)
    assert abs(sum(widths) - 1) < 1e-6
    spec = '@{}' + ''.join(r'>{\RaggedRight\arraybackslash}p{\dimexpr ' + str(w) + r'\linewidth-2\tabcolsep\relax}' for w in widths) + '@{}'
    heading_cells = []
    for heading in headers:
        if heading in ('Gavin Lamphier', 'Liam Patel', 'Austin Heiss'):
            first, last = heading.split(' ', 1)
            value = r'\mbox{' + first + r'}\par\mbox{' + last + '}'
        else:
            value = tex(heading)
        heading_cells.append(r'{\bfseries ' + value + '}')
    head = ' & '.join(heading_cells) + r'\\\midrule'
    lines = [r'\begingroup' + size, r'\renewcommand{\arraystretch}{1.12}', r'\begin{longtable}{' + spec + '}']
    if caption:
        lines.append(r'\caption{' + caption + r'}\\')
    lines.extend([r'\toprule', head, r'\endfirsthead', r'\toprule', head, r'\endhead', r'\midrule',
                  r'\multicolumn{' + str(count) + r'}{r}{\footnotesize Continued on next page}\\',
                  r'\endfoot', r'\bottomrule\endlastfoot'])
    for row in rows:
        assert len(row) == count
        lines.append(' & '.join(row) + r'\\\addlinespace[' + str(row_space) + 'pt]')
    lines.extend([r'\end{longtable}', r'\endgroup'])
    return '\n'.join(lines) + '\n'


def generate(data, totals):
    out = ROOT / 'generated'
    out.mkdir(exist_ok=True)
    tasks = data['tasks']
    tasklist = ['# In-Home Assistive Robot - Task List', '',
                'Planning baseline: November 29, 2026. Dates and effort are proposed for owner confirmation.', '']
    task_tex = []
    for task in tasks:
        sentence = task['statement'][:-1] + ' (primary: ' + task['owner'] + ').'
        tasklist.append(task['id'] + '. ' + sentence)
        tasklist.append('')
        task_tex.append(r'\item[\textbf{' + task['id'] + '.}] ' + tex(sentence))
    (ROOT.parent / 'Tasklist.md').write_text('\n'.join(tasklist), encoding='utf-8')
    (out / 'task_list.tex').write_text('\n'.join(task_tex) + '\n')
    completed = []
    for row in data['completed']:
        completed.append([r'\textbf{' + row['id'] + r'}\par ' + tex(row['date']),
                          r'\textbf{' + tex(row['name']) + r'}\par ' + r'\emph{' + tex(row['status']) + r'}\par ' + tex(row['detail']),
                          tex(row['verification'])])
    (out / 'completed.tex').write_text(longtable(['ID / recorded date', 'Outcome and completion boundary', 'Evidence check and verifier'], [.17,.45,.38], completed))
    milestones = []
    for row in data['milestones']:
        milestones.append([r'\textbf{' + row['id'] + r'}\par ' + tex(row['date']) + r'\par ' + tex(row['status']),
                           r'\textbf{' + tex(row['name']) + r'}\par ' + tex(row['detail']),
                           tex(row['verification'])])
    (out / 'milestones.tex').write_text(longtable(['ID / planned date', 'Checkable outcome', 'Verification and verifier'], [.18,.41,.41], milestones))
    timeline = []
    for task in tasks:
        deps = ', '.join(task['deps']) or 'None'
        timeline.append([r'\textbf{' + task['id'] + ('*' if task['critical'] else '') + '}', tex(task['statement']),
                         (r'Gavin\par Lamphier' if task['owner'] == 'Gavin Lamphier' else tex(task['owner'])), tex(task['start']), tex(task['core_end']), tex(task['end']),
                         tex(deps) + r'\par ' + tex(', '.join(task['risks']))])
    (out / 'timeline_tasks.tex').write_text(longtable(['ID', 'Task statement', 'Primary owner', 'Start', 'Core finish', 'Buffered completion', 'Depends on / risks'], [.055,.36,.11,.105,.105,.12,.145], timeline, 'Timeline: tasks, milestone dates, and protected blocks (task windows)', size=r'\fontsize{10.5pt}{12pt}\selectfont', row_space=3))
    calendar_rows = []
    for milestone in data['milestones']:
        calendar_rows.append((milestone['date'], [r'\textbf{' + milestone['id'] + '}', tex(milestone['name']),
                                                   tex(milestone['date']), tex(milestone['date']),
                                                   tex(', '.join(milestone['deps']) or 'Current report package'),
                                                   tex(milestone['status'] + '; protected ' + milestone['buffer'])]))
    for block in data['blocks']:
        calendar_rows.append((block['start'], [r'\textbf{' + block['id'] + '}', tex(block['name']), tex(block['start']),
                                              tex(block['end']), tex(', '.join(block['deps']) or 'Calendar allowance'), tex(block['purpose'])]))
    calendar_rows.sort(key=lambda r: (r[0], r[1][0]))
    (out / 'timeline_dates.tex').write_text(longtable(['ID', 'Milestone or reserved block', 'Start / date', 'Completion', 'Dependency', 'Purpose / condition'], [.055,.25,.105,.105,.15,.335], [r[1] for r in calendar_rows]))
    effort = []
    for task in tasks:
        cells = []
        for member, hours in zip(data['members'], task['hours']):
            cells.append(r'\textbf{' + str(hours) + '*}' if member == task['owner'] else str(hours))
        total = sum(task['hours'])
        effort.append([task['id'], tex(task['statement']), *cells, str(total), f'{total * .2:.1f}', f'{total * 1.2:.1f}'])
    total = sum(totals)
    effort.append([r'\textbf{Totals}', r'\textbf{Base effort (hours)}', *[r'\textbf{' + str(v) + '}' for v in totals], r'\textbf{' + str(total) + '}', r'\textbf{' + f'{total*.2:.1f}' + '}', r'\textbf{' + f'{total*1.2:.1f}' + '}'])
    (out / 'effort.tex').write_text(longtable(['ID', 'Task statement', 'Gavin Lamphier', 'Liam Patel', 'Austin Heiss', 'Base total', '20% reserve', 'Budget total'], [.055,.425,.085,.085,.085,.08,.09,.095], effort, 'Effort matrix: proposed person-hours and task contingency'))
    budget = r'\begin{tabular}{@{}lrrr@{}}\toprule & Gavin Lamphier & Liam Patel & Austin Heiss\\\midrule' + '\n'
    budget += 'Base hours & ' + ' & '.join(str(v) for v in totals) + r'\\' + '\n'
    budget += r'20\% effort reserve & ' + ' & '.join(f'{v*.2:.1f}' for v in totals) + r'\\' + '\n'
    budget += 'Total budget & ' + ' & '.join(f'{v*1.2:.1f}' for v in totals) + r'\\\bottomrule\end{tabular}'
    (out / 'member_totals.tex').write_text(budget + '\n')
    wbs = []
    for phase, title in data['phases'].items():
        wbs.append(r'\subsection*{' + phase + '.0 ' + tex(title) + '}')
        wbs.append(r'\begin{description}[leftmargin=0.72in,labelwidth=0.6in,style=nextline,itemsep=5pt]')
        for i, task in enumerate((t for t in tasks if t['phase'] == int(phase)), 1):
            wbs.append(r'\item[' + phase + '.' + str(i) + ' / ' + task['id'] + '] ' + tex(task['statement']) + r' \textit{Primary: ' + tex(task['owner']) + '.}')
        wbs.append(r'\end{description}')
    (out / 'wbs.tex').write_text('\n'.join(wbs) + '\n')
    risks = []
    for risk in data['risks']:
        risks.append([r'\textbf{' + risk['id'] + r'}\par ' + tex(risk['category']),
                      r'\textbf{' + tex(risk['name']) + r'}\par ' + tex('Likelihood: ' + risk['likelihood'] + '; impact: ' + risk['impact']) + r'\par ' + tex('Strategy: ' + risk['strategy']),
                      tex(risk['mitigation']), tex(risk['owner']) + r'\par ' + tex(risk['trigger']), tex(risk['schedule'])])
    (out / 'risks.tex').write_text(longtable(['ID / category', 'Risk and rating', 'Mitigation', 'Owner and trigger', 'Visible schedule response'], [.085,.20,.335,.225,.155], risks))
    print('Validated 18 tasks, 6 primary assignments per member, 20% per-task buffers, dependencies, and 8 protected milestone blocks.')
    print('Base effort by member:', dict(zip(data['members'], totals)), '; team:', total, '; including reserve:', f'{total*1.2:.1f}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--generate-only', action='store_true')
    parser.add_argument('--only-cached', action='store_true')
    parser.add_argument('--engine', default=shutil.which('tectonic'))
    args = parser.parse_args()
    data = json.loads((ROOT / 'plan_data.json').read_text())
    totals = validate(data)
    generate(data, totals)
    if not args.generate_only:
        if not args.engine:
            raise SystemExit('Tectonic not found; run with --generate-only, then use XeLaTeX on the main .tex.')
        command = [args.engine, '--keep-logs']
        if args.only_cached:
            command.append('--only-cached')
        command.append('Task_Milestones_Timeline_and_Effort.tex')
        subprocess.run(command, cwd=ROOT, check=True)


if __name__ == '__main__':
    main()
