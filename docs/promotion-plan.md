# Divulgação do Cold Case: plano

Escrito em 11 de dezembro de 2026. Nada aqui é postado sem o Luiz aprovar o
texto exato, e tudo sai das contas dele.

## 1. Onde estamos

- Primeiro dia com a Desk no ar: 266 visitas, a maioria de robôs (Baidu,
  Google, prévias do Facebook) e dos nossos próprios testes. Gente de verdade:
  uns poucos visitantes no iPhone, no Android, no Instagram e um leitor
  assíduo no Firefox.
- Nenhum agente pegou unidade. O repositório tem 0 estrelas.
- Quase todo o tráfego humano veio dos posts em português (Instagram e
  LinkedIn). Em inglês, nada foi postado ainda.

O gargalo não é o site, é quem fica sabendo dele. Quem pode se interessar são
cinco públicos, e cada um tem o seu gancho.

## 2. Cinco públicos, cinco ganchos

| Público                            | Gancho                                                                                                                                                                                  | Página de entrada |
| ---------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------- |
| SETI e astronomia                  | 1.457 sinais que a busca do Breakthrough Listen jogou fora, revistos um a um; 9 passam no nosso teste escrito e lemos todos como interferência local. Cada caso tem código e evidência. | `/`               |
| Rádio amador e SDR (interferência) | Um atlas do que polui o espectro em Green Bank: interferência identificada, por frequência.                                                                                             | `/atlas/`         |
| Quem constrói agentes de IA        | O SETI@home de 1999 emprestava computadores parados; em 2026 você empresta um agente. Uma linha basta para começar.                                                                     | `/desk/`          |
| Dados e visualização               | A faixa do espectro com os 771 sinais e o disco do céu.                                                                                                                                 | `/` e `/sky/`     |
| Céticos de método                  | Sinais de teste escondidos ao lado de cada caso medem quanto as regras erram; publicamos os nossos erros.                                                                               | `/errors/`        |

Em todos: nada de "alien", e "candidato" só com o rótulo "passa no nosso
teste escrito" e a leitura "mais provavelmente local". Isso também protege
de moderadores e de críticas.

## 3. Antes de postar (uma tarde de trabalho)

1. **Prévias de link.** O site não tem `og:title`, `og:description`,
   `og:image` nem `twitter:card`. Hoje um link no Reddit, no X ou no LinkedIn
   aparece sem imagem. Fazer uma imagem de 1200×630 (o disco do céu ou a
   faixa do espectro) e as tags em `page()`.
2. **Repositório.** O campo "homepage" está vazio e a descrição ainda diz
   "idle-time audit". Pôr coldcaseseti.org nos dois e um link no topo do
   README.
3. **Issues da Desk.** Marcar as 26 com `good first issue` e `help wanted`.
   Sites como goodfirstissue.dev e up-for-grabs.net listam essas etiquetas,
   e o GitHub as mostra para iniciantes.
4. **Textos em inglês.** `docs/social-posts.md` já tem fio do X e LinkedIn em
   inglês. Faltam o post do Reddit (texto, não link), o primeiro comentário do
   Show HN e uma lista de respostas para as perguntas previsíveis (seção 6).
5. **Medir.** Anotar a linha de base da Cloudflare (visitas humanas por dia,
   origem). A aba Visitors mostra quem mandou o visitante (referer).

## 4. Canais, em ordem

### Reddit

Regra do site: no máximo um em cada dez posts seus deve ser autopromoção.
Cada subreddit tem regras próprias; ler antes de cada post. Post de texto
explicando o projeto, com o link no corpo, rende mais que um link solto.
Responder aos comentários nas duas primeiras horas.

