Modelos locais para os leitores do Cold Case
============================================

Data: 2026-12-10. Estudo feito numa sessão separada, sem mudar código do projeto.

Pergunta
--------

Dá para trocar o Sonnet (API paga) por um modelo rodando nesta máquina, nos
dois pontos onde o Cold Case chama um modelo?

- leitores de casos abertos: coldcase/readers.py, prompts em
  agents/investigator.md e agents/challenger.md, saída JSON, cerca de 13 mil
  tokens por leitura mais a imagem do waterfall;
- a opinião de conteúdo em tools/desk_review.py.

Resposta curta: hoje não. Os dois candidatos que cabem na memória erraram
demais e levam de 2 a 4 minutos por leitura.

Máquina
-------

Apple M4, 24 GB de memória unificada, 10 núcleos.
Ollama já instalado (porta 11434). Modelos presentes: qwen2.5vl:7b (visão),
llama3.1:8b, llama3.2:3b, glm-ocr. Baixado para este teste: gemma3:12b
(visão, cerca de 8 GB). Não há MLX no ambiente do projeto.
Com os jobs do projeto rodando ao mesmo tempo (s3_pilot rodada 4 e o teste
do bl_extra), sobra espaço para um modelo de até uns 12 B quantizado.
Modelos de 27 B ou mais (gemma3:27b, qwen2.5vl:32b) passam de 16 GB e
disputariam memória com esses jobs; não foram baixados.

Candidatos
----------

- qwen2.5vl:7b: o leitor precisa ver o waterfall, então precisa de visão.
  Já estava na máquina.
- gemma3:12b: o maior modelo com visão que cabe com folga ao lado dos jobs.
- llama3.1:8b só texto ficou de fora: sem a imagem ele perde a principal
  evidência, e os dois modelos com visão já falharam no básico.

Teste
-----

Script de rascunho (fora do repositório): local_bench.py. Mesmo pedido que
readers.message monta: prompt do investigador como sistema, imagem
waterfall.png e brief.json como mensagem. Ollama /api/chat com
format json, temperatura 0, num_ctx 16384.

24 casos:

- 9 sinais de teste do céu (read-01, read-02, read-03 da Mesa; gabarito em
  cases/desk_key.json). Certo é não fechar o caso.
- 15 casos da casa já lidos pelo Sonnet (cases/verdicts/), sorteio fixo:
  5 unresolved, 5 not_a_tone, 5 do grupo rfi (rfi_probable, rfi_identified,
  not_recovered).

Medidas: JSON válido, sinais de teste mantidos abertos, mesmo veredito que o
Sonnet, mesmo lado que o Sonnet (fecha ou não fecha), segundos por leitura.

Resultados
----------

                          qwen2.5vl:7b   gemma3:12b

JSON válido 24/24 23/24
Sinais de teste abertos 9/9 5/9
Mesmo veredito (casa) 4/15 4/15
Mesmo lado (casa) 4/15 7/15
Segundos por leitura 131 (89-191) 234 (154-325)

Para comparar: um leitor que respondesse sempre "unresolved" teria 9/9 nos
sinais de teste e 5/15 de mesmo veredito.

Leitura dos números:

- qwen2.5vl:7b responde quase sempre "unresolved". Passa nos sinais de teste
  por isso, não por ler a imagem. Chamou de unresolved todos os 5 not_a_tone
  e os 5 do grupo rfi. Fica abaixo do leitor que sempre diz unresolved.
- gemma3:12b varia mais, mas fechou 4 dos 9 sinais de teste como
  rfi_probable. Esse é o erro que a Mesa existe para pegar: fechar um sinal
  verdadeiro. Também chamou de rfi_probable casos que o Sonnet deixou abertos.
- Os dois são de 4 a 8 vezes mais lentos que a API. Com a máquina ocupada
  pelos jobs, uma noite (cerca de 10 horas) daria umas 150 a 270 leituras.

Ressalvas: amostra pequena (15 casos da casa); o Sonnet é tomado como
referência, não como verdade; não testei o challenger nem a opinião do
desk_review, porque o investigador já falhou.

Recomendação
------------

Manter o Sonnet nos leitores e na opinião do desk_review. Não usar modelo
local para dar veredito que fecha caso.

Uso local que talvez valha a pena, sem veredito: triagem barata antes da API,
por exemplo marcar briefs com JSON quebrado ou imagem vazia. Isso não precisa
de modelo; um teste em Python resolve.

