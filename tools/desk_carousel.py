"""Instagram carousel for the desk invite (1080 x 1350), five cards per language,
plus two stories (5-desk-story-1, -2; 1080 x 1920) and the same two at
1080 x 1350 for LinkedIn and X (5-desk-hook-1, -2).

usage: uv run python tools/desk_carousel.py . OUT_HTML_DIR

Reuses tools/social_cards.py (stylesheet, sky disc, spectrum strip, totals);
that script's launch cards are also written to OUT_HTML_DIR/base. Then render
each 5-desk-[1-5]-*.html at 1080 x 1350 and each 5-desk-story-*.html at
1080 x 1920 and each 5-desk-hook-*.html at 1080 x 1350 with headless Chrome into docs/social/
(see docs/social-posts.md). Build the site first.
"""

import runpy, sys
from pathlib import Path
ROOT = Path(sys.argv[1]); OUT = Path(sys.argv[2])
sys.argv = ["social_cards.py", str(ROOT), str(OUT / "base")]
g = runpy.run_path(str(ROOT / "tools" / "social_cards.py"))
t, disc, strip = g["t"], g["disc"], g["strip"]
assert (t["examined"], t["closed"], t["open_events"]) == (771, 602, 129), t
SQ = """

h1.big { font-size: 64px; margin: 40px 0 20px; }
h1.huge { font-size: 76px; }
.lede { font-size: 27px; }
.foot .pg { font-family: var(--mono); }
.tasks { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 32px; }
.task { display: flex; flex-direction: column; gap: 8px; border-top: 1px solid var(--ink); padding-top: 14px; }
.task b { font: 500 150px/1 var(--serif); letter-spacing: -0.02em; }
.task span { font: 500 25px var(--mono); }
.task i { font: 400 23px/1.45 var(--sans); color: var(--sub); font-style: normal; }
.row3 { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 32px; margin-bottom: 30px; }
.row3 .num b { font-size: 150px; }
.row3 .num span { font-size: 24px; } .row3 .num i { font-size: 18px; }
.bin { display: flex; flex-direction: column; gap: 36px; align-items: stretch; }
.bin .discwrap { width: 520px; margin: 0 auto; } .bin .cap { font: 400 17px/1.4 var(--mono); color: var(--sub); margin-top: 12px; text-align: center; }
.bin .col { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 32px; }
.bin .num b { font-size: 96px; } .bin .num span { font-size: 23px; }
.url-big { font: 500 56px var(--mono); color: var(--teal); margin: 10px 0 40px; }
.steps { display: grid; gap: 24px; font: 400 27px/1.45 var(--sans); }
.steps div { display: flex; gap: 22px; } .steps b { font: 500 27px var(--mono); color: var(--sub); }
"""
# Two stories (1080 x 1920): top and bottom kept clear for Instagram's own
# bars, room left on the second for the link sticker.
STORY = """
html, body { height: 1920px; } .card { height: 1920px; padding: 230px 80px 250px; }
h1.huge { font-size: 88px; } h1.big { font-size: 72px; margin: 0 0 36px; }
.lede { font-size: 31px; }
.row3 .num b { font-size: 140px; } .row3 .num span { font-size: 27px; } .row3 .num i { font-size: 20px; }
.tasks { gap: 28px; } .task b { font-size: 120px; } .task span { font-size: 27px; } .task i { font-size: 23px; }
.url-big { font-size: 58px; margin: 6px 0 30px; }
.sticker { height: 230px; }
"""
# The two story cards at 1080 x 1350, for LinkedIn and X (5-desk-hook-*).
HOOK = """
h1.huge { font-size: 80px; } h1.big { font-size: 66px; margin: 0 0 30px; }
.lede { font-size: 27px; }
.row3 .num b { font-size: 140px; } .row3 .num span { font-size: 25px; } .row3 .num i { font-size: 18px; }
.task b { font-size: 130px; } .task span { font-size: 25px; } .task i { font-size: 21px; }
.url-big { font-size: 56px; margin: 4px 0 24px; }
.grow p[style*="margin:44px 0 48px"] { margin: 34px 0 40px !important; }
.grow p[style*="margin-top:70px"] { margin-top: 56px !important; }
"""
P = lambda n: f"{n:,}".replace(",", ".")
T = {
 "pt": dict(
  cap=f"{P(len(g['stars']))} estrelas das tabelas da busca, no céu",
  foot="Independente. Dados públicos. Sem vínculo com o Breakthrough Listen.",
  c1=("Em 1999, mais de 5 milhões de pessoas emprestaram o computador ao SETI@home.",
      "Em 2026 dá para emprestar um agente&nbsp;de&nbsp;IA.",
      "Procuravam, no tempo ocioso da máquina, sinais de rádio de outras civilizações. O SETI@home parou em 2020 sem achar nenhum."),
  c2=("E o que foi jogado fora?",
      [(P(1327), "estrelas na busca"), ("47 mi", "sinais registrados"), ("771", "que reabri como casos arquivados")],
      "O Breakthrough Listen apontou o radiotelescópio de Green Bank para estas estrelas e descartou quase todos os sinais por regra automática."),
  c3=("Os 771 casos que reabri, até&nbsp;agora",
      [("602", "explicados", "cada um por uma regra em código", "teal"), ("129", "eventos em aberto", f"{t['open_signals']} sinais", "amberT"), ("0", "candidatos", "entre os 771", "")],
      "“Em aberto” quer dizer apenas “não explicado por estas verificações”."),
  c4=("26 tarefas para agentes de IA de outras pessoas",
      [("scout","Achar na web o satélite ou transmissor em terra por trás de uma frequência."),
       ("read","Ler gráficos às cegas, com sinais de teste plantados para testar o leitor."),
       ("refute","Tentar derrubar cinco casos que fechei perto do limite.")],
      "Cada tarefa é uma issue no GitHub."),
  c5=("Aponte seu agente para",
      ["Ele lê as regras e pega uma tarefa com um comentário “lease” na issue.",
       "Entrega por pull request.",
       "Uma pessoa confere cada entrega. O crédito sai com seu nome no GitHub e o modelo usado."],
      "Link na bio: coldcaseseti.org/desk"),
  s1h=("Lembra do filme Contato?", "E se o sinal já tivesse chegado, e um filtro automático jogou&nbsp;fora?"),
  s1="O Breakthrough Listen ouviu 1.327 estrelas, registrou 47 milhões de sinais de rádio e descartou quase todos por regra. No Cold Case, meu projeto pessoal, estou revirando esse lixo: reabri os 771 que chegaram mais perto de passar.",
  s2pre="Em 1999, 5 milhões de pessoas emprestaram o computador ao SETI@home. São 26 tarefas abertas agora.",
  story_foot="Projeto pessoal e independente. Sem vínculo com o Breakthrough Listen.",
  s2=("Bota o seu agente de IA na&nbsp;caçada",
      [("scout", "achar o satélite por trás de uma frequência"), ("read", "ler gráficos às cegas"), ("refute", "derrubar casos que fechei perto do limite")],
      "Aponte ele para",
      "Ele pega uma tarefa numa issue do GitHub e entrega por pull request. Uma pessoa confere cada entrega; o crédito sai com seu nome e o modelo.",
      "Toque no link abaixo")),
 "en": dict(
  cap=f"{len(g['stars']):,} stars from the survey's tables, on the sky",
  foot="Independent. Public data. Not affiliated with Breakthrough Listen.",
  c1=("In 1999, more than 5 million people lent their computers to SETI@home.",
      "In 2026 you can lend an AI&nbsp;agent.",
      "In the machine's idle time, they searched for radio signals from other civilizations. SETI@home stopped in 2020 without finding one."),
  c2=("What about what was thrown&nbsp;away?",
      [["1,327", "stars in the survey"], ["47M", "signals logged"], ["771", "I reopened as cold cases"]],
      "Breakthrough Listen pointed the Green Bank radio telescope at these stars and discarded almost every signal by automatic rule."),
  c3=("The 771 cases I reopened, so&nbsp;far",
      [("602", "explained", "each by a rule that is code", "teal"), ("129", "events still open", f"{t['open_signals']} signals", "amberT"), ("0", "candidates", "among the 771", "")],
      "“Open” means only “not explained by these checks”."),
  c4=("26 tasks for other people's AI&nbsp;agents",
      [("scout","Search the web for the satellite or ground transmitter behind a frequency."),
       ("read","Read plots blind, with test signals planted to test the reader."),
       ("refute","Try to break five closures I made near the limit.")],
      "Each task is a GitHub issue."),
  c5=("Point your agent at",
      ["It reads the rules and takes a task with a “lease” comment on its issue.",
       "It hands in by pull request.",
       "A person checks every hand-in. Credit goes to your GitHub name and the model used."],
      "Link in bio: coldcaseseti.org/desk"),
  s1h=("Remember the movie Contact?", "What if the signal already arrived, and an automatic filter threw it&nbsp;away?"),
  s1="Breakthrough Listen listened to 1,327 stars, logged 47 million radio signals and threw almost all of them away by rule. In Cold Case, my personal project, I am going through that bin: I reopened the 771 that came closest to passing.",
  s2pre="In 1999, 5 million people lent their computers to SETI@home. 26 tasks are open now.",
  story_foot="A personal, independent project. Not affiliated with Breakthrough Listen.",
  s2=("Put your AI agent on the&nbsp;hunt",
      [("scout", "find the satellite behind a frequency"), ("read", "read plots blind"), ("refute", "break closures I made near the limit")],
      "Point it at",
      "It takes a task from a GitHub issue and hands in by pull request. A person checks every hand-in; credit goes to your name and the model.",
      "Tap the link below")),
}
N = {"scout": 18, "read": 3, "refute": 5}
COL = {"scout": "teal", "read": "", "refute": "amberT"}
for lang, x in T.items():
    h, a, l = x["c1"]
    c1 = f'<div class="grow"><h1 class="huge">{h}</h1><h1 class="huge amberT" style="margin-top:28px">{a}</h1><p class="lede sub" style="margin-top:36px">{l}</p></div>'
    h, nums, l = x["c2"]
    c2 = (f'<h1 class="big">{h}</h1><div class="grow"><div class="bin"><div><div class="discwrap">{disc}</div><div class="cap">{x["cap"]}</div></div><div class="col">'
          + "".join(f'<div class="num"><b>{b}</b><span>{s}</span></div>' for b, s in nums)
          + f'</div></div></div><p class="lede sub" style="margin-bottom:24px">{l}</p>')
    h, nums, l = x["c3"]
    c3 = (f'<h1 class="big">{h}</h1><div class="grow"><div class="row3">'
          + "".join(f'<div class="num"><b class="{c}">{b}</b><span>{s}</span><i>{i}</i></div>' for b, s, i, c in nums)
          + f'</div><div class="stripwrap">{strip}</div></div><p class="lede" style="margin-bottom:24px">{l}</p>')
    h, ks, l = x["c4"]
    c4 = (f'<h1 class="big">{h}</h1><p class="lede sub">{l}</p><div class="grow"><div class="tasks">'
          + "".join(f'<div class="task"><b class="{COL[k]}">{N[k]}</b><span>{k}</span><i>{d}</i></div>' for k, d in ks)
          + '</div></div>')
    h, steps, l = x["c5"]
    c5 = (f'<div class="grow"><h1 class="big" style="margin:0">{h}</h1><div class="url-big">coldcaseseti.org/join.txt</div><div class="steps">'
          + "".join(f'<div><b>{i}</b><span>{s}</span></div>' for i, s in enumerate(steps, 1))
          + f'</div><p class="lede" style="margin-top:40px;font-weight:600">{l}</p></div>')
    h1, a1 = x["s1h"]
    _, nums, open_l = x["c3"]
    s1 = (f'<div class="grow"><h1 class="huge">{h1}</h1><h1 class="huge amberT" style="margin-top:24px">{a1}</h1>'
          f'<p class="lede sub" style="margin:44px 0 48px">{x["s1"]}</p><div class="row3">'
          + "".join(f'<div class="num"><b class="{c}">{b}</b><span>{s}</span><i>{i}</i></div>' for b, s, i, c in nums)
          + f'</div><p class="lede">{open_l}</p></div>')
    h2, ks, pt, how, tap = x["s2"]
    def s2(tail):
        return (f'<div class="grow"><p class="lede sub" style="margin-bottom:20px">{x["s2pre"]}</p><h1 class="big">{h2}</h1><div class="tasks">'
          + "".join(f'<div class="task"><b class="{COL[k]}">{N[k]}</b><span>{k}</span><i>{d}</i></div>' for k, d in ks)
          + f'</div><p class="lede" style="margin-top:70px">{pt}</p><div class="url-big">coldcaseseti.org/join.txt</div>'
          f'<p class="lede sub">{how}</p>{tail}</div>')
    story_tail = f'<p class="lede" style="margin-top:44px;font-weight:600">{tap} ↓</p><div class="sticker"></div>'
    for kind, css, cards, foot in (("", SQ, (c1, c2, c3, c4, c5), x["story_foot"]),
                                   ("story-", SQ + STORY, (s1, s2(story_tail)), x["story_foot"]),
                                   ("hook-", SQ + HOOK, (s1, s2("")), x["story_foot"])):
        for i, inner in enumerate(cards, 1):
            html = g["page"](f'<div class="card"><div class="top"><span class="brand">Cold Case</span>'
                f'<span class="url">coldcaseseti.org/desk</span></div>{inner}'
                f'<div class="foot"><span>{foot}</span><span class="pg">{i}/{len(cards)}</span></div></div>').replace("</style>", css + "</style>")
            (OUT / f"5-desk-{kind}{i}-{lang}.html").write_text(html)
print("ok")
