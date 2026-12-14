---
tipo: curso
notion_id: 1c3b843c69aa81908ccde5fc16dd72ed
fonte_url: https://app.notion.com/p/1c3b843c69aa81908ccde5fc16dd72ed
titulo_original: Firewall and IDS/IPS Evasion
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
- Bypass Security Measures
ultima_edicao_origem: '2025-03-27T17:44:20.095Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/segmentacao-e-roteamento
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Nmap Enumeration/NMAP Notes/Firewall and IDS IPS Evasion 1c3b843c69aa81908ccde5fc16dd72ed.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 02 - Redes e telecomunicações
papel_estudo: aula
curso: Bug Bounty Course
modulo: Nmap Enumeration
areas_relacionadas:
- area/redes-e-telecomunicacoes
---
# Firewall and IDS IPS Evasion

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Nmap Enumeration|Bug Bounty Course]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

Tags: Bypass Security Measures
Página: 9

**Nmap oferece diversas maneiras de contornar regras de firewalls e IDS/IPS. Esses métodos incluem a fragmentação de pacotes, o uso de iscas, entre outros que discutiremos nesta seção.**

**Firewalls**

Um firewall é uma medida de segurança contra tentativas não autorizadas de conexão de redes externas. Cada sistema de segurança de firewall é baseado em um componente de software que monitora o tráfego de rede entre o firewall e as conexões de dados entrantes, decidindo como lidar com a conexão baseado nas regras estabelecidas. Ele verifica se pacotes individuais de rede são permitidos, ignorados ou bloqueados. Esse mecanismo é projetado para evitar conexões indesejadas que poderiam ser potencialmente perigosas.

**IDS/IPS**

Assim como o firewall, o sistema de detecção de intrusão (IDS) e o sistema de prevenção de intrusão (IPS) também são componentes baseados em software. O IDS examina a rede em busca de ataques potenciais, analisa-os e relata qualquer ataque detectado. O IPS complementa o IDS ao tomar medidas defensivas específicas se um ataque potencial for detectado. A análise desses ataques é baseada em correspondência de padrões e assinaturas. Se padrões específicos forem detectados, como uma varredura de detecção de serviço, o IPS pode impedir as tentativas pendentes de conexão.

**Determinar Firewalls e Suas Regras**

Já sabemos que quando uma porta é mostrada como filtrada, pode haver várias razões. Na maioria dos casos, firewalls têm regras específicas para lidar com conexões específicas. Os pacotes podem ser ou descartados ou rejeitados. Pacotes descartados são ignorados, e nenhum resposta é retornada pelo host.

Isso é diferente para pacotes rejeitados que são retornados com uma bandeira RST. Esses pacotes contêm diferentes tipos de códigos de erro ICMP ou não contêm nada.

Tais erros podem ser:

- *Net Unreachable*
- *Net Prohibited*
- *Host Unreachable*
- *Host Prohibited*
- *Port Unreachable*
- *Proto Unreachable*

O método de varredura TCP ACK do Nmap (-sA) é muito mais difícil de filtrar para firewalls e sistemas IDS/IPS do que varreduras regulares SYN (-sS) ou varreduras Connect (sT) porque ele envia apenas um pacote TCP com a bandeira ACK. Quando uma porta está fechada ou aberta, o host deve responder com uma bandeira RST. Ao contrário das conexões de saída, todas as tentativas de conexão (com a bandeira SYN) de redes externas são geralmente bloqueadas por firewalls. No entanto, os pacotes com a bandeira ACK frequentemente passam pelo firewall porque ele não pode determinar se a conexão foi primeiro estabelecida a partir da rede externa ou da rede interna.

Se observarmos essas varreduras, veremos como os resultados diferem.

**SYN-Scan**

```bash
Gabriel D@htb[/htb]$ sudo nmap 10.129.2.28 -p 21,22,25 -sS -Pn -n --disable-arp-ping --packet-trace
```

