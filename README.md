# Docs-as-code sample: semiconductor IP datasheet

A working example of how hardware documentation can be built like software:
plain-text sources in Git, a scripted build, automated checks that stop bad
content before release, and a diff report for every revision.

The product, **EX-PHY16 Multi-Rate SerDes PHY IP** by "Example Semiconductor", is
fictional. All content was written for this sample.

## Pipeline

```
data/registers.yaml ──► gen_registers.py ──► generated/registers.adoc ─┐
                         (validates map)                               │
docs/**/*.adoc ─────────────────────────────────────────────────────────┤
                                                                        ▼
                    check_terms.py · check_xrefs.py ──►  asciidoctor -b docbook5
                                                                        │
                                                                DocBook 5 XML
                                                         ┌──────────────┴──────────────┐
                                                  xsl/fo.xsl + FOP              xsl/html.xsl
                                                         │                             │
                                                        PDF ──► pdfdiff.py         HTML
                                                              (vs. last release)
```

| Stage | Tool | What it does |
| --- | --- | --- |
| Single source | `docs/shared/attributes.adoc` | Product name, revision and limits defined once and reused everywhere |
| Register map | `tools/gen_registers.py` | Validates `data/registers.yaml` (overlapping bits, gaps, reset values that do not fit, alignment) and generates the register tables |
| Terminology | `tools/check_terms.py` | Rejects variants listed in `data/terminology.yaml` (for example `pll`, `Gb/s`) |
| Cross-references | `tools/check_xrefs.py` | Rejects `<<links>>` to anchors that do not exist |
| Build | Asciidoctor, DocBook XSL, Apache FOP | AsciiDoc → DocBook 5 → XSL-FO → PDF, and DocBook → HTML |
| Revision review | `tools/pdfdiff.py` | Compares two PDF revisions and lists only the lines that changed, with page numbers |
| CI | GitHub Actions | Runs every check and build on each push and pull request, and uploads the PDF, HTML and diff report |

## Build locally

```sh
# Ubuntu / Debian
sudo apt-get install xsltproc docbook-xsl-ns fop libxml2-utils
sudo gem install asciidoctor
pip install -r requirements.txt

make            # checks + PDF + HTML into build/datasheet/
make diff OLD=examples/datasheet-rev1.0.pdf   # revision diff report
```

## What the checks catch

Introduce an error and the build stops before anything is published:

```
Register map check FAILED:
  - PHY_CTRL.RATE_SEL: bit 5 overlaps PHY_CTRL.LANE_EN
Terminology check FAILED:
  - docs/datasheet/chapters/01-overview.adoc:23: use 'PLL' instead of 'pll'
Cross-reference check FAILED:
  - docs/datasheet/chapters/01-overview.adoc:24: <<no-such-section>> has no matching anchor
```

## Revision diff

`examples/datasheet-rev1.0.pdf` is the previous release. Comparing it with the current build:

```
p.  7 + 2.2. Transmitter Output Swing
...
p.  9 - 0x8
p.  9 + 0xa
p. 11 + Added Section 2.2, "Transmitter Output Swing". Updated the reset value of TX_EQ_CFG.POST_CURSOR.

22 line(s) added, 3 line(s) removed
```

A reviewer reads 25 changed lines instead of 11 pages.

## Layout

```
data/            register map and terminology (single source of truth)
docs/datasheet/  AsciiDoc sources, one file per chapter
docs/shared/     attributes shared by every document
tools/           generators and checks (Python)
xsl/             PDF and HTML styling on top of DocBook XSL
examples/        previous release, used for the revision diff
```
