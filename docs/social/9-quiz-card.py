"""One 1080x1350 card in Portuguese for the dataset post (Dec 2026): a closed
and an open signal side by side, names left out, for the reader to guess.
usage: uv run python docs/social/9-quiz-card.py REPO OUTDIR
       (then render x9-quiz.html with headless Chrome at 1080 x 1350)"""

import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
css = (ROOT / "coldcase" / "site_templates" / "site.css").read_text()
CARD_CSS = re.search(
    r'CARD_CSS = """(.*?)"""',
    (ROOT / "tools" / "social_cards.py").read_text(),
    re.DOTALL,
).group(1)


def panels(cid, half):
    """The six panels of a case's plot, without titles, names and marks: the
    part within `half` of the panel's width (5 kHz) on each side of the middle."""
    im = Image.open(ROOT / "site_data" / "plots" / f"{cid}.webp").convert("RGB")
    a = np.asarray(im).astype(int)
    filled = (a.sum(2) < 600).mean(1) > 0.7  # rows that cross a panel
    edges = np.flatnonzero(np.diff(np.r_[0, filled.astype(int), 0]))
    rows = [(t, b) for t, b in edges.reshape(-1, 2) if b - t > 60]
    assert len(rows) == 6, rows
    t, b = rows[0]
    cols = np.flatnonzero((a[t:b].sum(2) < 600).mean(0) > 0.7)
    left, right = cols[0], cols[-1]
    mid, w = (left + right) / 2, right - left
    box = int(mid - half * w), int(mid + half * w)
    out = []
    for i, (t, b) in enumerate(rows):
        p = OUT / f"{cid}-{i}.png"
        im.crop((box[0], t + 5, box[1], b - 5)).save(p)
        out.append(p.resolve().as_uri())
    return out


A, B = panels("q00237", 0.32), panels("q00671", 0.107)  # B: zoom 3x
EXTRA = """
.quiz { display: grid; grid-template-columns: 150px 1fr 1fr; gap: 12px 22px; align-items: center; margin-top: 8px; }
.quiz img { width: 100%; height: 122px; display: block; border: 1px solid var(--ink); }
.quiz .h { font: 600 54px var(--serif); text-align: center; line-height: 1; }
.quiz .l { font: 500 22px/1.25 var(--mono); text-align: right; }
.quiz .off { color: var(--sub); }
"""
grid = "".join(
    f'<div class="l{" off" if i % 2 else ""}">{"ao lado" if i % 2 else "na estrela"}</div>'
    f'<img src="{A[i]}"><img src="{B[i]}">'
    for i in range(6)
)
(OUT / "x9-quiz.html").write_text(
    f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Serif:wght@400;500;600&display=swap">
<style>{css}{CARD_CSS}{EXTRA}</style></head><body><div class="card">
<div class="top"><span class="brand">Cold Case</span><span class="url">coldcaseseti.org</span></div>
<div class="grow"><h1 class="big" style="margin:0 0 10px;font-size:62px">Um destes sinais veio da Terra. O outro segue sem explicação.</h1>
<div class="quiz"><span></span><div class="h">A</div><div class="h">B</div>{grid}</div></div>
<div class="foot"><span>Dados reais do telescópio de Green Bank: seis olhadas de cinco minutos, de cima para baixo.
O B está ampliado três vezes na largura. Projeto pessoal, sem ligação com o Breakthrough Listen.</span><span class="pg"></span></div></div></body></html>"""
)
print("ok")
