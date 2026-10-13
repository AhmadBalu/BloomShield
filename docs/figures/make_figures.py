#!/usr/bin/env python3
"""
BloomShield — generate the documentation figures as SVG.

WHY SVG AND NO LIBRARY: SVG is resolution-independent (these figures are read on
a phone at a pitch table and on a projector), diffs as text in git, and needs no
matplotlib/Inkscape in the loop. Every number plotted here is either taken from a
verified source in the docs or computed from the measured dataset by
`data/scripts/bloom_event_stats.py` — nothing is illustrative.

Palette is copied from `docs/pitch/build_deck.py` so the figures belong to the
same visual family as the deck and the demo cockpit.

Run:  python3 docs/figures/make_figures.py
Out:  docs/figures/fig*.svg
"""
from __future__ import annotations

import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent

# ---------------------------------------------------------------- palette
BG     = "#08131f"
PANEL  = "#0f2131"
PANEL2 = "#132b3d"
LINE   = "#33454f"
TEXT   = "#eaf6ff"
MUTED  = "#8fb0c6"
DIM    = "#5b7f96"
CYAN   = "#5fd4ff"
AMBER  = "#fbbf24"
RED    = "#ff8080"
GREEN  = "#7ee0a0"
FONT   = "DejaVu Sans, Segoe UI, Helvetica, sans-serif"
MONO   = "DejaVu Sans Mono, SFMono-Regular, monospace"


def esc(s: str) -> str:
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def svg_open(w: int, h: int, title: str) -> list[str]:
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}">',
        f"<title>{esc(title)}</title>",
        f'<rect width="{w}" height="{h}" fill="{BG}"/>',
    ]


def txt(x, y, s, size: float = 14, fill=TEXT, weight="normal", anchor="start",
        font=FONT, opacity=1.0, ls="0") -> str:
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" '
            f'fill="{fill}" font-weight="{weight}" text-anchor="{anchor}" '
            f'letter-spacing="{ls}" opacity="{opacity}">{esc(s)}</text>')


def rect(x, y, w, h, fill=PANEL, stroke="none", rx=8, sw=1, opacity=1.0) -> str:
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke != "none" else ""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" '
            f'fill="{fill}"{st} opacity="{opacity}"/>')


def line(x1, y1, x2, y2, stroke=LINE, sw=1, dash="none", opacity=1.0) -> str:
    d = f' stroke-dasharray="{dash}"' if dash != "none" else ""
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" '
            f'stroke-width="{sw}"{d} opacity="{opacity}"/>')


def wrap(s: str, max_chars: int) -> list[str]:
    """SVG has no text wrapping — wrap by hand or the line runs off the canvas."""
    lines, cur = [], ""
    for word in s.split():
        cand = f"{cur} {word}".strip()
        if len(cand) <= max_chars or not cur:
            cur = cand
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def header(w, title, sub) -> list[str]:
    out = [f'<rect x="0" y="0" width="{w}" height="4" fill="{CYAN}"/>',
           txt(40, 54, title, 25, TEXT, "bold")]
    for i, ln in enumerate(wrap(sub, int((w - 84) / (13.5 * 0.55)))):
        out.append(txt(40, 80 + i * 19, ln, 13.5, MUTED))
    return out


def footer(w, h, s, size=12) -> str:
    """Wrapped footnote that grows UPWARD from the bottom, so it never overflows."""
    lines = wrap(s, int((w - 84) / (size * 0.55)))
    step = size + 5
    rule_y = h - 22 - step * len(lines)
    out = [line(40, rule_y, w - 40, rule_y, LINE, 1)]
    for i, ln in enumerate(lines):
        out.append(txt(40, rule_y + step * (i + 1) - 1, ln, size, DIM))
    return "".join(out)


def write(name: str, parts: list[str]) -> None:
    (HERE / name).write_text("\n".join(parts) + "\n</svg>\n", encoding="utf-8")
    print(f"  ✓ {name}")


