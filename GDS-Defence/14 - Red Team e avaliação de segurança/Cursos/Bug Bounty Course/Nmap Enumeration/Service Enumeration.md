---
tipo: curso
notion_id: 1c3b843c69aa813fb50cf2718a036ac2
fonte_url: https://app.notion.com/p/1c3b843c69aa813fb50cf2718a036ac2
titulo_original: Service Enumeration
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Nmap Enumeration
- NMAP Notes
tags_originais:
- Enumeration
ultima_edicao_origem: '2025-03-27T17:44:20.096Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Nmap Enumeration/NMAP Notes/Service Enumeration 1c3b843c69aa813fb50cf2718a036ac2.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Bug Bounty Course
modulo: Nmap Enumeration
---
# Service Enumeration

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Nmap Enumeration|Bug Bounty Course]]

Tags: Enumeration
Página: 6

**Detecção de Versão do Serviço**

É essencial para nós determinar o aplicativo e sua versão o mais precisamente possível. Podemos usar essa informação para procurar por vulnerabilidades conhecidas e analisar o código-fonte dessa versão, se a encontrarmos. Um número exato da versão nos permite buscar um exploit mais preciso que se encaixe no serviço e no sistema operacional do nosso alvo.

*Detecção de Versão do Serviço*

Recomenda-se realizar primeiro uma varredura rápida de portas, que nos dá uma visão geral dos portas disponíveis. Isso gera significativamente menos tráfego, o que é vantajoso para nós, pois, caso contrário, podemos ser descobertos e bloqueados pelos mecanismos de segurança. Podemos lidar com isso primeiro e executar uma varredura de portas em segundo plano, que mostra todas as portas abertas (`-p-`). Podemos usar a varredura de versão para analisar portas específicas para serviços e suas versões (`-sV`).

```bash
Gabriel D@htb[/htb]$ sudo nmap 10.129.2.28 -p- -sV
```

```less
Starting Nmap 7.80 ( https://nmap.org ) at 2020-06-15 19:44 CEST
[Space Bar]
Stats: 0:00:03 elapsed; 0 hosts completed (1 up), 1 undergoing SYN Stealth Scan
SYN Stealth Scan Timing: About 3.64% done; ETC: 19:45 (0:00:53 remaining)
Scanning Options	Description
10.129.2.28	Scans the specified target.
-p-	Scans all ports.
-sV	Performs service version detection on specified ports.
```

Outra opção (`--stats-every=5s`) que podemos usar é definir com que frequência o status deve ser mostrado. Aqui podemos especificar o número de segundos (`s`) ou minutos (`m`) após os quais queremos receber o status.

```bash
Gabriel D@htb[/htb]$ sudo nmap 10.129.2.28 -p- -sV --stats-every=5s
```

```less
Starting Nmap 7.80 ( https://nmap.org ) at 2020-06-15 19:46 CEST
Stats: 0:00:05 elapsed; 0 hosts completed (1 up), 1 undergoing SYN Stealth Scan
SYN Stealth Scan Timing: About 13.91% done; ETC: 19:49 (0:00:31 remaining)
Stats: 0:00:10 elapsed; 0 hosts completed (1 up), 1 undergoing SYN Stealth Scan
SYN Stealth Scan Timing: About 39.57% done; ETC: 19:48 (0:00:15 remaining)
Scanning Options	Description
10.129.2.28	Scans the specified target.
-p-	Scans all ports.
-sV	Performs service version detection on specified ports.
--stats-every=5s	Shows the progress of the scan every 5 seconds.
```

Também podemos aumentar o nível de verbosidade (`-v` / `-vv`), que nos mostra as portas abertas diretamente quando o Nmap as detecta.

```bash
Gabriel D@htb[/htb]$ sudo nmap 10.129.2.28 -p- -sV -v
```

