# Implementation planning

The editable report follows D0-D2: 12-point Times New Roman, letter paper, a separate team title page, numbered sections, plain ruled tables and landscape pages for wide tables. It contains the task list, milestone list, Table 1 timeline, Table 2 effort matrix, work breakdown structure and risk register in that order.

## Files

- `Task_Milestones_Timeline_and_Effort.tex`: editable report prose and layout.
- `Task_Milestones_Timeline_and_Effort.pdf`: compiled report for review/submission.
- `plan_data.json`: shared task statements, primary owners, dates, hours, phases, milestones and risks.
- `generated/*.tex`: tables/list fragments generated from the shared data; required for direct LaTeX compilation.
- `build_plan.py`: consistency checks and regeneration; preserves the main `.tex` file.
- `../Tasklist.md`: matching task list at the repository root.
- `../Project-Description.md`: current module/scope baseline, not an earlier submitted proposal.

## Build

From the repository root:

```sh
python3 Planning/build_plan.py
```

The script uses Python's standard library and Tectonic on PATH. Pass `--engine /absolute/path/to/tectonic` when necessary. Use `--only-cached` if the Tectonic package cache is already populated. Times New Roman must be installed; macOS Supplemental font files are used directly and are not redistributed.

To regenerate and validate without a compiler:

```sh
python3 Planning/build_plan.py --generate-only
```

Then compile `Task_Milestones_Timeline_and_Effort.tex` from this directory with Tectonic or XeLaTeX. Edit task data once in JSON; edit narrative/layout in the main `.tex`. Do not edit generated fragments independently.

## Confirmation items

- The user authorized proposed dates flagged for confirmation. April 22, 2027 is a proposed spring handoff, not an official course deadline.
- December 2, 2026 is the final-report date recorded in `Design_Diagrams/Peer_Review_Notes.md`; the Week 14 mapping and the complete Week 1 course calendar remain unconfirmed.
- December 11-January 10 and March 8-12 are proposed no-work blocks. Check exams, holidays, co-op rotations and actual recess dates before approving the baseline.
- All effort, capacity, reserve and task windows are planning estimates, not member commitments or logged work.
- Existing document completion does not prove submission, instructor acceptance, member sign-off, physical safety or participant validation. The report retains the known open items.
- The latest three-wheel hardware direction supersedes the earlier base comparison for planning. Lift clearance, tipping and power-off parking remain open; moving demonstrations require the documented qualification gates.

Commit the root task list, project description, this directory's source files/generated fragments, and the reviewed PDF to the team repository when the team is ready. This document build does not commit or push automatically.
