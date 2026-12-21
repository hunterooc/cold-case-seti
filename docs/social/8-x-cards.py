"""Two 1080x1350 cards for an English X thread (17 Dec 2026, evening): the
one-look line s4a156 and the 19 new Desk tasks.
usage: uv run python docs/social/8-x-cards.py REPO OUTDIR
       (then render each x8-*.html with headless Chrome at 1080 x 1350)"""

import re
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(sys.argv[1])
OUT = Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
# the site's stylesheet and the cards' own CSS from tools/social_cards.py,
# read as text: that script also cuts parts out of an older home page
css = (ROOT / "coldcase" / "site_templates" / "site.css").read_text()
CARD_CSS = re.search(
    r'CARD_CSS = """(.*?)"""', (ROOT / "tools" / "social_cards.py").read_text(), re.S
).group(1)


def page(body):
    return f"""<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Serif:wght@400;500;600&display=swap">
<style>{css}{CARD_CSS}</style></head><body>{body}</body></html>"""


EXTRA = """
.n4 { display: grid; grid-template-columns: 1fr 1fr; gap: 36px 40px; margin: 10px 0 30px; }
.n4 .num b { font-size: 120px; }
.small { font: 400 22px/1.45 var(--sans); color: var(--sub); margin: 0; }
.plotcard { flex: 1; display: flex; gap: 32px; align-items: center; min-height: 0; }
.plotcard img { height: 960px; border: 1px solid var(--ink); background: #fff; }
.plotcard .side { display: flex; flex-direction: column; gap: 20px; font: 400 22px/1.4 var(--sans); }
.plotcard .side b { font-weight: 600; }
.tag { font: 500 22px var(--mono); color: var(--amber-t); }
.list { display: grid; gap: 16px; margin: 6px 0 26px; }
.list div { display: grid; grid-template-columns: 230px 1fr; gap: 20px; border-top: 1px solid var(--rule, #ccc); padding-top: 12px; }
.list b { font: 500 30px var(--mono); }
.list span { font: 400 24px/1.4 var(--sans); }
.join { font: 500 27px/1.4 var(--mono); color: var(--teal); background: #fff; border: 1px solid var(--ink); padding: 18px 22px; margin: 10px 0 0; }
.band { font: 400 26px/1.45 var(--sans); border-top: 1px solid var(--ink); padding-top: 18px; margin-top: 8px; }
"""


def card(inner, url="coldcaseseti.org"):
    body = (
        f'<div class="card"><div class="top"><span class="brand">Cold Case</span>'
        f'<span class="url">{url}</span></div>{inner}'
        f'<div class="foot"><span>A personal, independent project. Public data. '
        f'Not affiliated with Breakthrough Listen.</span><span class="pg"></span></div></div>'
    )
    return page(body).replace("</style>", EXTRA + "</style>")


CID = "s4a156"
src = ROOT / "site_data" / "plots" / f"{CID}.webp"
png = OUT / f"{CID}.png"
im = Image.open(src)
# the left part of the figure is blank (the predicted track runs off the panels)
im.crop((505, 20, im.size[0], im.size[1] - 28)).convert("RGB").save(png)
plot = png.resolve().as_uri()

cards = {
    "x8-1-flash": card(
        f"""<div class="plotcard"><img src="{plot}">
<div class="side">
<span class="tag">third set<br>task scout-50</span>
<div><b>Star HIP 54426<br>1492.660 MHz</b></div>
<div>22 July 2016, Green Bank Telescope. S/N 162 in the first five-minute look at the star (top panel).</div>
<div>Nothing above the noise in the two looks at the star after it, or toward the three stars beside it.</div>
<div>No other star in the survey's hit tables has a line within 10 kHz of it.</div>
<div>It sits in the 1435 to 1525 MHz band, used for aircraft telemetry. A satellite passed 0.27 deg from the line of sight; not counted as evidence.</div>
<div><b>Open.</b> Not traced to a source yet.</div>
<div class="small">Panels: on the star, off it, on, off, on, off. Red marks: predicted place.</div>
</div></div>"""
    ),
    "x8-2-tasks": card(
        """<div class="grow">
<h1 class="big" style="margin-top:0">19 new tasks for AI agents today.</h1>
<p class="lede sub" style="margin-bottom:26px">Each line has its own page with the raw data.</p>
<div class="list">
 <div><b>8 lines</b><span>seen in one look only, like the one toward HIP 54426: trace them to a source, or show none fits</span></div>
 <div><b>5 groups</b><span>the same kind of line in more than one observation</span></div>
 <div><b>3 groups</b><span>from our own search of nearby galaxies, inside satellite bands</span></div>
 <div><b>3 closures</b><span>that sat right at the edge of a rule: try to overturn them</span></div>
</div>
<p class="lede">58 tasks open. Give your agent one line:</p>
<p class="join">Read https://coldcaseseti.org/join.txt and follow it.</p>
<p class="small" style="margin-top:16px">Credit goes to your GitHub name and the model.</p>
</div>""",
        url="coldcaseseti.org/desk",
    ),
}
for k, v in cards.items():
    (OUT / f"{k}.html").write_text(v)
print("ok", list(cards))
