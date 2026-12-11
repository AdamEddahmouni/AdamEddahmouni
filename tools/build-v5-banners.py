"""
Build the wide desktop project banners used by the Selected work section.

Each banner reuses one approved V4 project card (tools/build-v4-cards.mjs and
tools/build-imp-card.py): the card's artwork panel is scaled to the banner
height on the left and fades into the card surface, and the card's own copy
block (eyebrow, title, subtitle, chips) sits on the right. Nothing is redrawn
or re-typeset, so the banners stay consistent with the phone cards.

Local build tool only. The committed WebP files are what the README uses, and
tools/check-v4-assets.mjs validates them without Pillow.

    python3 -m pip install pillow numpy      # if not already installed
    python3 tools/build-v5-banners.py
"""

import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
OUT = os.path.join(ROOT, 'assets/studio-v4/presentation/gallery')
G = os.path.join(ROOT, 'assets/studio-v4/presentation/gallery')
PROJECTS = ['nosograph', 'agent-ready', 'short-squeeze-screener', 'integrated-market-platform']
W, H = 1600, 440
SCHEMES = {
  'dark':  dict(bg=(13, 27, 39), border=(47, 68, 77)),
  'light': dict(bg=(253, 252, 245), border=(202, 206, 198)),
}
ART = (16, 16, 612, 332)        # art panel inside the card
TXT = (14, 350, 614, 598)       # eyebrow, title, subtitle, chips
SS = 2

def rounded_mask(w, h, r):
    m = Image.new('L', (w * SS, h * SS), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w * SS - 1, h * SS - 1), r * SS, fill=255)
    return m.resize((w, h), Image.LANCZOS)

for p in PROJECTS:
    for s, c in SCHEMES.items():
        card = Image.open(os.path.join(G, f'{p}-desktop-{s}.webp')).convert('RGB')
        img = Image.new('RGB', (W, H), c['border'])
        inner = Image.new('RGB', (W - 4, H - 4), c['bg'])
        img.paste(inner, (2, 2), rounded_mask(W - 4, H - 4, 20))
        # art: scale the card's art panel to the banner height, fade its right edge
        art = card.crop(ART)
        ah = H - 32
        aw = round(art.width * ah / art.height)
        art = art.resize((aw, ah), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 60, 2))
        a = np.ones((ah, aw), np.float32)
        fade = 150
        ramp = np.linspace(1, 0, fade) ** 1.6
        a[:, aw - fade:] *= ramp
        bfade = 60
        a[ah - bfade:, :] *= (np.linspace(1, 0, bfade) ** 1.3)[:, None]
        am = Image.fromarray((a * 255).astype(np.uint8))
        rm = rounded_mask(aw, ah, 16)
        am = Image.fromarray((np.asarray(am, np.float32) * np.asarray(rm, np.float32) / 255).astype(np.uint8))
        img.paste(art, (16, 16), am)
        # copy block, reused from the card at a larger size
        t = card.crop(TXT)
        k = 1.15
        t = t.resize((round(t.width * k), round(t.height * k)), Image.LANCZOS)
        tx = 16 + aw + 36
        ty = (H - t.height) // 2
        tm = np.ones((t.height, t.width), np.float32)
        f = 14
        e = np.linspace(0, 1, f)
        tm[:f, :] *= e[:, None]; tm[-f:, :] *= e[::-1][:, None]
        tm[:, :f] *= e[None, :]; tm[:, -f:] *= e[::-1][None, :]
        tm = Image.fromarray((tm * 255).astype(np.uint8))
        img.paste(t, (tx, ty), tm)
        img.save(os.path.join(OUT, f'{p}-wide-{s}.webp'), 'WEBP', quality=88, method=6)
        print(p, s, 'art', aw, 'text at', tx, 'to', tx + t.width, os.path.getsize(os.path.join(OUT, f'{p}-wide-{s}.webp')))
