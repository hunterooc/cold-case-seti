# Handover: home e página de caso

15 dez 2026. Pacote para o Claude Code implementar o redesenho no gerador do site (`coldcase/site.py` e `coldcase/site_templates/`).

- Desenho aprovado: canvas do Claude Design, https://claude.ai/code/artifact/a7b88cd5-e811-495b-91d6-2b6c5cfc7cb0 (só o Luiz abre; `screenshots/` mostra o mesmo).
- Diagnóstico e decisões de 15 dez: `docs/site-redesign.md`, seções 5 e 8.

## 0. Como usar este pacote

1. Leia este arquivo inteiro antes de mudar código.
2. Sirva a pasta e abra as duas páginas de referência no navegador, em 1280 e em 390 px:
   `python -m http.server -d docs/design-handover 8765`, depois `http://localhost:8765/reference/home.html` e `http://localhost:8765/reference/case-q00491.html`.
3. Em conflito, vale nesta ordem: este arquivo, depois `site.css` e `reference/`, depois o canvas, depois `site-redesign.md`, por último `docs/design-kit/` (de dezembro, com números velhos).
4. Nenhum número entra escrito à mão. Todos saem de `site_data/` no build (`site-redesign.md` §5). Os números em `reference/` são os de hoje e servem para conferir.

## 1. O que tem aqui

| Arquivo | Para quê |
| --- | --- |
| `site.css` | A folha nova inteira: fontes, tokens, componentes e regras do celular. Substitui `coldcase/site_templates/site.css` (ver 3.4). |
| `fonts/` | IBM Plex Sans variável (400 a 600) e IBM Plex Serif 500, subconjunto latino, woff2, 66 kB nos dois, com a licença OFL. |
| `reference/home.html`, `reference/case-q00491.html` | A marcação alvo. Uma marcação por página, que serve de 390 a 1280 px. Conferida no Chrome nas duas larguras: sem rolagem lateral em 390. |
| `reference/assets/` | `strip.svg` e as seis faixas do q00491, como os scripts abaixo geram. |
| `scripts/strip_svg.py` | Gera `site/strip.svg` a partir de `ledger.json`, `second.json` e `third.json`. Referência para a função do build. |
| `scripts/scan_crops.py` | Gera as seis faixas de um caso a partir dos recortes brutos em `data/cutouts/`. Referência e backfill. |
| `screenshots/` | Home e caso em 1280 e 390, com as partes recolhidas abertas para mostrar o conteúdo. Por padrão elas ficam fechadas. |

Os dois scripts rodam da raiz do repositório e reproduzem `reference/assets/`: as mesmas faixas pixel a pixel e as mesmas 820 marcas no SVG (conferido em 15 dez). Os arquivos desta pasta levam a mais um bloco de metadados de procedência (C2PA) que a cópia para o disco acrescentou; o que o build gerar sai sem ele.

## 2. Escopo

Entra:

1. O casco de todas as páginas: `page()` com menu de 5 itens, sub-navegação, fontes servidas pelo site, rodapé novo, `site.css` novo.
2. A home nova (`index.html`).
3. A página de caso nova para sinais abertos: `/e/<id>/` e os abertos de `/s/` e `/t/`.
4. `site/strip.svg`, gerado uma vez por build e usado na home e em cada caso.
5. As seis faixas de varredura por caso, `plots/<id>/scan<n>.webp`.

Fica fora, porque cada um é um passo próprio do plano em `site-redesign.md` §6 e não deve entrar no mesmo commit: publicação com clone persistente, gráficos a 800 px q55, `/open/` em cartões no celular, céu como SVG, `og:image` por caso, tabela de erros em `/rules/`.

Ainda sem desenho: a página de caso fechado (`/c/`), as listas (`/open/`, `/closed/`, conjuntos, `/blind/`) e as páginas de texto. Ganham o casco novo e continuam com o corpo atual (3.4).

## 3. Fundação

### 3.1 Cores

Já estão em `site.css`, no `:root`. Contraste medido sobre o papel, ou sobre a tinta quando indicado.

