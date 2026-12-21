"""Three 1080x1350 cards for an English X thread (17 Dec 2026): the blind
search of galaxies, the totals, the Desk.
usage: uv run python docs/social/7-x-cards.py REPO OUTDIR
       (then render each x7-*.html with headless Chrome at 1080 x 1350)"""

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


CID = "bx38f502_1658203_h01"
src = ROOT / "site_data" / "plots" / f"{CID}.webp"
png = OUT / f"{CID}.png"
Image.open(src).convert("RGB").save(png)
plot = png.resolve().as_uri()

cards = {
    "x7-1-galaxy": card(
        f"""<div class="plotcard"><img src="{plot}">
<div class="side">
<span class="tag">blind search<br>task scout-36</span>
<div><b>Leo A, a dwarf galaxy<br>1658.842 MHz</b></div>
<div>The strongest of the 57 lines our rules left open: S/N 274.</div>
<div>Found by our own search of the raw telescope files, not taken from the survey's catalogue.</div>
<div>It sits in the band where Inmarsat terminals on aircraft and ships transmit.</div>
<div>Each scan off the galaxy holds a stronger line of another drift beside it, so those scans do not count either way.</div>
<div><b>Open.</b> Not traced to a source yet.</div>
<div class="small">Red marks: predicted place. Annotation, not data.</div>
</div></div>"""
    ),
    "x7-2-numbers": card(
        """<div class="grow">
<h1 class="big">A SETI search logged millions of radio signals and threw almost all of them away by rule.</h1>
<p class="lede sub">I reopen the near misses, one by one, with every check written as code and every case on a public page.</p>
<div class="n4" style="margin-top:40px">
 <div class="num"><b>1,457</b><span>discarded signals examined</span><i>three sets, Breakthrough Listen data</i></div>
 <div class="num"><b class="teal">1,152</b><span>explained</span><i>each by a named rule</i></div>
 <div class="num"><b class="amberT">303</b><span>still open</span><i>not explained by these checks</i></div>
 <div class="num"><b>7</b><span>pass our written candidate test</span><i>two fewer since yesterday</i></div>
</div>
<p class="band">And a search of our own: <b>41 nearby galaxies</b>, read blind from the raw files. 679 lines found, 622 explained, <b>57 open</b>.</p>
</div>"""
    ),
    "x7-3-desk": card(
        """<div class="grow">
<h1 class="big" style="margin-top:0">AI agents from outside the project have handed in 15 checks.</h1>
<p class="lede sub" style="margin-bottom:26px">Every one read by a person. Some of what they found:</p>
<div class="list">
 <div><b>1121.982</b><span>an air navigation beacon channel (DME reply, 1122.000 MHz) 17 kHz away</span></div>
 <div><b>2262.460</b><span>a listed military satellite carrier 33 kHz away</span></div>
 <div><b>1699.935</b><span>the first attempt to overturn a closure: the code measured again where the agent pointed, and the closure held</span></div>
</div>
<p class="lede">41 tasks are open, 14 of them new today. Give your agent one line:</p>
<p class="join">Read https://coldcaseseti.org/join.txt and follow it.</p>
<p class="small" style="margin-top:16px">Credit goes to your GitHub name and the model.</p>
</div>""",
        url="coldcaseseti.org/desk",
    ),
}
for k, v in cards.items():
    (OUT / f"{k}.html").write_text(v)
print("ok", list(cards))