# ================================================================ figures
def fig01_bloom_calendar() -> None:
    """The measured seasonal window — the project's strongest real asset."""
    W, H = 980, 580
    p = svg_open(W, H, "Measured bloom calendar at the intake")
    p += header(W, "The bloom window is known — it is not a guess",
                "Copernicus CMEMS L3 multi-4 km daily chlorophyll-a · Fujairah box "
                "56.8–57.6°E, 24.8–25.6°N · 1998–2026 · 6,714 valid days")

    days = [("Jan", 17), ("Feb", 95), ("Mar", 56), ("Apr", 9), ("May", 0), ("Jun", 0),
            ("Jul", 0), ("Aug", 0), ("Sep", 0), ("Oct", 0), ("Nov", 10), ("Dec", 4)]
    x0, y0, bw, gap = 70, 440, 58, 12
    maxv, top = 100, 130

    # gridlines
    for gv in (0, 25, 50, 75, 100):
        gy = y0 - (gv / maxv) * (y0 - top)
        p.append(line(x0 - 8, gy, x0 + 12 * (bw + gap) + 6, gy, LINE, 1,
                      "2 4" if gv else "none", 0.55 if gv else 0.9))
        p.append(txt(x0 - 16, gy + 4, str(gv), 11.5, DIM, anchor="end"))

    for i, (m, v) in enumerate(days):
        bx = x0 + i * (bw + gap)
        in_season = m in ("Nov", "Dec", "Jan", "Feb", "Mar", "Apr")
        col = CYAN if in_season else AMBER
        if v == 0:
            p.append(rect(bx, y0 - 3, bw, 3, col, rx=1.5, opacity=0.55))
            p.append(txt(bx + bw / 2, y0 - 14, "0", 12.5, AMBER, "bold", "middle"))
        else:
            bh = (v / maxv) * (y0 - top)
            p.append(f'<rect x="{bx}" y="{y0-bh}" width="{bw}" height="{bh}" rx="3" '
                     f'fill="{col}" opacity="0.92"/>')
            p.append(txt(bx + bw / 2, y0 - bh - 9, str(v), 13.5, TEXT, "bold", "middle"))
        p.append(txt(bx + bw / 2, y0 + 22, m, 12.5,
                     TEXT if in_season else MUTED, "bold" if in_season else "normal", "middle"))

    # season bracket
    p.append(f'<path d="M{x0} {top-24} H{x0+6*(bw+gap)-gap}" stroke="{CYAN}" '
             f'stroke-width="2" fill="none"/>')
    p.append(txt(x0 + (6 * (bw + gap) - gap) / 2, top - 32,
                 "BLOOM SEASON — Nov to Apr", 12.5, CYAN, "bold", "middle", ls="1.2"))
    p.append(f'<path d="M{x0+6*(bw+gap)} {top-24} H{x0+12*(bw+gap)-gap}" stroke="{AMBER}" '
             f'stroke-width="2" fill="none"/>')
    p.append(txt(x0 + 6 * (bw + gap) + (6 * (bw + gap) - gap) / 2, top - 32,
                 "MAY–OCT — ZERO AT THIS THRESHOLD", 12.5, AMBER, "bold", "middle", ls="1.2"))

    p.append(footer(W, H,
                    "Threshold: CHL > 5 µg/L · 191 bloom days = 2.84% of observed days · "
                    "~3.1 events/yr · median event 1 day (longest 13). NOT a cell count and "
                    "NOT TEP — a satellite surrogate. At ≤1 µg/L, 62 Jun–Oct days appear."))
    write("fig01_bloom_calendar.svg", p)


