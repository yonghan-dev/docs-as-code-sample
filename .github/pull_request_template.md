## What changed

<!-- One or two sentences: which sections, tables, registers or figures, which configuration, and why. -->

## Checklist

- [ ] `python tools/check_docs.py` reports no finding.
- [ ] `vale src` reports no error.
- [ ] Values that differ between configurations live in `src/config/*.adoc`, not in the text.
- [ ] Table and register changes made in `src/data/*.csv`.
- [ ] Figures edited in draw.io (`src/images/*.drawio.svg`).
- [ ] `python tools/build.py --strict` builds both PDFs, and the PDFs are committed.
- [ ] The revision history in `src/chapters/revision-history.adoc` has an entry.