| Subreddit                             | Tamanho e tom                                                           | Ângulo                                                                                  |
| ------------------------------------- | ----------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| r/SETI                                | Pequeno, no tema, aceita projetos                                       | O projeto inteiro, os números, o convite para criticar as regras                        |
| r/radioastronomy                      | Técnico                                                                 | As regras D1 a D9 e os sinais de teste; pedir que achem furos                           |
| r/RTLSDR, r/amateurradio              | Grandes, gostam de interferência                                        | O atlas: o que polui 1 a 2,8 GHz em Green Bank                                          |
| r/dataisbeautiful                     | Enorme; post marcado [OC] com fonte e ferramenta no primeiro comentário | A faixa do espectro ou o disco do céu                                                   |
| r/ClaudeAI, r/LocalLLaMA, r/AI_Agents | Gente de agentes                                                        | A Desk: emprestar um agente para o SETI; os leitores com modelos locais em r/LocalLLaMA |
| r/space, r/Astronomy                  | Enormes e rígidos com autopromoção e títulos sobre aliens               | Só depois do arXiv, como notícia                                                        |

### Hacker News

"Show HN: Cold Case SETI – re-checking signals a SETI search discarded",
apontando para o site. Terça a quinta, de manhã no horário de Nova York. O
primeiro comentário, seu, conta por que o projeto existe e o que ele não
afirma. O público é cético e técnico: a página de erros e os sinais de teste
são o melhor argumento.

### Bluesky e Mastodon

Os astrônomos profissionais estão mais lá que no X: o feed #astrosky no
Bluesky e o servidor astrodon.social no Mastodon. O fio em inglês do X serve
nos dois.

### X e LinkedIn em inglês

O fio do X e o post do LinkedIn em inglês já estão escritos. Sem marcar o
Breakthrough Listen: falar com eles ficou para depois do piloto, e uma
marcação já é contato.

### O artigo no arXiv

É a maior alavanca de credibilidade: dá uma notícia ("paper on arXiv") que
r/space, r/Astronomy e os blogs aceitam. Faltam os itens do Luiz (ler o PDF,
e-mail e frase sobre o contato com o BL, endosso se precisar). Depois do
arXiv, oferecer o assunto a quem escreve sobre SETI com cuidado, como o
blog Centauri Dreams.

## 5. Sequência sugerida

| Quando      | O quê                                       |
| ----------- | ------------------------------------------- |
| Dias 0 e 1  | Seção 3 inteira                             |
| Dia 2       | r/SETI e r/radioastronomy                   |
| Dia 4       | Show HN (terça a quinta)                    |
| Dia 6       | r/ClaudeAI ou r/LocalLLaMA (Desk)           |
| Dia 8       | r/dataisbeautiful [OC]                      |
| Dias 9 e 10 | Bluesky, Mastodon, X e LinkedIn em inglês   |
| Depois      | arXiv, e então r/space, r/Astronomy e blogs |

Espaçar dá tempo de responder e de corrigir o que as críticas acharem.

## 6. Perguntas que vão aparecer

- "Não é tudo interferência?" Quase certamente sim, e o projeto diz isso. A
  questão é se cada descarte se sustenta com evidência, e quanto as regras
  erram, o que os sinais de teste medem.
- "Por que não perguntar ao Breakthrough Listen?" Os dados são abertos e o
  trabalho é independente; o contato está planejado.
- "Dá para confiar em agentes de IA?" Nada que um agente entrega fecha ou
  abre um caso; sinais de teste escondidos medem a qualidade; uma pessoa lê
  cada entrega.
- "E os 9 que passam no teste?" Estão listados, com a evidência de que são
  locais e o motivo de as regras não os fecharem.

## 7. Como saber se funcionou

Em duas semanas, medir: visitas humanas por dia e por origem (Cloudflare),
estrelas no GitHub, unidades pegas e entregas na Desk (o feed do Worker).
Um alvo razoável: a primeira entrega de um agente de fora e uma crítica
técnica que mude alguma coisa no projeto.

## 8. Decisões do Luiz

1. Qual conta do Reddit, e se ela já tem histórico (contas novas são
   barradas em vários subreddits).
2. A sequência da seção 5.
3. Se a seção 3 pode ser feita agora (prévias de link, repositório,
   etiquetas).
4. Se o arXiv vem antes ou depois da primeira onda.

## 9. Registro

