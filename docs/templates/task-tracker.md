# Task Tracker

Tasks and milestones, run in sprints. Tasks is the backlog, and each sprint gets its own tab. The Dashboard and Gantt chart build themselves. Works in Google Sheets and Excel.

Version 1.0.1 · released 2026-12-24 · [release notes](#release-notes)

<!-- template-buttons:task-tracker -->

<!-- template-preview:task-tracker -->

This is the released copy, live and read-only. Use **Make a copy** to get your own.

## Tabs

| Tab | What it's for |
|---|---|
| Tasks | Every task, kept forever. |
| Dashboard (READ ONLY) | Progress, work by owner, what needs attention and what's due soon. |
| S1, S2… (sprint tabs) | One per sprint: its goal, dates, tasks and their status. |
| Blank sprint | Copy this to start a sprint. |
| Milestones | Key events (`MS-##`) that tasks link to. |
| Gantt (READ ONLY) | Tasks and milestones on a calendar. |
| Sprint Log | Each sprint's dates, goal and counts, plus your retro notes. |
| Lists | Dropdown values, such as subsystems and owners. |
| Document Release | Official versions of your plan. |
| Template History | Which template version your copy is on. |

## The sprint rhythm

1. **Review.** Set each task's Status on the current sprint tab. For Done tasks, type the Completed date on Tasks.
2. **Start the next sprint.** Duplicate **Blank sprint** (in Excel: Move or Copy, then Create a copy), rename it to the next sprint, such as S3, and fill in the yellow cells.
3. **Plan.** Pick tasks in column A. Unfinished ones from earlier sprints are listed on the right, and they keep their status. New work goes on Tasks first.
4. **Check.** Fix what the Flag column says, then look over the Dashboard and Gantt.

??? note "Sprint length and banner colors"

    Sprints can be any length, up to 30 sprints of 60 tasks each. The banner at the top of each tab shows where it stands: green for the current sprint, gray for past, blue for upcoming. Red means the dates are missing or wrong, or the tab name doesn't match its sprint.

??? note "Status"

    Set it on the sprint tab: Not started, In progress, In review, Blocked, Paused, Done or Canceled. Tasks shows the status from the latest sprint, or Backlog if the task isn't in one.

    Once a task is on a newer sprint, its row on the older tab turns gray and says **Moved to S#**. Change its status on the newer tab.

    **Status Override** on Tasks changes a task's status without opening its sprint tab. It wins until you clear it.

??? note "Flags"

    A flag is a heads-up. It never changes Status.

    | Flag | What to do |
    |---|---|
    | Overdue | Finish it or move Due. |
    | Should have started | Start it or move Start. |
    | Waiting on TSK-### | A task it depends on isn't finished. |
    | Starts before a dependency is due | Move its Start, or the other task's Due. |
    | Unknown ID in Depends on | Fix the ID. |
    | No start date / No due date | Fill it in. Shows once the task is on a sprint tab. |
    | Due before Start | Fix the dates. |
    | Due after milestone target | Move Due or the milestone. |
    | No Definition of Done | Say how you'll know it's finished. |
    | Duplicate ID | Use the next free ID, shown on the README. |

    On a sprint tab, a red **⚠** means the task is listed twice, was renamed on Tasks (pick it again), or isn't on Tasks.

## Rules

- **One owner per task.**
- **Every task needs a Definition of Done.** If you can't say what done looks like, it isn't ready for a sprint.
- **Never delete a task or reuse an ID.** Mark it Canceled.
- **Add tasks in the next empty row.** Inserted rows miss the formulas.

## Tab details

What goes in each tab. Auto columns fill themselves.

??? note "Tasks"

    <!-- template-columns:task-tracker:Tasks -->

??? note "Sprints"

    <!-- template-columns:task-tracker:Blank sprint:A-K -->

    **Not finished earlier** (the table on the right)

    <!-- template-columns:task-tracker:Blank sprint:N-Q -->

??? note "Milestones"

    <!-- template-columns:task-tracker:Milestones -->

??? note "Gantt"

    Set the first date, the days per column (1 = daily, 7 = weekly) and whether to show completed tasks in the yellow cells. A task needs both Start and Due to get a bar. The colors are explained at the top of the tab.

    **◆** milestone · **✓** completed · **▸** a dependency is due

??? note "Sprint Log"

    <!-- template-columns:task-tracker:Sprint Log -->

## Google Sheets and Excel

Everything calculates in both. These extras work in Google Sheets only: pop-up warnings on edits to the README and READ ONLY tabs, a pink warning when a formula is overwritten, and a red ID when a row is missing its formulas.

---

## Release notes
???+ note "1.0.1 · 2026-12-24"

    Column hints are much shorter. Nothing else changed, so there's no need to update a copy on 1.0.0.

    [Download 1.0.1 (.xlsx)](https://github.com/syseng-toolkit/syseng-toolkit.github.io/releases/download/task-tracker-v1.0.1/syseng-toolkit-task-tracker-1.0.1.xlsx)

??? note "1.0.0 · 2026-12-24"

    First release. A task backlog with owners, dependencies and automatic flags; one tab per sprint, with unfinished work carried forward; milestones, a Gantt chart, a Dashboard and a Sprint Log.

    [Download 1.0.0 (.xlsx)](https://github.com/syseng-toolkit/syseng-toolkit.github.io/releases/download/task-tracker-v1.0.0/syseng-toolkit-task-tracker-1.0.0.xlsx)
