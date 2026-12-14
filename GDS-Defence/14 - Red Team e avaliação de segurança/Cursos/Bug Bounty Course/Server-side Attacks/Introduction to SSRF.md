---
tipo: curso
notion_id: 1c3b843c69aa81638917f887cd64ba85
fonte_url: https://app.notion.com/p/1c3b843c69aa81638917f887cd64ba85
titulo_original: Introduction to SSRF
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Server-side Attacks
- Server-side Attack Notes
tags_originais:
- SSRF
ultima_edicao_origem: '2025-03-27T17:43:37.470Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/seguranca-web
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Server-side Attacks/Server-side Attack Notes/Introduction to SSRF 1c3b843c69aa81638917f887cd64ba85.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 08 - Segurança de aplicações e produtos
papel_estudo: aula
curso: Bug Bounty Course
modulo: Server-side Attacks
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Introduction to SSRF

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Server-side Attacks|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: SSRF
Página: 2

### Vulnerabilidades SSRF

As vulnerabilidades SSRF fazem parte do Top 10 da OWASP. Esse tipo de vulnerabilidade ocorre quando uma aplicação web busca recursos adicionais de um local remoto com base em dados fornecidos pelo usuário, como uma URL.

### Server-side Request Forgery

Suponha que um servidor web busque recursos remotos com base em entradas do usuário. Nesse caso, um atacante pode coagir o servidor a fazer requisições para URLs arbitrárias fornecidas pelo atacante, ou seja, o servidor web é vulnerável a SSRF. Embora isso possa não parecer particularmente grave a princípio, dependendo da configuração da aplicação web, vulnerabilidades SSRF podem ter consequências devastadoras, como veremos nas próximas seções.

Além disso, se a aplicação web depender de um esquema de URL ou protocolo fornecido pelo usuário, um atacante pode causar comportamentos indesejados adicionais manipulando o esquema de URL. Por exemplo, os seguintes esquemas de URL são comumente usados na exploração de vulnerabilidades SSRF:

- **http:// e https://**: Esses esquemas de URL buscam conteúdo via requisições HTTP/S. Um atacante pode usar isso na exploração de vulnerabilidades SSRF para contornar WAFs, acessar endpoints restritos ou acessar endpoints na rede interna.
- **file://**: Esse esquema de URL lê um arquivo do sistema de arquivos local. Um atacante pode usar isso na exploração de vulnerabilidades SSRF para ler arquivos locais no servidor web (LFI).
- **gopher://**: Esse protocolo pode enviar bytes arbitrários para o endereço especificado. Um atacante pode usar isso na exploração de vulnerabilidades SSRF para enviar requisições HTTP POST com payloads arbitrários ou se comunicar com outros serviços, como servidores SMTP ou bancos de dados.

Para mais detalhes sobre técnicas avançadas de exploração de SSRF, como bypass de filtros e DNS rebinding, confira o módulo de *Técnicas Modernas de Exploração Web*.