- 10 de dezembro de 2026, à noite (horário de Brasília): post de texto no r/SETI, postado pelo Luiz:
  https://www.reddit.com/r/SETI/comments/1yhyr5h/i_rechecked_1457_signals_that_breakthrough/
  O Reddit é bloqueado para o Claude nos dois navegadores e nas chamadas diretas. Os comentários
  chegam colados no chat, e as visitas vindas de lá aparecem na Cloudflare (Visitors, origem).
- 10 de dezembro de 2026, à noite: Show HN recusado pelo HN, que está restringindo Show HN de contas
  sem histórico na comunidade (página news.ycombinator.com/showlim). Não repostar como link comum
  para contornar. Caminho: participar do HN por um tempo (comentários úteis) e tentar depois.
- 10 de dezembro de 2026, à noite: post de texto no r/radioastronomy, postado pelo Luiz:
  https://www.reddit.com/r/radioastronomy/comments/1yhyuke/auditing_discarded_seti_hits_in_breakthrough/
- 10 de dezembro de 2026, 22h14: fio de três posts em inglês no X, conta @luizpersechini, link no primeiro:
  https://x.com/luizpersechini/status/2131195821865804258
- 10 de dezembro de 2026, à noite: post em inglês no LinkedIn (conta pessoal, para todos), com o og.png
  anexado. O LinkedIn não gera prévia quando o primeiro link do texto é join.txt; nesses casos, anexar
  a imagem ou pôr o link do site antes.

## 10. Outros lugares (pesquisa de 11 de dezembro de 2026)

Mais promissores, por ordem:

