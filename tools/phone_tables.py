#!/usr/bin/env python3
"""Reshapes Markdown tables that cannot fit a phone screen (390 px wide, a 358 px text column), without dropping text.

    python3 tools/phone_tables.py            reshape the hand-written guide pages in place
    python3 tools/phone_tables.py --check    exit 1 if a page still holds a table that would be reshaped

`narrow(lines)` is importable: tools/build_figures_page.py (generated FIGURES pages) and tools/build_readme_excerpts.py
(README excerpts) call it on their output, so generated pages are reshaped by their generators, not by hand.

A table's narrowest possible width is estimated from its longest unbreakable word per column (GitHub wraps table
cells at spaces only; a long file path or e-mail address pushes the table sideways). Then:

* a table that fits stays as it is;
* a table of three or more columns that fits once its columns 2..n are stacked becomes a two-column table: the first
  column stays, the other cells of a row follow each other in the second cell, one per line; from the fourth column on
  a cell carries its column heading as a label ("*Heading:* value"), because its place no longer says what it is;
* any other table becomes a list: the column headings in one italic line, then one list item per row with the first
  cell first and the other cells on their own lines (same labels from the fourth column on).

Every cell's text is kept verbatim and in its order; only the table markup changes. The approach follows the
ecosystem hub's phone layout (tools/build_readme_excerpts.py, narrow_tables, there).
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COLUMN_PX = 358          # 390 px screen minus GitHub's 16 px side padding
CELL_PAD_PX = 28         # 2 x 13 px cell padding + border
PX_PER_CHAR = 9.0        # 16 px body text, a conservative average glyph width
GENERATED = {"guide/FIGURES.md", "guide/FIGURES.ru.md"}  # written by tools/build_figures_page.py, which reshapes them
SEP = re.compile(r"^\|[\s:|-]+\|\s*$")


def cells_of(row):
    return [c.strip() for c in re.split(r"(?<!\\)\|", row.strip().strip("|"))]


def longest_word(cell):
    """Characters in the longest unbreakable run of a cell as rendered (link targets, tags and emphasis removed)."""
    t = re.sub(r"\]\([^)]*\)", "]", cell)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"[*`\[\]]", "", t)
    return max([len(w) for w in t.split()] or [0])


def min_width(rows):
    """Estimated narrowest width (px) of a table given as lists of cells."""
    ncol = max(len(r) for r in rows)
    w = 0
    for k in range(ncol):
        w += max(longest_word(r[k]) if k < len(r) else 0 for r in rows) * PX_PER_CHAR + CELL_PAD_PX
    return w


def stacked(head, c):
    return [c[k] if k < 3 or len(head) == 3 else "*%s:* %s" % (head[k], c[k]) for k in range(1, len(head)) if c[k]]


def reshape(block):
    """block: the lines of one table (header, separator, rows). Returns the replacement lines."""
    head = cells_of(block[0])
    raw = [cells_of(r) for r in block[2:]]
    if any(len(r) > len(head) for r in raw):
        return block  # a row with more cells than headings: left alone rather than risk dropping a cell
    rows = [r + [""] * (len(head) - len(r)) for r in raw]
    if min_width([head] + rows) <= COLUMN_PX:
        return block
    if len(head) >= 3:
        two_head = [head[0], " · ".join(h for h in head[1:] if h)]
        two_rows = [[r[0], "<br>".join(stacked(head, r))] for r in rows]
        if min_width([two_head] + two_rows) <= COLUMN_PX:
            return (["| %s | %s |" % tuple(two_head), "|---|---|"] +
                    ["| %s | %s |" % (a, b) for a, b in two_rows])
    out = ["*%s*" % " · ".join(h for h in head if h), ""]
    for r in rows:
        out.append("- " + "<br>".join([x for x in [r[0]] + stacked(head, r) if x]))
    return out


def narrow(lines):
    """Reshape every table in a list of Markdown lines that cannot fit a phone screen (code blocks untouched)."""
    out, i, in_code = [], 0, False
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("```"):
            in_code = not in_code
        if in_code or not (ln.startswith("|") and i + 1 < len(lines) and SEP.match(lines[i + 1])):
            out.append(ln)
            i += 1
            continue
        j = i
        while j < len(lines) and lines[j].startswith("|"):
            j += 1
        blk = lines[i:j]
        new = reshape(blk)
        if new is not blk and new[0].startswith("*") and out and out[-1].strip():
            out.append("")  # a list needs a blank line before it
        out += new
        if new is not blk and new[0].startswith("*") and j < len(lines) and lines[j].strip():
            out.append("")
        i = j
    return out


def pages():
    fs = sorted(glob.glob(os.path.join(ROOT, "guide", "*.md")))
    return [f for f in fs if os.path.relpath(f, ROOT) not in GENERATED]


def main():
    check = "--check" in sys.argv
    changed = []
    for f in pages():
        old = open(f, encoding="utf-8").read()
        new = "\n".join(narrow(old.split("\n")))
        if new != old:
            changed.append(os.path.relpath(f, ROOT))
            if not check:
                open(f, "w", encoding="utf-8").write(new)
    print("phone tables: %d page(s) %s" % (len(changed), "need reshaping" if check else "reshaped"))
    for c in changed:
        print("  ", c)
    return 1 if check and changed else 0


if __name__ == "__main__":
    sys.exit(main())
