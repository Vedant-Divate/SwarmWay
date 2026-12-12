"""Build the Swarmway LinkedIn carousel.

Renders four 1080x1350 slide images from the real screenshots in
docs/linkedin-images/, saves PNG previews, and assembles the final PDF.

Regenerate (from repo root):
    uv run --with pillow python docs/linkedin-carousel/build_carousel.py
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

W, H = 1080, 1350
MARGIN = 64
INK = (245, 241, 232)
MUTED = (168, 176, 186)
FAINT = (118, 128, 140)
ACCENT = (96, 155, 255)
RED = (229, 72, 77)
AMBER = (233, 162, 59)
BG = (13, 17, 23)
CARD = (22, 28, 36)
LINE = (52, 62, 76)

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / 'linkedin-images'
OUT_PDF = HERE / 'Swarmway_LinkedIn_Carousel.pdf'
PREVIEWS = HERE / 'previews'

FONT_DIR = Path('C:/Windows/Fonts')


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    name = 'arialbd.ttf' if bold else 'arial.ttf'
    try:
        return ImageFont.truetype(str(FONT_DIR / name), size)
    except OSError:
        return ImageFont.truetype(str(FONT_DIR / 'segoeui.ttf'), size)


def wrap(draw: ImageDraw.ImageDraw, text: str, fnt, max_w: int) -> list[str]:
    lines: list[str] = []
    for para in text.split('\n'):
        words = para.split()
        cur = ''
        for word in words:
            trial = (cur + ' ' + word).strip()
            if draw.textlength(trial, font=fnt) <= max_w or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def draw_text_block(draw, x, y, text, fnt, fill, max_w, leading=1.35):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += int(fnt.size * leading)
    return y


def paste_cover(base: Image.Image, src: Image.Image, box, focus_y=0.15):
    x0, y0, x1, y1 = box
    fitted = ImageOps.fit(src, (x1 - x0, y1 - y0), Image.LANCZOS, centering=(0.5, focus_y))
    mask = Image.new('L', (x1 - x0, y1 - y0), 0)
    md = ImageDraw.Draw(mask)
    md.rounded_rectangle([0, 0, x1 - x0 - 1, y1 - y0 - 1], radius=28, fill=255)
    base.paste(fitted, (x0, y0), mask)
    d = ImageDraw.Draw(base)
    d.rounded_rectangle(box, radius=28, outline=LINE, width=2)


def header(draw, idx: int):
    draw.text((MARGIN, 52), 'SWARMWAY', font=font(26, bold=True), fill=INK)
    tw = draw.textlength('SWARMWAY', font=font(26, bold=True))
    draw.ellipse([MARGIN + tw + 12, 66, MARGIN + tw + 24, 78], fill=ACCENT)
    label = f'{idx:02d} / 04'
    f = font(24, bold=True)
    draw.text((W - MARGIN - draw.textlength(label, font=f), 54), label, font=f, fill=FAINT)


def footer(draw, left: str, right: str = ''):
    draw.line([(MARGIN, H - 92), (W - MARGIN, H - 92)], fill=LINE, width=2)
    draw.text((MARGIN, H - 68), left, font=font(23), fill=MUTED)
    if right:
        f = font(23, bold=True)
        draw.text((W - MARGIN - draw.textlength(right, font=f), H - 68), right, font=f, fill=ACCENT)


def chip(draw, x, y, text):
    f = font(24, bold=True)
    w = draw.textlength(text, font=f) + 44
    draw.rounded_rectangle([x, y, x + w, y + 52], radius=26, outline=LINE, width=2, fill=CARD)
    draw.text((x + 22, y + 12), text, font=f, fill=INK)
    return x + w + 16


def slide_base(idx: int) -> tuple[Image.Image, ImageDraw.ImageDraw]:
    img = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(img)
    header(d, idx)
    return img, d


def slide1() -> Image.Image:
    img, d = slide_base(1)
    y = 150
    d.text((MARGIN, y), 'MULTI-AGENT PATH FINDING', font=font(24, bold=True), fill=ACCENT)
    y += 56
    y = draw_text_block(
        d,
        MARGIN,
        y,
        'Many robots.\nOne shared floor.',
        font(74, bold=True),
        INK,
        W - 2 * MARGIN,
        1.08,
    )
    y += 18
    y = draw_text_block(
        d,
        MARGIN,
        y,
        'Swarmway makes optimal coordination visible — every conflict, constraint and replan, step by step.',
        font(32),
        MUTED,
        W - 2 * MARGIN,
        1.4,
    )
    y += 36
    paste_cover(
        img, Image.open(SRC / '01-landing.png'), (MARGIN, y, W - MARGIN, y + 540), focus_y=0.05
    )
    y += 540 + 34
    d.text(
        (MARGIN, y),
        'Optimal for sum-of-costs · 4-connected · stay-at-goal',
        font=font(25, bold=True),
        fill=INK,
    )
    footer(d, 'swarm-way.vercel.app', 'Watch the demo')
    return img


def slide2() -> Image.Image:
    img, d = slide_base(2)
    y = 150
    d.text((MARGIN, y), 'SEE IT IN ACTION', font=font(24, bold=True), fill=ACCENT)
    y += 56
    y = draw_text_block(
        d, MARGIN, y, 'Paths that\nnever collide.', font(74, bold=True), INK, W - 2 * MARGIN, 1.08
    )
    y += 18
    y = draw_text_block(
        d,
        MARGIN,
        y,
        'A full multi-agent plan in 3D — play, pause and scrub every timestep.',
        font(32),
        MUTED,
        W - 2 * MARGIN,
        1.4,
    )
    y += 36
    paste_cover(
        img,
        Image.open(SRC / '02-workspace-3d-board.png'),
        (MARGIN, y, W - MARGIN, y + 520),
        focus_y=0.25,
    )
    y += 520 + 36
    x = chip(d, MARGIN, y, '3D playback')
    x = chip(d, x, y, 'Timestep scrubber')
    chip(d, x, y, 'Accessible inspector')
    footer(d, 'Live: swarm-way.vercel.app', 'github.com/Vedant-Divate/SwarmWay')
    return img


def slide3() -> Image.Image:
    img, d = slide_base(3)
    y = 150
    d.text((MARGIN, y), 'UNDER THE HOOD — CBS', font=font(24, bold=True), fill=ACCENT)
    y += 56
    y = draw_text_block(
        d,
        MARGIN,
        y,
        'Optimality, one\nconflict at a time.',
        font(68, bold=True),
        INK,
        W - 2 * MARGIN,
        1.08,
    )
    y += 18
    y = draw_text_block(
        d,
        MARGIN,
        y,
        'Conflict-Based Search branches on conflicts: impose a constraint, replan one agent, keep the cheaper branch.',
        font(31),
        MUTED,
        W - 2 * MARGIN,
        1.4,
    )
    y += 34
    paste_cover(
        img,
        Image.open(SRC / '03-search-constraint-tree.png'),
        (MARGIN, y, W - MARGIN, y + 470),
        focus_y=0.0,
    )
    y += 470 + 34
    labels = [('Conflict', RED), ('Constraint', AMBER), ('Replan', ACCENT)]
    x = MARGIN
    for label, color in labels:
        f = font(27, bold=True)
        tw = d.textlength(label, font=f)
        d.rounded_rectangle([x, y, x + tw + 44, y + 56], radius=28, outline=color, width=3)
        d.text((x + 22, y + 13), label, font=f, fill=color)
        x += tw + 44 + 18
    footer(d, 'Vertex + edge conflicts · spacetime constraints', '')
    return img


def slide4() -> Image.Image:
    img, d = slide_base(4)
    y = 150
    d.text((MARGIN, y), 'ENGINEERING BEHIND IT', font=font(24, bold=True), fill=ACCENT)
    y += 56
    y = draw_text_block(
        d,
        MARGIN,
        y,
        'Built to be verified,\nnot just shown.',
        font(66, bold=True),
        INK,
        W - 2 * MARGIN,
        1.08,
    )
    y += 30
    paste_cover(
        img, Image.open(SRC / '04-benchmarks.png'), (MARGIN, y, W - MARGIN, y + 420), focus_y=0.14
    )
    y += 420 + 36
    # Verified stats (run 20261105-1754-5db8a24-dirty-headline)
    stats = [
        ('CBS  13/24 solved', 'median SoC 226 where it solves'),
        ('Prioritized  20/24', 'median SoC 336.5 — faster, costlier'),
    ]
    for title, sub in stats:
        d.ellipse([MARGIN, y + 10, MARGIN + 14, y + 24], fill=ACCENT)
        d.text((MARGIN + 34, y), title, font=font(32, bold=True), fill=INK)
        d.text((MARGIN + 34, y + 44), sub, font=font(26), fill=MUTED)
        y += 104
    y = draw_text_block(
        d,
        MARGIN,
        y + 6,
        'Pure-Python CBS + space-time A* · independent validity checker · brute-force cross-checks · property suite',
        font(26),
        MUTED,
        W - 2 * MARGIN,
        1.4,
    )
    footer(d, 'swarm-way.vercel.app', 'github.com/Vedant-Divate/SwarmWay')
    return img


def main() -> None:
    PREVIEWS.mkdir(parents=True, exist_ok=True)
    slides = [slide1(), slide2(), slide3(), slide4()]
    names = ['slide-1.png', 'slide-2.png', 'slide-3.png', 'slide-4.png']
    for img, name in zip(slides, names, strict=True):
        img.save(PREVIEWS / name, optimize=True)
    slides[0].save(OUT_PDF, 'PDF', save_all=True, append_images=slides[1:], resolution=150.0)
    print(f'Wrote {OUT_PDF} ({len(slides)} pages)')
    for name in names:
        print(f'Wrote {PREVIEWS / name}')


if __name__ == '__main__':
    main()
