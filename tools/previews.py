"""Render the images of the README from the PDFs in pdf/ (run after tools/build.py).

    python tools/previews.py            (needs PyMuPDF: pip install pymupdf)

assets/covers.png  the two covers
assets/pages.png   the same page in the two configurations, side by side
"""
from pathlib import Path
import fitz

ROOT = Path(__file__).resolve().parent.parent
PDF, OUT = ROOT / "pdf", ROOT / "assets"
INK = (0.12, 0.30, 0.35)


def page_of(doc, text, after=1):
    """First page after the cover that contains text."""
    for i in range(after, doc.page_count):
        if text in doc[i].get_text():
            return i
    raise SystemExit(f"{doc.name}: no page with {text!r}")


def strip(items, name, scale=0.42, gap=16, zoom=1.6):
    """items: (document, page index, caption) side by side on a light background."""
    w, h, top = 595.28 * scale, 841.89 * scale, 22
    sheet = fitz.open()
    page = sheet.new_page(width=len(items) * w + (len(items) + 1) * gap, height=h + 2 * gap + top)
    page.draw_rect(page.rect, color=None, fill=(0.95, 0.96, 0.96))
    for k, (doc, index, caption) in enumerate(items):
        x = gap + k * (w + gap)
        r = fitz.Rect(x, gap + top, x + w, gap + top + h)
        page.draw_rect(r + (2, 2, 2, 2), color=None, fill=(0.80, 0.84, 0.85))  # shadow
        page.draw_rect(r, color=None, fill=(1, 1, 1))                          # PDF pages have no background
        page.show_pdf_page(r, doc, index)
        page.insert_textbox(fitz.Rect(x, 8, x + w, gap + top), caption, fontsize=9, fontname="helv", align=1, color=INK)
    OUT.mkdir(parents=True, exist_ok=True)
    page.get_pixmap(matrix=fitz.Matrix(zoom, zoom)).save(OUT / name)
    print(f"assets/{name}")


def main():
    single = fitz.open(PDF / "csi2-rx-ip-datasheet-single-stream.pdf")
    multi = fitz.open(PDF / "csi2-rx-ip-datasheet-multi-stream.pdf")
    strip([(single, 0, "Single-stream configuration"), (multi, 0, "Multi-stream configuration")], "covers.png", scale=0.5)
    timing = "Pixel Clock Frequency"
    strip([(single, page_of(single, timing), "Single-stream: its clock limits and example"),
           (multi, page_of(multi, timing), "Multi-stream: same source, other values")], "pages.png", scale=0.5)


if __name__ == "__main__":
    main()
