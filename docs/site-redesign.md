# Site: proposta de redesenho (mais limpo, mais chamativo, mais eficiente)

14 dez 2026. Proposta, nada aplicado. Medido no build local de hoje (`coldcase.site build`, sem export novo), servido em localhost:8791. Protótipo de duas páginas e screenshots ficam fora do repositório, no scratchpad da sessão (enviados ao Luiz à parte).

## Resumo

1. O site é honesto e sério, mas a home esconde o que tem de melhor: o gráfico das seis varreduras de um sinal. A proposta põe um sinal real no topo da home, com as seis varreduras rotuladas, e funde o gráfico com a tabela "scan by scan" na página de caso.
2. Três números da home precisam mudar antes de qualquer cor ou fonte: "1,150 explained" mistura 468 mostrados como locais com 524 bursts e 158 não encontrados de novo; "9 pass our written candidate test" está no bloco de destaque; a caixa da Desk vem antes dos resultados.
3. O menu passa de 11 itens para 5 (Signals, How we decide, Sky, Help, About), sem mudar nenhuma URL.
4. O site pesa 224 MB, 185 MB em gráficos. Gráficos a 800 px e qualidade 55 cortam 62 MB. A faixa do espectro repetida em 1.549 páginas é 75% de todo o HTML; um SVG compartilhado corta cerca de 23 MB de HTML e faz uma mudança de status deixar de reescrever todas as páginas.
5. A publicação baixa a árvore inteira do gh-pages (227 MB, 3.159 arquivos) a cada vez. Um clone persistente resolve.

## 1. Diagnóstico

### 1.1 Eficiência (medido)

| O quê                          | Hoje                                                                                                            | Observação                                                                                      |
| ------------------------------ | --------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| Site inteiro                   | 224 MB, 1.549 páginas HTML, 1.540 gráficos                                                                      | gh-pages: 3.159 arquivos, 227 MB                                                                |
| Gráficos (`plots/*.webp`)      | 185 MB, mediana 129 kB, 990x1364 px                                                                             | mostrados a no máximo ~760 px de largura                                                        |
| HTML total                     | 32 MB                                                                                                           |                                                                                                 |
| Faixa do espectro inline       | 15,6 kB por página, em quase todas                                                                              | ~24 MB dos 32 MB; 61% de uma página de caso                                                     |
| Home                           | 105 kB (20 kB gzip), 1.759 atributos `style=`, 49 kB só de estilos inline                                       | o disco do céu é feito de ~1.100 elementos posicionados                                         |
| `/sky/`                        | 167 kB (30 kB gzip), 1.348 `style=`                                                                             | mesmo motivo                                                                                    |
| `/closed/`                     | 291 kB (21 kB gzip)                                                                                             | tabela inteira no HTML                                                                          |
| Página de caso típica (q00491) | 26 kB HTML + gráfico 134 kB                                                                                     |                                                                                                 |
| Fontes Google                  | 3 famílias, 8 pesos pedidos, 6 arquivos latin, ~100 kB, 2 origens de terceiros, CSS que bloqueia a renderização | o Google vê cada visitante                                                                      |
| `/desk/api/live` 404           | só local                                                                                                        | em produção responde 200 (worker); localmente a home mostra "– agents" e a Desk "not answering" |
| Publicação                     | `git fetch --depth 1` traz todos os blobs da ponta (227 MB), `cp -R` de 224 MB, `git add -A` rehash de tudo     | as últimas três publicações mudaram 1, 91 e 300+ arquivos                                       |

Teste de recompressão em 40 gráficos (média por gráfico, projeção para 1.540):

| Variante    | kB  | Total  |
| ----------- | --- | ------ |
| hoje        | 134 | 206 MB |
| 990 px, q45 | 115 | 177 MB |
| 800 px, q55 | 81  | 124 MB |
| 800 px, q45 | 72  | 111 MB |
| 660 px, q55 | 57  | 87 MB  |

800 px a q55 continua legível. O protótipo usa recortes de cada varredura (~20 kB cada); com as varreduras sem sinal reduzidas à altura em que aparecem (38 px), uma página de caso fica em ~50 a 60 kB de imagem.

