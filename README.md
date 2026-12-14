# Docs as Code: A Datasheet Section Built Like Software

One AsciiDoc source builds the *Clocks and Timing* section of a fictional **MIPI CSI-2 RX IP** datasheet in two
configurations. Every pull request runs prose lint, source checks and a strict PDF build.

**Read the output:** [single-stream PDF](pdf/csi2-rx-ip-datasheet-single-stream.pdf) · [multi-stream PDF](pdf/csi2-rx-ip-datasheet-multi-stream.pdf)

![The same page in the two configurations](assets/pages.png)

## How It Works

| Practice | Where |
|---|---|
| **Single source.** Clock limits and the worked example are attributes in a configuration file. The text refers to them by name, so one sentence gives the right numbers for each configuration. | [`src/config`](src/config) |
| **Tables as CSV.** A diff of a table shows the changed cell. | [`src/data`](src/data) |
| **Editable figures.** draw.io files saved as `.drawio.svg`: draw.io edits them and the document uses them as they are. | [`src/images`](src/images) |
| **CI quality gates.** Vale checks style and terms. A checker fails on any Asciidoctor warning and on missing images. | [`.github/workflows`](.github/workflows) |

## Build

```sh
gem install asciidoctor-pdf     # Ruby
python tools/build.py           # both PDFs
python tools/check_docs.py      # source checks
vale sync && vale src           # prose lint
```

[한국어 README](README.ko.md)

> The IP, its signals and limits are invented. The text follows the published MIPI CSI-2 and D-PHY specifications.
