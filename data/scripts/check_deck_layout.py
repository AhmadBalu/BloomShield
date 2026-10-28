#!/usr/bin/env python3
"""Layout checker for the senior-project deck: find text that actually collides.

The naive check (do two shape boxes overlap?) reports mostly false positives, because a text box is
declared with a generous height while its text is short. This computes the RENDERED extent of every
text box - wrapping the runs with the real font metrics, then measuring the height they need - and
flags a collision only when one box's rendered text runs into another box that is painted over it.

That is how the slide-8 bug was found: the gate boxes 3 and 4 were underneath the explanatory
paragraph, because the paragraph is 5.48 in wide and started at x=7.00 while the gates ran to
x=12.25.

Usage:  python3 data/scripts/check_deck_layout.py [deck.pptx]
Exit code 1 if any collision is found.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

from PIL import ImageFont
from pptx import Presentation
from pptx.util import Emu

DECK = Path(sys.argv[1] if len(sys.argv) > 1 else
            "/root/bloomshield Latest/docs/SeniorProject/BloomShield_Senior_Project.pptx")
FONT_DIR = Path("/root/.fonts")
FILES = {
    ("IBM Plex Sans", False): "IBMPlexSans-Regular.ttf",
    ("IBM Plex Sans", True): "IBMPlexSans-SemiBold.ttf",
    ("IBM Plex Mono", False): "IBMPlexMono-Regular.ttf",
    ("IBM Plex Mono", True): "IBMPlexMono-Medium.ttf",
}
# P052 is a system font (URW Palatino) not under ~/.fonts, so resolve it by absolute path
ABSOLUTE = {
    ("P052", False): "/usr/share/fonts/opentype/urw-base35/P052-Roman.otf",
    ("P052", True): "/usr/share/fonts/opentype/urw-base35/P052-Bold.otf",
}
_cache: dict = {}


def face(name, bold):
    key = (name, bool(bold))
    if key not in _cache:
        if key in ABSOLUTE:
            path = Path(ABSOLUTE[key])
        else:
            path = FONT_DIR / FILES.get(key, FILES[("IBM Plex Sans", False)])
        _cache[key] = ImageFont.truetype(str(path), 400) if path.exists() else None
    return _cache[key]


def text_width_in(s, name, bold, pt):
    f = face(name, bold)
    if f is None:
        return len(s) * pt * 0.5 / 72.0
    return (f.getlength(s) / 400.0) * pt / 72.0


def rendered_height(shape):
    """Estimated rendered height of a text box, in inches."""
    tf = shape.text_frame
    w_in = Emu(shape.width).inches
    total = 0.0
    for p in tf.paragraphs:
        if not p.runs:
            continue
        size = max((r.font.size.pt for r in p.runs if r.font.size), default=15)
        name = next((r.font.name for r in p.runs if r.font.name), "IBM Plex Sans")
        bold = any(r.font.bold for r in p.runs)
        ls = p.line_spacing if isinstance(p.line_spacing, (int, float)) else 1.28
        sa = p.space_after.pt if p.space_after else 0
        # wrap the paragraph's runs as one string (good enough: the deck mixes fonts rarely)
        s = "".join(r.text for r in p.runs)
        if not s.strip():
            total += (size * ls) / 72.0
            continue
        tw = text_width_in(s, name, bold, size)
        lines = max(1, math.ceil(tw / max(w_in, 0.1)))
        total += lines * (size * ls) / 72.0 + sa / 72.0
    return total


def main():
    prs = Presentation(str(DECK))
    collisions = 0
    for i, slide in enumerate(prs.slides):
        texts = []
        for idx, sh in enumerate(slide.shapes):
            if not sh.has_text_frame or not sh.text_frame.text.strip():
                continue
            L = Emu(sh.left).inches
            T = Emu(sh.top).inches
            W = Emu(sh.width).inches
            B = Emu(sh.top + sh.height).inches
            texts.append((idx, L, T, W, B, sh.text_frame.text.strip()))
        for a in range(len(texts)):
            ia, La, Ta, Wa, Ba, tta = texts[a]
            h = rendered_height(slide.shapes[ia])
            ra = Ta + h                      # rendered bottom of A
            for c in range(len(texts)):
                if a == c:
                    continue
                ic, Lc, Tc, Wc, Bc, ttc = texts[c]
                if ic <= ia:
                    continue               # only later-painted boxes can cover A
                ox = min(La + Wa, Lc + Wc) - max(La, Lc)
                if ox <= 0.05:
                    continue
                # B's text starts inside A's rendered text?
                if Ta + 0.05 < Tc < ra:
                    print(f"  slide {i+1}: A's text runs into B "
                          f"({Ta:.2f}->{ra:.2f} vs B at {Tc:.2f})")
                    print(f"      A: {tta[:70]!r}")
                    print(f"      B: {ttc[:70]!r}")
                    collisions += 1
                # B's rendered text runs into A's rendered text?
                hb = rendered_height(slide.shapes[ic])
                if Tc + hb > Ta + 0.05 and Ta > Tc and Ta < Tc + hb:
                    print(f"  slide {i+1}: B's text runs into A "
                          f"(B {Tc:.2f}->{Tc+hb:.2f} vs A at {Ta:.2f})")
                    print(f"      A: {tta[:70]!r}")
                    print(f"      B: {ttc[:70]!r}")
                    collisions += 1
    # out-of-bounds
    oob = 0
    for i, slide in enumerate(prs.slides):
        for sh in slide.shapes:
            if sh.left is None:
                continue
            L, T = Emu(sh.left).inches, Emu(sh.top).inches
            R, B = L + Emu(sh.width).inches, T + Emu(sh.height).inches
            if R > 13.34 or B > 7.51 or L < -0.01 or T < -0.01:
                print(f"  slide {i+1}: shape out of bounds R{R:.2f} B{B:.2f}")
                oob += 1
    print(f"\ntext collisions: {collisions}   out-of-bounds: {oob}")
    return 1 if (collisions or oob) else 0


if __name__ == "__main__":
    sys.exit(main())
