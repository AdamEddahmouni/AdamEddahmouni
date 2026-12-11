"""
Close the frame on the phone project cards.

The phone cards are crops of taller plates (tools/build-v4-cards.mjs and
tools/build-imp-card.py), so their side borders ran off the top and bottom of
the image and the artwork touched the top edge. This draws the missing top and
bottom borders in the side border's own colour, insets the artwork from the top
by the same margin it already has at the sides, and rounds its top corners, so
each card reads as one closed panel on a phone. Safe to run more than once.

Run it after build-imp-card.py:

    python3 tools/close-mobile-frames.py
"""

import os

import numpy as np
from PIL import Image, ImageDraw

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
G = os.path.join(ROOT, 'assets/studio-v4/presentation/gallery')
PROJECTS = ['nosograph', 'agent-ready', 'short-squeeze-screener', 'integrated-market-platform']
W, H = 676, 646
LINE = 2          # side border width in the plates
INSET = 14        # art margin at the sides; now used at the top too
RADIUS = 14
SS = 4

for p in PROJECTS:
    for scheme in ('light', 'dark'):
        path = os.path.join(G, f'{p}-mobile-{scheme}.webp')
        im = Image.open(path).convert('RGB')
        assert im.size == (W, H), (path, im.size)
        a = np.asarray(im).astype(np.float32)
        border = tuple(int(v) for v in np.median(a[360:640, 0:LINE].reshape(-1, 3), 0))
        bg = tuple(int(v) for v in np.median(a[600:640, 300:500].reshape(-1, 3), 0))

        # Background band above the art, with rounded art corners cut from it.
        band = Image.new('L', (W * SS, (INSET + RADIUS) * SS), 255)
        ImageDraw.Draw(band).rounded_rectangle(
            (INSET * SS, INSET * SS, (W - INSET) * SS - 1, (INSET + RADIUS * 3) * SS),
            RADIUS * SS, fill=0)
        band = band.resize((W, INSET + RADIUS), Image.LANCZOS)
        im.paste(Image.new('RGB', band.size, bg), (0, 0), band)

        d = ImageDraw.Draw(im)
        d.rectangle((0, 0, W - 1, LINE - 1), fill=border)
        d.rectangle((0, H - LINE, W - 1, H - 1), fill=border)
        d.rectangle((0, 0, LINE - 1, H - 1), fill=border)
        d.rectangle((W - LINE, 0, W - 1, H - 1), fill=border)
        im.save(path, 'WEBP', quality=88, method=6)
        print(f'{os.path.relpath(path, ROOT)}: {os.path.getsize(path)} bytes')
