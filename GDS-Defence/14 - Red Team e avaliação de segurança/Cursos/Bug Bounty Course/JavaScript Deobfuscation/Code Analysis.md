---
tipo: curso
notion_id: 1c3b843c69aa81b89da7cfd1bd6b2a6f
fonte_url: https://app.notion.com/p/1c3b843c69aa81b89da7cfd1bd6b2a6f
titulo_original: Code Analysis
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- JavaScript Deobfuscation
- Java Deobfuscation Notes
tags_originais:
- Examples
ultima_edicao_origem: '2025-03-27T17:42:17.387Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/linguagens-e-algoritmos
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/JavaScript Deobfuscation/Java Deobfuscation Notes/Code Analysis 1c3b843c69aa81b89da7cfd1bd6b2a6f.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: aula
curso: Bug Bounty Course
modulo: JavaScript Deobfuscation
---
# Code Analysis

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#JavaScript Deobfuscation|Bug Bounty Course]]

Tags: Examples
Página: 7

**Agora que desobfuscamos o código, podemos começar a analisá-lo:** 

```jsx
'use strict';
function generateSerial() {
  ...SNIP...
  var xhr = new XMLHttpRequest;
  var url = "/serial.php";
  xhr.open("POST", url, true);
  xhr.send(null);
};
```

Vemos que o arquivo secret.js contém apenas uma função, **generateSerial**. **Requisições HTTP**

Vamos examinar cada linha da função **generateSerial**. **Variáveis do Código**

A função começa definindo uma variável **xhr**, que cria um objeto de **XMLHttpRequest**. Como podemos não saber exatamente o que **XMLHttpRequest** faz em JavaScript, vamos procurar no Google **XMLHttpRequest** para ver para que ele é usado.

Depois de ler sobre isso, vemos que é uma função JavaScript que lida com requisições web.

A segunda variável definida é a **URL**, que contém uma URL para **/serial.php**, que deve estar no mesmo domínio, pois nenhum domínio foi especificado. **Funções do Código**

Em seguida, vemos que **xhr.open** é usado com "POST" e **URL**. Podemos procurar novamente essa função no Google, e vemos que ela abre a requisição HTTP definida 'GET ou POST' para a URL, e então a próxima linha **xhr.send** enviaria a requisição.

Então, tudo o que **generateSerial** está fazendo é simplesmente enviar uma requisição POST para **/serial.php**, sem incluir nenhum dado POST ou recuperar nada em retorno.

Os desenvolvedores podem ter implementado essa função sempre que precisarem gerar um serial, como ao clicar em um determinado botão de **Generate Serial**, por exemplo. No entanto, como não vimos nenhum elemento HTML semelhante que gere seriais, os desenvolvedores ainda não devem ter usado essa função e a mantiveram para uso futuro.

Com o uso da desobfuscação de código e análise de código, conseguimos descobrir essa função. Agora, podemos tentar replicar sua funcionalidade para ver se ela é tratada no lado do servidor ao enviar uma requisição POST. Se a função estiver habilitada e tratada no lado do servidor, podemos descobrir uma funcionalidade não lançada, que geralmente tende a ter bugs e vulnerabilidades.
