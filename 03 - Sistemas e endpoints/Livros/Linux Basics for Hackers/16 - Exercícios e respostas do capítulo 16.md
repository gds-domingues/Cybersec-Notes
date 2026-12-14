---
tipo: referência
notion_id: 1c3b843c69aa815bb83dd6830e632391
fonte_url: https://app.notion.com/p/1c3b843c69aa815bb83dd6830e632391
titulo_original: Capítulo 16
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
capitulo: 16
ordem_leitura: 33
---
# 16 - Exercícios e respostas do capítulo 16

[[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Índice - Linux Basics for Hackers|Linux Basics for Hackers]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/16 - Automatizando Tarefas com Agendamento de Jobs|Leitura]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/15 - Exercícios e respostas do capítulo 15|← Anterior]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/17 - Exercícios e respostas do capítulo 17|Próximo →]]

Exercícios – Capítulo 16: Automatizando Tarefas com Agendamento de Jobs

1. Qual comando exibe e edita o arquivo <b>crontab</b> para agendar tarefas?
2. Como você agenda um script para ser executado todos os domingos à meia-noite?
3. Qual o significado do campo "dia da semana" no arquivo <b>crontab</b>?
4. Qual é o uso do atalho <code>@daily</code> no <b>crontab</b>?
5. Como você agendaria o <b>MySQLscanner</b> para ser executado apenas nos meses de junho, julho e agosto?
6. Qual o comando para adicionar um serviço ao <b>rc.d</b> para execução na inicialização?
7. Como você define um script para ser executado automaticamente a cada reinicialização?
8. Explique o que são os níveis de execução no Linux e como eles afetam o comportamento do sistema.
9. Como você agendaria uma tarefa para ser executada no dia 15 e 30 de cada mês?
10. O que é o daemon <b>cron</b> e qual a sua função?

Respostas dos Exercícios – Capítulo 16

1. Use o comando <code>crontab -e</code>.
2. Adicione a seguinte linha ao arquivo <b>crontab</b>: <code>00 0 * * 0 /caminho/para/o/script.sh</code>.
3. O campo "dia da semana" varia de 0 a 7, onde 0 e 7 representam domingo.
4. O atalho <code>@daily</code> agenda a tarefa para ser executada uma vez por dia, à meia-noite.
5. Use a seguinte linha: <code>00 2 * 6-8 * /usr/share/MySQLsscanner.sh</code>.
6. Use o comando <code>update-rc.d nome_do_serviço defaults</code>.
7. Adicione o atalho <code>@reboot</code> ao <b>crontab</b> para executar na reinicialização.
8. Níveis de execução determinam quais serviços são iniciados. Por exemplo, o nível 1 é modo de usuário único.
9. Adicione a linha <code>00 2 15,30 * * /caminho/para/o/script.sh</code> ao <b>crontab</b>.
10. O <b>cron</b> é um daemon que verifica periodicamente o arquivo <b>crontab</b> e executa tarefas agendadas.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa815bb83dd6830e632391)
