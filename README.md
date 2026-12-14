# Docs as Code: A Datasheet Built Like Software

This repository builds the datasheet of a fictional **MIPI CSI-2 RX IP** in two configurations from one source tree.
The sources are plain AsciiDoc, CSV tables and draw.io figures. Asciidoctor PDF turns them into PDFs, and every pull
request goes through prose lint, source checks and a full build on GitHub Actions.

> The IP, its signals and registers are invented. The datasheet follows the published MIPI CSI-2 and D-PHY specifications.

[한국어 README](README.ko.md)

![The two covers](assets/covers.png)

## Read the Output

| Configuration | Datasheet |
|---|---|
| Single-stream: 16-bit PPI, one output stream, up to 2 pixels for each clock | [csi2-rx-ip-datasheet-single-stream.pdf](pdf/csi2-rx-ip-datasheet-single-stream.pdf) |
| Multi-stream: 32-bit PPI, four output streams, up to 4 pixels for each clock | [csi2-rx-ip-datasheet-multi-stream.pdf](pdf/csi2-rx-ip-datasheet-multi-stream.pdf) |

## What the Repository Shows

| Practice | How it is done here | Where to look |
|---|---|---|
| **Single sourcing** | One document, two configurations. A configuration file sets feature flags (`multi_stream`, `ppi32`) and values. The text tests the flags, never a product name. | [`src/config`](src/config) |
| **Facts in one place** | Bus widths, lane rates, clock limits and worked examples are attributes. Text and table cells refer to them by name. | [`src/config`](src/config) |
| **Data as CSV** | Signal lists, parameters and the register map are CSV files. A diff shows the changed cell. | [`src/data`](src/data) |
| **Generated register table** | A script turns `registers.csv` into the register table, with only the registers that the configuration has. | [`tools/gen_registers.py`](tools/gen_registers.py) |
| **Editable figures** | Figures are draw.io files saved as `.drawio.svg`: draw.io opens and edits them, and the document uses them as they are. | [`src/images`](src/images) |
| **Layout apart from content** | Fonts, colours, the cover and the footer are in one theme file. | [`theme`](theme) |
| **Automated quality gates** | Vale checks style and terms. The checker fails on any Asciidoctor warning and on any `REGISTER.FIELD` that the configuration's register map does not have. | [`.github/workflows`](.github/workflows) |

The same source gives two datasheets. The block diagram, the bus widths and the port names follow the configuration:

![Single-stream and multi-stream pages side by side](assets/variants.png)

![Inside pages](assets/pages.png)

## Pipeline

```mermaid
flowchart LR
  subgraph src["Sources (reviewed in pull requests)"]
    A["AsciiDoc<br/>src/chapters"]
    C["Configurations<br/>src/config"]
    T["Tables<br/>src/data/*.csv"]
    R["Register map<br/>registers.csv"]
    D["draw.io figures<br/>src/images"]
  end
  R -- "gen_registers.py" --> G["register table"]
  A & C & T & G & D --> P["Asciidoctor PDF<br/>theme/datasheet-theme.yml"]
  P --> O["2 PDFs"]
  A -. "every pull request" .-> L["Vale · check_docs.py · strict build"]
```

## Repository Map

```text
src/
  datasheet.adoc        top-level document: title, attributes, section order
  config/               one file for each configuration: feature flags and values
  chapters/             the sections
  data/                 CSV tables: parameters, signals, registers
  images/               draw.io figures (.drawio.svg)
theme/                  Asciidoctor PDF theme and cover
tools/
  build.py              one command: register table, both PDFs
  check_docs.py         Asciidoctor warnings, register fields, images
  gen_registers.py      register table from registers.csv
  previews.py           the images of this README
pdf/                    the finished documents
```

## Build

```sh
gem install asciidoctor-pdf             # Ruby

python tools/build.py                   # both PDFs
python tools/build.py -c multi-stream   # one configuration
python tools/check_docs.py              # source checks
vale sync && vale src                   # prose lint
```

## Quality Gates

| Gate | Tool | Catches |
|---|---|---|
| Prose | [Vale](https://vale.sh) with the Microsoft style and [house rules](styles/House) | Wrong terms ("VC ID" for *VC-ID*), missing unit spaces, vague words |
| Sources | [`check_docs.py`](tools/check_docs.py) | Missing includes, undefined attributes, broken cross references, table rows with missing cells, missing images, register fields that the configuration does not have |
| Build | `build.py --strict` | Any Asciidoctor message during the PDF build |

## A Change, End to End

Renaming a register field, for example:

1. Change the field in `src/data/registers.csv`.
2. Run `python tools/check_docs.py`. It lists every place in the text and the tables that still uses the old name, for
   each configuration.
3. Fix those places, run `python tools/build.py`, and add a line to the revision history.
4. Open a pull request. The reviewer sees the CSV diff, the text changes and the rebuilt PDFs. CI repeats every check.
5. Tag the merge (`v1.3.0`). The release workflow builds the PDFs and attaches them to a GitHub release.

## Design Decisions

- **Feature flags, not product names, in conditions.** `ifdef::multi_stream[]` says why a block is there, and still holds when
  a third configuration shares the feature.
- **Generate only what repeats data.** The register table repeats `registers.csv`, so a script writes it. Figures are drawn
  by hand in draw.io, because a good figure is a design decision.
- **Conditions only where the content differs.** Conditions mark whole blocks, never part of a sentence, so each
  configuration reads as one document.
- **Plain, open tools.** Standard AsciiDoc, Asciidoctor PDF, draw.io and Vale. Anyone can clone the repository and build
  the PDFs.
