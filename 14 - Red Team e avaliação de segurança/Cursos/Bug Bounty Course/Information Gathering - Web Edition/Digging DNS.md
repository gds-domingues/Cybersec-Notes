---
tipo: curso
notion_id: 1c3b843c69aa8171a62cd278e3c8f8d1
fonte_url: https://app.notion.com/p/1c3b843c69aa8171a62cd278e3c8f8d1
titulo_original: Digging DNS
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Information Gathering - Web Edition
- Info Gathering Notes
tags_originais:
- DNS
ultima_edicao_origem: '2025-03-27T17:41:51.995Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/protocolos-de-rede
- tecnologia/dns
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Information Gathering - Web Edition/Info Gathering Notes/Digging DNS 1c3b843c69aa8171a62cd278e3c8f8d1.md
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
modulo: Information Gathering - Web Edition
areas_relacionadas:
- area/redes-e-telecomunicacoes
---
# Digging DNS

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Information Gathering - Web Edition|Bug Bounty Course]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

Tags: DNS
Página: 5

### Ferramentas DNS

O reconhecimento DNS envolve o uso de ferramentas especializadas projetadas para consultar servidores DNS e extrair informações valiosas. Aqui estão algumas das ferramentas mais populares e versáteis no arsenal dos profissionais de reconhecimento web:

| Ferramenta | Principais Características | Casos de Uso |
| --- | --- | --- |
| dig | Ferramenta versátil de consulta DNS que suporta vários tipos de consultas (A, MX, NS, TXT, etc.) e saída detalhada. | Consultas DNS manuais, transferências de zona (se permitidas), solução de problemas DNS e análise detalhada de registros DNS. |
| nslookup | Ferramenta simples de consulta DNS, principalmente para registros A, AAAA e MX. | Consultas básicas de DNS, verificações rápidas de resolução de domínio e registros de servidor de correio. |
| host | Ferramenta simplificada de consulta DNS com saída concisa. | Verificações rápidas de registros A, AAAA e MX. |
| dnsenum | Ferramenta automatizada de enumeração DNS, ataques de dicionário, força bruta, transferências de zona (se permitidas). | Descoberta de subdomínios e coleta eficiente de informações DNS. |
| fierce | Ferramenta de reconhecimento DNS e enumeração de subdomínios com pesquisa recursiva e detecção de wildcards. | Interface amigável para reconhecimento DNS, identificação de subdomínios e potenciais alvos. |
| dnsrecon | Combina múltiplas técnicas de reconhecimento DNS e suporta vários formatos de saída. | Enumeração abrangente de DNS, identificação de subdomínios e coleta de registros DNS para análises adicionais. |
| theHarvester | Ferramenta OSINT que coleta informações de várias fontes, incluindo registros DNS (endereços de e-mail). | Coleta de endereços de e-mail, informações de funcionários e outros dados associados a um domínio de várias fontes. |
| Serviços de Consulta DNS Online | Interfaces amigáveis para realizar consultas DNS. | Consultas rápidas e fáceis de DNS, conveniente quando ferramentas de linha de comando não estão disponíveis, verificação de disponibilidade de domínio ou informações básicas. |

### O Comando dig

O comando dig (Domain Information Groper) é uma ferramenta versátil e poderosa para consultar servidores DNS e recuperar vários tipos de registros DNS. Sua flexibilidade, saída detalhada e personalizável o tornam uma escolha popular.

### Comandos Comuns do dig

| Comando | Descrição |
| --- | --- |
| `dig domain.com` | Realiza uma consulta padrão de registro A para o domínio. |
| `dig domain.com A` | Recupera o endereço IPv4 (registro A) associado ao domínio. |
| `dig domain.com AAAA` | Recupera o endereço IPv6 (registro AAAA) associado ao domínio. |
| `dig domain.com MX` | Encontra os servidores de correio (registros MX) responsáveis pelo domínio. |
| `dig domain.com NS` | Identifica os servidores de nome autoritativos para o domínio. |
| `dig domain.com TXT` | Recupera quaisquer registros TXT associados ao domínio. |
| `dig domain.com CNAME` | Recupera o registro de nome canônico (CNAME) para o domínio. |
| `dig domain.com SOA` | Recupera o registro de início de autoridade (SOA) para o domínio. |
| `dig @1.1.1.1 domain.com` | Especifica um servidor de nome específico para consultar; neste caso, 1.1.1.1. |
| `dig +trace domain.com` | Mostra o caminho completo da resolução DNS. |
| `dig -x 192.168.1.1` | Realiza uma pesquisa reversa no endereço IP 192.168.1.1 para encontrar o nome de host associado. |
| `dig +short domain.com` | Fornece uma resposta curta e concisa à consulta. |
| `dig +noall +answer domain.com` | Exibe apenas a seção de resposta da saída da consulta. |
| `dig domain.com ANY` | Recupera todos os registros DNS disponíveis para o domínio (Nota: muitos servidores DNS ignoram consultas ANY para reduzir a carga e evitar abusos, conforme RFC 8482). |

**Cuidado:** Alguns servidores podem detectar e bloquear consultas excessivas de DNS. Use com cautela e respeite os limites de taxa. Sempre obtenha permissão antes de realizar reconhecimento extensivo de DNS em um alvo.

### Exemplo de Uso do dig

Aqui está um exemplo de saída do comando dig para o domínio google.com:

```
; <<>> DiG 9.18.24-0ubuntu0.22.04.1-Ubuntu <<>> google.com
;; global options: +cmd
;; Got answer:
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 16449
;; flags: qr rd ad; QUERY: 1, ANSWER: 1, AUTHORITY: 0, ADDITIONAL: 0
;; WARNING: recursion requested but not available

;; QUESTION SECTION:
;google.com.                    IN      A

;; ANSWER SECTION:
google.com.             0       IN      A       142.251.47.142

;; Query time: 0 msec
;; SERVER: 172.23.176.1#53(172.23.176.1) (UDP)
;; WHEN: Thu Jun 13 10:45:58 SAST 2024
;; MSG SIZE  rcvd: 54
```

Esta saída é o resultado de uma consulta DNS usando o comando dig para o domínio google.com. O comando foi executado em um sistema executando DiG versão 9.18.24-0ubuntu0.22.04.1-Ubuntu. A saída pode ser dividida em quatro seções principais:

- **Cabeçalho**: Descreve o tipo de consulta, status da operação, e identificador único da consulta.
- **Seção de Pergunta**: Especifica a pergunta feita, neste caso, "Qual é o endereço IPv4 (registro A) para google.com?"
- **Seção de Resposta**: Mostra a resposta à consulta, indicando que o endereço IP associado ao google.com é 142.251.47.142.
- **Rodapé**: Inclui informações como o tempo de consulta, o servidor DNS que forneceu a resposta, o protocolo usado e o tamanho da mensagem recebida.

Espero que isso ajude a entender melhor como utilizar ferramentas DNS e interpretar seus resultados para reconhecimento web.
