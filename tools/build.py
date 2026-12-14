"""Build the datasheet: the register table, then one PDF for each configuration.

    python tools/build.py                  # both configurations
    python tools/build.py -c multi-stream  # one configuration
    python tools/build.py --strict         # fail on any Asciidoctor message (CI)

Needs asciidoctor-pdf (gem install asciidoctor-pdf). The figures are draw.io files (src/images/*.drawio.svg) that the
document uses as they are: edit them in draw.io, nothing renders them.

Outputs:
    src/generated/registers.adoc           from src/data/registers.csv (not committed)
    pdf/csi2-rx-ip-datasheet-<config>.pdf  the finished documents
"""
import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_registers  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
PDF = ROOT / "pdf"
THEME = ROOT / "theme" / "datasheet-theme.yml"
CONFIGS = sorted(p.stem for p in (SRC / "config").glob("*.adoc"))


def build(config):
    exe = shutil.which("asciidoctor-pdf")
    if not exe:
        sys.exit("asciidoctor-pdf not found: gem install asciidoctor-pdf")
    out = PDF / f"csi2-rx-ip-datasheet-{config}.pdf"
    PDF.mkdir(exist_ok=True)
    r = subprocess.run([exe, "-v", "-a", f"config={config}", "-a", "attribute-missing=warn", "--theme", str(THEME),
                        "-o", str(out), str(SRC / "datasheet.adoc")],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    found = [l for l in (r.stdout + r.stderr).splitlines() if l.startswith("asciidoctor:")]
    if r.returncode or not out.is_file():
        print(r.stdout + r.stderr)
        sys.exit(f"build failed: {config}")
    count = re.search(rb"/Type\s*/Pages\s*/Count\s+(\d+)", out.read_bytes())
    print(f"pdf: {out.relative_to(ROOT).as_posix()}  {int(count.group(1)) if count else '?'} pages  {len(found)} message(s)")
    for m in found:
        print("   " + m)
    return len(found)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("-c", "--config", action="append", choices=CONFIGS, help="configurations to build (default: all)")
    ap.add_argument("--strict", action="store_true", help="exit 1 when Asciidoctor reports anything")
    a = ap.parse_args()
    gen_registers.write()
    found = sum(build(c) for c in (a.config or CONFIGS))
    if a.strict and found:
        print(f"{found} message(s): failing because of --strict")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