```bash
Starting Nmap 7.80 ( https://nmap.org ) at 2020-06-15 20:03 CEST
NSE: Loaded 45 scripts for scanning.
Initiating ARP Ping Scan at 20:03
Scanning 10.129.2.28 [1 port]
Completed ARP Ping Scan at 20:03, 0.03s elapsed (1 total hosts)
Initiating Parallel DNS resolution of 1 host. at 20:03
Completed Parallel DNS resolution of 1 host. at 20:03, 0.02s elapsed
Initiating SYN Stealth Scan at 20:03
Scanning 10.129.2.28 [65535 ports]
Discovered open port 995/tcp on 10.129.2.28
Discovered open port 80/tcp on 10.129.2.28
Discovered open port 993/tcp on 10.129.2.28
Discovered open port 143/tcp on 10.129.2.28
Discovered open port 25/tcp on 10.129.2.28
Discovered open port 110/tcp on 10.129.2.28
Discovered open port 22/tcp on 10.129.2.28
<SNIP>
Scanning Options	Description
10.129.2.28	Scans the specified target.
-p-	Scans all ports.
-sV	Performs service version detection on specified ports.
-v	Increases the verbosity of the scan, which displays more detailed information.
```

**Captura de Banner**

Uma vez concluída a varredura, veremos todas as portas TCP com o serviço correspondente e suas versões que estão ativas no sistema.

```bash
Gabriel D@htb[/htb]$ sudo nmap 10.129.2.28 -p- -sV
```

```less
Starting Nmap 7.80 ( https://nmap.org ) at 2020-06-15 20:00 CEST
Nmap scan report for 10.129.2.28
Host is up (0.013s latency).
Not shown: 65525 closed ports
PORT      STATE    SERVICE      VERSION
22/tcp    open     ssh          OpenSSH 7.6p1 Ubuntu 4ubuntu0.3 (Ubuntu Linux; protocol 2.0)
25/tcp    open     smtp         Postfix smtpd
80/tcp    open     http         Apache httpd 2.4.29 ((Ubuntu))
110/tcp   open     pop3         Dovecot pop3d
139/tcp   filtered netbios-ssn
143/tcp   open     imap         Dovecot imapd (Ubuntu)
445/tcp   filtered microsoft-ds
993/tcp   open     ssl/imap     Dovecot imapd (Ubuntu)
995/tcp   open     ssl/pop3     Dovecot pop3d
MAC Address: DE:AD:00:00:BE:EF (Intel Corporate)
Service Info: Host:  inlane; OS: Linux; CPE: cpe:/o:linux:linux_kernel

Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 91.73 seconds
Scanning Options	Description
10.129.2.28	Scans the specified target.
-p-	Scans all ports.
-sV	Performs service version detection on specified ports.
```

Principalmente, o Nmap verifica os banners das portas escaneadas e os imprime. Se não conseguir identificar versões através dos banners, o Nmap tenta identificá-las através de um sistema de correspondência baseado em assinatura, mas isso aumenta significativamente a duração da varredura. Uma desvantagem dos resultados apresentados pelo Nmap é que a varredura automática pode omitir algumas informações porque às vezes o Nmap não sabe como lidar com elas. Vamos examinar um exemplo disso.

```bash
Gabriel D@htb[/htb]$ sudo nmap 10.129.2.28 -p- -sV -Pn -n --disable-arp-ping --packet-trace
```

```less
Starting Nmap 7.80 ( https://nmap.org ) at 2020-06-16 20:10 CEST
<SNIP>
NSOCK INFO [0.4200s] nsock_trace_handler_callback(): Callback: READ SUCCESS for EID 18 [10.129.2.28:25] (35 bytes): 220 inlane ESMTP Postfix (Ubuntu)..
Service scan match (Probe NULL matched with NULL line 3104): 10.129.2.28:25 is smtp.  Version: |Postfix smtpd|||
NSOCK INFO [0.4200s] nsock_iod_delete(): nsock_iod_delete (IOD #1)
Nmap scan report for 10.129.2.28
Host is up (0.076s latency).

PORT   STATE SERVICE VERSION
25/tcp open  smtp    Postfix smtpd
MAC Address: DE:AD:00:00:BE:EF (Intel Corporate)
Service Info: Host:  inlane

Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 0.47 seconds
Scanning Options	Description
10.129.2.28	Scans the specified target.
-p-	Scans all ports.
-sV	Performs service version detection on specified ports.
-Pn	Disables ICMP Echo requests.
-n	Disables DNS resolution.
--disable-arp-ping	Disables ARP ping.
--packet-trace	Shows all packets sent and received.
```

