---
tipo: referência
notion_id: 1c3b843c69aa81fda7faeb3a208aca9f
fonte_url: https://app.notion.com/p/1c3b843c69aa81fda7faeb3a208aca9f
titulo_original: Capítulo 11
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
- tema/telemetria
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Linux Basics for Hackers/Exercícios e respostas/Capítulo 11 1c3b843c69aa81fda7faeb3a208aca9f.md
cobertura_conteudo: completa
responsavel: gds_area_03
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: exercicio-livro
obra: Linux Basics for Hackers
capitulo: 11
ordem_leitura: 23
---
# 11 - Exercícios e respostas do capítulo 11

[[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Índice - Linux Basics for Hackers|Linux Basics for Hackers]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/11 - Sistema de Logs|Leitura]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/10 - Exercícios e respostas do capítulo 10|← Anterior]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/12 - Exercícios e respostas do capítulo 12|Próximo →]]

### Exercícios – Capítulo 11: O Sistema de Logs

1. Qual comando é utilizado para localizar arquivos relacionados ao rsyslog no sistema?
2. Como abrir o arquivo de configuração do rsyslog para visualização e edição?
3. Explique o formato básico de uma regra de log no rsyslog.
4. Como uma regra de log como `.emerg *` funciona?
5. Qual é o papel do arquivo `/etc/logrotate.conf`?
6. Como verificar onde os logs de eventos críticos do kernel são armazenados?
7. Qual a função do comando `shred` no contexto da destruição de logs?
8. Como você desativaria o daemon de logs em um sistema Kali Linux?
9. O que acontece quando um arquivo de log é rotacionado pelo logrotate?
10. Como você poderia ocultar sua atividade sem remover os logs?

### Respostas dos Exercícios – Capítulo 11

1. O comando é `locate rsyslog`.
2. Use o comando `leafpad /etc/rsyslog.conf`.
3. O formato básico é `facilidade.prioridade ação`, onde "facilidade" refere-se ao programa que gera o log, "prioridade" refere-se ao nível de severidade, e "ação" define onde o log é armazenado.
4. A regra `.emerg *` indica que todos os eventos de prioridade "emerg" (emergência) serão enviados para todos os usuários conectados.
5. O arquivo `/etc/logrotate.conf` define as regras para rotacionar e arquivar logs no sistema.
6. Verifique o arquivo de log com a regra `kern.crit`, normalmente armazenado em `/var/log/kernel`.
7. O `shred` sobrescreve o conteúdo de um arquivo múltiplas vezes, dificultando sua recuperação.
8. O comando é `service rsyslog stop`.
9. Quando um arquivo de log é rotacionado, ele é renomeado (por exemplo, de `auth.log` para `auth.log.1`), e um novo arquivo de log vazio é criado.
10. Para ocultar sua atividade sem remover os logs, você pode desativar temporariamente o sistema de logs, executar suas ações e depois reativar o daemon de logs.
