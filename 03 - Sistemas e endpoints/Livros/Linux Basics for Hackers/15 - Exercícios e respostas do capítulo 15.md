---
tipo: referência
notion_id: 1c3b843c69aa811aa6e3f3ddfb35ee29
fonte_url: https://app.notion.com/p/1c3b843c69aa811aa6e3f3ddfb35ee29
titulo_original: Capítulo 15
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Linux Basics for Hackers
- Exercícios e respostas
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:46:52.318Z'
tags:
- area/sistemas-e-endpoints
- tipo/referencia
- origem/gds-defence
- tecnologia/linux
- estudo/exercicio-livro
- tema/sistemas-operacionais
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_03
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: exercicio-livro
obra: Linux Basics for Hackers
capitulo: 15
ordem_leitura: 31
---
# 15 - Exercícios e respostas do capítulo 15

[[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Índice - Linux Basics for Hackers|Linux Basics for Hackers]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/15 - Gerenciando o Kernel do Linux e Módulos de Kernel Carregáveis|Leitura]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/14 - Exercícios e respostas do capítulo 14|← Anterior]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/16 - Exercícios e respostas do capítulo 16|Próximo →]]

Exercícios – Capítulo 15: Gerenciando o Kernel do Linux e Módulos de Kernel Carregáveis

1. O que são LKMs e qual é sua função no Linux?
2. Qual comando exibe informações detalhadas sobre a versão do kernel?
3. Como você ajusta os parâmetros do kernel temporariamente com sysctl?
4. Qual arquivo deve ser editado para fazer alterações permanentes no kernel com sysctl?
5. Qual comando lista todos os módulos de kernel carregados no sistema?
6. Como você carrega um módulo de kernel e garante que suas dependências sejam tratadas?
7. Explique a função do comando <code>modinfo</code>.
8. Qual o procedimento para remover um módulo de kernel do sistema?
9. Como verificar se um módulo de kernel foi carregado corretamente após sua inserção?
10. Quais são os riscos de se adicionar um LKM malicioso ao kernel?

Respostas dos Exercícios – Capítulo 15

1. LKMs são módulos que podem ser carregados e descarregados do kernel sem a necessidade de recompilá-lo, permitindo que funcionalidades sejam adicionadas ou removidas dinamicamente.
2. O comando é <code>uname -a</code>.
3. Use o comando <code>sysctl -w</code>.
4. O arquivo a ser editado é <code>/etc/sysctl.conf</code>.
5. O comando é <code>lsmod</code>.
6. Use o comando <code>modprobe nome_do_módulo</code>.
7. O <code>modinfo</code> exibe informações detalhadas sobre um módulo de kernel, como sua versão e dependências.
8. Para remover um módulo, use o comando <code>modprobe -r nome_do_módulo</code>.
9. Use o comando <code>dmesg</code> para verificar se o módulo foi carregado corretamente.
10. Um LKM malicioso pode dar controle total do sistema ao invasor, permitindo manipular processos, ocultar atividades e comprometer a segurança do sistema.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa811aa6e3f3ddfb35ee29)
