#!/usr/bin/env python3
"""Fail when a cross-reference <<id>> points to an anchor that does not exist."""
import re
import sys
from pathlib import Path

ANCHOR = re.compile(r"^\[#([\w-]+)|\[\[([\w-]+)\]\]", re.M)
XREF = re.compile(r"<<([\w-]+)(?:,[^>]*)?>>")


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "docs")
    files = sorted(root.rglob("*.adoc"))
    anchors = set()
    for path in files:
        for m in ANCHOR.finditer(path.read_text(encoding="utf-8")):
            anchors.add(m.group(1) or m.group(2))
    broken = []
    for path in files:
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for m in XREF.finditer(line):
                if m.group(1) not in anchors:
                    broken.append(f"{path}:{lineno}: <<{m.group(1)}>> has no matching anchor")
    if broken:
        print("Cross-reference check FAILED:")
        print("\n".join(f"  - {b}" for b in broken))
        sys.exit(1)
    print(f"Cross-references OK ({len(anchors)} anchors)")


if __name__ == "__main__":
    main()
