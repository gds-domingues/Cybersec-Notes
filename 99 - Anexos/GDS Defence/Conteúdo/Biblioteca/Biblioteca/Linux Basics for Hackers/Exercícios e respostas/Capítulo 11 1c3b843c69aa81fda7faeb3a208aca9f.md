# Capítulo 11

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