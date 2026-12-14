---
tipo: curso
notion_id: 1c3b843c69aa81a1a2dbe201f6d37f65
fonte_url: https://app.notion.com/p/1c3b843c69aa81a1a2dbe201f6d37f65
titulo_original: Cross-Site Scripting (XSS)
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Introduction to Web Applications
- Intro Web Application Notes
tags_originais:
- Front End Vulnerabillities
ultima_edicao_origem: '2025-03-27T17:42:17.390Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/seguranca-web
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Introduction to Web Applications/Intro Web Application Notes/Cross-Site Scripting (XSS) 1c3b843c69aa81a1a2dbe201f6d37f65.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
aliases:
- Cross-Site Scripting (XSS) - 01f6d37f65
- Cross-Site Scripting (XSS) - 050c3be921
notion_ids_consolidados:
- 1c3b843c69aa81a1a2dbe201f6d37f65
- 1c3b843c69aa810490dfd3b119a1bfa6
- 1c3b843c69aa8191bbdbee050c3be921
fontes_notion_consolidadas:
- https://app.notion.com/p/1c3b843c69aa81a1a2dbe201f6d37f65
- https://app.notion.com/p/1c3b843c69aa810490dfd3b119a1bfa6
- https://app.notion.com/p/1c3b843c69aa8191bbdbee050c3be921
fontes_exportacao_consolidadas:
- 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Introduction to Web Applications/Intro Web Application Notes/Cross-Site Scripting (XSS) 1c3b843c69aa81a1a2dbe201f6d37f65.md
notas_consolidadas:
- 08 - Segurança de aplicações e produtos/Segurança Web/Cross-Site Scripting (XSS) - 01f6d37f65.md
- 14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/Introduction to Web Applications/Cross-Site Scripting (XSS).md
- 08 - Segurança de aplicações e produtos/Segurança Web/Cross-Site Scripting (XSS) - 050c3be921.md
areas_de_origem:
- 08 - Segurança de aplicações e produtos
papel_estudo: aula
curso: Bug Bounty Course
modulo: Introduction to Web Applications
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Cross-Site Scripting (XSS)

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Introduction to Web Applications|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Front End Vulnerabillities
Página: 9

Vulnerabilidades de Injeção de HTML muitas vezes podem ser utilizadas também para realizar ataques de Cross-Site Scripting (XSS) ao injetar código JavaScript para ser executado no lado do cliente. Uma vez que podemos executar código na máquina da vítima, potencialmente podemos obter acesso à conta da vítima ou até mesmo à sua máquina. XSS é muito semelhante à Injeção de HTML na prática. No entanto, XSS envolve a injeção de código JavaScript para realizar ataques mais avançados no lado do cliente, em vez de simplesmente injetar código HTML. Existem três tipos principais de XSS:

| **Type** | **Description** |
| --- | --- |
| `Reflected XSS` | Occurs when user input is displayed on the page after processing (e.g., search result or error message). |
| `Stored XSS` | Occurs when user input is stored in the back end database and then displayed upon retrieval (e.g., posts or comments). |
| `DOM XSS` | Occurs when user input is directly shown in the browser and is written to an `HTML` DOM object (e.g., vulnerable username or page title). |

Podemos tentar injetar o seguinte código JavaScript de XSS DOM como payload, que deveria nos mostrar o valor do cookie para o usuário atual:

```jsx
#"><img src=/ onerror=alert(document.cookie)>
```

Depois de inserir nosso payload e clicar em ok, vemos que uma janela de alerta aparece com o valor do cookie dentro dela:

Este payload está acessando a árvore de documentos HTML e recuperando o valor do objeto cookie. Quando o navegador processa nossa entrada, ela será considerada um novo DOM, e nosso JavaScript será executado, exibindo o valor do cookie de volta para nós em um pop-up.

Um atacante pode aproveitar isso para roubar sessões de cookies e enviá-las para si mesmos e tentar usar o valor do cookie para autenticar na conta da vítima. O mesmo ataque pode ser usado para realizar vários tipos de outros ataques contra os usuários de um aplicativo da web. XSS é um tópico vasto que será abordado em detalhes em módulos posteriores.
