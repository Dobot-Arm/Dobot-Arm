#!/usr/bin/env python3
"""Turn the Markdown sources into the rendered profile READMEs.

The sources (README.src.md, README.zh-CN.src.md) stay plain Markdown so they are
easy to edit. This script rewrites every Markdown table as an HTML table with
explicit cell widths, so all tables end at the same right edge on GitHub.

Usage:
    python3 scripts/build_readme.py           # regenerate README.md / README.zh-CN.md
    python3 scripts/build_readme.py --check   # exit 1 if the generated files are stale
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = {
    "README.src.md": "README.md",
    "README.zh-CN.src.md": "README.zh-CN.md",
}

# Column widths in pixels; each set sums to 846, the width of GitHub's profile column.
WIDTHS = {
    "Language": [100, 260, 210, 276],
    "语言": [100, 260, 210, 276],
    "Robot": [190, 200, 456],
    "你的机器人": [190, 200, 456],
    "Protocol": [190, 180, 476],
    "协议": [190, 180, 476],
    "Package": [260, 200, 386],
    "包": [260, 200, 386],
    "Account": [220, 626],
    "账号": [220, 626],
}
DEFAULT_TWO_COLUMN = [360, 486]
DEFAULT_THREE_COLUMN = [200, 200, 446]

HEADER = "<!-- Generated from {src} by scripts/build_readme.py. Edit the source file instead. -->\n\n"


def inline(text: str) -> str:
    """Convert the inline Markdown used in table cells to HTML."""
    text = text.replace("&", "&amp;")
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", text)
    return text


def widths_for(header: list[str]) -> list[int]:
    first = header[0]
    if first in WIDTHS and len(WIDTHS[first]) == len(header):
        return WIDTHS[first]
    return DEFAULT_TWO_COLUMN if len(header) == 2 else DEFAULT_THREE_COLUMN


def row_html(cells: list[str], tag: str, widths: list[int]) -> str:
    parts = [
        f'    <{tag} align="left" width="{width}">{inline(cell)}</{tag}>'
        for cell, width in zip(cells, widths)
    ]
    return "  <tr>\n" + "\n".join(parts) + "\n  </tr>"


def convert(text: str) -> str:
    lines = text.splitlines()
    out: list[str] = []
    i = 0
    while i < len(lines):
        if lines[i].startswith("|"):
            block = []
            while i < len(lines) and lines[i].startswith("|"):
                block.append(lines[i])
                i += 1
            rows = [[c.strip() for c in line.strip().strip("|").split("|")] for line in block]
            header, body = rows[0], rows[2:]
            widths = widths_for(header)
            out += ["<table>", "  <thead>", row_html(header, "th", widths), "  </thead>", "  <tbody>"]
            out += [row_html(row, "td", widths) for row in body]
            out += ["  </tbody>", "</table>"]
        else:
            out.append(lines[i])
            i += 1
    return "\n".join(out) + "\n"


def main() -> int:
    check = "--check" in sys.argv[1:]
    stale = []
    for source_name, output_name in SOURCES.items():
        source = ROOT / source_name
        output = ROOT / output_name
        text = re.sub(r"\A<!--.*?-->\s*", "", source.read_text(), count=1, flags=re.S)
        rendered = HEADER.format(src=source_name) + convert(text)
        if check:
            if not output.exists() or output.read_text() != rendered:
                stale.append(output_name)
        else:
            output.write_text(rendered)
            print(f"wrote {output_name}")
    if check:
        if stale:
            print("stale: " + ", ".join(stale))
            return 1
        print("generated files are up to date")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
