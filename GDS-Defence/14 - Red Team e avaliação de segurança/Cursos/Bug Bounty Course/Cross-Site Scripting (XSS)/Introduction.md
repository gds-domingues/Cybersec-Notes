---
tipo: curso
notion_id: 1c3b843c69aa812a99bdc65d788390cc
fonte_url: https://app.notion.com/p/1c3b843c69aa812a99bdc65d788390cc
titulo_original: Introduction
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Cross-Site Scripting (XSS)
- XSS Notes
tags_originais:
- XSS Basics
ultima_edicao_origem: '2025-03-27T17:42:03.386Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/seguranca-web
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Cross-Site Scripting (XSS)/XSS Notes/Introduction 1c3b843c69aa812a99bdc65d788390cc.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 08 - Segurança de aplicações e produtos
papel_estudo: aula
curso: Bug Bounty Course
modulo: Cross-Site Scripting (XSS)
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Introduction

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Cross-Site Scripting (XSS)|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: XSS Basics
Página: 1

**À medida que as aplicações web se tornam mais avançadas e mais comuns, também aumentam as vulnerabilidades nas aplicações web. Entre os tipos mais comuns de vulnerabilidades em aplicações web estão as vulnerabilidades de Cross-Site Scripting (XSS). As vulnerabilidades XSS aproveitam uma falha na sanitização de entradas do usuário para "escrever" código JavaScript na página e executá-lo no lado do cliente, levando a vários tipos de ataques.**

## O que é XSS

Uma aplicação web típica funciona recebendo o código HTML do servidor back-end e renderizando-o no navegador da internet do cliente. Quando uma aplicação web vulnerável não sanitiza corretamente a entrada do usuário, um usuário malicioso pode injetar código JavaScript extra em um campo de entrada (por exemplo, comentário/resposta), de modo que, uma vez que outro usuário visualize a mesma página, ele execute inadvertidamente o código JavaScript malicioso.

As vulnerabilidades XSS são executadas exclusivamente no lado do cliente e, portanto, não afetam diretamente o servidor back-end. Elas podem afetar apenas o usuário que executa a vulnerabilidade. O impacto direto das vulnerabilidades XSS no servidor back-end pode ser relativamente baixo, mas são muito comuns em aplicações web, o que equivale a um risco médio (baixo impacto + alta probabilidade = risco médio), que devemos sempre tentar reduzir detectando, remediando e prevenindo proativamente esses tipos de vulnerabilidades.

![[99 - Anexos/GDS Defence/attachments/e5908463-0996-40b2-93bd-ae502ad99d82/Untitled.png]]

### **Ataques XSS**

As vulnerabilidades XSS podem facilitar uma ampla gama de ataques, que podem ser qualquer coisa que possa ser executada através do código JavaScript do navegador. Um exemplo básico de um ataque XSS é fazer com que o usuário alvo envie inadvertidamente seu cookie de sessão para o servidor web do atacante. Outro exemplo é fazer com que o navegador do alvo execute chamadas de API que levam a uma ação maliciosa, como alterar a senha do usuário para uma senha escolhida pelo atacante. Existem muitos outros tipos de ataques XSS, desde mineração de Bitcoin até a exibição de anúncios.

Como os ataques XSS executam código JavaScript dentro do navegador, eles são limitados ao motor JS do navegador (por exemplo, V8 no Chrome). Eles não podem executar código JavaScript em todo o sistema para fazer algo como execução de código a nível de sistema. Nos navegadores modernos, eles também são limitados ao mesmo domínio do site vulnerável. No entanto, ser capaz de executar JavaScript no navegador de um usuário ainda pode levar a uma grande variedade de ataques, conforme mencionado acima. Além disso, se um pesquisador habilidoso identificar uma vulnerabilidade binária em um navegador web (por exemplo, um estouro de heap no Chrome), ele pode utilizar uma vulnerabilidade XSS para executar um exploit JavaScript no navegador do alvo, que eventualmente quebra a sandbox do navegador e executa código na máquina do usuário.

As vulnerabilidades XSS podem ser encontradas em quase todas as aplicações web modernas e têm sido ativamente exploradas nas últimas duas décadas. Um exemplo bem conhecido de XSS é o Samy Worm, que foi um worm baseado em navegador que explorou uma vulnerabilidade XSS armazenada no site de rede social MySpace em 2005. Ele era executado ao visualizar uma página infectada, postando uma mensagem na página do MySpace da vítima que dizia: "Samy é meu herói." A mensagem em si também continha a mesma carga útil em JavaScript para repostar a mesma mensagem quando visualizada por outros. Em um único dia, mais de um milhão de usuários do MySpace tinham essa mensagem postada em suas páginas. Embora essa carga útil específica não tenha causado nenhum dano real, a vulnerabilidade poderia ter sido utilizada para propósitos muito mais nefastos, como roubar informações de cartão de crédito dos usuários, instalar keyloggers em seus navegadores ou até mesmo explorar uma vulnerabilidade binária nos navegadores web dos usuários (o que era mais comum em navegadores web naquela época).

Em 2014, um pesquisador de segurança identificou acidentalmente uma vulnerabilidade XSS no painel do TweetDeck do Twitter. Essa vulnerabilidade foi explorada para criar um tweet de auto-retweet no Twitter, que levou o tweet a ser retweetado mais de 38.000 vezes em menos de dois minutos. Eventualmente, isso forçou o Twitter a desligar temporariamente o TweetDeck enquanto corrigiam a vulnerabilidade.

Até hoje, mesmo as aplicações web mais proeminentes têm vulnerabilidades XSS que podem ser exploradas. Até mesmo a página de pesquisa do Google teve várias vulnerabilidades XSS em sua barra de pesquisa, a mais recente das quais foi em 2019, quando foi encontrada uma vulnerabilidade XSS na biblioteca XML. Além disso, o servidor Apache, o servidor web mais utilizado na internet, uma vez relatou uma vulnerabilidade XSS que estava sendo ativamente explorada para roubar senhas de usuários de certas empresas. Tudo isso nos diz que as vulnerabilidades XSS devem ser levadas a sério e um bom esforço deve ser feito para detectá-las e preveni-las.

## **Tipos de XSS**

Existem três principais tipos de vulnerabilidades XSS:

| **Tipo** | **Descrição** |
| --- | --- |
| **XSS Armazenado (Persistente)** | O tipo mais crítico de XSS, que ocorre quando a entrada do usuário é armazenada no banco de dados do back-end e depois exibida na recuperação (por exemplo, postagens ou comentários). |
| **XSS Refletido (Não Persistente)** | Ocorre quando a entrada do usuário é exibida na página após ser processada pelo servidor de back-end, mas sem ser armazenada (por exemplo, resultado de busca ou mensagem de erro). |
| **XSS Baseado em DOM** | Outro tipo de XSS não persistente que ocorre quando a entrada do usuário é diretamente mostrada no navegador e é completamente processada no lado do cliente, sem atingir o servidor back-end (por exemplo, através de parâmetros HTTP do lado do cliente ou tags âncora). |

### Vamos abordar cada um desses tipos nas próximas seções e trabalhar em exercícios para ver como cada um deles ocorre, e também veremos como cada um deles pode ser utilizado em ataques.