Contraste (WCAG): texto ok. `--sub` 5,8:1, `--amber-t` 5,6:1, `--teal` 5,5:1. O amarelo das bandeiras `--amber` #e0a100 tem 2,05:1 sobre o papel, abaixo de 3:1 para gráficos que carregam significado ("open"). `--hair` 1,5:1 é só decoração.

### 1.2 Clareza e apelo (leitor leigo, sem ver minhas conclusões)

Um subagente fez o papel de visitante vindo do X. O que ele relatou, em ordem do que faria ir embora:

1. A segunda coisa da home é a caixa "– agents holding a unit now / Read https://coldcaseseti.org/join.txt and follow it". Parece onboarding de cripto; o "–" parece quebrado (é o 404 local; em produção há número).
2. A primeira frase depois do título é negativa e sobre um número não definido: "None of the 771 is a candidate."
3. Nenhuma imagem de sinal na home. O gráfico de q00491 (linha amarela numa varredura, nada nas outras cinco) foi "a única coisa do site que me fez dizer oh", e está numa página que ele nunca teria achado.
4. "the 771", "second set", "third set", "blind search" são nomes sem significado. O parágrafo cinza mono "Counted together above, measured apart…" é onde ele desistiu.
5. "we read them as most likely local": "local" não é explicado.
6. Na página de caso, desistiu nos leitores de IA ("seed.recovered true", "off_scans_stacked.margin_over_control_max is -1.7"). O veredito em linguagem simples (banda de satélite, deriva estranha) está enterrado em "Flagged, not closed".
7. A Desk não diz por que alguém ajudaria; "unit", "lease", "hand-in", "scout" são jargão.
8. Celular: o menu de 11 itens ocupa três linhas; a tabela de `/open/` corta à direita e cada linha tem ~170 px de altura (três casos por tela); os rótulos do eixo se amontoam.

O que funciona e deve ficar: o título ("A second look at the signals a search for extraterrestrial technology threw away"), a definição repetida de "open", a página de erros, o tom.

### 1.3 Credibilidade (astrônomo cético, sem ver minhas conclusões)

Outro subagente leu o site como um radioastrônomo de technosignatures. Pontos que conferi nos dados (`site/data/*.json`, totals):

- "1,150 explained … each by a named rule": são 468 mostrados como locais (122 no 771, 253 no segundo, 93 no terceiro), 524 bursts (367 + 0 + 157) e 158 não encontrados de novo (113 + 0 + 45). A própria `/rules/` diz que um burst não é mostrado como local. Conferido.
- "9 pass our written candidate test" aparece em destaque logo depois de "None of the 771 is a candidate". Segundo ele, a margem é aditiva (1,5 acima do controle mais forte, ~1% a S/N 200), e um dos nove (s3r102) tem o TELSTAR 12 a 0,003° e 1 s do pico, em banda de satélite móvel, com deriva quase zero. Não conferi s3r102; vale conferir antes de mexer no texto.
- A home diz "about 3%" de fechamentos errados; por conjunto ele achou 2,7% (771), 1,2% ou 5,3% (segundo, conforme o denominador) e 2 de 623 (terceiro). Não conferi.
- Contagens que não batem, segundo ele: `/about/` "Fourteen things so far" contra 15 em `/errors/`; atlas "These five" sobre quatro cartões; `/sky/` conta estrelas só do 771; `/blind/` "As of 15 December 2026" (é a data UTC do export, não erro, mas confunde quem está em 14 dez). Não conferi os dois primeiros.
- Falta na página de caso: RA/Dec, nome do arquivo bruto e URL, a linha da hit table (frequência e deriva do catálogo, com o sinal), referencial de frequência (topocêntrico), resolução, um JSON por caso e um comando para refazer. A numeração das varreduras difere entre a tabela (1 a 6), o texto da regra e o texto da IA (scans[0..5]).
- Em `/rules/`: uma tabela única regra x conjunto x plantados x recuperados x fechados por engano, com intervalo de 95%; definir "leak"; um teste de interferência intermitente (linha só numa varredura ON), que é o padrão dominante dos abertos.
- O que o faria compartilhar: a transparência por caso, a página de erros, a análise de 1412,484 MHz.

Essas são correções de conteúdo, não de visual. Entram na proposta como passos próprios, porque mudar o visual sem elas deixaria o problema mais bonito.

