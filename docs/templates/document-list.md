# Document List

The register of every document in a project: one row per document, with its ID, where it lives and a link. If it isn't in the Document List, it doesn't officially exist. Works in Google Sheets and Excel.

Version 1.0.0 · released 2026-11-25 · [release notes](#release-notes)

<!-- template-buttons:document-list -->

<!-- template-preview:document-list -->

This is the released copy, live and read-only. Use **Make a copy** to get your own.

## Tabs

| Tab | What it's for |
|---|---|
| Document List | One row per document. Add new documents at the bottom. |
| Template History | Release notes for this template. The last row is the version your copy is on. |

## How to use it

- **Give every document a D-number** (`D-001`, `D-002`…) and a row, including links to things that don't live in the same place: the code repository, the CAD, a folder of drawings.
- **Make this the one place links live.** Other documents refer to each other by D-number, and the Document List holds the link. When a file moves, you update one cell.
- **Release** is the document's own release or version (for example 1.0, 2.1 or Rev A), not the template's.

## Rules

- **Never reuse or renumber an ID.** A retired document stays in the list with Status = Obsolete.

## Tab details

What goes in each column.

??? note "Document List"

    <!-- template-columns:document-list:Document List -->

## Google Sheets and Excel

Everything works in both. In Google Sheets the README tab warns before you edit it; Excel has no warning-only protection.

---

## Release notes
???+ note "1.0.0 · 2026-11-25"

    First release. One row per project document (D-###): title, type, release, status, location, link, created by, date added, notes.

    [Download 1.0.0 (.xlsx)](https://github.com/syseng-toolkit/syseng-toolkit.github.io/releases/download/document-list-v1.0.0/syseng-toolkit-document-list-1.0.0.xlsx)