def fig02_threshold_curve() -> None:
    """p* = 1/(1+R) — and the condition that makes the headline honest."""
    W, H = 980, 660
    p = svg_open(W, H, "Decision threshold versus cost ratio")
    p += header(W, "Act now, or wait — decided by expected value",
                "p* = 1/(1+R),  R = (C_hit − C_mit)/C_fa   ·   every figure MODELLED, not measured")

    ox, oy, cw, ch = 90, 420, 800, 280
    Rs = [1 + i * 0.35 for i in range(int(48 / 0.35) + 1)]

    def px(r): return ox + (r - 1) / 47 * cw
    def py(val): return oy - val / 0.6 * ch

    for gv in (0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6):
        gy = py(gv)
        p.append(line(ox, gy, ox + cw, gy, LINE, 1, "2 4", 0.5))
        p.append(txt(ox - 14, gy + 4, f"{int(gv*100)}%", 11.5, DIM, anchor="end"))

    # the R >= 9 validity band
    p.append(rect(px(9), py(0.6), px(48) - px(9), py(0) - py(0.6), "#0f2a1c",
                  rx=4, opacity=0.85))
    p.append(txt((px(9) + px(48)) / 2, 148, "VALIDITY BAND — headline holds while R ≥ 9",
                12, GREEN, "bold", "middle", ls="1"))

    pts = " ".join(f"{px(r):.1f},{py(1/(1+r)):.1f}" for r in Rs)
    p.append(f'<polyline points="{pts}" fill="none" stroke="{CYAN}" stroke-width="3"/>')

    for r, note, col in ((2.5, "R = 2.5 → p* 28.6%   WAIT on a 10% signal", RED),
                         (10, "R = 10 → p* 9.1%   the worked default", AMBER)):
        cx, cy = px(r), py(1 / (1 + r))
        p.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="6.5" fill="{col}" '
                 f'stroke="{BG}" stroke-width="2.5"/>')
        p.append(line(cx, cy, cx, oy, col, 1.5, "3 3", 0.6))
        p.append(txt(cx, cy - 16, f"p* {1/(1+r)*100:.1f}%", 13, col, "bold", "middle"))

    # annotate the two markers below the axis so they don't collide with the curve
    p.append(f'<rect x="{px(2.5)-92}" y="{oy+34}" width="300" height="30" rx="6" '
             f'fill="{PANEL}" stroke="{RED}" stroke-width="1.5" opacity="0.95"/>')
    p.append(txt(px(2.5) - 18, oy + 54, "R = 2.5 → WAIT on a 10% signal (p* 28.6%)",
                 12, RED, "bold"))
    p.append(f'<rect x="{px(10)-40}" y="{oy+34}" width="300" height="30" rx="6" '
             f'fill="{PANEL}" stroke="{AMBER}" stroke-width="1.5" opacity="0.95"/>')
    p.append(txt(px(10) + 42, oy + 54, "R = 10 → ACT at ~10% (p* 9.1%)",
                 12, AMBER, "bold"))

    p.append(line(ox, oy, ox + cw, oy, TEXT, 1.5))
    p.append(line(ox, oy, ox, py(0.6), TEXT, 1.5))
    p.append(txt(ox + cw / 2, oy + 96, "cost ratio R  =  (C_hit − C_mit) / C_fa",
                 13.5, TEXT, "bold", "middle"))
    p.append(txt(ox - 44, py(0.3), "p*", 14, CYAN, "bold", "middle"))

    p.append(footer(W, H,
                    "R is a RATIO — an equal error in both costs cancels, so what matters is "
                    "whether the ratio holds. At R = 2.5 the same rule says WAIT on a 10% signal. "
                    "Advisory, human in the loop."))
    write("fig02_threshold_curve.svg", p)


def fig03_removal_gap() -> None:
    """The founding claim: pretreatment strips the cells, not the dissolved fraction."""
    W, H = 980, 460
    p = svg_open(W, H, "Removal gap between chlorophyll and TEP")
    p += header(W, "It is not the cells — it is what they leak",
                "Conventional pretreatment at a full-scale 300,000 m³/d SWRO plant "
                "(peer-reviewed, non-attributed)")

    rows = [("Chlorophyll-a removed", 90, CYAN, "≈90%"),
            ("Silt density index (SDI) removed", 90, CYAN, "≈90%"),
            ("Transparent exopolymer particles (TEP) removed", 30, RED, "≈30%")]
    x0, y0, bw, bh, gap = 60, 150, 700, 44, 26

    for i, (label, val, col, disp) in enumerate(rows):
        y = y0 + i * (bh + gap)
        p.append(rect(x0, y, bw, bh, PANEL, rx=6))
        p.append(f'<rect x="{x0}" y="{y}" width="{bw*val/100:.1f}" height="{bh}" rx="6" '
                 f'fill="{col}" opacity="0.9"/>')
        p.append(txt(x0 + 16, y + 29, label, 14.5, BG, "bold"))
        p.append(txt(x0 + bw + 18, y + 30, disp, 17, col, "bold"))

    # the gap callout
    gy = y0 + 2 * (bh + gap)
    p.append(line(x0 + bw * 0.30, gy, x0 + bw * 0.90, gy, AMBER, 2, "4 4"))
    p.append(txt(x0 + bw * 0.60, gy + 34, "THE GAP  ≈60 points — "
                 "and the dissolved fraction is the one that fouls RO", 13.5, AMBER, "bold",
                 "middle"))

    p.append(footer(W, H,
                    "Consequence: 'kill the bloom' can make fouling WORSE — lysing cells "
                    "releases the AOM/TEP that survives pretreatment. No-lysis is also a "
                    "public-health argument (retain toxins intracellularly for upstream removal)."))
    write("fig03_removal_gap.svg", p)