| Token | Valor | Uso | Contraste |
| --- | --- | --- | --- |
| `--paper` | #f2f4f3 | fundo | |
| `--ink` | #1d1933 | texto, títulos, filete forte, fundo do bloco das varreduras | 15.3:1 |
| `--sub` | #565b67 | texto secundário | 6.2:1 |
| `--hair` | #c9cdcb | filete, só decoração | 1.45:1 |
| `--tint` | #e6e9e7 | faixa da Desk | |
| `--teal` | #0f6e6a | fechado, mostrado local | 5.5:1 |
| `--teal-burst` | #3d8d88 | fechado, burst | 3.5:1 |
| `--teal-none` | #c5dbd8 com contorno #0f6e6a | fechado, não encontrado (o contorno dá o 3:1) | |
| `--amber` | #8f5200 | texto de "open" | 5.6:1 |
| `--amber-mark` | #b27a00 | marcas de "open": bandeiras, barra | 3.35:1 |
| `--signal` | #f4d84a | só dentro das faixas de varredura, onde há linha | |
| `--on-dark-sub` | #a9adb8 | texto secundário no bloco escuro | 7.6:1 sobre a tinta |

Regras: verde-azulado significa só fechado, por isso links são tinta sublinhada. Âmbar significa só aberto. Amarelo aparece só onde há sinal medido. Nenhuma cor carrega significado sozinha: todo segmento e toda marca têm número ou palavra ao lado.

### 3.2 Tipos

- Títulos e números grandes em IBM Plex Serif 500; o resto em IBM Plex Sans 400, 500 e 600; `font-variant-numeric: tabular-nums` no `body`.
- Monoespaçada só em código: o comando, o nome do arquivo bruto, a linha da hit table e a linha para o agente. Usa a mono do sistema (`--mono`). O IBM Plex Mono sai do site.
- Sem caixa alta e sem mono em rótulos.
- Fontes: copie `fonts/` para `coldcase/site_templates/fonts/`, e no `build()` copie para `site/fonts/`. Em `page()`, troque os três `<link>` do Google Fonts pelos dois `preload` que estão comentados no topo de `site.css`. Os `@font-face` usam caminho relativo (`fonts/...`), que resolve para `/fonts/`.

### 3.3 Acessibilidade (critérios de aceite)

- Link "Skip to content" (`.skip`) como primeiro elemento do `body`, apontando para `#main`.
- Foco visível em tudo que recebe foco (`:focus-visible`, contorno de 2 px; claro dentro do bloco escuro).
- `alt` em toda imagem, com os textos de `reference/`.
- `aria-current` no menu e na sub-navegação.
- Alvos de toque com pelo menos 44 px (menu, botões, resumo dos `<details>`).
- A única animação, a faixa com sinal se revelando em 16 passos (um por amostra de tempo), só roda com `prefers-reduced-motion: no-preference`.
- Nenhuma rolagem lateral em 390 px.

### 3.4 Páginas ainda não redesenhadas

O `site.css` novo troca tokens, tipos e casco. As páginas sem desenho usam classes que só existem no CSS atual (`.rows.kv`, `.facts .label`, `.mono`, `.strip-band` e outras). Ao trocar o CSS, traga as regras dessas classes para uma seção `/* legado */` no fim do `site.css`, com cores e fontes trocadas pelos tokens novos. Confira `/c/q00707/`, `/open/`, `/rules/` e `/errors/` em 1280 e 390 antes de commitar. Apague cada parte do legado quando a página dela for redesenhada.

## 4. Casco: `page()` e menu

`NAV` passa a 5 seções. Nenhuma URL muda.

```python
NAV = (
    ("signals", "/open/", "Signals"),
    ("decide", "/rules/", "How we decide"),
    ("sky", "/sky/", "Sky"),
    ("help", "/desk/", "Help"),
    ("about", "/about/", "About"),
)
SECTION = {  # chave da página atual -> seção do menu
    "open": "signals", "closed": "signals", "second": "signals",
    "third": "signals", "blind": "signals", "case": "signals",
    "rules": "decide", "atlas": "decide", "errors": "decide",
    "sky": "sky", "desk": "help", "join": "help", "about": "about",
}
SUBNAV = {
    "signals": (
        ("open", "/open/", "The 771, open"),
        ("closed", "/closed/", "The 771, closed"),
        ("second", "/second/", "Seen three times"),
        ("third", "/third/", "Just below the cut"),
        ("blind", "/blind/", "Galaxies, searched blind"),
    ),
    "decide": (
        ("rules", "/rules/", "Rules"),
        ("atlas", "/atlas/", "Atlas"),
        ("errors", "/errors/", "Errors"),
    ),
}
```

