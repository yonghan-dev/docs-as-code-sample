# Contributing

This guide covers where each kind of content lives, the writing rules, and the checks a change must pass.

## Where Things Live

| To change | Edit | Never edit |
|---|---|---|
| A value that differs between configurations | `src/config/<configuration>.adoc` | the number in the text |
| The text of a section | `src/chapters/<section>.adoc` | |
| A table | `src/data/<table>.csv` | |
| A register or field | `src/data/registers.csv` | `src/generated/` (made by the build) |
| A figure | `src/images/<name>.drawio.svg` in draw.io (desktop app or the VS Code extension) | |
| Fonts, colours, cover, footer | `theme/` | the text |

## Configurations

- A configuration file sets feature flags (`multi_stream`, `ppi32`, `pixel4_mode`) and values.
- Test a feature flag, not a configuration name: `ifdef::multi_stream[]`.
- Mark whole blocks only: a list item, a paragraph, a section. Never mark part of a sentence.
- A register that only some configurations have names its feature flag in the `feature` column of `registers.csv`.
- A figure that differs between configurations has the configuration in its file name (`block-diagram-multi-stream.drawio.svg`),
  and the text selects it with `image::block-diagram-{config}.drawio.svg[]`.

## Figures

- Draw in draw.io and save as `.drawio.svg`, so that the file stays editable.
- Use plain text labels (Formatted Text off, Word Wrap off). Asciidoctor PDF does not draw HTML labels.
- Black lines, white blocks, and light blue (`#dae8fc`) for the IP itself.

## Writing Rules

- Present tense and active voice: "The IP drops the packet", not "The packet is dropped".
- Title Case for headings. Sentence case for table and figure titles.
- One term for one thing. `styles/House/Terms.yml` lists the terms; add a line when a review finds two names for the same thing.
- Numbers with units: a numeral and a space, `2.5 Gbps`.
- Write a register field as `REGISTER.FIELD` (`CTRL.EN`), so that the checker can find it in the register map.

## Before a Pull Request

```sh
python tools/check_docs.py      # no finding
vale src                        # no error
python tools/build.py --strict  # both PDFs, no message; commit the PDFs
```

Add a line to the revision history in `src/chapters/revision-history.adoc`.