def fig04_decision_pipeline() -> None:
    """What the product is: a decision layer over levers the plant already has."""
    W, H = 1000, 480
    p = svg_open(W, H, "The decision layer pipeline")
    p += header(W, "A decision layer — not a forecast and not hardware",
                "We consume the forecast the plant already receives and return one action")

    boxes = [
        (60,  "FORECAST", "Already arriving\n(SWCC / SEAWATCH /\nnational AI)", DIM, "NOT OURS"),
        (300, "DECISION LAYER", "Cost-loss rule\np > p* = 1/(1+R)\n→ ACT or WAIT", CYAN, "OURS"),
        (540, "RESPONSE", "Which of the five\nlevers, and when\n(seq) 'act' fires", CYAN, "OURS"),
        (780, "PLANT", "Existing train:\ndraw · DAF · GMF\n· UF · throttle", DIM, "THEIRS"),
    ]
    bw2, bh2, by = 200, 150, 150
    for x, title, body, col, tag in boxes:
        p.append(rect(x, by, bw2, bh2, PANEL, stroke=col, sw=1.6))
        p.append(txt(x + bw2 / 2, by + 34, title, 15, col, "bold", "middle", ls="0.8"))
        for j, ln in enumerate(body.split("\n")):
            p.append(txt(x + bw2 / 2, by + 66 + j * 21, ln, 12.5, MUTED, anchor="middle"))
        p.append(f'<rect x="{x+bw2/2-44}" y="{by+bh2-30}" width="88" height="20" rx="10" '
                 f'fill="{col}" opacity="0.16"/>')
        p.append(txt(x + bw2 / 2, by + bh2 - 16, tag, 10.5, col, "bold", "middle", ls="0.7"))

        if x < 780:
            ax = x + bw2 + 12
            p.append(f'<path d="M{ax} {by+bh2/2-7} l16 7 l-16 7 z" fill="{MUTED}"/>')

    # the closed loop back from validation
    p.append(f'<path d="M880 {by+bh2+18} V{by+bh2+62} H390 V{by+bh2+22}" fill="none" '
             f'stroke="{GREEN}" stroke-width="2" stroke-dasharray="6 4"/>')
    p.append(f'<path d="M382 {by+bh2+30} l8 -10 l8 10 z" fill="{GREEN}"/>')
    p.append(txt(635, by + bh2 + 84, "ONE PLANT'S OWN RECORDS — calibration closes the loop "
                 "(and can kill the rule)", 12.5, GREEN, "bold", "middle"))

    p.append(footer(W, H,
                    "Advisory: a human authorises every action. We add no hardware, claim no "
                    "fouling control, and do not claim the forecast. Validation is a "
                    "retrospective on the plant's closed records."))
    write("fig04_decision_pipeline.svg", p)


def fig05_response_menu() -> None:
    """The five industry-standard responses, plus the path we reject."""
    W, H = 1000, 560
    p = svg_open(W, H, "The five responses and the rejected path")
    p += header(W, "The menu is the industry's, not ours",
                "Five responses from the sector's reference manual (IOC/UNESCO–IDA Guide No. 78, "
                "Ch. 9 · grade B)")

    items = [
        ("①", "AVOID", "Subsurface / beach-well\nintake", "offshore weir bypass"),
        ("②", "SEPARATE GENTLY", "Coagulation + DAF", "40–50% removal in seawater"),
        ("③", "SEPARATE CONVENTIONALLY", "Coagulation + GMF", "most commonly installed"),
        ("④", "POLISH", "Coagulation + UF/MF", ">99% cells at 0.5–1.5 mg Fe/L"),
        ("⑤", "CONTAIN", "Throttle / stop", "suspend Cl + DBNPA + CIP after"),
    ]
    cw2, chh, gx, gy = 168, 168, 16, 150
    for i, (num, name, mid, sub) in enumerate(items):
        x = 40 + i * (cw2 + gx)
        p.append(rect(x, gy, cw2, chh, PANEL, stroke=CYAN, sw=1.4))
        p.append(txt(x + cw2 / 2, gy + 38, num, 22, CYAN, "bold", "middle"))
        p.append(txt(x + cw2 / 2, gy + 66, name, 10.5, MUTED, "bold", "middle", ls="0.9"))
        for j, ln in enumerate(mid.split("\n")):
            p.append(txt(x + cw2 / 2, gy + 96 + j * 20, ln, 13, TEXT, "bold", "middle"))
        p.append(txt(x + cw2 / 2, gy + chh - 14, sub, 10.5, DIM, anchor="middle"))

    # rejected path
    ry = gy + chh + 46
    p.append(rect(40, ry, 920, 86, "#2a1418", stroke=RED, sw=1.6))
    p.append(txt(64, ry + 34, "✕   REJECTED — oxidative lysis", 14.5, RED, "bold"))
    p.append(txt(64, ry + 60, "Chlorine / copper / ferrate: kills cells and releases AOM + "
                 "intracellular toxins → more fouling, plus a health trade.", 12.5, MUTED))
    p.append(txt(880, ry + 48, "counterfactual", 11, RED, "bold", "end", opacity=0.8))

    p.append(footer(W, H,
                    "Suspending chlorination in ⑤ is paired with the plant's toxin barrier and "
                    "toxin monitoring — never a substitute for them (forbidden claim #11 / G-n)."))
    write("fig05_response_menu.svg", p)


