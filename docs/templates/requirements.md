# Requirements

What the system must do, how each requirement flows down from the one above it, and how it will be verified. Works in Google Sheets and Excel.

Version 1.0.0 · released 2026-11-25 · [release notes](#release-notes)

<!-- template-buttons:requirements -->

<!-- template-preview:requirements -->

This is the released copy, live and read-only. Use **Make a copy** to get your own.

## Tabs

| Tab | What it's for |
|---|---|
| Dashboard (READ ONLY) | Status counts, % verified, by subsystem, verification method and priority, recent changes, and what needs attention. |
| Requirements | The master list. One row per requirement, kept forever. |
| Lists | Dropdown values (subsystems, owners). Change names here once. |
| By Subsystem (READ ONLY) | Pick a subsystem in the yellow cell to see only its requirements. |
| Trace Tree (READ ONLY) | Indented outline of the flow-down, parent → children. |
| Change Log | One line per change to a requirement: date, ID, what changed, was, now, reason, by. History is never overwritten. |
| Document Release | Official released versions of your requirements (v1.0, v1.1…), for example at a design review. |
| Template History | Release notes for this template. The last row is the version your copy is on. |

## Writing good requirements

- **One "shall" per row.** If a sentence asks for two things, split it into two requirements. The Check column flags rows with no "shall".
- **Verifiable.** Someone must be able to check it pass/fail with the chosen Verification method. If it's about a quantity, give the number, units and a tolerance where it applies (0.75 kg, 600 mm, ±0.5°). Requirements that aren't about a quantity ("shall use a USB-C connector") don't need one.
- **No solutions.** Say what is needed, not how to build it.

??? note "Linking requirements"

    - **Parent** is the one requirement this one flows down from. Leave it blank for top-level (system) requirements. The parent's **Children** column fills in by itself, and the Trace Tree shows the whole hierarchy.
    - **Related** is for loose links to requirements that interact but aren't in the flow-down: a shared constraint, an interface, a derived value. List them comma-separated (`REQ-003, REQ-005`). The other side shows them under **Linked From**.

??? note "Status"

    | Status | Meaning |
    |---|---|
    | Draft | Proposed, still being worded. Never agreed. |
    | Needs Review | Was agreed, but something it depends on changed, so re-check it before trusting it again. Set by hand. |
    | Accepted | The team agrees this is the right requirement. |
    | Verified | The Verification method (Test / Design / Analysis / Inspection) was carried out and passed. |
    | Obsolete | Retired, kept for history. Never delete a requirement. |

## Logging a change

Add a line at the bottom of the Change Log, newest last (Ctrl+; types today's date). The requirement's Last Changed and # Changes update by themselves. For a change to the content of a requirement that has children, the **Children to check** column lists them, so you can decide whether any need updating. It's a heads-up only; nothing changes automatically.

## Rules

- **Never delete a requirement or reuse its ID.** Mark it Obsolete.
- **One owner per requirement.**
- **Log every change** in the Change Log.

## Tab details

What goes in each tab. Auto columns fill themselves.

??? note "Requirements"

    <!-- template-columns:requirements:Requirements -->

??? note "Change Log"

    <!-- template-columns:requirements:Change Log -->

## Google Sheets and Excel

Everything calculates in both. Two extras are Google Sheets only: warning-only protection on the README and READ ONLY tabs, and the bright pink warning when a formula is typed over.

---

## Release notes
???+ note "1.0.0 · 2026-11-25"

    First release. Requirements list (REQ-###) with Parent and Related trace links, and automatic Children, Linked From and Check columns. Change Log with Children to check. By Subsystem, Trace Tree and Dashboard views (READ ONLY). Document Release tab for the project's own releases.

    [Download 1.0.0 (.xlsx)](https://github.com/syseng-toolkit/syseng-toolkit.github.io/releases/download/requirements-v1.0.0/syseng-toolkit-requirements-1.0.0.xlsx)
