"""Check the datasheet sources without building the PDFs. Runs in CI on every pull request.

    python tools/check_docs.py          # needs Python and Asciidoctor (gem install asciidoctor)

For each configuration the script converts the document with Asciidoctor (-v, attribute-missing=warn) and reports:

  asciidoctor  everything Asciidoctor reports: a missing include, an undefined attribute, a cross reference to
               a missing id, a table row with the wrong number of cells
  image        an image the document uses that does not exist

Exit status 1 when anything is found. Under GitHub Actions each finding is also an annotation.
"""
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build import CONFIGS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"

findings = []


def report(kind, where, msg):
    if (kind, where, msg) not in findings:
        findings.append((kind, where, msg))


def locate(text):
    """file:line of the first source line that contains text, for the report."""
    for f in sorted(SRC.rglob("*")):
        if f.suffix in (".adoc", ".csv"):
            for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
                if text in line:
                    return f"{f.relative_to(ROOT).as_posix()}:{n}"
    return "src/datasheet.adoc"


def convert(config):
    """Asciidoctor's HTML of the document for one configuration, and its log lines."""
    exe = shutil.which("asciidoctor")
    if not exe:
        sys.exit("asciidoctor not found: gem install asciidoctor")
    r = subprocess.run([exe, "-v", "-a", f"config={config}", "-a", "attribute-missing=warn", "-b", "html5",
                        "-o", "-", str(SRC / "datasheet.adoc")], capture_output=True, text=True, encoding="utf-8")
    return r.stdout, [l for l in r.stderr.splitlines() if l.startswith("asciidoctor:")]


def check(config):
    page, log = convert(config)
    for line in log:
        msg = line.removeprefix("asciidoctor: ")
        m = re.search(r"(\S+\.(?:adoc|csv)): line (\d+): ", msg)
        where = f"src/{m.group(1)}:{m.group(2)}" if m else "src/datasheet.adoc"
        report("asciidoctor", where, f"{msg[m.end():] if m else msg} ({config})")
    for src in sorted(set(re.findall(r'<img src="([^"]+)"', page))):
        if not (SRC / src).is_file():
            report("image", locate(Path(src).name.replace(config, "{config}")), f"{src}: no such file ({config})")


def main():
    for config in CONFIGS:
        check(config)
    ci = os.environ.get("GITHUB_ACTIONS") == "true"
    for kind, where, msg in findings:
        print(f"{where}: {kind}: {msg}")
        if ci:
            file, _, line = where.partition(":")
            print(f"::error file={file},line={line or 1},title={kind}::{msg}")
    print(f"check_docs: {len(CONFIGS)} configurations checked, {len(findings)} finding(s)")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
