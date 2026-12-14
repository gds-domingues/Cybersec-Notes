---
tipo: referência
notion_id: 1c3b843c69aa81c1afdeca8410ac3bd1
fonte_url: https://app.notion.com/p/1c3b843c69aa81c1afdeca8410ac3bd1
titulo_original: Capítulo 11
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Linux Basics for Hackers
- Linux Basics for Hackers
tags_originais:
- Sistema de Logs
ultima_edicao_origem: '2025-03-27T17:47:12.852Z'
tags:
- area/sistemas-e-endpoints
- tipo/referencia
- origem/gds-defence
- tecnologia/linux
- tema/telemetria
- estudo/capitulo
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Linux Basics for Hackers/Linux Basics for Hackers/Capítulo 11 1c3b843c69aa81c1afdeca8410ac3bd1.md
cobertura_conteudo: completa
responsavel: gds_area_03
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
notion_ids_associados:
- 1c3b843c69aa81889bc0e3c0942b31ff
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa81889bc0e3c0942b31ff
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / Linux Basics for Hackers
papel_estudo: capitulo
obra: Linux Basics for Hackers
capitulo: 11
cursos_associados:
- 30 Dias de CyberSec
ordem_leitura: 22
---
# 11 - Sistema de Logs

[[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/00 - Índice - Linux Basics for Hackers|Linux Basics for Hackers]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/11 - Exercícios e respostas do capítulo 11|Prática]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/10 - Gerenciamento de Sistemas de Arquivos e Dispositivos de Armazenamento|← Anterior]]  ·  [[03 - Sistemas e endpoints/Livros/Linux Basics for Hackers/12 - Usando e Abusando de Serviços|Próximo →]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

Tags: Sistema de Logs
Capítulo: 11

### Capítulo 11: O Sistema de Logs

Os logs em sistemas Linux são registros de eventos que ocorrem no sistema operacional e nas aplicações. Esses arquivos são fundamentais tanto para administradores quanto para hackers, pois podem fornecer evidências de ataques ou falhas de segurança. Como um hacker ou um administrador de sistemas, é crucial entender como funcionam os logs, onde estão localizados e como manipulá-los.

### O Daemon de Logs rsyslog

No Linux, o processo de log é geralmente gerenciado por um daemon chamado `syslogd`, ou uma de suas variantes, como o **rsyslog** ou **syslog-ng**. O Kali Linux, que é baseado no Debian, utiliza por padrão o rsyslog para registrar eventos do sistema.

Para inspecionar todos os arquivos relacionados ao rsyslog no seu sistema, execute o comando:

```
kali > locate rsyslog
```

A saída mostrará arquivos como `/etc/rsyslog.conf`, que é o principal arquivo de configuração do rsyslog, conforme visto na **Figura 11-1**.

**Figura 11-1**: Listando arquivos do rsyslog.

### O Arquivo de Configuração do rsyslog

A configuração do rsyslog é feita por meio de um arquivo de texto simples, localizado em `/etc/rsyslog.conf`. Abra este arquivo para visualizá-lo:

```bash
kali > leafpad /etc/rsyslog.conf
```

O arquivo de configuração contém instruções sobre como o sistema deve registrar eventos, como mostrado no **Listing 11-1**.

**Listing 11-1**: O arquivo de configuração `/etc/rsyslog.conf`.

### Regras de Log do rsyslog

As regras de log no rsyslog determinam que tipo de informações são registradas, que programas têm suas mensagens registradas, e onde os logs são armazenados. Cada regra de log segue o formato básico:

```css
facilidade.prioridade           ação
```

Aqui estão alguns exemplos de regras de log no arquivo de configuração:

```jsx
mail.* /var/log/mail
kern.crit /var/log/kernel
*.emerg *
```

O significado de cada parte é o seguinte:

- **facilidade**: Refere-se ao programa ou serviço que está gerando os logs, como o kernel ou o sistema de e-mail.
- **prioridade**: Define o nível de severidade das mensagens que serão registradas.
- **ação**: Determina onde as mensagens serão armazenadas.

Veja na **Figura 11-2** como essas regras são organizadas no arquivo de configuração.

**Figura 11-2**: Regras de log no arquivo `/etc/rsyslog.conf`.

### Rotacionando Logs com logrotate

Com o tempo, os arquivos de log podem ocupar muito espaço em disco. Para evitar isso, o Linux usa uma ferramenta chamada **logrotate**, que automaticamente arquiva e remove logs antigos. O comportamento do logrotate pode ser configurado no arquivo `/etc/logrotate.conf`.

```bash
kali > leafpad /etc/logrotate.conf
```

Neste arquivo, você pode definir a frequência com que os logs são rotacionados e por quanto tempo os backups são mantidos, como mostrado no **Listing 11-3**.

**Listing 11-3**: Arquivo de configuração do logrotate.

### Removendo Evidências

Como hacker, é importante saber como remover evidências de suas atividades em sistemas comprometidos. Uma maneira segura de fazer isso é usar o comando **shred** para destruir arquivos de log de forma irreversível. O comando `shred` sobrescreve o conteúdo do arquivo várias vezes, tornando sua recuperação quase impossível:

```bash
kali > shred -f -n 10 /var/log/auth.log.*
```

Este comando sobrescreve o arquivo `auth.log` e outros arquivos de log rotacionados, como `auth.log.1`, `auth.log.2`, etc., 10 vezes, conforme ilustrado na **Figura 11-3**.

**Figura 11-3**: Arquivo de log destruído com o comando `shred`.

### Desabilitando o Sistema de Logs

Outra técnica para cobrir suas trilhas em um sistema é desabilitar completamente o daemon de logs. Isso impede o sistema de registrar qualquer atividade. No Kali Linux, o daemon de logs pode ser desativado com o seguinte comando:

```arduino
kali > service rsyslog stop
```

Isso desativa o registro de logs até que o daemon seja reiniciado.