Se olharmos para os resultados do Nmap, podemos ver o estado da porta, o nome do serviço e o nome do host. No entanto, vamos observar esta linha aqui:

```
NSOCK INFO [0.4200s] nsock_trace_handler_callback(): Callback: READ SUCCESS for EID 18 [10.129.2.28:25] (35 bytes): 220 inlane ESMTP Postfix (Ubuntu)..
```

Então vemos que o servidor SMTP em nosso alvo nos deu mais informações do que o Nmap nos mostrou. Porque aqui, vemos que é a distribuição Linux Ubuntu. Isso acontece porque, após um handshake TCP bem-sucedido, o servidor muitas vezes envia um banner para identificação. Isso serve para informar ao cliente com qual serviço ele está trabalhando. No nível de rede, isso acontece com um flag PSH no cabeçalho TCP. No entanto, pode acontecer que alguns serviços não forneçam imediatamente tais informações. Também é possível remover ou manipular os banners dos serviços correspondentes. Se nos conectarmos manualmente ao servidor SMTP usando `nc`, capturarmos o banner e interceptarmos o tráfego de rede usando `tcpdump`, podemos ver o que o Nmap não nos mostrou.

**Tcpdump**

```bash
Gabriel D@htb[/htb]$ sudo tcpdump -i eth0 host 10.10.14.2 and 10.129.2.28
```

```rust
tcpdump: verbose output suppressed, use -v or -vv for full protocol decode
listening on eth0, link-type EN10MB (Ethernet), capture size 262144 bytes
N
```

**Nc**

```bash
Gabriel D@htb[/htb]$  nc -nv 10.129.2.28 25
```

```css
Connection to 10.129.2.28 port 25 [tcp/*] succeeded!
220 inlane ESMTP Postfix (Ubuntu)
```

**Tcpdump - Intercepted Traffic**

```
Service Enumeration
18:28:07.128564 IP 10.10.14.2.59618 > 10.129.2.28.smtp: Flags [S], seq 1798872233, win 65535, options [mss 1460,nop,wscale 6,nop,nop,TS val 331260178 ecr 0,sackOK,eol], length 0
18:28:07.255151 IP 10.129.2.28.smtp > 10.10.14.2.59618: Flags [S.], seq 1130574379, ack 1798872234, win 65160, options [mss 1460,sackOK,TS val 1800383922 ecr 331260178,nop,wscale 7], length 0
18:28:07.255281 IP 10.10.14.2.59618 > 10.129.2.28.smtp: Flags [.], ack 1, win 2058, options [nop,nop,TS val 331260304 ecr 1800383922], length 0
18:28:07.319306 IP 10.129.2.28.smtp > 10.10.14.2.59618: Flags [P.], seq 1:36, ack 1, win 510, options [nop,nop,TS val 1800383985 ecr 331260304], length 35: SMTP: 220 inlane ESMTP Postfix (Ubuntu)
18:28:07.319426 IP 10.10.14.2.59618 > 10.129.2.28.smtp: Flags [.], ack 36, win 2058, options [nop,nop,TS val 331260368 ecr 1800383985], length 0
```

As três primeiras linhas mostram o handshake TCP.

1. [SYN] 18:28:07.128564 IP 10.10.14.2.59618 > 10.129.2.28.smtp: Flags [S], ...
2. [SYN-ACK] 18:28:07.255151 IP 10.129.2.28.smtp > 10.10.14.2.59618: Flags [S.], ...
3. [ACK] 18:28:07.255281 IP 10.10.14.2.59618 > 10.129.2.28.smtp: Flags [.], ...

Depois disso, o servidor SMTP de destino nos envia um pacote TCP com as flags PSH e ACK, onde PSH indica que o servidor de destino está enviando dados para nós e com ACK informa simultaneamente que todos os dados necessários foram enviados.

1. [PSH-ACK] 18:28:07.319306 IP 10.129.2.28.smtp > 10.10.14.2.59618: Flags [P.], ...
O último pacote TCP que enviamos confirma o recebimento dos dados com um ACK.
2. [ACK] 18:28:07.319426 IP 10.10.14.2.59618 > 10.129.2.28.smtp: Flags [.], ...