def fig06_evidence_grades() -> None:
    """Grade distribution across the evidence ledger — the honesty scoreboard."""
    ledger = (ROOT / "docs" / "research" / "EVIDENCE_LEDGER.md").read_text(encoding="utf-8")
    counts = {g: 0 for g in "ABCDX"}
    for ln in ledger.splitlines():
        m = re.match(r"^\|\s*E\d+\s*\|", ln)
        if not m:
            continue
        grade = None
        for cell in reversed([c.strip() for c in ln.split("|")]):
            cm = re.fullmatch(r"\*{0,2}([ABCDX])\*{0,2}", cell)
            if cm:
                grade = cm.group(1)
                break
        if grade:
            counts[grade] += 1
    total = sum(counts.values())

    W, H = 980, 580
    p = svg_open(W, H, "Evidence grade distribution")
    p += header(W, "Every claim carries its grade",
                f"Evidence ledger v4.7 · {total} graded entries · A peer-reviewed · B institutional "
                "· C vendor/secondary · D our reasoning · X unverified")

    meta = [("A", "peer-reviewed / primary", CYAN),
            ("B", "credible institutional", GREEN),
            ("C", "vendor / secondary", AMBER),
            ("D", "our own reasoning", MUTED),
            ("X", "unverified / risk", RED)]
    x0, y0, bw, gap = 90, 400, 110, 46
    mx = max(counts.values()) or 1
    for i, (g, label, col) in enumerate(meta):
        x = x0 + i * (bw + gap)
        bh = (counts[g] / mx) * 240
        p.append(f'<rect x="{x}" y="{y0-bh}" width="{bw}" height="{max(bh,3)}" rx="4" '
                 f'fill="{col}" opacity="0.9"/>')
        p.append(txt(x + bw / 2, y0 - bh - 12, str(counts[g]), 19, TEXT, "bold", "middle"))
        p.append(txt(x + bw / 2, y0 + 26, f"Grade {g}", 14.5, col, "bold", "middle"))
        p.append(txt(x + bw / 2, y0 + 48, label, 10.5, DIM, anchor="middle"))
    p.append(line(x0 - 20, y0, x0 + 5 * (bw + gap) + 20, y0, TEXT, 1.5))

    xr, yr = 760, 150
    p.append(rect(xr, yr, 190, 168, PANEL, stroke=LINE, sw=1))
    p.append(txt(xr + 16, yr + 28, "READ IT HONESTLY", 11, MUTED, "bold", ls="0.8"))
    for j, ln in enumerate(["The white paper on this", "page is short on purpose.",
                            "We hold no plant data.", "D-grade reasoning is",
                            "labelled D, not promoted."]):
        p.append(txt(xr + 16, yr + 54 + j * 21, ln, 11.5, TEXT))

    p.append(footer(W, H,
                    "A high D count is deliberate: the cost pair, the threshold and the "
                    "no-lysis-sequencing benefit are our reasoning until one plant's records "
                    "calibrate them. X entries are treated as RISKS, not assets."))
    write("fig06_evidence_grades.svg", p)


