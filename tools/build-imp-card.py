"""
Build the Integrated Market Platform project card in the V4 gallery style.

The three original V4 cards are crops of approved raster plates (see
tools/build-v4-cards.mjs). Integrated Market Platform had no plate, so this
script draws a matching fourth card: it reuses the Short Squeeze Screener card
as the frame (border, divider, corners), paints over that card's artwork and
copy, draws a procedural market-surface illustration in the V4 teal/copper
palette, and sets the copy in the same type families the plates use.

Local build tool only. The committed WebP files are what the README uses, and
tools/check-v4-assets.mjs validates them without Pillow or fonts.

    python3 -m pip install pillow numpy      # if not already installed
    FONT_DIR=/path/to/fonts python3 tools/build-imp-card.py

FONT_DIR must hold these Google Fonts files (all SIL Open Font License):
    EBGaramond400.ttf   EB Garamond, weight 400   (card title)
    InterReg.ttf        Inter, weight 400         (subtitle)
    Inter.ttf           Inter, weight 500         (chips)
    PlexMono400.ttf     IBM Plex Mono, weight 400 (eyebrow label)
"""

import math
import os
import random
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
GALLERY = os.path.join(ROOT, 'assets/studio-v4/presentation/gallery')
FONT_DIR = os.environ.get('FONT_DIR')
if not FONT_DIR:
    sys.exit('Set FONT_DIR to a folder with the fonts listed in the docstring.')

PROJECT = 'integrated-market-platform'
TEMPLATE = 'short-squeeze-screener'

COPY = {
    'number': '04',
    'eyebrow': 'MARKET RESEARCH PLATFORM',
    'title': 'Integrated Market Platform',
    'subtitle': 'Evidence-checked paper decisions',
    'chips': ['Python', 'TypeScript', 'Paper-only'],
}

SCHEMES = {
    'dark': {
        'bg': (13, 27, 39),
        'art_top': (1, 6, 16),
        'art_bottom': (13, 27, 39),
        'title': (245, 241, 232),
        'muted': (168, 183, 190),
        'accent': (45, 205, 192),
        'chip_fill': (16, 30, 39),
        'teal': (34, 211, 197),
        'copper': (255, 138, 91),
        'mesh': (34, 211, 197),
        'glow': True,
    },
    'light': {
        'bg': (253, 252, 245),
        'art_top': (238, 236, 225),
        'art_bottom': (253, 252, 245),
        'title': (10, 17, 23),
        'muted': (75, 90, 99),
        'accent': (11, 110, 106),
        'chip_fill': (242, 239, 229),
        'teal': (11, 122, 116),
        'copper': (190, 82, 40),
        'mesh': (60, 110, 110),
        'glow': False,
    },
}

