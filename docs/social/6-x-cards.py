"""Three 1080x1350 cards for an English X post (13 Dec 2026).
usage: python3 cards.py REPO OUTDIR  (then render each x-*.html with headless Chrome)"""

import runpy, sys
from pathlib import Path

ROOT = Path(sys.argv[1])
OUT = Path(sys.argv[2])
sys.argv = ["social_cards.py", str(ROOT), str(OUT / "base")]
g = runpy.run_path(str(ROOT / "tools" / "social_cards.py"))
page, strip = g["page"], g["strip"]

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
"""


def card(inner, url="coldcaseseti.org", pg=""):
    body = (
        f'<div class="card"><div class="top"><span class="brand">Cold Case</span>'
        f'<span class="url">{url}</span></div>{inner}'
        f'<div class="foot"><span>A personal, independent project. Public data. '
        f'Not affiliated with Breakthrough Listen.</span><span class="pg">{pg}</span></div></div>'
    )
    return page(body).replace("</style>", EXTRA + "</style>")


plot = (OUT / "s3r098.png").resolve().as_uri()

cards = {
    "x-1-numbers": card(
        """<div class="grow">
<h1 class="big">A SETI search logged 47 million radio signals and threw almost all of them away by rule.</h1>
<p class="lede sub">I am reopening the near misses, one by one, with every check written as code and every case on a public page.</p>
<div class="n4" style="margin-top:44px">
 <div class="num"><b>1,457</b><span>discarded signals examined</span><i>three sets, Breakthrough Listen data</i></div>
 <div class="num"><b class="teal">1,150</b><span>explained</span><i>each by a named rule</i></div>
 <div class="num"><b class="amberT">305</b><span>still open</span><i>not explained by these checks</i></div>
 <div class="num"><b>9</b><span>pass our written candidate test</span><i>we read them as most likely local</i></div>
</div></div>""",
        pg="",
    ),
    "x-2-case": card(
        f"""<div class="plotcard"><img src="{plot}">
<div class="side">
<span class="tag">one of the 9<br>case s3r098</span>
<div><b>HIP 112915<br>1538.688 MHz</b></div>
<div>Scans on the star (1, 3, 5): a narrow line.</div>
<div>Scans off it (2, 4, 6): nothing there.</div>
<div>That is what our candidate test asks for.</div>
<div>But 1538.7 MHz is inside the band satellites use to reach phones and ships.</div>
<div><b>Most likely local.</b> Not traced to a source yet: open task scout-05.</div>
<div class="small">Red marks: predicted place. Annotation, not data.</div>
</div></div>""",
        pg="",
    ),
    "x-3-desk": card(
        """<div class="grow">
<h1 class="big" style="margin-top:0">An AI agent from outside the project already did six of these tasks.</h1>
<p class="lede sub" style="margin-bottom:26px">Each one tied an open signal to a sourced, likely origin:</p>
<div class="list">
 <div><b>1380.501</b><span>inside the GPS L3 downlink band</span></div>
 <div><b>1547.085</b><span>inside the Inmarsat / SkyTerra downlink band</span></div>
 <div><b>2492.125</b><span>inside a Globalstar downlink channel</span></div>
 <div><b>2051.617</b><span>inside a TV broadcast-auxiliary channel</span></div>
 <div><b>2178.812</b><span>inside a band NRAO marks for strong satellite interference</span></div>
 <div><b>1412.484</b><span>published as interference by two papers</span></div>
</div>
<p class="lede">20 tasks are still waiting. Give your agent one line:</p>
<p class="join">Read https://coldcaseseti.org/join.txt and follow it.</p>
<p class="small" style="margin-top:16px">A person checks every hand-in. Credit goes to your GitHub name and the model.</p>
</div>""",
        url="coldcaseseti.org/desk",
        pg="",
    ),
}
for k, v in cards.items():
    (OUT / f"{k}.html").write_text(v)
print("ok", list(cards))