def fig07_events_timeline() -> None:
    """Regional events and the prior-art timeline the pitch now anchors on."""
    W, H = 1040, 480
    p = svg_open(W, H, "Regional bloom events and the prior-art timeline")
    p += header(W, "This is a Gulf problem, not an imported one",
                "Events that shaped the argument — regional and domestic, with prior art dated honestly")

    ax, ay = 90, 250
    p.append(line(ax, ay, W - 60, ay, TEXT, 2))

    events = [
        (0.06, "2008–09", "Arabian Gulf", "Cochlodinium polykrikoides — plants shut for "
         "weeks to months; >650 t fish deaths", AMBER, -1),
        (0.38, "Aug 2021", "Shuqaiq, Saudi Red Sea", "RO production suspended — ~28% of daily "
         "production lost; 30% cut to Asir & Jazan", CYAN, 1),
        (0.68, "Jan 2025", "Middle East IWP", "SEAWATCH®/Fugro live: 7-day intake forecasts "
         "activating pretreatment (prior art)", RED, -1),
        (0.93, "Oct 2026", "MiyahThon", "This project — a decision layer over the plant's "
         "own levers", GREEN, 1),
    ]
    for fx, date, where, body, col, side in events:
        x = ax + fx * (W - 150)
        p.append(f'<circle cx="{x:.1f}" cy="{ay}" r="9" fill="{col}" stroke="{BG}" stroke-width="3"/>')
        p.append(line(x, ay, x, ay - 30, col, 1.5, "3 3", 0.7))
        ty = ay - 60 if side < 0 else ay + 74
        p.append(txt(x, ty - 24, date, 15, col, "bold", "middle"))
        p.append(txt(x, ty - 6, where, 11.5, TEXT, "bold", "middle"))
        for j, ln in enumerate(re.split(r"(?<=.{34})\s+", body)):
            p.append(txt(x, ty + 14 + j * 15, ln, 10.5, MUTED, anchor="middle"))
        if side < 0:
            p.append(line(x, ay - 30, x, ay - 34, col, 1.5))

    p.append(footer(W, H,
                    "The 2021 Shuqaiq event is Saudi Arabia's own: its documented cause was "
                    "pretreatment clogging and unacceptable feedwater quality (high SDI), NOT "
                    "destroyed membranes. SEAWATCH is named because a judge will find it."))
    write("fig07_events_timeline.svg", p)


def fig08_architecture() -> None:
    """Where the product sits, and what it deliberately does not do."""
    W, H = 1040, 720
    p = svg_open(W, H, "System architecture and scope")
    p += header(W, "Where we sit — and what we deliberately do not do",
                "Three interfaces: forecast in, action out, plant records for validation")

    layers = [
        ("IN — event forecast: existing, not ours", DIM,
         ["SWCC / national forecasting", "Vendor forecasts (SEAWATCH®)", "Satellite + model products"],
         "Event forecast: consumed\nRisk model: ours, measured"),
        ("DECISION LAYER — ours (software)", CYAN,
         ["Cost-loss rule: p > p* = 1/(1+R)", "Species-aware response selection",
          "Sequence + timing of the five levers"],
         "Advisory · human authorises"),
        ("OUT — the plant's own levers", GREEN,
         ["Depth-selectable intake draw", "Coagulation + DAF / GMF / UF", "Controlled throttle + containment"],
         "Nothing added to the treatment path"),
        ("VALIDATION — the plant's records", AMBER,
         ["Pre-registered retrospective", "False-alarm & hit outcomes",
          "Calibrates R — or falsifies the rule"],
         "One plant. Then we know."),
    ]
    y = 132
    for title, col, bullets, tag in layers:
        lh = 88
        p.append(rect(40, y, W - 80, lh, PANEL, stroke=col, sw=1.5))
        p.append(f'<rect x="40" y="{y}" width="5" height="{lh}" fill="{col}"/>')
        p.append(txt(64, y + 30, title, 14.5, col, "bold", ls="0.6"))
        for j, b in enumerate(bullets):
            p.append(txt(300 + j * 240, y + 52, "· " + b, 11.5, TEXT))
        p.append(txt(W - 64, y + 30, tag, 11.5, col, "bold", "end"))
        y += lh + 14
        if y < 570:
            p.append(f'<path d="M{(W)/2 - 7} {y-14} l7 11 l7 -11 z" fill="{MUTED}"/>')

    p.append(footer(W, H,
                    "Fences: no day-level event-forecast skill · no treatment device · no TEP sensor "
                    "· we do not claim to control fouling · no forecast-accuracy figure. "
                    "Software-only; the moat is thin and we say so."))
    write("fig08_system_architecture.svg", p)


