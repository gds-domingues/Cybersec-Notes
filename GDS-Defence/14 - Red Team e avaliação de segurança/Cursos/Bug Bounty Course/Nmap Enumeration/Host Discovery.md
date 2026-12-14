---
tipo: curso
notion_id: 1c3b843c69aa81d4932dfa948c6ceef3
fonte_url: https://app.notion.com/p/1c3b843c69aa81d4932dfa948c6ceef3
titulo_original: Host Discovery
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Nmap Enumeration/NMAP Notes/Host Discovery 1c3b843c69aa81d4932dfa948c6ceef3.md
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
# Host Discovery

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Nmap Enumeration|Bug Bounty Course]]

Tags: Enumeration
Página: 3

Quando precisamos realizar um teste de penetração interno para toda a rede de uma empresa, por exemplo, o primeiro passo é obter uma visão geral dos sistemas online com os quais podemos trabalhar. Para descobrir ativamente tais sistemas na rede, podemos utilizar várias opções de descoberta de host do Nmap. Existem muitas opções que o Nmap oferece para determinar se nosso alvo está ativo ou não. O método mais eficaz de descoberta de host é usar solicitações de eco ICMP, nas quais iremos nos aprofundar.

É sempre recomendável armazenar cada varredura individualmente. Isso pode ser usado posteriormente para comparação, documentação e relatórios. Afinal, diferentes ferramentas podem produzir resultados diferentes. Portanto, pode ser benéfico distinguir quais ferramentas produzem quais resultados.

```bash
# Varredura de Intervalo de Rede
# Descoberta de Host
Gabriel D@htb[/htb]$ sudo nmap 10.129.2.0/24 -sn -oA tnet | grep for | cut -d" " -f5

10.129.2.4
10.129.2.10
10.129.2.11
10.129.2.18
10.129.2.19
10.129.2.20
10.129.2.28
```

```
# Opções de Varredura    Descrição
10.129.2.0/24            Faixa de rede alvo.
-sn                      Desativa a varredura de portas.
-oA tnet                 Armazena os resultados em todos os formatos começando pelo nome 'tnet'.
```

Este método de varredura funciona apenas se os firewalls dos hosts permitirem. Caso contrário, podemos usar outras técnicas de varredura para descobrir se os hosts estão ativos ou não. Vamos examinar mais de perto essas técnicas em "Evasão de Firewall e IDS".

```bash
# Varredura de Lista de IPs
# Descoberta de Host
Gabriel D@htb[/htb]$ cat hosts.lst

10.129.2.4
10.129.2.10
10.129.2.11
10.129.2.18
10.129.2.19
10.129.2.20
10.129.2.28
```

```bash
# Se usarmos a mesma técnica de varredura na lista pré-definida, o comando será assim:
# Descoberta de Host
Gabriel D@htb[/htb]$ sudo nmap -sn -oA tnet -iL hosts.lst | grep for | cut -d" " -f5

10.129.2.18
10.129.2.19
10.129.2.20
```

```
# Opções de Varredura    Descrição
-sn                      Desativa a varredura de portas.
-oA tnet                 Armazena os resultados em todos os formatos começando pelo nome 'tnet'.
-iL                      Realiza varreduras definidas contra alvos na lista 'hosts.lst'.
```

Neste exemplo, vemos que apenas 3 dos 7 hosts estão ativos. Lembre-se, isso pode significar que os outros hosts ignoram as solicitações padrão de eco ICMP devido às suas configurações de firewall. Como o Nmap não recebe resposta, marca esses hosts como inativos.

```bash
# Varredura de Múltiplos IPs
# Descoberta de Host
Gabriel D@htb[/htb]$ sudo nmap -sn -oA tnet 10.129.2.18 10.129.2.19 10.129.2.20 | grep for | cut -d" " -f5

10.129.2.18
10.129.2.19
10.129.2.20
```

```bash
# Se esses endereços IP estiverem próximos uns dos outros, também podemos definir o intervalo no respectivo octeto.
# Descoberta de Host
Gabriel D@htb[/htb]$ sudo nmap -sn -oA tnet 10.129.2.18-20 | grep for | cut -d" " -f5

10.129.2.18
10.129.2.19
10.129.2.20
```

```bash
# Varredura de IP Único
# Descoberta de Host
Gabriel D@htb[/htb]$ sudo nmap 10.129.2.18 -sn -oA host

Iniciando Nmap 7.80 ( https://nmap.org ) em 2020-06-14 23:59 CEST
Relatório de varredura Nmap para 10.129.2.18
Host está ativo (latência 0.087s).
Endereço MAC: DE:AD:00:00:BE:EF
Varredura Nmap concluída: 1 endereço IP (1 host ativo) varrido em 0.11 segundos
```

```
# Opções de Varredura    Descrição
10.129.2.18              Realiza varreduras definidas contra o alvo.
-sn                      Desativa a varredura de portas.
-oA host                 Armazena os resultados em todos os formatos começando pelo nome 'host'.
```

Se desativarmos a varredura de portas (-sn), o Nmap automaticamente realizará uma varredura de ping com solicitações de eco ICMP (-PE). Assim que essa solicitação for enviada, geralmente esperamos uma resposta ICMP se o host pingado estiver vivo. O fato mais interessante é que nossas varreduras anteriores não fizeram isso porque antes que o Nmap pudesse enviar uma solicitação de eco ICMP, ele enviaria um ping ARP resultando em uma resposta ARP. Podemos confirmar isso com a opção "--packet-trace". Para garantir que as solicitações de eco ICMP sejam enviadas, também definimos a opção (-PE) para isso.

```bash
# Descoberta de Host
Gabriel D@htb[/htb]$ sudo nmap 10.129.2.18 -sn -oA host -PE --packet-trace

Iniciando Nmap 7.80 ( https://nmap.org ) em 2020-06-15 00:08 CEST
ENVIADO (0.0074s) ARP quem-tem 10.129.2.18 diga 10.10.14.2
RCVD (0.0309s) ARP resposta 10.129.2.18 está em DE:AD:00:00:BE:EF
Relatório de varredura Nmap para 10.129.2.18
Host está ativo (latência 0.023s).
Endereço MAC: DE:AD:00:00:BE:EF
Varredura Nmap concluída: 1 endereço IP (1 host ativo) varrido em 0.05 segundos
```

```
# Opções de Varredura    Descrição
10.129.2.18              Realiza varreduras definidas contra o alvo.
-sn                      Desativa a varredura de portas.
-oA host                 Armazena os resultados em todos os formatos começando pelo nome 'host'.
-PE                      Realiza a varredura de ping usando 'solicitações de eco ICMP' contra o alvo.
--packet-trace           Mostra todos os pacotes enviados e recebidos.
```

Outra maneira de determinar por que o Nmap marcou nosso alvo como "ativo" é com a opção "--reason".

```bash
# Descoberta de Host
Gabriel D@htb[/htb]$ sudo nmap 10.129.2.18 -sn -oA host -PE --reason

Iniciando Nmap 7.80 ( https://nmap.org ) em 2020-06-15 00:10 CEST
ENVIADO (0.0074s) ARP quem-tem 10.129.2.18 diga 10.10.14.2
RCVD (0.0309s) ARP resposta 10.129.2.18 está em DE:AD:00:00:BE:EF
Relatório de varredura Nmap para 10.129.2.18
Host está ativo, recebeu resposta ARP (latência 0.028s).
Endereço MAC: DE:AD:00:00:BE:EF
Varredura Nmap concluída: 1 endereço IP (1 host ativo) varrido em 0.03 segundos
```
