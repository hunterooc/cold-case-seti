"""Reference: the spectrum strip as one shared SVG, written once per build.

Every signal of the 771 and of the sets counted apart (second, third) as a
thin mark at its frequency, darker where several share a frequency; the open
ones also carry an amber flag above. The galaxies searched blind are not in it.

usage (repo root):  python -I docs/design-handover/scripts/strip_svg.py [--data site/data] [--out site/strip.svg]

The SVG holds marks only, no text: axis, band names, the L/S edge at 1900 MHz
and a case's marker are HTML around it (see reference/*.html and site.css).
viewBox 0 0 1700 64 is 1100 to 2800 MHz at 1 MHz per unit; with
preserveAspectRatio="none" it stretches to any width at 64 px tall, so a
position on the page is left = (f - 1100) / 1700 * 100 %.

Counting rule, as the site counts today: a signal is open when its ledger
entry has no closing kind (kind is null); status "member" (a signal inside an
open event) is open too. Check: 1,457 marks, 305 flagged.
"""
import argparse
import json
from pathlib import Path

import numpy as np

LO, HI = 1100, 2800
INK, AMBER = "#1d1933", "#b27a00"  # amber for marks: 3.35:1 on the paper #f2f4f3


def opacity(n, a):
    """n marks of opacity a laid over each other."""
    return 1 - (1 - a) ** n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="site/data")
    ap.add_argument("--out", default="site/strip.svg")
    a = ap.parse_args()
    marks, flags = np.zeros(HI - LO, int), np.zeros(HI - LO, int)
    n_all = n_open = 0
    for name in ("ledger", "second", "third"):
        for c in json.loads((Path(a.data) / f"{name}.json").read_text())["cases"]:
            i = min(max(int(np.floor(c["freq"] - LO)), 0), HI - LO - 1)
            marks[i] += 1
            n_all += 1
            if c.get("kind") is None:
                flags[i] += 1
                n_open += 1
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1700 64" preserveAspectRatio="none" '
        f'role="img" aria-label="{n_all:,} signals placed by frequency from 1100 to 2800 MHz; '
        f'the {n_open:,} open ones flagged above">',
        f'<g fill="{AMBER}">',
    ]
    for i in np.nonzero(flags)[0]:
        o = f"{opacity(flags[i], 0.75):.2f}"
        svg.append(f'<rect x="{i}" y="2" width="1.2" height="18" fill-opacity="{o}"/>')
        svg.append(f'<rect x="{i}" y="2" width="4" height="5" fill-opacity="{o}"/>')
    svg.append(f'</g><g fill="{INK}">')
    for i in np.nonzero(marks)[0]:
        o = f"{opacity(marks[i], 0.45):.2f}"
        svg.append(f'<rect x="{i}" y="24" width="1.3" height="40" fill-opacity="{o}"/>')
    svg.append("</g></svg>")
    Path(a.out).write_text("".join(svg))
    print(a.out, f"{n_all:,} signals, {n_open:,} open")


if __name__ == "__main__":
    main()
