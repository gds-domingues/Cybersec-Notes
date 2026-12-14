---
tipo: curso
notion_id: 1c3b843c69aa8112b478d41d7e777df9
fonte_url: https://app.notion.com/p/1c3b843c69aa8112b478d41d7e777df9
titulo_original: Template Engines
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
- SSTI
ultima_edicao_origem: '2025-03-27T17:43:37.472Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Server-side Attacks/Server-side Attack Notes/Template Engines 1c3b843c69aa8112b478d41d7e777df9.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Bug Bounty Course
modulo: Server-side Attacks
---
# Template Engines

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Server-side Attacks|Bug Bounty Course]]

Tags: SSTI
Página: 7

### Motores de Template e Suas Utilizações

Um motor de template é um software que combina templates predefinidos com dados gerados dinamicamente, frequentemente utilizado por aplicações web para gerar respostas dinâmicas. Um caso de uso comum para motores de template é um site com cabeçalhos e rodapés compartilhados para todas as páginas. Um template pode adicionar conteúdo dinamicamente, mas manter o cabeçalho e o rodapé iguais. Isso evita instâncias duplicadas de cabeçalho e rodapé em diferentes locais, reduzindo a complexidade e permitindo melhor manutenção do código. Exemplos populares de motores de template são Jinja e Twig.

### Templating

Motores de template geralmente requerem duas entradas: um template e um conjunto de valores a serem inseridos no template. O template pode ser fornecido como uma string ou um arquivo e contém locais predefinidos onde o motor de template insere os valores gerados dinamicamente. Os valores são fornecidos como pares chave-valor, permitindo que o motor de template coloque o valor fornecido no local do template marcado com a chave correspondente. A geração de uma string a partir do template de entrada e dos valores de entrada é chamada de rendering.

A sintaxe do template depende do motor de template utilizado. Para fins de demonstração, usaremos a sintaxe do motor de template Jinja nesta seção. Considere a seguinte string de template:

```
jinja2Copy code
Hello {{ name }}!
```

Ela contém uma única variável chamada `name`, que é substituída por um valor dinâmico durante a renderização. Quando o template é renderizado, o motor de template deve receber um valor para a variável `name`. Por exemplo, se fornecermos a variável `name="vautia"` para a função de renderização, o motor de template gerará a seguinte string:

```
Hello vautia!
```

Como podemos ver, o motor de template simplesmente substitui a variável no template pelo valor dinâmico fornecido à função de renderização.

Enquanto o exemplo acima é simplista, muitos motores de template modernos suportam operações mais complexas, tipicamente fornecidas por linguagens de programação, como condições e loops. Por exemplo, considere a seguinte string de template:

```
jinja2Copy code
{% for name in names %}
Hello {{ name }}!
{% endfor %}
```

O template contém um loop `for` que percorre todos os elementos em uma variável `names`. Assim, precisamos fornecer à função de renderização um objeto na variável `names` que possa ser iterado. Por exemplo, se passarmos uma lista como `names=["vautia", "21y4d", "Pedant"]`, o motor de template gerará a seguinte string:

```
Hello vautia!
Hello 21y4d!
Hello Pedant!
```

Dessa forma, o motor de template permite criar conteúdo dinâmico de maneira eficiente e organizada, facilitando a manutenção e a reutilização de código em aplicações web.