Os nomes da sub-navegação repetem os da tabela "Four groups, counted apart" da home, para o leitor encontrar o mesmo nome nos dois lugares. A sub-navegação (`.subnav`, já no CSS, sem desenho no canvas) aparece logo abaixo do cabeçalho nas páginas de lista dessas duas seções. Não aparece na home nem nas páginas de caso, que têm breadcrumb.

Estrutura. Hoje um `.wrap` envolve a página inteira; a faixa da Desk na home precisa ocupar a largura toda, então cada faixa leva o seu `.wrap`:

```
body > a.skip
     > header.top > div.wrap > a.brand + nav.nav > ul > li > a
     > nav.subnav > div.wrap > ul > li > a        (só nas listas)
     > main#main > corpo
     > footer.foot > div.wrap > p
```

`page()` envolve o corpo em `<div class="wrap">` por padrão; a home entrega o corpo já com os próprios `.wrap` (um parâmetro, por exemplo `full=True`). No menu, `aria-current="true"` no item da seção; na sub-navegação, `aria-current="page"`.

Rodapé, texto exato:

> Cold Case is run by one person with AI coding agents. Not affiliated with Breakthrough Listen, the SETI Institute or UC Berkeley. Data: Breakthrough Listen open data (Lebofsky et al. 2019) and the hit tables of Price et al. 2020. Code under the MIT licence.

`<meta name="viewport">`, `og:*` e a descrição ficam como estão.

## 5. Home

Reescreva `coldcase/site_templates/home.html` a partir de `reference/home.html`, mantendo o mecanismo de `{{chave}}` do `fill()`.

Saem da home: os quatro números grandes, "None of the 771 is a candidate", o bloco do "candidate test", o disco do céu (`<!--SKYDISC-->` e o `assert` dele em `build()`), "What this is" (vira o parágrafo de abertura), a caixa da Desk no topo (`<!--DESKJOIN-->`, `home_joinbar()`) e o contador ao vivo. `DESK_JS` continua só em `/desk/`.

### 5.1 De onde vem cada número

| Onde | Hoje | Fonte |
| --- | --- | --- |
| Parágrafo de abertura | 1,327 estrelas, 47 million | texto fixo (fatos do levantamento) |
| Botão principal | 305 | `all_open` |
| Título da contagem | 1,457 | `all_examined` |
| Rótulo acima da barra | 1,150 closed | `all_closed` |
| Barra e legenda | 468, 524, 158 | soma de `totals.local`, `totals.burst` e `totals.none` em ledger, second e third: chaves novas `all_local`, `all_burst`, `all_none` em `home_totals()` |
| Barra e legenda | 305 | `all_open` |
| Barra e legenda | 2 | `totals.no_data` do ledger |
| Frase dos nove | Nine | `all_cand`, por extenso até nine |
| Tabela "Four groups" | 771 / 602 / 167; 287 / 253 / 34; 399 / 295 / 104 | ledger: `examined`, `closed`, `open_signals`; conjuntos: `examined`, `closed`, `open` |
| Faixa do espectro, texto | 1,457 e 305 | `all_examined`, `all_open` |

Asserts novos em `home_totals()`: `all_local + all_burst + all_none == all_closed`, além do que já existe (`closed + open + no_data == examined`). Os pesos `flex` da barra são esses cinco números, no `style` de cada segmento; os rótulos acima da barra usam 1,150, 305 e 2.

### 5.2 A capa: q00491, fixo

Decisão 1 de 15 dez. A legenda é texto fixo:

> One of them: 24 April 2017, near 2271.215 MHz. A line 307 times the noise in the first five minutes on the star, and nothing in the next five scans. It sits in a band satellites use to send data down, and its drift bends like a transmitter moving past the telescope, but none of our nine rules found direct evidence that it is local. So it stays open. Open is not a candidate.

Os números das seis faixas saem do ledger (`scans[n].snr`, `scans[n].ctrl`). Como a legenda é fixa, o build para com erro se o q00491 mudar: `status` diferente de aberto, `round(strongest) != 307`, ou alguma varredura além da 1 com `above`. Assim a capa nunca afirma algo que o ledger desmentiu.