### 1.4 Compartilhamento

Todas as 1.549 páginas usam o mesmo `og:image` (o cartão geral). Um post sobre um caso mostra o cartão genérico. Os títulos já são bons ("q00491: HIP 116819 at 2271.215 MHz · Cold Case").

## 2. Direção visual

O site hoje é um jornal de papel cinza: filetes, mono em caixa alta para rótulos, tudo do mesmo peso. É limpo, mas nada chama. A proposta gasta a ousadia num lugar só: os próprios dados.

- O elemento memorável: as seis varreduras, empilhadas num bloco tinta-escuro, cada uma com rótulo em HTML (On/Off, estrela, força contra o ruído, controle). A varredura com o sinal é alta; as outras são faixas finas. Isso é a home (um sinal real como capa) e é o coração da página de caso (gráfico e tabela "scan by scan" fundidos). Uma única animação: a varredura com o sinal se revela de cima para baixo ao carregar, como o tempo no gráfico; desligada com `prefers-reduced-motion`.
- Paleta: mantém a identidade e o significado. Papel #f2f4f3, tinta #1d1933, cinza #565b67, filete #c9cdcb, fechado #0f6e6a (e dois tons mais claros para burst e não encontrado), aberto #8f5200 para texto, bandeira #c98a00 (escurecer até 3:1; ver 1.1), amarelo do sinal #f4d84a, usado só onde há sinal.
- Tipos: IBM Plex Serif 500 para títulos e números grandes, IBM Plex Sans (um arquivo variável, 400 a 600) para o resto, com algarismos tabulares. Sai o mono dos rótulos e a caixa alta; mono só para frequências em tabelas, se fizer falta. Fontes servidas pelo próprio site.
- Navegação: 5 portas. Signals (os quatro conjuntos, com abas), How we decide (regras, atlas, erros), Sky, Help (a Desk), About. As URLs atuais ficam.
- Home, nesta ordem: título; um parágrafo que diz quem, o quê e com que dados; o sinal real com legenda que termina em "Open is not a candidate"; dois botões; "1,457 signals checked so far" como uma barra dividida (468 / 524 / 158 / 305 / 2) com os quatro conjuntos numa tabela recolhida; três portas por público (curioso, astrônomo, quem tem agente); a faixa do espectro; os três passos; três mudanças recentes; a Desk com um motivo em linguagem simples; rodapé que diz quem faz o site.
- Página de caso: status, título, fatos numa linha; "What we know" (três frases simples tiradas das bandeiras) ao lado de "Why it is still open" (as regras que não fecharam); as seis varreduras; a faixa com o marcador; todas as verificações como lista com ✓ e !; os leitores de IA recolhidos com resumo humano; "Check it yourself" com arquivo, linha da hit table e comando.

Protótipo: home 4,1 kB gzip, caso 3,4 kB gzip, CSS 3,2 kB gzip, faixa SVG 1,9 kB gzip (cacheada uma vez), fontes 49 kB em 2 arquivos.

## 3. Proposta, em ordem de impacto por esforço