```
Starting Nmap 7.80 ( https://nmap.org ) at 2020-06-21 14:56 CEST
SENT (0.0278s) TCP 10.10.14.2:57347 > 10.129.2.28:22 S ttl=53 id=22412 iplen=44  seq=4092255222 win=1024 <mss 1460>
SENT (0.0278s) TCP 10.10.14.2:57347 > 10.129.2.28:25 S ttl=50 id=62291 iplen=44  seq=4092255222 win=1024 <mss 1460>
SENT (0.0278s) TCP 10.10.14.2:57347 > 10.129.2.28:21 S ttl=58 id=38696 iplen=44  seq=4092255222 win=1024 <mss 1460>
RCVD (0.0329s) ICMP [10.129.2.28 > 10.10.14.2 Port 21 unreachable (type=3/code=3) ] IP [ttl=64 id=40884 iplen=72 ]
RCVD (0.0341s) TCP 10.129.2.28:22 > 10.10.14.2:57347 SA ttl=64 id=0 iplen=44  seq=1153454414 win=64240 <mss 1460>
RCVD (1.0386s) TCP 10.129.2.28:22 > 10.10.14.2:57347 SA ttl=64 id=0 iplen=44  seq=1153454414 win=64240 <mss 1460>
SENT (1.1366s) TCP 10.10.14.2:57348 > 10.129.2.28:25 S ttl=44 id=6796 iplen=44  seq=4092320759 win=1024 <mss 1460>
```

```
Nmap scan report for 10.129.2.28
Host is up (0.0053s latency).

PORT   STATE    SERVICE
21/tcp filtered ftp
22/tcp open     ssh
25/tcp filtered smtp
MAC Address: DE:AD:00:00:BE:EF (Intel Corporate)

Nmap done: 1 IP address (1 host up) scanned in 0.07 seconds
```

**ACK-Scan**

```bash
Gabriel D@htb[/htb]$ sudo nmap 10.129.2.28 -p 21,22,25 -sA -Pn -n --disable-arp-ping --packet-trace
```

```
Starting Nmap 7.80 ( https://nmap.org ) at 2020-06-21 14:57 CEST
SENT (0.0422s) TCP 10.10.14.2:49343 > 10.129.2.28:21 A ttl=49 id=12381 iplen=40  seq=0 win=1024
SENT (0.0423s) TCP 10.10.14.2:49343 > 10.129.2.28:22 A ttl=41 id=5146 iplen=40  seq=0 win=1024
SENT (0.0423s) TCP 10.10.14.2:49343 > 10.129.2.28:25 A ttl=49 id=5800 iplen=40  seq=0 win=1024
RCVD (0.1252s) ICMP [10.129.2.28 > 10.10.14.2 Port 21 unreachable (type=3/code=3) ] IP [ttl=64 id=55628 iplen=68 ]
RCVD (0.1268s) TCP 10.129.2.28:22 > 10.10.14.2:49343 R ttl=64 id=0 iplen=40  seq=1660784500 win=0
SENT (1.3837s) TCP 10.10.14.2:49344 > 10.129.2.28:25 A ttl=59 id=21915 iplen=40  seq=0 win=1024
```

```
Nmap scan report for 10.129.2.28
Host is up (0.083s latency).

PORT   STATE      SERVICE
21/tcp filtered   ftp
22/tcp unfiltered ssh
25/tcp filtered   smtp
MAC Address: DE:AD:00:00:BE:EF (Intel Corporate)

Nmap done: 1 IP address (1 host up) scanned in 0.15 seconds
```

**Opções de Varredura Descrição**

- **10.129.2.28**: Varre o alvo especificado.
- **p 21,22,25**: Varre apenas as portas especificadas.
- **sS**: Realiza varredura SYN nas portas especificadas.
- **sA**: Realiza varredura ACK nas portas especificadas.
- **Pn**: Desabilita solicitações de eco ICMP.
- **n**: Desabilita resolução DNS.
- **-disable-arp-ping**: Desabilita ping ARP.
- **-packet-trace**: Mostra todos os pacotes enviados e recebidos.

Por favor, preste atenção nos pacotes RCVD e suas bandeiras definidas que recebemos do nosso alvo. Com a varredura SYN (-sS), nosso alvo tenta estabelecer a conexão a dois segmentos de pacotes,
