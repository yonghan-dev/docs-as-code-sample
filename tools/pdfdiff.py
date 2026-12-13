#!/usr/bin/env python3
"""Compare two PDF revisions page by page and report what changed.

Usage: python tools/pdfdiff.py old.pdf new.pdf [-o report.html]

Writes a plain-text summary to stdout and, with -o, an HTML report that
highlights added and removed lines, so a reviewer only reads what changed.
"""
import argparse
import difflib
import html
import sys

import pymupdf


def page_lines(path):
    with pymupdf.open(path) as doc:
        return [
            [l.strip() for l in page.get_text().splitlines() if l.strip()]
            for page in doc
        ]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("old")
    ap.add_argument("new")
    ap.add_argument("-o", "--output")
    args = ap.parse_args()

    old_lines = [l for page in page_lines(args.old) for l in page]
    new_pages = page_lines(args.new)
    new_lines = [l for page in new_pages for l in page]
    # Map each new line back to its page for the report.
    line_page = [i + 1 for i, page in enumerate(new_pages) for _ in page]

    added, removed, rows = 0, 0, []
    sm = difflib.SequenceMatcher(a=old_lines, b=new_lines, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        page = line_page[j1] if j1 < len(line_page) else line_page[-1]
        for l in old_lines[i1:i2]:
            removed += 1
            rows.append((page, "-", l))
        for l in new_lines[j1:j2]:
            added += 1
            rows.append((page, "+", l))

    for page, sign, text in rows:
        print(f"p.{page:>3} {sign} {text}")
    print(f"\n{added} line(s) added, {removed} line(s) removed")

    if args.output:
        body = "\n".join(
            f'<tr class="{"add" if s == "+" else "del"}"><td>{p}</td><td>{s}</td>'
            f"<td>{html.escape(t)}</td></tr>"
            for p, s, t in rows
        )
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(
                "<!DOCTYPE html><meta charset=utf-8><title>PDF diff</title>"
                "<style>body{font-family:sans-serif}td{padding:2px 8px}"
                ".add{background:#e6ffec}.del{background:#ffebe9}</style>"
                f"<h1>PDF diff</h1><p>{html.escape(args.old)} &rarr; {html.escape(args.new)}: "
                f"{added} added, {removed} removed</p>"
                f"<table><tr><th>Page</th><th></th><th>Text</th></tr>{body}</table>"
            )
    return 0


if __name__ == "__main__":
    sys.exit(main())