| #   | Mudança                                                                                        | Impacto                                              | Esforço                    |
| --- | ---------------------------------------------------------------------------------------------- | ---------------------------------------------------- | -------------------------- |
| 1   | Home: tirar a caixa da Desk do topo; sinal real no lugar                                       | alto (5 primeiros segundos)                          | baixo                      |
| 2   | Dividir "1,150 explained" em 468 / 524 / 158, na home e em `/rules/`                           | alto (credibilidade)                                 | baixo                      |
| 3   | Tirar "9 pass…" do bloco de destaque; frase abaixo, com link                                   | alto                                                 | baixo                      |
| 4   | Menu de 11 para 5, com abas em Signals e How we decide                                         | alto (celular e orientação)                          | médio                      |
| 5   | Faixa do espectro como um SVG compartilhado e marcador por CSS                                 | −23 MB de HTML, menos páginas mudadas por publicação | baixo                      |
| 6   | Publicação com clone persistente do gh-pages                                                   | publicar de minutos para segundos (não medido)       | baixo                      |
| 7   | Gráficos a 800 px, q55 (ou recortes por varredura)                                             | −62 MB (ou mais)                                     | baixo                      |
| 8   | Fontes no próprio site, 2 ou 3 arquivos, `preload`                                             | −50 kB, sem terceiros, sem bloqueio                  | baixo                      |
| 9   | Página de caso: varreduras fundidas com a tabela; "What we know"; IA recolhida                 | alto (leigo e astrônomo)                             | médio                      |
| 10  | Página de caso: proveniência (arquivo, linha da hit table, RA/Dec, referencial, JSON, comando) | alto para astrônomo                                  | médio                      |
| 11  | `/open/` no celular: lista em cartões em vez da tabela de 1.080 px                             | médio                                                | médio                      |
| 12  | Céu da home e `/sky/` como um SVG ou canvas lido de JSON                                       | −75 kB na home, −130 kB em `/sky/`                   | médio                      |
| 13  | `og:image` por evento aberto (1200x630, recorte do sinal + título)                             | médio (posts)                                        | médio; ~130 imagens, ~8 MB |
| 14  | CSS inline de `home.html` e `errors.html` em classes                                           | manutenção                                           | baixo                      |
| 15  | Correções de contagem: Fourteen/15, "These five", `/sky/` só do 771, data do `/blind/`         | médio                                                | baixo                      |
| 16  | `/rules/`: tabela única de erros com intervalos; definir "leak"                                | alto para astrônomo                                  | médio                      |

## 4. O que muda em cada arquivo

- `coldcase/site.py`
  - `NAV`: 5 entradas; abas por seção (nova função pequena que desenha a sub-navegação).
  - `page()`: tira as fontes do Google, põe `preload` das fontes locais; `og:image` por página quando houver.
  - `strip()`: devolve `<img src="/strip.svg">` mais o marcador; nova função que escreve `site/strip.svg` uma vez por build.
  - home: ordem nova das seções; barra dividida; tabela dos conjuntos; portas; a Desk desce.
  - `case_page()`: bloco das varreduras (recortes ou o gráfico com rótulos HTML), "What we know" e "Why it is still open" a partir de `why` e das bandeiras, leitores recolhidos, bloco de proveniência.
  - `DESK_JS`: quando a API falha, esconder o contador em vez de mostrar "–".
  - recompressão dos gráficos onde eles são copiados para `site/plots/`, ou recortes por varredura.
- `coldcase/site_templates/site.css`: tokens novos, tipos, sem caixa alta, bloco escuro das varreduras, portas, barra, lista de verificações, cartões de `/open/` no celular.
- `coldcase/site_templates/home.html`: reescrita do topo; estilos inline para classes.
- `coldcase/site_templates/errors.html`, `about.html`, `atlas.html`, `rules.html`: estilos inline para classes; correções de contagem e texto.
- novo `coldcase/site_templates/fonts/` (2 ou 3 woff2, licença OFL junto).
- `tools/publish_site.sh`: clone persistente (por exemplo `.cache/gh-pages`, ignorado pelo git), `rsync --delete --checksum` do `site/` para ele, commit e push; `SITE_SQUASH=1` continua como está.
- o gerador do `og.png` (onde ele é feito hoje) ganha a versão por caso.

## 5. Riscos e o que não pode mudar

- Os números. Nada de arredondar, juntar ou reescrever contagens fora do que os dados dizem. Toda frase nova com número sai de `site_data` no build, não escrita à mão.
- O tom contido. "Open" nunca vira candidato, nem por cor, nem por tamanho. O amarelo do sinal não pode virar a cor de "open".
- Nenhum dado pessoal. O rodapé diz "run by one person", sem nome.
- As URLs. `/e/`, `/c/`, `/s/`, `/t/`, `/b/` e as páginas de lista continuam onde estão; links externos e o paper apontam para elas.
- A Desk depende de `join.txt` e de `/desk/api/`; a caixa muda de lugar, não de comportamento.
- O recorte por varredura depende das posições dos painéis no gráfico; se o gráfico mudar de layout, o recorte quebra. Alternativa mais segura: gerar os recortes junto com o gráfico.
- Recompressão dos gráficos: conferir a legibilidade de casos fracos (S/N perto de 10) antes de trocar todos.
- O clone persistente da publicação não pode virar fonte da verdade: se ele divergir, apagar e refazer; `SITE_SQUASH=1` continua como saída de emergência.
- Esta proposta não toca `site_data/`, `tools/bl_extra.py`, `desk/` nem nada que a outra sessão está editando.