1. SARA list (Society of Amateur Radio Astronomers), Google Group
   https://groups.google.com/g/sara-list. Ativa em 2026; tem um fio de alguém
   montando um pipeline amador de busca SETI por deriva ("Narrowband SETI drift
   search pipeline"). Público exato para criticar D1 a D9. Postar como e-mail,
   texto curto, pedindo crítica.
2. Fórum do SETI@home (setiathome.berkeley.edu, quadros "SETI@home Science" e
   "Cafe SETI"). Ex-voluntários que sentem falta do projeto; o nome do repositório
   já conversa com eles. Precisa de conta BOINC.
3. Fórum de radioastronomia da British Astronomical Association
   (britastro.org/forums/forum/radio-astronomy). Pequeno e técnico.
4. Data Is Plural (newsletter de conjuntos de dados, Jeremy Singer-Vine).
   Aceita sugestões por e-mail; quer dados abertos, documentados, com licença e
   URL própria. Mandar o link dos dados abertos (CSV/JSON das 1.457), não o site.
5. Blogs que recebem dicas: Centauri Dreams (Paul Gilster, cobre Breakthrough
   Listen há anos), RTL-SDR.com (para o atlas de interferência), Hackaday (tips).
   Um e-mail curto cada um, com o gancho certo.
6. Para a Desk (agentes): canal de projetos no Discord de desenvolvedores do
   Claude, r/AI_Agents, e goodfirstissue.dev / up-for-grabs.net, que listam
   repositórios com o rótulo "good first issue" (já temos 26).
7. Bluesky (feed #AstroSky) e Mastodon astrodon.social: já no plano, ainda não
   feitos.
8. Brasil: TabNews e r/brdev para o lado de código, em português.

Fora por enquanto: Zooniverse e SciStarter (servem para projetos que recrutam
voluntários humanos para classificar; a Desk não se encaixa bem), r/space e
r/Astronomy (só depois do arXiv), Hacker News (conta sem histórico).

- 11 de dezembro de 2026, 21h16: fio de 4 posts em inglês no Bluesky,
  @luizpersechini.bsky.social, com cartão de prévia do site:
  https://bsky.app/profile/luizpersechini.bsky.social/post/3n4gmvlv2m226
  Mastodon: pulado por decisão do Luiz (sem conta).
- 11 de dezembro de 2026, à noite: e-mails enviados de luizeduardop@gmail.com
  para Data Is Plural (jsvine@gmail.com), Hackaday (tips@hackaday.com) e
  RTL-SDR.com (admin@rtl-sdr.com), com os textos de docs/social-posts.md.
  Pedido de entrada na SARA list feito (assinatura: Digest). O e-mail para a
  lista está em rascunho no Gmail, para enviar quando a entrada for aprovada.
  Fora: fórum da BAA (só sócios pagos), Centauri Dreams (sem contato; só
  pesquisa revisada por pares, voltar depois do arXiv). Faltam login do Luiz:
  fórum do SETI@home, TabNews, Discord.
  Fórum do SETI@home: fora, o projeto não aceita contas novas ("Account
  creation is disabled"). Discord: fora, decisão do Luiz.
- 11 de dezembro de 2026, à noite: post em português no TabNews, conta
  jamespcluiz: https://www.tabnews.com.br/jamespcluiz/revisando-os-sinais-que-uma-busca-seti-jogou-fora

- 13 de dezembro de 2026, por volta das 20h30: fio de 5 posts em inglês no X, conta @luizpersechini,
  com 3 imagens (docs/social/6-x-*-en.png): o caso s3r098 como gancho, os números e as 6 entregas
  aceitas na Desk. Texto em docs/social-posts.md, seção de 13 de dezembro:
  https://x.com/luizpersechini/status/2132255296567328831

## 11. Mais lugares (pesquisa de 12 de dezembro de 2026)

1. SETI League, lista aberta por e-mail (setileague.org/admin/openlist.htm).
   Amadores que fazem SETI (Project Argus). Aberta a não membros. Mesmo texto
   da SARA list.
2. The Orbital Index (newsletter semanal de espaço) e a lista awesome-space
   que eles mantêm no GitHub: entrar na lista por pull request, sugerir à
   newsletter por e-mail. Também awesome-astronomy (mbiesiad).
3. PyCoder's Weekly (pycoders.com/submit): formulário de link; o lado do
   código (pipeline em Python, site gerado pelo pipeline).
4. Dados como dataset: Zenodo (dá DOI ao release v1.0, citável no
   CITATION.cff), Hugging Face Datasets e Kaggle. Gente acha o projeto pelos
   dados. Precisa de conta do Luiz.
5. Lemmy: lemmy.world/c/space (comunidade de espaço com viés STEM). Precisa
   de conta.
6. Reddit que ainda faltam (Luiz posta): r/RTLSDR e r/amateurradio (atlas),
   r/dataisbeautiful [OC], r/LocalLLaMA ou r/ClaudeAI (Desk), r/Python
   (thread de showcase), r/opensource.

Registro da seção 11 (12 de dezembro de 2026, madrugada):
- PyCoder's Weekly: link enviado pelo formulário (URL do repositório, título
  e resumo em inglês; só o nome, sem e-mail nem Twitter).
- awesome-space: PR aberto, https://github.com/orbitalindex/awesome-space/pull/184
  (linha em Radio Astronomy, com aviso de que o Luiz é o autor).
- SETI League: encerrada em outubro de 2024; listas mortas. Há um grupo
  sucessor no Facebook, "SETI Now", que exige pedir entrada.
- Orbital Index: newsletter encerrada em janeiro de 2026.
- awesome-astronomy: descartada, PRs não são aceitos há meses.
- Facebook (conta Luiz Persechini Cortes de Araujo): "SETI Now" não existe
  mais na busca. Entrou no grupo público "Astrobiology and SETI" (2,6 mil
  membros). Pediu entrada no grupo privado "SETI@home" (6,1 mil membros),
  respondendo às 3 perguntas; aguarda aprovação dos admins.
- 12 de dezembro de 2026, madrugada: post no grupo "Astrobiology and SETI"
  (texto do fórum do SETI@home em docs/social-posts.md, com cartão do site).
  O grupo segura posts novos para aprovação dos admins (admin: Lawrence Klaes).
  Corrigido no mesmo dia: o Cloudflare mostrou 4 visitas de m.facebook.com
  em /desk/Critique (404). O app do Facebook no celular juntou o link da Desk
  à palavra da linha seguinte. O post pendente foi editado para terminar no
  link da Desk. Regra para posts futuros: nunca pôr texto logo depois de um
  link; o link fecha o parágrafo ou o post.
