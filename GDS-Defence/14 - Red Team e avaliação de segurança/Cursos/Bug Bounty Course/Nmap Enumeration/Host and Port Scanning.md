---
tipo: curso
notion_id: 1c3b843c69aa819c98ebde7e726c0f64
fonte_url: https://app.notion.com/p/1c3b843c69aa819c98ebde7e726c0f64
titulo_original: Host and Port Scanning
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
ultima_edicao_origem: '2025-03-27T17:44:20.097Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Nmap Enumeration/NMAP Notes/Host and Port Scanning 1c3b843c69aa819c98ebde7e726c0f64.md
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
# Host and Port Scanning

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Nmap Enumeration|Bug Bounty Course]]

Tags: Enumeration
Página: 4

É essencial entender como a ferramenta que utilizamos funciona e como ela executa e processa as diferentes funções. Só entenderemos os resultados se soubermos o que eles significam e como são obtidos. Portanto, vamos analisar de perto e analisar alguns dos métodos de escaneamento.

Após descobrirmos que nosso alvo está vivo, queremos obter uma imagem mais precisa do sistema. As informações que precisamos incluem:

- **Portas abertas e seus serviços**
- **Versões dos serviços**
- **Informações fornecidas pelos serviços**
- **Sistema operacional**

Existem um total de 6 estados diferentes para uma porta escaneada que podemos obter:

| Estado | Descrição |
| --- | --- |
| open | Indica que a conexão com a porta escaneada foi estabelecida. Essas conexões podem ser conexões TCP, datagramas UDP ou associações SCTP. |
| closed | Quando a porta é mostrada como fechada, o protocolo TCP indica que o pacote que recebemos de volta contém uma bandeira RST. Esse método de escaneamento também pode ser usado para determinar se nosso alvo está vivo ou não. |
| filtered | O Nmap não consegue identificar corretamente se a porta escaneada está aberta ou fechada porque ou não há resposta do alvo para a porta, ou recebemos um código de erro do alvo. |
| unfiltered | Este estado de uma porta ocorre apenas durante o escaneamento TCP-ACK e significa que a porta é acessível, mas não pode ser determinado se está aberta ou fechada. |
| open | filtered |
| closed | filtered |

**Descobrindo Portas TCP Abertas**

Por padrão, o Nmap escaneia as 1000 principais portas TCP com o escaneamento SYN (-sS). Este escaneamento SYN é configurado apenas por padrão quando o executamos como root, devido às permissões de soquete necessárias para criar pacotes TCP crus. Caso contrário, o escaneamento TCP (-sT) é executado por padrão. Isso significa que se não definirmos portas e métodos de escaneamento, esses parâmetros são configurados automaticamente. Podemos definir as portas uma a uma (-p 22,25,80,139,445), por intervalo (-p 22-445), pelas principais portas (--top-ports=10) do banco de dados do Nmap que foram definidas como mais frequentes, escaneando todas as portas (-p-) ou definindo um escaneamento rápido de portas, que contém as 100 principais portas (-F).

**Escaneando as 10 Principais Portas TCP**

```bash
Gabriel D@htb[/htb]$ sudo nmap 10.129.2.28 --top-ports=10
```

