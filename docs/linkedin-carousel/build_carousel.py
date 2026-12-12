"""Slice the carousel full-page capture into 4 slides and build the PDF.

Source design: carousel.html (4 slides, each 1080x1350 CSS px, stacked with
40px gaps -> tops at 0, 1390, 2780, 4170).

Capture step (done in a browser):
  1. Open carousel.html (images live in ./assets/).
  2. Take a full-page screenshot at max width 1080.
  3. Save it as fullpage.png next to this script.

Then regenerate previews + PDF with:
    uv run --with pillow python docs/linkedin-carousel/build_carousel.py
"""

from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
FULLPAGE = HERE / 'fullpage.png'
OUT_PDF = HERE / 'Swarmway_LinkedIn_Carousel.pdf'
PREVIEWS = HERE / 'previews'

SLIDE_W, SLIDE_H = 1080, 1350
TOPS_CSS = [0, 1390, 2780, 4170]  # slide tops in carousel.html layout


def main() -> None:
    if not FULLPAGE.exists():
        raise SystemExit(f'Missing {FULLPAGE} — capture carousel.html first (see README.md).')
    page = Image.open(FULLPAGE).convert('RGB')
    if page.size[0] != SLIDE_W:
        raise SystemExit(
            f'fullpage.png width is {page.size[0]}, expected {SLIDE_W} (capture at maxWidth 1080).'
        )
    scale = page.size[0] / SLIDE_W
    PREVIEWS.mkdir(parents=True, exist_ok=True)
    slides: list[Image.Image] = []
    for i, top in enumerate(TOPS_CSS, start=1):
        y0 = int(top * scale)
        y1 = y0 + int(SLIDE_H * scale)
        crop = page.crop((0, y0, page.size[0], min(y1, page.size[1])))
        if crop.size != (SLIDE_W, SLIDE_H):
            crop = crop.resize((SLIDE_W, SLIDE_H), Image.LANCZOS)
        out = PREVIEWS / f'slide-{i}.png'
        crop.save(out, optimize=True)
        slides.append(crop)
        print(f'Wrote {out}')
    slides[0].save(OUT_PDF, 'PDF', save_all=True, append_images=slides[1:], resolution=150.0)
    print(f'Wrote {OUT_PDF} ({len(slides)} pages)')


if __name__ == '__main__':
    main()
