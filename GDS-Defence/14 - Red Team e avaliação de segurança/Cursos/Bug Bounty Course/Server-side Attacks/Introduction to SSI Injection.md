---
tipo: curso
notion_id: 1c3b843c69aa811caff0f3323332c7e0
fonte_url: https://app.notion.com/p/1c3b843c69aa811caff0f3323332c7e0
titulo_original: Introduction to SSI Injection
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
- SSI Injection
ultima_edicao_origem: '2025-03-27T17:43:37.471Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Server-side Attacks/Server-side Attack Notes/Introduction to SSI Injection 1c3b843c69aa811caff0f3323332c7e0.md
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
# Introduction to SSI Injection

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Server-side Attacks|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: SSI Injection
Página: 13

### Inclusão no Lado do Servidor (SSI) e Injeção SSI

A Inclusão no Lado do Servidor (SSI) é uma tecnologia utilizada por aplicações web para criar conteúdo dinâmico em páginas HTML. SSI é suportado por muitos servidores web populares, como Apache e IIS. O uso de SSI pode frequentemente ser inferido pela extensão do arquivo. Extensões típicas incluem `.shtml`, `.shtm` e `.stm`. No entanto, servidores web podem ser configurados para suportar diretivas SSI em extensões de arquivos arbitrárias. Portanto, não podemos concluir de forma conclusiva se SSI está sendo usado apenas pela extensão do arquivo.

### Diretivas SSI

SSI utiliza diretivas para adicionar conteúdo dinamicamente gerado a uma página HTML estática. Essas diretivas consistem nos seguintes componentes:

- **name**: o nome da diretiva
- **parameter name**: um ou mais parâmetros
- **value**: um ou mais valores dos parâmetros

Uma diretiva SSI tem a seguinte sintaxe:

```html
<!--#name param1="value1" param2="value" -->
```

Algumas diretivas SSI comuns incluem:

- **printenv**: Esta diretiva imprime variáveis de ambiente. Ela não aceita variáveis.

```html
<!--#printenv -->
```

- **config**: Esta diretiva altera a configuração do SSI especificando os parâmetros correspondentes. Por exemplo, pode ser usada para alterar a mensagem de erro com o parâmetro `errmsg`:

```html
<!--#config errmsg="Error!" -->
```

- **echo**: Esta diretiva imprime o valor de qualquer variável fornecida no parâmetro `var`. Múltiplas variáveis podem ser impressas especificando vários parâmetros `var`. As seguintes variáveis são suportadas:
    - **DOCUMENT_NAME**: o nome do arquivo atual
    - **DOCUMENT_URI**: o URI do arquivo atual
    - **LAST_MODIFIED**: timestamp da última modificação do arquivo atual
    - **DATE_LOCAL**: hora local do servidor

```html
<!--#echo var="DOCUMENT_NAME" var="DATE_LOCAL" -->
```

- **exec**: Esta diretiva executa o comando dado no parâmetro `cmd`:

```html
<!--#exec cmd="whoami" -->
```

- **include**: Esta diretiva inclui o arquivo especificado no parâmetro `virtual`. Ela só permite a inclusão de arquivos no diretório raiz da web.

```html
<!--#include virtual="index.html" -->
```

### Injeção SSI

A injeção SSI ocorre quando um atacante consegue injetar diretivas SSI em um arquivo que é posteriormente servido pelo servidor web, resultando na execução das diretivas SSI injetadas. Esse cenário pode ocorrer em várias circunstâncias. Por exemplo, quando a aplicação web contém uma vulnerabilidade de upload de arquivos que permite a um atacante enviar um arquivo contendo diretivas SSI maliciosas para o diretório raiz da web. Além disso, os atacantes podem ser capazes de injetar diretivas SSI se uma aplicação web gravar a entrada do usuário em um arquivo no diretório raiz da web.