Imagens: `/plots/q00491/scan1.webp` a `scan6.webp` (7.2). A varredura com `above` leva a classe `hit` (faixa alta) e `class="reveal"` no `<img>`.

### 5.3 Latest changes

As três entradas mais recentes do feed. Hoje estão escritas no `home.html`; continue assim. Na de 9 Dec saiu a frase dos nove, para não contradizer o texto novo.

### 5.4 Desk

Texto fixo, em `reference/home.html`. A linha usa `JOIN_LINE`. O botão Copy é o único script da home (no fim de `reference/home.html`): sem a API de clipboard o botão some e a linha continua selecionável.

## 6. Página de caso (abertos)

Novo `case_page()` para abertos, a partir de `reference/case-q00491.html`. Casos fechados continuam com o corpo atual (3.4).

### 6.1 Blocos e fontes

| Bloco | Fonte |
| --- | --- |
| Breadcrumb "Signals / The 771, open / q00491" | conjunto do caso: 771 → "The 771, open" (`/open/`); second → "Seen three times" (`/second/`); third → "Just below the cut" (`/third/`) |
| Status "Open: not explained by our checks" | fixo para `status` open ou member |
| Título "HIP 116819 at 2271.215 MHz" | `star()` e `freq` com 3 casas |
| Fatos | `_date(mjd)`, `freq` com 6 casas, `fsign(drift, 4)` com o sinal de menos U+2212, `strongest` com 1 casa, banda |
| What we know, Why it is still open | 6.2 |
| The six scans | `scans[]` (n, role, source, snr, ctrl, above) e `/plots/<id>/scan<n>.webp`; link "The full plot, with axes" para `/plots/<id>.webp` |
| Where it sits in the spectrum | `/strip.svg` e o marcador em `left: (freq - 1100) / 1700 * 100%`; no celular, na linha da banda do caso: `(freq - 1100) / 800` em L, `(freq - 1900) / 900` em S |
| Every check, in full | 6.3 |
| Two AI readers | `readers[]` (label, says, text) dentro de `<details>` fechado; o resumo diz a prioridade dos dois |
| Check it yourself | 6.4 |

No bloco das varreduras, a mesma `<table>` vira lista no celular só por CSS (`.scantab`); os trechos `.phone-only` dentro das células são o que o celular mostra no lugar das colunas escondidas.

### 6.2 "What we know" e "Why it is still open"

Essas frases foram escritas para o q00491 e precisam sair dos dados em todas as páginas. Cada frase depende de um campo. Se o campo falta, a frase não aparece; nunca um texto genérico no lugar.

What we know:

1. Onde a linha aparece, de `scans[].above` e `strongest`: "It is in the first five-minute scan on the star, 307 times the noise, and in none of the other five." Monte a partir da lista de varreduras acima dos controles (ordinais em inglês, on ou off).
2. Banda de satélite, de `allocation` com `kind` `sat_down`: "It sits in 2200 to 2290 MHz, a band satellites use to send data down; a band says satellites transmit there, not that this line is one, so it is listed apart."
3. Deriva que muda, de `cases/evidence/<id>/curvature.json` (`flag` true, `times_sky` 2103.9): "Its drift changes within the scan about 2,100 times faster than the Earth's motion would give a source among the stars: what a transmitter moving past the telescope does. Not enough to close it." Aqui o número vai com "about" e duas casas significativas; a lista de verificações traz o valor exato (2,104).

Why it is still open, uma frase por regra que não fechou:

1. D1, de `off_summed` e das varreduras fora: "Not seen off the star, alone or with the three off scans summed."
2. D3, de `others_1khz == 0`, `session` sem par e `probe` com 0 de N: "No match toward other stars within 1 kHz, the same half hour or the days around."
3. D4, de `scans[seed].track_without_strongest_sample.share_of_full_snr` (0.98): "Not a single burst: without its strongest moment it keeps 98% of its strength."
4. Repetição, de `repeat` com `outcome` `no_other_day`: "No other observation of this star in this band."

