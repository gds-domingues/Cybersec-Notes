---
tipo: referência
notion_id: 1c3b843c69aa816dadb0ebbe76c133f4
fonte_url: https://app.notion.com/p/1c3b843c69aa816dadb0ebbe76c133f4
titulo_original: Capítulo 6
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Linux Basics for Hackers
- Exercícios e respostas
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:46:52.319Z'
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
capitulo: 6
ordem_leitura: 13
---
# 06 - Exercícios e respostas do capítulo 6

[[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Índice - Linux Basics for Hackers|Linux Basics for Hackers]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/06 - Gerenciamento de Processos|Leitura]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/05 - Exercícios e respostas do capítulo 5|← Anterior]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/07 - Exercícios e respostas do capítulo 7|Próximo →]]

Exercícios – Capítulo 6: Gerenciamento de Processos

1. Qual comando lista todos os processos em execução no sistema?
2. Como você pode encerrar um processo com o PID 4567?
3. Qual a função do comando <code>top</code>?
4. Como localizar o PID de um processo específico com <code>ps</code>?
5. O que acontece quando você usa o comando <code>kill -9</code>?
6. Como visualizar apenas os processos do usuário atual?
7. Qual comando exibe os processos em execução com informações detalhadas de CPU e memória?
8. Como alternar entre a exibição de processos em ordem de uso de memória no <code>top</code>?
9. O que o comando <code>pkill</code> faz, e como ele difere de <code>kill</code>?
10. Como enviar um sinal para recomeçar um processo sem terminá-lo?

Respostas dos Exercícios – Capítulo 6

1. O comando é <code>ps aux</code>.
2. Use <code>kill 4567</code>.
3. O <code>top</code> exibe processos em tempo real, mostrando o uso da CPU e memória.
4. Use <code>ps aux | grep nome_do_processo</code>.
5. O <code>kill -9</code> força o encerramento imediato de um processo.
6. O comando é <code>ps ux</code>.
7. Use o comando <code>top</code>.
8. Pressione <code>M</code> enquanto estiver no <code>top</code> para ordenar por uso de memória.
9. O <code>pkill</code> encerra processos com base no nome, enquanto <code>kill</code> usa o PID.
10. Use <code>kill -HUP PID</code>.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa816dadb0ebbe76c133f4)
