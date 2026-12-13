#!/usr/bin/env python3
"""Fail when a forbidden term variant from data/terminology.yaml appears in the sources."""
import re
import sys
from pathlib import Path

import yaml


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "docs")
    terms = yaml.safe_load(Path("data/terminology.yaml").read_text(encoding="utf-8"))["terms"]
    problems = []
    for path in sorted(root.rglob("*.adoc")):
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if line.lstrip().startswith("//"):
                continue
            for t in terms:
                for bad in t["forbidden"]:
                    # Case-sensitive on purpose: "pll" is wrong, "PLL" is right.
                    if re.search(rf"(?<![\w.]){re.escape(bad)}(?![\w])", line):
                        problems.append(f"{path}:{lineno}: use '{t['preferred']}' instead of '{bad}'")
    if problems:
        print("Terminology check FAILED:")
        print("\n".join(f"  - {p}" for p in problems))
        sys.exit(1)
    print("Terminology OK")


if __name__ == "__main__":
    main()