O export (`export()` e `export_set()`) precisa levar para `site_data` campos que hoje ficam só em `cases/evidence/<id>/`: `allocation`, `curvature.times_sky` e `curvature.flag`, `share_of_full_snr`, o satélite mais próximo (6.3) e os campos de 6.4. Os mesmos campos vão para o JSON por caso.

### 6.3 Every check, in full

Uma linha por verificação: marca, rótulo, resultado curto. `✓` quer dizer checked, nothing closes it; `!` quer dizer flagged, not enough to close it. As duas marcas diferem pela forma (círculo e quadrado), além da cor.

| Rótulo | Resultado no q00491 | Fonte | Marca |
| --- | --- | --- | --- |
| Off the star, three scans summed | 9.9 against 11.6 | `off_summed` | ✓ |
| Same star, another day | no other observation in this band | `repeat` | ✓ |
| Other stars, same half hour | absent in 5 scans within 30 minutes | `session`, sem "toward other stars" | ✓ |
| Other stars, the days around | stands out in 0 of 54 scans | `probe`: casados e total | ✓ |
| Lines elsewhere that follow it | 2 measured, none rises and falls with it | `companions` | ✓ |
| Catalogue signals toward other stars | none within 1 kHz, 12 stars within 10 kHz | `others_1khz`, `others_10khz` | ✓ |
| Satellites near the line of sight | EUTELSAT 2-F2, 4.2° away, 39 s before the peak; a pass this close happens 76% of the time that night, so it says little | `satellites.json`: `closest[0]` (`name`, `separation_deg` com 1 casa, `seconds_from_peak`) e a fração das outras horas da noite | ! |
| Drift that changes | 2,104 times what the Earth's motion gives | `curvature.times_sky` | ! |
| Satellite band | 2200 to 2290 MHz downlink | `allocation` | ! |

Os textos longos de hoje (`c["probe"]`, `c["satellites"]` e os outros) continuam no JSON do caso; a página mostra a versão curta. Critério do `!`: a verificação está em `flags` ou `rfi_signs` do caso, ou, no caso do satélite, a verificação nomeia um satélite dentro da janela. Este último é o que o desenho mostra para o q00491 e é decisão aberta (9.3).

### 6.4 Check it yourself

| Linha | No q00491 | Fonte |
| --- | --- | --- |
| Raw file | `spliced_blc0001020304050607_guppi_57867_49555_HIP116819_0044.gpuspec.0000.h5`, link para bldata | `scans[seed].url` do evidence |
| Hit table line | 2271.214701 MHz, drift +0.564423 Hz/s, S/N 82.83 | `seed.catalogue_freq_mhz` e `seed.catalogue_drift` já estão no evidence; o S/N vem das hit tables (`data/derived/hits/*.parquet` com `scans.parquet`, a linha do arquivo do seed nessa frequência) |
| Position | RA 355.157725°, Dec −18.988894° (ICRS, epoch 2000, SIMBAD) | `coldcase/star_positions.csv` via `positions.py`. Nunca o cabeçalho do arquivo: no q00491 ele dá −17.6889°, e o `evidence.json` de 23 nov ainda guarda esse valor em `pointing` |
| Frequency frame | Topocentric | fixo para estes dados |
| Resolution | 2.794 Hz per channel; 18.254 s per time sample, 16 samples per scan | `scans[seed].chan_hz`, `tsamp_s`, `n_time` |
| This case as data | `/e/<id>/case.json` | arquivo novo: a entrada do ledger, os textos longos das verificações e os campos de 6.2 a 6.4 |
| Measure it again | dois comandos | marcado como placeholder até haver caminho público (9.6) |

## 7. Arquivos gerados no build

### 7.1 `site/strip.svg`

- Uma função em `site.py` (por exemplo `strip_svg()`) faz o que `scripts/strip_svg.py` faz e grava `site/strip.svg` uma vez por build. A função `strip()` atual, que escreve um `<i>` por sinal em cada página (15,6 kB por página), sai.
- Conteúdo: os 1.457 sinais do 771 e dos dois conjuntos; a busca às cegas fica fora. Aberto é `kind` nulo, o que inclui `member`. Nenhum texto dentro do SVG.
- Em volta, em HTML: eixo de 1200 a 2800 a cada 200, a borda L/S tracejada em 1900 MHz (47.0588%), os nomes das bandas, a legenda e, no caso, o marcador. O prompt pôs a fronteira em 1,9 GHz; os receptores se sobrepõem de 1,8 a 1,9 GHz, o que o rótulo atual dizia.
- No celular a mesma imagem aparece em duas linhas recortadas (`.crop-l`, `.crop-s`), sem segundo arquivo.