## 6. Plano em commits pequenos

1. Contagens e texto: dividir "explained" na home e em `/rules/`; tirar "9 pass" do destaque; Fourteen/15; "These five"; nota de data no `/blind/`. Só texto e `site.py`.
2. Home: Desk desce para o fim; contador escondido quando a API falha.
3. Faixa do espectro como SVG compartilhado. Conferir que nenhuma página perde o marcador.
4. Fontes locais e `preload`; tirar Google Fonts.
5. Publicação com clone persistente; medir o tempo antes e depois.
6. Gráficos a 800 px q55 (ou o tamanho que o Luiz escolher); conferir 10 casos fracos.
7. Menu de 5 e abas.
8. Tokens, tipos e CSS novos (sem caixa alta, sem mono nos rótulos); estilos inline de `home.html` e `errors.html` para classes.
9. Home nova: sinal real no topo, barra dividida, portas, passos.
10. Página de caso: varreduras fundidas com a tabela, "What we know", "Why it is still open", IA recolhida.
11. Página de caso: bloco de proveniência e JSON por caso.
12. `/open/` em cartões no celular.
13. Céu como SVG ou canvas.
14. `og:image` por evento aberto.
15. `/rules/`: tabela única de erros com intervalos.

Cada passo: build, olhar home, `/open/`, um caso de cada tipo em desktop e celular, publicar só quando o Luiz pedir.

## 7. Decisões que só o Luiz pode tomar

1. Qual sinal vai na capa da home (q00491 é o mais visual; precisa ser um aberto e não pode parecer escolhido para impressionar). Fixo ou trocando?
2. Se "1,150 explained" vira "468 shown to be local, 524 bursts, 158 not found again", e se bursts e não encontrados continuam contando como "closed".
3. O que fazer com o "candidate test": tirar do destaque, renomear, mudar a margem para relativa, rever s3r102.
4. Se a Desk sai do topo da home.
5. Os 5 itens do menu e seus nomes.
6. Quanto perder nos gráficos: 800 px q55 (−62 MB), 660 px (−119 MB) ou recortes por varredura.
7. Se o rodapé diz "run by one person with AI coding agents" na home.
8. Se vale gerar `og:image` por caso (~130 imagens, ~8 MB).

## 8. Decisões do Luiz (15 dez 2026)

1. Capa: q00491 fixo, com legenda dizendo que é um sinal aberto escolhido por ser legível, muito provavelmente interferência, com link para o caso.
2. Números: "1,150 closed: 468 shown to be local, 524 bursts, 158 not found again". Os três continuam contando como fechados.
3. Candidate test: sai do bloco de destaque e vira uma frase com link. Antes de mexer no texto, conferir a alegação de que o TELSTAR 12 estava a 0,003° do pico do s3r102.
4. Desk: desce para depois dos resultados, com texto que deixe claro que é trabalho de pesquisa.
5. Menu: Signals, How we decide, Sky, Help, About; nenhuma URL muda.
6. Gráficos: 800 px, qualidade 55. O gráfico em resolução cheia deixa de estar no site.
7. Rodapé da home: "run by one person with AI coding agents", sem nome.
8. og:image por evento aberto, só os abertos (~130 imagens, ~8 MB).

Conferido o s3r102 (15 dez): a alegação vem dos nossos próprios dados e está certa. `cases/evidence/s3r102/satellites.json`: o feixe estava a 0,06° do cinturão geoestacionário; TELSTAR 12 (ORION 2, NORAD 25949) a 0,003° do eixo, 1 s antes do pico; ECHOSTAR 11, DIRECTV 5 e ECHOSTAR 10 a menos de 1°. A linha (1548,663 MHz) está na faixa de descida móvel por satélite (1525-1559 MHz) e quase não deriva, como um transmissor parado em relação ao chão; o caso já tem dois sinais de interferência (D12 e faixa de satélite) e a página já mostra o satélite como marca. O que falta é o texto: hoje ele conta entre os nove que "passam no teste de candidato" sem dizer, ali, que o telescópio apontava para o cinturão geoestacionário.