def fig09_detection_layer() -> None:
    """The photo-based bloom identification layer — design proposal, NOT built (E53)."""
    W, H = 1080, 620
    p = svg_open(W, H, "The photo-based detection layer")
    p += header(W, "The species axis — where a photo enters the pipeline",
                "Photo → classifier → taxon call → response selection · "
                "design proposal, NOT built (grade D, ledger E53)")

    bw2, bh2, gap, by = 228, 170, 24, 168
    boxes = [
        (48, "PHOTO REPORT",
         "fisher · crew · operator\ncoastal resident\nphone + coarse\nlocation + timestamp",
         CYAN, "COMMUNITY"),
        (48 + 252, "CLASSIFIER",
         "image model →\ntaxon call +\nconfidence\n(no model of ours yet)",
         AMBER, "NOT BUILT"),
        (48 + 504, "TAXON CALL",
         "bloom / no-bloom;\nbuoyant dinoflagellate ·\ndiatom · cyanobacteria\nprovenance = UNVALIDATED",
         GREEN, "ADVISORY"),
        (48 + 756, "RESPONSE SELECTION",
         "biases WHICH\nof the five levers:\nDAF · GMF · UF · contain\n(act/wait rule applies)",
         CYAN, "OURS"),
    ]
    for x, title, body, col, tag in boxes:
        p.append(rect(x, by, bw2, bh2, PANEL, stroke=col, sw=1.6))
        p.append(txt(x + bw2 / 2, by + 32, title, 13.5, col, "bold", "middle", ls="0.6"))
        for j, ln in enumerate(body.split("\n")):
            p.append(txt(x + bw2 / 2, by + 62 + j * 20, ln, 11.5, MUTED, anchor="middle"))
        p.append(f'<rect x="{x+bw2/2-46}" y="{by+bh2-30}" width="92" height="20" rx="10" '
                 f'fill="{col}" opacity="0.16"/>')
        p.append(txt(x + bw2 / 2, by + bh2 - 16, tag, 10.5, col, "bold", "middle", ls="0.7"))
        if x != 48 + 756:
            ax = x + bw2 + 5
            p.append(f'<path d="M{ax} {by+bh2/2-8} l16 8 l-16 8 z" fill="{MUTED}"/>')

    # corroboration gate strip
    gy = by + bh2 + 34
    p.append(rect(48, gy, W - 96, 84, PANEL2, stroke=AMBER, sw=1.4))
    p.append(txt(66, gy + 28, "CORROBORATE BEFORE TRUST", 12, AMBER, "bold", ls="0.8"))
    for j, ln in enumerate(wrap(
            "A taxon call is a lead, not a fact. It may bias a cheap, reversible action; it may NOT "
            "drive a throttle/shutdown until a second photo, a plant lab sample, or a satellite "
            "anomaly in the same place and day (E51) corroborates it.", 116)):
        p.append(txt(66, gy + 50 + j * 16, ln, 11.5, TEXT))

    # accuracy floor note
    fy = gy + 84 + 26
    p.append(rect(48, fy, W - 96, 52, "2a1418", stroke=RED, sw=1.4))
    p.append(txt(66, fy + 22, "BELOW THE ACCURACY FLOOR → DISCARDED FOR SELECTION", 11.5, RED, "bold", ls="0.5"))
    p.append(txt(66, fy + 41, "proposed floor: bloom/no-bloom ≥ 0.90 · taxon ≥ 0.80 (our design "
                 "decision, E53) — then kept only as a 'bloom reported' flag", 10.5, MUTED))

    p.append(footer(W, H,
                    "NOT built: no trained classifier, no labelled set, no measured accuracy of "
                    "ours. Any classifier performance belongs to its publisher and is graded in "
                    "research/IMAGE_DETECTION_PRIOR_ART.md. Never a lab confirmation; never a "
                    "substitute for the plant's toxin monitoring."))
    write("fig09_detection_layer.svg", p)


def main() -> None:
    HERE.mkdir(parents=True, exist_ok=True)
    print("generating figures ->", HERE)
    fig01_bloom_calendar()
    fig02_threshold_curve()
    fig03_removal_gap()
    fig04_decision_pipeline()
    fig05_response_menu()
    fig06_evidence_grades()
    fig07_events_timeline()
    fig08_architecture()
    fig09_detection_layer()
    print("done.")


if __name__ == "__main__":
    main()