# Content rectangles measured from the existing cards (see the diff in the
# pull request that added this script). Everything outside them is the
# template's frame and stays untouched.
LAYOUTS = {
    'desktop': {
        'size': (628, 640),
        'art': (14, 14, 614, 334),
        'radius': 16,
        'clear': [(30, 352, 600, 377), (30, 405, 610, 475), (30, 480, 610, 510),
                  (28, 534, 610, 590), (570, 598, 592, 616)],
        'eyebrow_y': 354, 'eyebrow_size': 17, 'eyebrow_x': (33, 88),
        'title_y': 398, 'title_size': 56, 'title_max': 560,
        'subtitle_y': 483, 'subtitle_size': 19,
        'chips_y': 538, 'chip_h': 47, 'chip_size': 17, 'chip_pad': 15,
        'dot': (580, 606, 3),
    },
    'mobile': {
        'size': (676, 646),
        'art': (14, 0, 662, 336),
        'radius': 0,
        'clear': [(30, 355, 650, 384), (30, 412, 660, 490), (30, 494, 660, 526),
                  (28, 552, 660, 614), (612, 618, 640, 642)],
        'eyebrow_y': 358, 'eyebrow_size': 19, 'eyebrow_x': (34, 94),
        'title_y': 404, 'title_size': 62, 'title_max': 610,
        'subtitle_y': 496, 'subtitle_size': 21,
        'chips_y': 556, 'chip_h': 52, 'chip_size': 18, 'chip_pad': 16,
        'dot': (625, 630, 4),
    },
}


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def lerp(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def market_art(w, h, scheme, seed=11):
    """Procedural market surface: wireframe terrain, a candle series, flowing
    price ribbons and the decision points where each paper decision is checked."""
    s = SCHEMES[scheme]
    k = 2  # supersample for clean anti-aliasing
    W, H = w * k, h * k
    rnd = random.Random(seed)

    grad = np.linspace(0, 1, H) ** 1.5
    top, bot = np.array(s['art_top'], float), np.array(s['art_bottom'], float)
    rows_rgb = top[None, :] + (bot - top)[None, :] * grad[:, None]
    base = Image.fromarray(np.repeat(rows_rgb[:, None, :], W, axis=1).astype('uint8')).convert('RGBA')

    glow_layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    sharp_layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    g = ImageDraw.Draw(glow_layer)
    d = ImageDraw.Draw(sharp_layer)

    def tint(t):
        return lerp(s['teal'], s['copper'], min(1.0, max(0.0, (t - 0.3) / 0.6)))

    # Perspective wireframe terrain across the lower part of the artwork.
    horizon = H * 0.56
    def height(u, v):
        return (0.55 * math.sin(u * 6.0 + 0.8) + 0.35 * math.sin(u * 13.0 + v * 4.0)
                + 0.45 * math.cos(v * 5.0 + u * 3.0) + 0.6 * math.exp(-((u - 0.72) ** 2) / 0.02))
    rows, cols = 22, 56
    grid = []
    for r in range(rows):
        v = r / (rows - 1)
        depth = 0.15 + 0.85 * v ** 1.6
        y0 = horizon + (H - horizon) * (v ** 1.25)
        grid.append([(W / 2 + (c / (cols - 1) - 0.5) * W * (0.8 + 1.6 * depth),
                      y0 - height(c / (cols - 1), v) * 70 * k * (0.35 + depth))
                     for c in range(cols)])
    for r in range(rows):
        a = int(50 + 120 * (r / rows))
        for c in range(cols - 1):
            col = tint(c / cols)
            d.line([grid[r][c], grid[r][c + 1]], fill=col + (a,), width=k)
    for c in range(cols):
        col = tint(c / cols)
        d.line([grid[r][c] for r in range(rows)], fill=col + (60,), width=k)

    # Flowing ribbon of thin price paths.
    def wave(t, phase, amp, off):
        return H * off + math.sin(t * 5.6 + phase) * amp * H + math.sin(t * 13 + phase * 1.7) * amp * H * 0.25
    for j in range(14):
        ph = 1.9 + j * 0.05
        line = [(W * i / 300, wave(i / 300, ph, 0.10 + j * 0.002, 0.44 + j * 0.007)) for i in range(301)]
        col = s['copper'] if j % 3 else tint(0.2)
        d.line(line, fill=col + (70 if j % 3 else 90,), width=k)

    # Candle series, teal on the left warming to copper on the right.
    n = 20
    x0, x1 = W * 0.05, W * 0.95
    step = (x1 - x0) / n
    price, series = 0.0, []
    for i in range(n):
        o = price
        c = o + 0.9 * math.sin(i / 3.4) + 0.35 + rnd.uniform(-0.9, 0.9)
        series.append((o, c, max(o, c) + rnd.uniform(0.2, 0.7), min(o, c) - rnd.uniform(0.2, 0.7)))
        price = c
    lo_all = min(x[3] for x in series)
    hi_all = max(x[2] for x in series)
    def y(p):  # the series spans 14% to 60% of the artwork's height
        return H * 0.60 - (p - lo_all) / (hi_all - lo_all) * H * 0.46
    for i, (o, c, hi, lo) in enumerate(series):
        t = i / (n - 1)
        cx = x0 + step * (i + 0.5)
        bw = step * 0.6
        col = tint(t)
        top_y, bot_y = sorted((y(o), y(c)))
        bot_y = max(bot_y, top_y + 4 * k)
        for layer, alpha in ((g, 200), (d, 240)):
            layer.line([(cx, y(hi)), (cx, y(lo))], fill=col + (alpha,), width=k * 2)
            layer.rounded_rectangle([cx - bw / 2, top_y, cx + bw / 2, bot_y], radius=k * 2,
                                    fill=col + (alpha,))

    # Evidence path with decision checkpoints.
    ev = [(W * i / 300, wave(i / 300, 0.3, 0.07, 0.30)) for i in range(301)]
    g.line(ev, fill=s['teal'] + (255,), width=3 * k)
    d.line(ev, fill=s['teal'] + (255,), width=2 * k)
    for t in (0.14, 0.38, 0.62, 0.84):
        x, yy = ev[int(t * 300)]
        r = 6 * k
        g.ellipse([x - r, yy - r, x + r, yy + r], fill=s['teal'] + (255,))
        d.ellipse([x - r, yy - r, x + r, yy + r], fill=s['art_top'] + (255,), outline=s['teal'] + (255,), width=2 * k)

    if s['glow']:
        blur = glow_layer.filter(ImageFilter.GaussianBlur(10 * k))
        base = Image.alpha_composite(base, blur)
        base = Image.alpha_composite(base, blur)
        sky = ImageDraw.Draw(base)
        for _ in range(30):
            x, yy = rnd.uniform(0, W), rnd.uniform(0, H * 0.4)
            r = rnd.uniform(0.6, 1.8) * k
            sky.ellipse([x - r, yy - r, x + r, yy + r], fill=(255, 196, 150, rnd.randint(60, 170)))
    else:
        shadow = glow_layer.filter(ImageFilter.GaussianBlur(8 * k))
        sa = np.asarray(shadow).copy()
        sa[..., 3] = (sa[..., 3] * 0.25).astype('uint8')
        base = Image.alpha_composite(base, Image.fromarray(sa))
    base = Image.alpha_composite(base, sharp_layer)
    return base.resize((w, h), Image.LANCZOS).convert('RGB')


def build(layout_name, scheme):
    L = LAYOUTS[layout_name]
    s = SCHEMES[scheme]
    card = Image.open(os.path.join(GALLERY, f'{TEMPLATE}-{layout_name}-{scheme}.webp')).convert('RGB')
    assert card.size == L['size'], (card.size, L['size'])
    d = ImageDraw.Draw(card)

    for box in L['clear']:
        d.rectangle(box, fill=s['bg'])

    # Artwork, faded into the card background along its lower edge.
    ax0, ay0, ax1, ay1 = L['art']
    aw, ah = ax1 - ax0, ay1 - ay0
    art = market_art(aw, ah, scheme)
    mask = Image.new('L', (aw, ah), 255)
    mp = mask.load()
    fade = int(ah * 0.24)
    for y in range(ah - fade, ah):
        a = int(255 * (1 - ((y - (ah - fade)) / fade) ** 1.4))
        for x in range(aw):
            mp[x, y] = a
    if L['radius']:
        rmask = Image.new('L', (aw, ah), 0)
        ImageDraw.Draw(rmask).rounded_rectangle([0, 0, aw - 1, ah + L['radius']], L['radius'], fill=255)
        mask = Image.fromarray(np.minimum(np.asarray(mask), np.asarray(rmask)))
    bg = Image.new('RGB', (aw, ah), s['bg'])
    region = card.crop(L['art'])
    # Clear the template artwork to the background, keeping the frame pixels
    # that sit outside the rounded art area.
    if L['radius']:
        region = Image.composite(bg, region, rmask)
    else:
        region = bg
    region = Image.composite(art, region, mask)
    card.paste(region, (ax0, ay0))

    # Copy.
    num_x, label_x = L['eyebrow_x']
    mono = font('PlexMono400.ttf', L['eyebrow_size'])
    d.text((num_x, L['eyebrow_y']), COPY['number'], font=mono, fill=s['accent'])
    x = label_x
    for ch in COPY['eyebrow']:  # tracked caps, as on the plates
        d.text((x, L['eyebrow_y']), ch, font=mono, fill=s['muted'])
        x += mono.getlength(ch) + 0.6

    size = L['title_size']
    while True:
        tf = font('EBGaramond400.ttf', size)
        if tf.getlength(COPY['title']) <= L['title_max'] or size <= 30:
            break
        size -= 1
    d.text((num_x - 1, L['title_y'] + (L['title_size'] - size) * 0.6), COPY['title'], font=tf, fill=s['title'])

    d.text((num_x + 3, L['subtitle_y']), COPY['subtitle'], font=font('InterReg.ttf', L['subtitle_size']), fill=s['muted'])

    cf = font('Inter.ttf', L['chip_size'])
    cx = num_x
    for label in COPY['chips']:
        tw = cf.getlength(label)
        w = tw + 2 * L['chip_pad']
        y0 = L['chips_y']
        d.rounded_rectangle([cx, y0, cx + w, y0 + L['chip_h']], 10, fill=s['chip_fill'], outline=s['accent'], width=1)
        d.text((cx + L['chip_pad'], y0 + L['chip_h'] / 2), label, font=cf, fill=s['accent'], anchor='lm')
        cx += w + 12

    dx, dy, r = L['dot']
    d.ellipse([dx - r, dy - r, dx + r, dy + r], fill=s['accent'])

    out = os.path.join(GALLERY, f'{PROJECT}-{layout_name}-{scheme}.webp')
    card.save(out, 'WEBP', quality=88, method=6)
    print(f'{os.path.relpath(out, ROOT)}: {os.path.getsize(out)} bytes')


if __name__ == '__main__':
    for layout_name in LAYOUTS:
        for scheme in SCHEMES:
            build(layout_name, scheme)