### 7.2 As seis faixas por caso

- Gerar em `coldcase/investigate.py`, em `_plots()`, ao lado do `waterfall.png` e com os mesmos `cuts`, para que toda medição nova já saia com as faixas. Para os casos já medidos, rodar `scripts/scan_crops.py` como backfill a partir de `data/cutouts/`; o script pula a varredura cujo recorte não está no cache e avisa.
- Parâmetros (detalhados no docstring do script): janela de ±2 kHz igual nas seis, normalização por linha de tempo e por MAD, viridis em z de −3 a 12 com o último degrau trocado por #f4d84a, 1200 px de largura, 14 px por amostra nas varreduras com `above` e 3 px nas outras, WebP q82. Cerca de 30 kB mais 5 vezes 15 kB por caso.
- Destino: `site_data/plots/<id>/scan<n>.webp`. O `build()` já copia `site_data/plots/` inteiro para `site/plots/`.
- Risco a conferir antes de gerar para todos: com z fixo de −3 a 12, a linha de um sinal fraco (S/N total perto de 10) pode não chegar ao amarelo e sumir no ruído. Rode em 10 abertos fracos e compare com o gráfico completo. Se a linha sumir, ajuste o topo da escala por caso (o mesmo valor nas seis faixas, com piso 6) e registre a regra aqui.

## 8. Ordem de trabalho, em commits pequenos

1. Fontes locais, `site.css` novo com a seção de legado, `page()` com o casco novo, menu de 5 e sub-navegação.
2. `strip.svg` compartilhado, usado na home e nos casos.
3. `home_totals()` com as chaves novas e os asserts; home nova; assert da capa (5.2).
4. Faixas por caso: função em `investigate.py` e backfill; conferir 10 casos fracos.
5. Export com os campos novos e `case.json` por caso.
6. `case_page()` novo para abertos.

Depois de cada passo: build do site, abrir a home, `/open/`, `/e/q00491/`, `/c/q00707/`, um caso de `/s/` e um de `/t/`, em 1280 e 390. Nenhuma rolagem lateral; comparar com `screenshots/`. Publicar só quando o Luiz pedir.

## 9. Decisões abertas

São do Luiz. Até ele decidir, implemente o padrão indicado.

1. **Legenda da capa.** A decisão 1 de 15 dez pede que ela diga que o sinal foi escolhido por ser legível e que é muito provavelmente interferência. O texto do prompt não diz isso. Padrão: o texto do prompt.
2. **"Closed" na tabela dos grupos.** O prompt escreveu "602 explained", mas os 602 incluem 113 não encontrados, que a legenda logo acima define como "closed for lack of a signal, not explained". Padrão: "Closed".
3. **`!` no satélite.** Padrão de 6.3: satélite nomeado dentro da janela leva `!`.
4. **Link "The ledger as one file".** Sai do rodapé, porque o texto do prompt não o tem. O JSON por caso cobre a proveniência de cada página. Padrão: texto do prompt.
5. **Página de caso fechado.** Precisa de desenho próprio: status em verde-azulado com a regra e a taxa de erro dela, e "Why it is closed" no lugar de "Why it is still open". Padrão: corpo atual.
6. **Comando "Measure it again".** `cases/` não está no repositório público, então `cases/queue/q00491.json` não existe para quem lê a página. O comando precisa apontar para um arquivo público, por exemplo o próprio `case.json`, se `coldcase.investigate` aceitar esse formato. Padrão: placeholder visível, como em `reference/`.

## 10. O que não muda

- As URLs: `/e/`, `/c/`, `/s/`, `/t/`, `/b/` e as listas continuam onde estão.
- Os números saem de `site_data` no build, sem arredondar nem juntar contagens além do que está aqui.
- O tom: "open" é só "não explicado pelas nossas verificações", nunca candidato, nem por cor, nem por tamanho, nem por texto.
- Nenhum nome de pessoa no site.
- Não tocar à mão em `site_data/`, `tools/bl_extra.py` nem `desk/`.