Vale refazer este teste quando aparecer um modelo com visão de até uns 14 B
claramente melhor que o gemma3:12b, ou se a máquina ficar livre para um de
27 B a 32 B (baixar passa de 20 GB; pedir antes). O critério mínimo para
usar: 9/9 sinais de teste abertos e pelo menos 12/15 de mesmo lado.

O que mudaria em readers.py (não implementado)
----------------------------------------------

Se um modelo local passar no critério acima:

- variável de ambiente COLDCASE_BACKEND=anthropic|ollama, padrão anthropic;
  COLDCASE_MODEL continua escolhendo o modelo dentro do backend;
- uma função que manda o mesmo pedido ao Ollama: POST /api/chat, mensagem de
  sistema com o prompt, mensagem do usuário com o texto do brief e a imagem
  em base64 no campo images, format json, temperatura 0, num_ctx 16384,
  num_predict 2500, timeout de pelo menos 10 minutos;
- readers.parse continua igual (o JSON volta como texto);
- o registro de gasto (spend.jsonl) anota backend e modelo, com custo zero e
  os tokens que o Ollama devolve (prompt_eval_count, eval_count);
- uma leitura por vez: o Ollama local não aguenta leitores em paralelo como
  a API;
- o veredito guarda o nome do modelo, como já faz, para separar leituras
  locais das do Sonnet;
- tools/desk_review.py ganharia a mesma escolha de backend para a opinião.

Tentativa com modelos maiores (2026-12-10, manhã)
-------------------------------------------------

Candidatos com visão que cabem em 24 GB, pelas páginas do Ollama:
gemma4:26b (16 GB, MoE, visão), qwen3.5:27b (17 GB, visão),
mistral-small3.2:24b (15 GB, visão). qwen3-vl:30b e qwen2.5vl:32b
passam de 20 GB.

gemma4:26b foi baixado e começou o teste. A primeira leitura levou 109 s e
manteve aberto o sinal de teste. Na segunda, com os jobs s3_pilot e
bl_extra rodando e os apps abertos, a memória livre caiu para 14% e o swap
para 17,7 GB; a leitura travou por mais de 20 minutos. O teste foi parado
para não atrapalhar os jobs. qwen3.5:27b, maior e denso, não foi tentado.

Conclusão: modelos de 15 a 17 GB só dão para testar com a máquina livre
(sem os jobs e com Chrome, Teams e Outlook fechados).

Segunda tentativa, depois da rodada 4 (2026-12-10, 14:18)
---------------------------------------------------------

Com o s3_pilot parado e só o bl_extra (150 MB) e os leitores da API rodando,
gemma4:26b de novo não coube: em 4 minutos, antes de terminar a primeira
leitura, a memória livre caiu para 9% e o teste foi parado pelo vigia.
O que ocupa a memória não são os jobs, e sim os apps abertos (Claude,
Chrome, Teams, Outlook somam perto de 10 GB). Com 24 GB, um modelo de 16 GB
não cabe junto com eles. Não existe versão menor do gemma4:26b no Ollama
(a menor é a de 16 GB). qwen3.5:27b (17 GB) não foi baixado.

Para testar 26 B a 27 B: fechar Chrome, Teams e Outlook durante o teste
(cerca de 1 a 2 horas por modelo). Sem isso, o teto prático nesta máquina
é um modelo de uns 12 GB.

Decisão (2026-12-10): ideia deixada de lado por enquanto. Leitores e opinião seguem no Sonnet.

Nota (2026-12-13): no Ollama local, qwen3.5:27b deu lugar a qwen3.8:27b
(18 GB, 27,8 B, nvfp4, com visão, tools e thinking). A restrição acima continua
valendo: só dá para testar com Chrome, Teams e Outlook fechados.

Nota (2026-12-18): os dois qwen3.8:27b (MLX nvfp4 e q4_K_M) foram removidos.
No teste de 2026-12-17, com o Chrome aberto e o llama3.1:8b carregado, o q4_K_M
gerou 1,1 tok/s com swap e o MLX parou por falta de memória (OOM). Hoje não há
modelo de 27B no Ollama local.

Nota (2026-12-18): comparação de modelos pequenos, com o Chrome fechado, mas com
d10_test.py, Teams e a VM krunkit (8 GB) rodando. Prompt de ~4k tokens, sem thinking:
qwen3.5:9b-q4_K_M 53,6/6,0 tok/s (prefill/decode), gemma4:12b-it-q4_K_M 30,7/6,6,
bonsai-2:27b 15,8/3,6. Os três acertaram horário e extração de cupom para JSON e
erraram uma soma em reais com vírgula decimal. Ficou o qwen3.5:9b; gemma4 e bonsai
foram removidos.
