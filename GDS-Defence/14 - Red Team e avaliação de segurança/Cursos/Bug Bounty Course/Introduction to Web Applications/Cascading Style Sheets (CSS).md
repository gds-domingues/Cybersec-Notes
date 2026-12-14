---
tipo: curso
notion_id: 1c3b843c69aa81ac84fdf43679a8de89
fonte_url: https://app.notion.com/p/1c3b843c69aa81ac84fdf43679a8de89
titulo_original: Cascading Style Sheets (CSS)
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Introduction to Web Applications/Intro Web Application Notes/Cascading Style Sheets (CSS) 1c3b843c69aa81ac84fdf43679a8de89.md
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
# Cascading Style Sheets (CSS)

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Introduction to Web Applications|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Front End Components
Página: 5

CSS (Cascading Style Sheets) é a linguagem de estilo usada junto com o HTML para formatar e definir o estilo dos elementos HTML. Assim como o HTML, existem várias versões do CSS, e cada versão subsequente introduz um novo conjunto de recursos que podem ser usados para formatar os elementos HTML. Os navegadores são atualizados juntamente com ele para suportar esses novos recursos.

Exemplo
Em um nível fundamental, o CSS é usado para definir o estilo de cada classe ou tipo de elementos HTML (ou seja, body ou h1), de modo que qualquer elemento dentro dessa página seja representado conforme definido no arquivo CSS. Isso pode incluir a família de fontes, o tamanho da fonte, a cor de fundo, a cor e o alinhamento do texto, entre outros.

```css
body {
  background-color: black;
}

h1 {
  color: white;
  text-align: center;
}

p {
  font-family: helvetica;
  font-size: 10px;
}
```

Como mencionado anteriormente, é por isso que podemos definir IDs únicos ou nomes de classes para certos elementos HTML para que possamos mais tarde fazer referência a eles dentro do CSS ou JavaScript quando necessário.

Sintaxe
O CSS define o estilo de cada elemento HTML ou classe entre chaves {}, dentro das quais as propriedades são definidas com seus valores (ou seja, elemento { propriedade: valor; }).

Cada elemento HTML tem muitas propriedades que podem ser definidas por meio do CSS, como altura, posição, borda, margem, preenchimento, cor, alinhamento de texto, tamanho da fonte e centenas de outras propriedades. Todas essas podem ser combinadas e usadas para projetar páginas da web visualmente atraentes.

O CSS pode ser usado para animações avançadas para uma ampla variedade de usos, desde mover itens até animações 3D avançadas. Muitas propriedades CSS estão disponíveis para animações, como @keyframes, animation, animation-duration, animation-direction e muitas outras. Você pode ler sobre e experimentar muitas dessas propriedades de animação aqui.

Uso
O CSS é frequentemente usado junto com JavaScript para fazer cálculos rápidos, ajustar dinamicamente as propriedades de estilo de determinados elementos HTML ou realizar animações avançadas com base em teclas pressionadas ou na localização do cursor do mouse.

O seguinte exemplo ilustra lindamente essas capacidades do CSS quando usado com HTML e JavaScript "Parallax Depth Cards - de Andy Merskin no CodePen":

(WEB APPLICATION HERE)

Você pode clicar nas guias no canto superior esquerdo para visualizar o código-fonte.

Isso mostra que mesmo que o HTML e o CSS estejam entre os fundamentos mais básicos do desenvolvimento web, quando usados corretamente, podem ser usados para construir páginas da web visualmente impressionantes, o que pode tornar a interação com aplicativos da web uma experiência muito mais fácil e amigável ao usuário.

Além disso, o CSS pode ser usado junto com outras linguagens para implementar seus estilos, como XML ou dentro de itens SVG, e também pode ser usado em plataformas de desenvolvimento móvel modernas para projetar Interfaces de Usuário (UI) de aplicativos móveis completos.

Frameworks
Muitos podem considerar o CSS difícil de desenvolver. Em contraste, outros podem argumentar que é ineficiente definir manualmente o estilo e o design de todos os elementos HTML em cada página da web. É por isso que muitos frameworks de CSS foram introduzidos, que contêm uma coleção de folhas de estilo CSS e designs, para tornar muito mais rápido e fácil criar belos elementos HTML.

Além disso, esses frameworks são otimizados para uso em aplicativos da web. Eles são projetados para serem usados com JavaScript e para uso amplo dentro de um aplicativo da web e contêm elementos geralmente necessários em aplicativos da web modernos. Alguns dos frameworks de CSS mais comuns são:

- Bootstrap
- SASS
- Foundation
- Bulma
- Pure
