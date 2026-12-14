# Docs as Code: A Datasheet Built Like Software

One AsciiDoc source builds the datasheet of a fictional **MIPI CSI-2 RX IP** in two configurations.
Every pull request runs prose lint, source checks and a strict PDF build.

**Read the output:** [single-stream PDF](pdf/csi2-rx-ip-datasheet-single-stream.pdf) · [multi-stream PDF](pdf/csi2-rx-ip-datasheet-multi-stream.pdf)

![The two covers](assets/covers.png)

- **Single source.** Feature flags, not product names, choose the content of each configuration.
- **Data in CSV.** Signals, parameters and the register map are CSV files, and a script generates the register table.
- **CI quality gates.** Vale checks style and terms. A checker fails on broken references and on register fields that
  the configuration does not have.

Details: [How it works](docs/how-it-works.md) · [한국어 README](README.ko.md)

> The IP, its signals and registers are invented. The datasheet follows the published MIPI CSI-2 and D-PHY specifications.
