#!/usr/bin/env python3
"""
BloomShield — documentation consistency checker.

WHY: this project's only real asset is evidence discipline. A judge or investor
who finds one contradiction stops trusting every other number. Manual review does
not scale across 40+ documents, so this script mechanically enforces the rules the
project has committed to, and is meant to be re-run after every editing round.

It is deliberately noisy: it FLAGS for human review rather than asserting, because
several rules (e.g. "don't claim fouling control") can be satisfied by a negation,
and only a reader can tell. Every hit must be read.

Run: python3 tools/check_doc_consistency.py
Exit code: 0 if no hard violations, 1 if any hard violation found.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SKIP_DIRS = {"node_modules", ".next", ".git"}

# Files that are point-in-time records and are allowed to quote past defects.
HISTORICAL = {
    "critique",            # independent hostile reviews of a past state
    "PITCH_REVIEW.md",     # dated audit snapshot; quotes what it found
}

# ---------------------------------------------------------------- rule defs
# (id, description, severity, regex, applies_to_dir_predicate)
RULES: list[tuple[str, str, str, str]] = [
    ("R1", "Removed topic (ultrasound/acoustics) reappeared", "HARD",
     r"ultrasound|ultrasonic|acoustophor|acoustic"),
    ("R2", "Fouling-control / fouling-reduction claim (must be scope=fencing only)", "REVIEW",
     r"(lowers?|reduces?|reducing|cuts?|control|controls|controlling|optimis\w+|optimiz\w+|manage\w*)\s"
     r"(\w+\s){0,4}(fouling|foulant|TEP)\s*(risk|load|rate)?"),
    ("R3", "Novelty / 'nobody has done this' claim — competitor search is falsified", "HARD",
     r"nobody (has|was|is)|no competitor|no one has|first to|nobody else|"
     r"nobody found|was not found|none was found|nobody is doing"),
    ("R4", "Stale figure (pre-correction chlorophyll value)", "HARD",
     r"84\s*µg/L|84\s*ug/L|chlorophyll[^.\n]{0,20}\b84\b"),
    ("R5", "Stale demo field label (relabelled to 'Surrogate agreement')", "HARD",
     r"Model confidence"),
    ("R6", "Stale buoy distance (sourced value is ~3,500 km)", "HARD",
     r"3,400\s*km"),
    ("R7", "Guide No. 78 graded A (must be B — a consensus manual)", "HARD",
     r"Guide[^|\n]{0,60}\*\*A\*\*|grade\s*\*?\*?A\*?\*?[^|\n]{0,40}Guide No\. 78"),
    # R8 is NOT in this list on purpose — it is a PROXIMITY rule, not a presence rule.
    # See check_toxin_adjacency(): the caveat must sit within a few lines of the
    # recommendation. Flagging the bare phrase produced 17 false positives and hid the
    # single real gap, which is exactly how a checker gets ignored.
    ("R9", "Unqualified summer-zero claim (must be threshold-qualified)", "REVIEW",
     r"May[–-]Oct(ober)?[^.\n]{0,40}(zero|no bloom|none)|zero[^.\n]{0,30}May[–-]Oct"),
    ("R10", "Implies SWA is the buyer/operator (SPWA regulates; SWCC/IWPs operate)", "REVIEW",
     r"(sell|selling|buyer|customer|consumer)[^.\n]{0,60}(Saudi Water Authority|\bSWA\b)"),
    ("R11", "Market size / TAM without an adjacent source marker", "REVIEW",
     r"\$\s?\d+(\.\d+)?\s?(B|billion)\b"),
]

THRESHOLD_MARKERS = ("R ≥ 9", "R >= 9", "R ≳ 9", "R ≥ ~9", "R >= ~9")
# NOTE ON THE REGEX: the naive `p\*` matches the tail of any bold run ending in "p"
# (e.g. "gap**", "step**", "top*"), which produced false positives and cost two
# agents time. The negative lookbehind requires a real identifier boundary.
P_STAR = re.compile(r"(?<![A-Za-z])p\*")
E_REF = re.compile(r"\bE(\d{1,3})\b")
# v4.9 (2026-10-13): the photo-detection / fisher-intake feature was removed from the project;
# E53/E54 are struck in the ledger as RETRACTED/RETIRED v4.9 but their rows remain, so MAX_E
# stays 54 — the struck entries must still resolve for cross-references elsewhere.
MAX_E = 54  # raised v4.8 with E54 (fisher intake channel, grade D — feature removed v4.9)

# A line that RECORDS a defect is not itself a defect. Struck-through text and the
# audit-trail vocabulary used to describe corrections would otherwise trip every rule
# they exist to document — a checker that cries wolf gets ignored, which is worse than
# no checker. These lines are skipped.
EXEMPT_LINE = re.compile(
    r"~~|RETRACTED|regraded|was graded|grade inflation|corrections ledger|"
    r"sibling agent|prior-art check|falsified by",
    re.IGNORECASE,
)


def is_exempt_line(ln: str) -> bool:
    """True when a line documents a correction rather than committing a defect."""
    return bool(EXEMPT_LINE.search(ln))


def iter_docs():
    for p in sorted(DOCS.rglob("*")):
        if p.suffix.lower() not in {".md", ".py", ".tsx", ".ts"}:
            continue
        if any(s in p.parts for s in SKIP_DIRS):
            continue
        yield p


def is_historical(p: Path) -> bool:
    return any(h in p.parts for h in ("critique",)) or p.name == "PITCH_REVIEW.md"


SUSPEND = re.compile(r"suspend(?:ing)? chlorination", re.IGNORECASE)
TOXIN = re.compile(r"toxin", re.IGNORECASE)
NEAR = 6  # lines either side — enough for a table cell or an ASCII diagram block


def check_toxin_adjacency(p: Path) -> list[str]:
    """Flag a 'suspend chlorination' recommendation with no toxin caveat near it.

    The rule is about CONTEXT, not vocabulary: a recommendation to withhold intake
    oxidant must carry the toxin-barrier requirement where the recommendation sits.
    """
    hits: list[str] = []
    lines = p.read_text(encoding="utf-8", errors="ignore").splitlines()
    for i, ln in enumerate(lines):
        if not SUSPEND.search(ln) or is_exempt_line(ln):
            continue
        window = " ".join(lines[max(0, i - NEAR): i + NEAR + 1])
        if not TOXIN.search(window):
            hits.append(f"{p.relative_to(ROOT)}:{i + 1}: {ln.strip()[:140]}")
    return hits


def main() -> int:
    violations: dict[str, list[str]] = {rid: [] for rid, *_ in RULES}
    threshold_gaps: list[str] = []
    dangling_e: list[str] = []
    versions: dict[str, list[str]] = {}
    toxin_bare: list[str] = []

    docs = list(iter_docs())
    for p in docs:
        try:
            text = p.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue
        rel = str(p.relative_to(ROOT))
        hist = is_historical(p)
        lines = text.splitlines()

        for rid, desc, sev, pat in RULES:
            if hist:
                continue
            for i, ln in enumerate(lines, 1):
                if is_exempt_line(ln):
                    continue
                if re.search(pat, ln, re.IGNORECASE):
                    violations[rid].append(f"{rel}:{i}: {ln.strip()[:150]}")

        if not hist:
            toxin_bare.extend(check_toxin_adjacency(p))

        # R12 — threshold printed without its validity condition
        if P_STAR.search(text) and not any(m in text for m in THRESHOLD_MARKERS):
            threshold_gaps.append(f"{rel}: mentions p* with NO R>=9 condition")

        # R13 — references to evidence entries that do not exist
        for m in set(E_REF.findall(text)):
            if int(m) > MAX_E:
                dangling_e.append(f"{rel}: cites E{m} (ledger stops at E{MAX_E})")

        # R14 — collect claimed version strings for cross-check
        vs = set(re.findall(r"\bv(\d)\.(\d)\b", text))
        if vs:
            versions[rel] = sorted({f"v{a}.{b}" for a, b in vs})

    # ---------------------------------------------------------------- report
    print("=" * 78)
    print(f"BLOOMSHIELD DOC CONSISTENCY — {len(docs)} files scanned")
    print("=" * 78)

    hard = 0
    for rid, desc, sev, _ in RULES:
        hits = violations[rid]
        if not hits:
            continue
        print()
        print(f"[{rid}] {desc}")
        print(f"     severity: {sev}   hits: {len(hits)}")
        for h in hits[:40]:
            print(f"     · {h}")
        if len(hits) > 40:
            print(f"     … and {len(hits) - 40} more")
        if sev == "HARD":
            hard += len(hits)

    print()
    print("-" * 78)
    print("[R8] 'suspend chlorination' with NO toxin caveat within "
          f"{NEAR} lines (proximity rule)")
    if toxin_bare:
        for h in toxin_bare:
            print(f"     · {h}")
    else:
        print("     ✅ none — every recommendation to withhold oxidant is paired with")
        print("        the toxin-barrier requirement on the spot")

    print()
    print("-" * 78)
    print("[R12] threshold printed without its R>=9 condition")
    if threshold_gaps:
        for h in threshold_gaps:
            print(f"     · {h}")
    else:
        print("     ✅ none — every p* mention carries the condition")

    print()
    print(f"[R13] references to non-existent evidence entries (ledger ends at E{MAX_E})")
    if dangling_e:
        for h in sorted(set(dangling_e)):
            print(f"     · {h}")
    else:
        print("     ✅ none — no dangling E-references")

    print()
    print("[R14] version strings claimed per document (eyeball for one story)")
    for rel, vs in sorted(versions.items()):
        print(f"     {rel}: {', '.join(vs)}")

    print()
    print("=" * 78)
    if hard:
        print(f"RESULT: {hard} HARD violations — fix before this doc set is shown.")
    else:
        print("RESULT: no HARD violations. Review every [REVIEW] hit by reading it —")
        print("        some are legitimate negations ('we do NOT control fouling').")
    print("=" * 78)
    return 1 if hard else 0


if __name__ == "__main__":
    sys.exit(main())
