"""Check the datasheet sources without building the PDFs. Runs in CI on every pull request.

    python tools/check_docs.py          # needs Python and Asciidoctor (gem install asciidoctor)

For each configuration the script converts the document with Asciidoctor (-v, attribute-missing=warn) and reports:

  asciidoctor  everything Asciidoctor reports: a missing include, an undefined attribute, a cross reference to
               a missing id, a table row with the wrong number of cells
  register     a REGISTER.FIELD in the text or a table that the configuration's register map does not have.
               src/data/registers.csv is the register map; a register with a feature flag exists only in the
               configurations that set the flag (PPI_CFG.WIDTH32 in the single-stream datasheet is an error)
  image        an image the document uses that does not exist

Exit status 1 when anything is found. Under GitHub Actions each finding is also an annotation.
"""
import html
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_registers  # noqa: E402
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
        if f.suffix in (".adoc", ".csv") and "generated" not in f.parts:
            for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
                if text in line:
                    return f"{f.relative_to(ROOT).as_posix()}:{n}"
    return "src/data/registers.csv"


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
    flags = set(re.findall(r"^:([A-Za-z0-9_][A-Za-z0-9_-]*):", (SRC / "config" / f"{config}.adoc").read_text(encoding="utf-8"), re.M))
    registers = {name: fields for name, (feature, fields) in gen_registers.registers().items()
                 if not feature or feature in flags}
    text = html.unescape(re.sub(r"<[^>]+>", " ", page))
    # REGISTER.FIELD: a name with an underscore, or one of the register names without one (CTRL)
    plain = "|".join(sorted(n for n in gen_registers.registers() if "_" not in n))
    field_ref = re.compile(rf"\b([A-Z][A-Za-z0-9_]*_[A-Z0-9_]+|{plain})\.([A-Z][A-Z0-9_]*)\b")
    for reg, field in sorted(set(field_ref.findall(text))):
        name = re.sub(r"^STREAM\d", "STREAMn", reg)
        if name not in registers:
            report("register", locate(f"{reg}.{field}"), f"{reg}.{field}: no register {name} in the {config} configuration")
        elif field not in registers[name]:
            report("register", locate(f"{reg}.{field}"), f"{reg}.{field}: {name} has no field {field}")
    for src in sorted(set(re.findall(r'<img src="([^"]+)"', page))):
        if not (SRC / src).is_file():
            report("image", locate(Path(src).name.replace(config, "{config}")), f"{src}: no such file ({config})")


def main():
    gen_registers.write()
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
