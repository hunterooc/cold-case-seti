# Regras do projeto

- Jobs longos de CPU com pool de processos (`tools/fast_controls.py`, remeasure, follow_dry, `tools/bl_extra.py run`) rodam com `taskpolicy -b` desde o início, salvo pedido do Luiz. Ao parar um job, encerrar a árvore inteira (`pkill -P <pid>` nos workers, depois o pai) e procurar órfãos com `ps -ax -o pid,ppid,command | rg multiprocessing` (ppid 1). Detalhes na memória `mac-background-jobs`.
- Posts do Cold Case abrem com gancho e história e explicam o projeto antes de pedir algo. Tom sensacionalista, mas nunca afirmar sinal alienígena. Nunca publicar sem o Luiz aprovar o texto exato, e conferir o @ da conta antes de digitar. Detalhes na memória `social-posts-style`.
