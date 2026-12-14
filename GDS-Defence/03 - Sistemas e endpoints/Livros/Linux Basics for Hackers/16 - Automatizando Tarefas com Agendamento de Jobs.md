---
tipo: referência
notion_id: 1c3b843c69aa8189b78cd4197705d8f7
fonte_url: https://app.notion.com/p/1c3b843c69aa8189b78cd4197705d8f7
titulo_original: Capítulo 16
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Linux Basics for Hackers
- Linux Basics for Hackers
tags_originais:
- Automatizando Tarefas com Agendamento de Jobs
ultima_edicao_origem: '2025-03-27T17:47:12.853Z'
tags:
- area/sistemas-e-endpoints
- tipo/referencia
- origem/gds-defence
- tecnologia/linux
- estudo/capitulo
- tema/sistemas-operacionais
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_03
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
notion_ids_associados:
- 1c3b843c69aa8160821de4f119854eaf
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa8160821de4f119854eaf
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / Linux Basics for Hackers
papel_estudo: capitulo
obra: Linux Basics for Hackers
capitulo: 16
cursos_associados:
- 30 Dias de CyberSec
ordem_leitura: 32
---
# 16 - Automatizando Tarefas com Agendamento de Jobs

[[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Índice - Linux Basics for Hackers|Linux Basics for Hackers]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/16 - Exercícios e respostas do capítulo 16|Prática]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/15 - Gerenciando o Kernel do Linux e Módulos de Kernel Carregáveis|← Anterior]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/17 - Fundamentos de Scripting em Python para Hackers|Próximo →]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

### Capítulo 16: Automatizando Tarefas com Agendamento de Jobs

Administradores de sistemas e hackers muitas vezes precisam agendar tarefas para serem executadas automaticamente em horários específicos. Isso é feito principalmente com o uso de ferramentas como <b>cron</b> e <b>at</b> no Linux. Neste capítulo, abordaremos como agendar jobs (tarefas) para execução automática, seja para manutenção regular de sistemas, backups, ou até varreduras de vulnerabilidades em rede.

### Agendando um Evento ou Tarefa Automática

O daemon <b>cron</b> é uma ferramenta poderosa para agendar a execução regular de tarefas em sistemas Linux. O <b>cron</b> lê o arquivo <b>crontab</b> (cron table), onde os comandos e os horários de execução são definidos. O arquivo <b>crontab</b> tem sete campos:

1. Minuto (0-59)
2. Hora (0-23)
3. Dia do mês (1-31)
4. Mês (1-12)
5. Dia da semana (0-7, onde 0 e 7 representam domingo)
6. Usuário
7. Comando a ser executado

Aqui está um exemplo de entrada no <b>crontab</b>:

```shell
30 2 * * 1-5 root /root/myscanningscript
```

Essa linha configura o cron para executar o script <code>/root/myscanningscript</code> de segunda a sexta-feira às 2h30 da manhã, conforme ilustrado na <b>Figura 16-1</b>.

<b>Figura 16-1</b>: Exemplo de agendamento de tarefas com <b>crontab</b>.

### Agendando uma Tarefa de Backup

Digamos que você deseja fazer backups automáticos de arquivos no meio da noite para evitar impacto na performance do sistema. O ideal seria agendar essa tarefa para, por exemplo, 2h da manhã de domingo. Para isso, adicione a seguinte linha ao arquivo <b>crontab</b>:

```shell
00 2 * * 0 backup /bin/systembackup.sh
```

Isso executará o script de backup todo domingo às 2h da manhã.

### Usando o <b>crontab</b> para Agendar o MySQLscanner

O <b>MySQLscanner</b> é um script que busca sistemas que estejam executando o banco de dados MySQL ao procurar por portas abertas na rede. Para agendar o <b>MySQLscanner</b> para ser executado diariamente às 9h da manhã, adicione a seguinte linha ao <b>crontab</b>:

```shell
00 9 * * * user /usr/share/MySQLsscanner.sh
```

Isso agendará o scanner para ser executado diariamente às 9h da manhã, garantindo que o scanner não interfira nas atividades diárias, conforme mostrado na <b>Figura 16-2</b>.

<b>Figura 16-2</b>: Agendando o MySQLscanner com <b>crontab</b>.

### Atalhos do Crontab

Existem vários atalhos no <b>crontab</b> que podem ser usados para simplificar o agendamento de tarefas. Estes atalhos incluem:

- <b>@yearly</b>: Executa uma vez por ano.
- <b>@monthly</b>: Executa uma vez por mês.
- <b>@weekly</b>: Executa uma vez por semana.
- <b>@daily</b>: Executa uma vez por dia.
- <b>@reboot</b>: Executa a cada reinicialização do sistema.

Se você deseja executar o <b>MySQLscanner</b> toda noite à meia-noite, pode usar o seguinte atalho:

```sql
@midnight user /usr/share/MySQLsscanner.sh
```

### Scripts de Inicialização com <b>rc.d</b>

Sempre que o sistema Linux é inicializado, diversos scripts são executados para configurar o ambiente. Estes scripts são conhecidos como <b>rc scripts</b> e podem ser encontrados em <code>/etc/init.d/</code>. Eles são executados em diferentes níveis de execução (runlevels), como ilustrado na <b>Figura 16-3</b>.

- <b>0</b>: Desliga o sistema
- <b>1</b>: Modo single-user
- <b>2-5</b>: Modo multiusuário
- <b>6</b>: Reinicia o sistema

Você pode adicionar serviços ao script <b>rc.d</b> para serem executados automaticamente na inicialização usando o comando <b>update-rc.d</b>:

```sql
kali > update-rc.d nome_do_serviço defaults
```

Isso garante que o serviço ou script seja iniciado automaticamente na inicialização.

## Propriedades no Notion

- **Capítulo** — 16
- **Exercícios e respostas** — ["https://app.notion.com/p/1c3b843c69aa815bb83dd6830e632391"]
- **Tags** — ["Automatizando Tarefas com Agendamento de Jobs"]

[Original no Notion](https://app.notion.com/p/1c3b843c69aa8189b78cd4197705d8f7)
