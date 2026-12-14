---
tipo: curso
notion_id: 1c3b843c69aa81f49a0aeb48e42858cf
fonte_url: https://app.notion.com/p/1c3b843c69aa81f49a0aeb48e42858cf
titulo_original: Source Code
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
- Introduction
ultima_edicao_origem: '2025-03-27T17:42:17.387Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/linguagens-e-algoritmos
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/JavaScript Deobfuscation/Java Deobfuscation Notes/Source Code 1c3b843c69aa81f49a0aeb48e42858cf.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Bug Bounty Course
modulo: JavaScript Deobfuscation
---
# Source Code

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#JavaScript Deobfuscation|Bug Bounty Course]]

Tags: Introduction
Página: 2

**Código Fonte**

A maioria dos sites hoje utiliza JavaScript para realizar suas funções. Enquanto o HTML é usado para determinar os principais campos e parâmetros do site, e o CSS é usado para determinar seu design, o JavaScript é usado para executar qualquer função necessária para o funcionamento do site. Isso acontece nos bastidores, e nós só vemos a bela interface frontal do site e interagimos com ela.

Mesmo que todo esse código fonte esteja disponível no lado do cliente, ele é renderizado pelos nossos navegadores, então não costumamos prestar muita atenção ao código fonte HTML. No entanto, se quisermos entender as funcionalidades do lado do cliente de uma determinada página, geralmente começamos olhando o código fonte da página. Esta seção mostrará como podemos descobrir o código fonte que contém tudo isso e entender seu uso geral.

**HTML**

---

Começaremos o exercício abaixo, abrindo o Firefox em nossa PwnBox e visitando a URL mostrada na pergunta.

---

Como podemos ver, o site diz Gerador Secreto de Serial, sem ter nenhum campo de entrada ou mostrar qualquer funcionalidade clara. Então, nosso próximo passo é dar uma olhada no seu código fonte. Podemos fazer isso pressionando [CTRL + U], o que deve abrir a visualização do código fonte do site.

**CSS**

---

O código CSS é definido internamente no mesmo arquivo HTML entre os elementos

, ou definido externamente em um arquivo .css separado e referenciado dentro do código HTML.

---

Neste caso, vemos que o CSS é definido internamente, como visto no trecho de código abaixo:

```html
    <style>
        *,
        html {
            margin: 0;
            padding: 0;
            border: 0;
        }
        ...SNIP...
        h1 {
            font-size: 144px;
        }
        p {
            font-size: 64px;
        }
    </style>

```

Se um estilo CSS da página for definido externamente, o arquivo .css externo é referenciado com a tag `<link>` dentro do cabeçalho HTML, como segue:

```html
<head>
    <link rel="stylesheet" href="style.css">
</head>

```

**JavaScript**

---

O mesmo conceito se aplica ao JavaScript. Ele pode ser escrito internamente entre os elementos

ou escrito em um arquivo .js separado e referenciado dentro do código HTML.

---

Podemos ver em nosso código HTML que o arquivo .js é referenciado externamente:

```html
<script src="secret.js"></script>

```

Podemos verificar o script clicando em `secret.js`, o que nos levará diretamente ao script. Quando visitamos, vemos que o código é muito complicado e não pode ser compreendido:

```jsx
eval(function (p, a, c, k, e, d) { e = function (c) { '...SNIP... |true|function'.split('|'), 0, {}))

```
