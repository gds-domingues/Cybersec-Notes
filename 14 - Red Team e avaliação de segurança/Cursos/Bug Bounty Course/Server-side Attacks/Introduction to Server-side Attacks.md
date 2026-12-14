---
tipo: curso
notion_id: 1c3b843c69aa81ccb61ad74a4a1febaf
fonte_url: https://app.notion.com/p/1c3b843c69aa81ccb61ad74a4a1febaf
titulo_original: Introduction to Server-side Attacks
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
- Introduction
ultima_edicao_origem: '2025-03-27T17:43:37.472Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Server-side Attacks/Server-side Attack Notes/Introduction to Server-side Attacks 1c3b843c69aa81ccb61ad74a4a1febaf.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: aula
curso: Bug Bounty Course
modulo: Server-side Attacks
---
# Introduction to Server-side Attacks

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Server-side Attacks|Bug Bounty Course]]

Tags: Introduction
Página: 1

### Ataques do lado do servidor vs. Ataques do lado do cliente

Os ataques do lado do servidor visam a aplicação ou serviço fornecido por um servidor, enquanto um ataque do lado do cliente ocorre na máquina do cliente, não no servidor em si. Entender e identificar essas diferenças é essencial para testes de penetração e caça a vulnerabilidades.

Por exemplo, vulnerabilidades como Cross-Site Scripting (XSS) visam o navegador web, ou seja, o cliente. Por outro lado, ataques do lado do servidor têm como alvo o servidor web. Neste módulo, discutiremos quatro classes de vulnerabilidades do lado do servidor:

1. **Server-Side Request Forgery (SSRF)**
2. **Server-Side Template Injection (SSTI)**
3. **Server-Side Includes (SSI) Injection**
4. **eXtensible Stylesheet Language Transformations (XSLT) Server-Side Injection**

### Server-Side Request Forgery (SSRF)

**Server-Side Request Forgery (SSRF)** é uma vulnerabilidade onde um atacante pode manipular uma aplicação web para enviar requisições não autorizadas a partir do servidor. Essa vulnerabilidade geralmente ocorre quando uma aplicação faz requisições HTTP a outros servidores com base em entradas do usuário. A exploração bem-sucedida de SSRF pode permitir a um atacante acessar sistemas internos, contornar firewalls e obter informações sensíveis.

### Server-Side Template Injection (SSTI)

Aplicações web podem utilizar motores de templates e templates do lado do servidor para gerar respostas, como conteúdo HTML, de forma dinâmica. Esta geração é frequentemente baseada em entradas do usuário, permitindo que a aplicação web responda dinamicamente. Quando um atacante consegue injetar código no template, pode ocorrer uma vulnerabilidade de **Server-Side Template Injection (SSTI)**. SSTI pode levar a vários riscos de segurança, incluindo vazamento de dados e até comprometimento total do servidor através de execução remota de código.

### Server-Side Includes (SSI) Injection

Semelhante aos templates do lado do servidor, **Server-Side Includes (SSI)** podem ser usados para gerar respostas HTML dinamicamente. Diretivas SSI instruem o servidor web a incluir conteúdo adicional de forma dinâmica. Essas diretivas são incorporadas em arquivos HTML. Por exemplo, SSI pode ser usado para incluir conteúdo presente em todas as páginas HTML, como cabeçalhos ou rodapés. Quando um atacante consegue injetar comandos nas diretivas SSI, pode ocorrer uma injeção de **Server-Side Includes (SSI) Injection**. A injeção SSI pode levar a vazamento de dados ou até execução remota de código.

### XSLT Server-Side Injection

A **injeção de XSLT (Extensible Stylesheet Language Transformations) do lado do servidor** é uma vulnerabilidade que surge quando um atacante pode manipular transformações XSLT realizadas no servidor. XSLT é uma linguagem usada para transformar documentos XML em outros formatos, como HTML, e é comumente empregada em aplicações web para gerar conteúdo dinamicamente. No contexto de injeção de XSLT do lado do servidor, os atacantes exploram fraquezas em como as transformações XSLT são manipuladas, permitindo-lhes injetar e executar código arbitrário no servidor.

4o