Iniciando Nmap 7.80 ( [https://nmap.org](https://nmap.org/) ) em 2020-06-15 15:36 CEST
Relatório de escaneamento Nmap para 10.129.2.28
Host está ativo (latência de 0.021s).

| PORT | STATE | SERVICE |
| --- | --- | --- |
| 21/tcp | closed | ftp |
| 22/tcp | open | ssh |
| 23/tcp | closed | telnet |
| 25/tcp | open | smtp |
| 80/tcp | open | http |
| 110/tcp | open | pop3 |
| 139/tcp | filtered | netbios-ssn |
| 443/tcp | closed | https |
| 445/tcp | filtered | microsoft-ds |
| 3389/tcp | closed | ms-wbt-server |

Endereço MAC: DE:AD:00:00:BE

(Intel Corporate)

Nmap concluído: 1 endereço IP (1 host ativo) escaneado em 1.44 segundos

**Opções de Escaneamento**

- **10.129.2.28**: Escaneia o alvo especificado.
- **-top-ports=10**: Escaneia as principais portas especificadas como as mais frequentes.

Nós vemos que apenas escaneamos as 10 principais portas TCP do nosso alvo, e o Nmap exibe seu estado correspondente. Se rastrearmos os pacotes que o Nmap envia, veremos a bandeira RST na porta TCP 21 que nosso alvo nos envia de volta. Para ter uma visão clara do escaneamento SYN, desativamos os pedidos de eco ICMP (-Pn), resolução DNS (-n) e escaneamento de ARP ping (--disable-arp-ping).

**Nmap - Rastreando os Pacotes**

```bash
Gabriel D@htb[/htb]$ sudo nmap 10.129.2.28 -p 21 --packet-trace -Pn -n --disable-arp-ping
```

Iniciando Nmap 7.80 ( [https://nmap.org](https://nmap.org/) ) em 2020-06-15 15:39 CEST
SENT (0.0429s) TCP 10.10.14.2:63090 > 10.129.2.28:21 S ttl=56 id=57322 iplen=44 seq=1699105818 win=1024 <mss 1460>
RCVD (0.0573s) TCP 10.129.2.28:21 > 10.10.14.2:63090 RA ttl=64 id=0 iplen=40 seq=0 win=0
Relatório de escaneamento Nmap para 10.11.1.28
Host está ativo (latência de 0.014s).

| PORT | STATE | SERVICE |
| --- | --- | --- |
| 21/tcp | closed | ftp |

Endereço MAC: DE:AD:00:00:BE

(Intel Corporate)

Nmap concluído: 1 endereço IP (1 host ativo) escaneado em 0.07 segundos

**Opções de Escaneamento**

- **10.129.2.28**: Escaneia o alvo especificado.
- **p 21**: Escaneia apenas a porta especificada.
- **-packet-trace**: Mostra todos os pacotes enviados e recebidos.
- **Pn**: Desativa os pedidos de eco ICMP.
- **n**: Desativa a resolução DNS.
- **-disable-arp-ping**: Desativa o escaneamento de ARP ping.

Podemos ver na linha SENT que nós (10.10.14.2) enviamos um pacote TCP com a bandeira SYN (S) para nosso alvo (10.129.2.28). Na linha RCVD seguinte, podemos ver que o alvo responde com um pacote TCP contendo as bandeiras RST e ACK (RA). As bandeiras RST e ACK são usadas para reconhecer o recebimento do pacote TCP (ACK) e para encerrar a sessão TCP (RST).

**Solicitação**

| Mensagem | Descrição |
| --- | --- |
| SENT (0.0429s) | Indica a operação SENT do Nmap, que envia um pacote para o alvo. |
| TCP | Mostra o protocolo que está sendo usado para interagir com a porta alvo. |
| 10.10.14.2:63090 > | Representa nosso endereço IPv4 e a porta de origem, que será usada pelo Nmap para enviar os pacotes. |
| 10.129.2.28:21 | Mostra o endereço IPv4 do alvo e a porta de destino. |
| S | Bandeira SYN do pacote TCP enviado. |
| ttl=56 id=57322 iplen=44 seq=1699105818 win=1024 mss 1460 | Parâmetros adicionais do cabeçalho TCP. |

**Resposta**

| Mensagem | Descrição |
| --- | --- |
| RCVD (0.0573s) | Indica um pacote recebido do alvo. |
| TCP | Mostra o protocolo que está sendo usado. |
| 10.129.2.28:21 > | Representa o endereço IPv4 do alvo e a porta de origem, que será usada para responder. |
| 10.10.14.2:63090 | Mostra nosso endereço IPv4 e a porta que será respondida. |
| RA | Bandeiras RST e ACK do pacote TCP enviado. |
| ttl=64 id=0 iplen=40 seq=0 win=0 | Parâmetros adicionais do cabeçalho TCP. |

**Conclusão**

O escaneamento SYN do Nmap é uma excelente ferramenta para determinar se uma porta TCP está aberta ou fechada. Neste caso, nossa porta 21 estava fechada, pois recebemos uma bandeira RST do nosso alvo de volta.

More information about port scanning techniques we can find at: [https://nmap.org/book/man-port-scanning-techniques.html](https://nmap.org/book/man-port-scanning-techniques.html)
