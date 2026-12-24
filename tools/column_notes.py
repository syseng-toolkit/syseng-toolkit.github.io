"""Copies a released template's column notes into data/columns/<key>.yml.

    python3 tools/column_notes.py RELEASED.xlsx <key> <version>

The template's page builds its column tables from that file (hooks/vmodel.py), so the site says
exactly what the header notes in the template say. Don't edit the .yml by hand: change the note
in the template and run this again at its next release.
"""
import os
import re
import sys
import zipfile
from xml.etree import ElementTree as ET

import yaml

NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
RID = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
OUT = os.path.join(os.path.dirname(__file__), "..", "data", "columns")


def split(ref):
    col, row = re.match(r"([A-Z]+)(\d+)$", ref).groups()
    n = 0
    for ch in col:
        n = n * 26 + ord(ch) - 64
    return int(row), n


def entries(cells, notes, dropdowns=()):
    """[{cell, name, note}] in reading order. cells: {ref: text}, notes: {ref: text},
    dropdowns: {(row, column)} of cells with a dropdown (adds dropdown: true to that column).
    An input cell is named after the label to its left ("Goal ▸"); hidden helpers are skipped."""
    by_pos = {split(r): t for r, t in cells.items()}
    out = []
    for ref in sorted(notes, key=split):
        row, col = split(ref)
        left = by_pos.get((row, col - 1), "").strip()
        name = left.rstrip("▸ ") if left.endswith("▸") else cells.get(ref, "")
        name, note = " ".join(name.split()), " ".join(notes[ref].split())
        if name and not re.search(r"\(helper\)|\(hidden\)", name) and not note.startswith("Hidden helper"):
            out.append({"cell": ref, "name": name, "note": note})
            if (row + 1, col) in dropdowns:
                out[-1]["dropdown"] = True
    return out


def text(el):
    return "".join(t.text or "" for t in el.iter(NS + "t"))


def rels(z, part):
    folder, name = part.rsplit("/", 1)
    path = f"{folder}/_rels/{name}.rels"
    if path not in z.namelist():
        return []
    out = []
    for r in ET.fromstring(z.read(path)):
        target = r.get("Target")
        target = target.lstrip("/") if target.startswith("/") else os.path.normpath(f"{folder}/{target}").replace(os.sep, "/")
        out.append((r.get("Id"), r.get("Type").rsplit("/", 1)[-1], target))
    return out


def dropdown_cells(sheet):
    """Row 2 cells (the first row under the headers) that have a list dropdown."""
    found = set()
    for v in sheet.iter():
        if not v.tag.endswith("}dataValidation") or v.get("type") != "list":
            continue
        ref = v.get("sqref") or " ".join(e.text or "" for e in v if e.tag.endswith("}sqref"))
        for area in ref.split():
            first, last = (area.split(":") * 2)[:2]
            (r1, c1), (r2, c2) = split(first), split(last)
            if r1 <= 2 <= r2:
                found.update((2, c) for c in range(c1, c2 + 1))
    return found


def read_xlsx(path):
    tabs = {}
    with zipfile.ZipFile(path) as z:
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            shared = [text(si) for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall(NS + "si")]
        parts = {i: target for i, _, target in rels(z, "xl/workbook.xml")}
        for s in ET.fromstring(z.read("xl/workbook.xml")).iter(NS + "sheet"):
            part = parts[s.get(RID)]
            comments = [t for _, kind, t in rels(z, part) if kind == "comments"]
            if not comments:
                continue
            notes = {c.get("ref"): text(c) for c in ET.fromstring(z.read(comments[0])).iter(NS + "comment")}
            cells = {}
            sheet = ET.fromstring(z.read(part))
            for c in sheet.iter(NS + "c"):
                v = c.find(NS + "v")
                if c.get("t") == "s" and v is not None:
                    cells[c.get("r")] = shared[int(v.text)]
                elif c.get("t") == "inlineStr":
                    cells[c.get("r")] = text(c)
                elif v is not None:
                    cells[c.get("r")] = v.text or ""
            found = entries(cells, notes, dropdown_cells(sheet))
            if found:
                tabs[s.get("name")] = found
    return tabs


def write(key, version, tabs):
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, f"{key}.yml")
    with open(path, "w", encoding="utf-8") as f:
        f.write("# Made by tools/column_notes.py from the released template's header notes. Don't edit by hand.\n")
        yaml.safe_dump({"version": version, "tabs": tabs}, f, sort_keys=False, allow_unicode=True, width=1000)
    return path


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    found = read_xlsx(sys.argv[1])
    if not found:
        sys.exit("No column notes found in that file.")
    print(write(sys.argv[2], sys.argv[3], found))
    for tab, rows in found.items():
        print(f"  {tab}: {len(rows)}")
