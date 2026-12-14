---
tipo: curso
notion_id: 1c3b843c69aa8142a705feea12e0279b
fonte_url: https://app.notion.com/p/1c3b843c69aa8142a705feea12e0279b
titulo_original: HTML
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
- Front End Components
ultima_edicao_origem: '2025-03-27T17:42:17.390Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Introduction to Web Applications/Intro Web Application Notes/HTML 1c3b843c69aa8142a705feea12e0279b.md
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
modulo: Introduction to Web Applications
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# HTML

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Introduction to Web Applications|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Front End Components
Página: 4

O primeiro e mais dominante componente do front end das aplicações web é o HTML (HyperText Markup Language). O HTML está no cerne de qualquer página web que vemos na internet. Ele contém os elementos básicos de cada página, incluindo títulos, formulários, imagens e muitos outros elementos. O navegador da web, por sua vez, interpreta esses elementos e os exibe para o usuário final.

A seguir, está um exemplo muito básico de uma página HTML:

```html
<!DOCTYPE html>
<html>
    <head>
        <title>Page Title</title>
    </head>
    <body>
        <h1>A Heading</h1>
        <p>A Paragraph</p>
    </body>
</html>
```

![[99 - Anexos/GDS Defence/attachments/caf25448-3297-4569-a283-59137fcae761/Untitled.png]]

Como podemos ver, os elementos HTML são exibidos em forma de árvore, semelhante ao XML e outras linguagens:

**HTML Structure**

```html
document
 - html
   -- head
      --- title
   -- body
      --- h1
      --- p
```

Cada elemento pode conter outros elementos HTML, enquanto a tag HTML principal deve conter todos os outros elementos dentro da página, que se enquadram no documento, distinguindo entre HTML e documentos escritos para outras linguagens, como documentos XML.

Os elementos HTML do código acima podem ser visualizados da seguinte forma:

```html
<html>
    <head>
        <title>Título da Página</title>
    </head>
    <body>
        <h1>Um Título</h1>
        <p>Um Parágrafo</p>
    </body>
</html>
```

Cada elemento HTML é aberto e fechado com uma tag que especifica o tipo de elemento, por exemplo, **`<p>`** para parágrafos, onde o conteúdo seria colocado entre essas tags. As tags também podem conter o id ou a classe do elemento, necessário para o CSS formatar adequadamente o elemento. Tanto as tags quanto o conteúdo compõem o elemento inteiro.

Codificação de URL
Um conceito importante a aprender em HTML é a Codificação de URL, ou codificação percentual. Para um navegador exibir corretamente o conteúdo de uma página, ele tem que saber o charset em uso. Em URLs, por exemplo, os navegadores só podem usar a codificação ASCII, que permite apenas caracteres alfanuméricos e certos caracteres especiais. Portanto, todos os outros caracteres fora do conjunto de caracteres ASCII têm que ser codificados dentro de uma URL. A codificação de URL substitui caracteres ASCII não seguros por um símbolo **`%`** seguido por dois dígitos hexadecimais.

Por exemplo, o caractere de aspas simples **`'`** é codificado para **`%27`**, que pode ser entendido pelos navegadores como uma aspa simples. URLs não podem ter espaços nelas e substituirão um espaço por um **`+`** (sinal de adição) ou **`%20`**. Algumas codificações comuns de caracteres são:

| **Caractere** | **Codificação** |
| --- | --- |
| espaço | **`%20`** |
| ! | **`%21`** |
| " | **`%22`** |
| # | **`%23`** |
| $ | **`%24`** |
| % | **`%25`** |
| & | **`%26`** |
| ' | **`%27`** |
| ( | **`%28`** |
| ) | **`%29`** |

Uma tabela completa de codificação de caracteres pode ser vista aqui.

Muitas ferramentas online podem ser usadas para realizar codificação/decodificação de URL. Além disso, o popular proxy web Burp Suite possui um decodificador/codificador que pode ser usado para converter entre vários tipos de codificações. Experimente codificar/decodificar alguns caracteres e strings usando [esta ferramenta online](https://www.urlencoder.org/).

Uso
O elemento **`<head>`** geralmente contém elementos que não são impressos diretamente na página, como o título da página, enquanto todos os elementos principais da página estão localizados sob **`<body>`**. Outros elementos importantes incluem o **`<style>`**, que contém o código CSS da página, e o **`<script>`**, que contém o código JS da página, como veremos na próxima seção.

Cada um desses elementos é chamado de DOM (Modelo de Objeto de Documento). O World Wide Web Consortium (W3C) define o DOM como:

"O Modelo de Objeto de Documento (DOM) da W3C é uma interface neutra de plataforma e linguagem que permite que programas e scripts acessem e atualizem dinamicamente o conteúdo, a estrutura e o estilo de um documento."

O padrão DOM é separado em 3 partes:

- DOM Core - o modelo padrão para todos os tipos de documento
- DOM XML - o modelo padrão para documentos XML
- DOM HTML - o modelo padrão para documentos HTML

Por exemplo, a partir da visualização da árvore acima, podemos nos referir aos DOMs como **`document.head`** ou **`document.h1`**, e assim por diante.

Compreender a estrutura do DOM HTML pode nos ajudar a entender onde cada elemento que vemos na página está localizado, o que nos permite visualizar o código-fonte de um elemento específico na página e procurar por problemas potenciais. Podemos localizar elementos HTML pelo seu id, pelo nome da tag ou pelo nome da classe.

Isso também é útil quando queremos utilizar vulnerabilidades no front-end (como XSS) para manipular elementos existentes ou criar novos elementos para atender às nossas necessidades.
