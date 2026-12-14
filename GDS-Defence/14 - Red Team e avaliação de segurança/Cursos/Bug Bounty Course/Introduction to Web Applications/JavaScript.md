---
tipo: curso
notion_id: 1c3b843c69aa81df99befa8ab6c982f6
fonte_url: https://app.notion.com/p/1c3b843c69aa81df99befa8ab6c982f6
titulo_original: ' JavaScript'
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
ultima_edicao_origem: '2025-03-27T17:42:17.389Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/linguagens-e-algoritmos
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Introduction to Web Applications/Intro Web Application Notes/JavaScript 1c3b843c69aa81df99befa8ab6c982f6.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 04 - Programação e automação
papel_estudo: aula
curso: Bug Bounty Course
modulo: Introduction to Web Applications
areas_relacionadas:
- area/programacao-e-automacao
---
# JavaScript

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Introduction to Web Applications|Bug Bounty Course]]  ·  [[04 - Programação e automação/Mapa - Programação e automação|Programação e automação]]

Tags: Front End Components
Página: 6

O JavaScript é uma das linguagens mais utilizadas no mundo. É principalmente usada para desenvolvimento web e desenvolvimento móvel. O JavaScript é normalmente usado na parte frontal de uma aplicação para ser executado dentro de um navegador. Ainda assim, existem implementações de JavaScript para o backend usadas para desenvolver aplicativos da web completos, como o NodeJS.

Enquanto o HTML e o CSS são principalmente responsáveis pela aparência de uma página da web, o JavaScript é geralmente usado para controlar qualquer funcionalidade que a página da web da parte frontal requer. Sem JavaScript, uma página da web seria principalmente estática e não teria muita funcionalidade ou elementos interativos.

Exemplo
Dentro do código-fonte da página, o código JavaScript é carregado com a tag <script>, da seguinte forma:

```html
<script type="text/javascript">
..código JavaScript..
</script>
```

Uma página da web também pode carregar código JavaScript remoto com src e o link do script, da seguinte forma:

```html
<script src="./script.js"></script>
```

Um exemplo de uso básico de JavaScript dentro de uma página da web é o seguinte:

```jsx
document.getElementById("button1").innerHTML = "Texto Alterado!";
```

O exemplo acima altera o conteúdo do elemento HTML button1. A partir daqui, existem muitos usos mais avançados de JavaScript em uma página da web. O seguinte mostra um exemplo do que o código JavaScript acima faria quando vinculado a um clique de botão:

Assim como o HTML, existem muitos sites disponíveis online para experimentar com JavaScript. Um exemplo é o JSFiddle, que pode ser usado para testar JavaScript, CSS e HTML e salvar trechos de código. O JavaScript é uma linguagem avançada, e sua sintaxe não é tão simples quanto a do HTML ou CSS.

Uso
A maioria dos aplicativos da web comuns depende muito do JavaScript para conduzir toda a funcionalidade necessária na página da web, como atualizar a visualização da página da web em tempo real, atualizar dinamicamente o conteúdo em tempo real, aceitar e processar a entrada do usuário e muitas outras funcionalidades potenciais.

O JavaScript também é usado para automatizar processos complexos e realizar solicitações HTTP para interagir com os componentes do backend e enviar e recuperar dados, por meio de tecnologias como Ajax.

Além da automação, o JavaScript também é frequentemente usado junto com CSS, como mencionado anteriormente, para conduzir animações avançadas que não seriam possíveis apenas com CSS. Sempre que visitamos uma página da web interativa e dinâmica que usa muitas animações avançadas e visualmente atraentes, estamos vendo o resultado de código JavaScript ativo sendo executado em nosso navegador.

Todos os navegadores da web modernos estão equipados com motores JavaScript que podem executar código JavaScript no lado do cliente sem depender do servidor da web do backend para atualizar a página. Isso torna o uso do JavaScript uma maneira muito rápida de alcançar um grande número de processos rapidamente.

Frameworks
À medida que os aplicativos da web se tornam mais avançados, pode ser ineficiente usar JavaScript puro para desenvolver um aplicativo da web inteiro do zero. É por isso que uma série de frameworks JavaScript foram introduzidos para melhorar a experiência de desenvolvimento de aplicativos da web.

Essas plataformas introduzem bibliotecas que tornam muito simples recriar funcionalidades avançadas, como login de usuário e registro de usuário, e introduzem novas tecnologias com base nas existentes, como o uso de código HTML em mudança dinâmica, em vez de usar código HTML estático.

Essas plataformas usam JavaScript como sua linguagem de programação ou usam uma implementação de JavaScript que compila seu código em código JavaScript.

Alguns dos frameworks JavaScript de front-end mais comuns são:

- Angular
- React
- Vue
- jQuery
Uma lista e comparação de frameworks JavaScript comuns podem ser encontradas [aqui](https://en.wikipedia.org/wiki/Comparison_of_JavaScript_frameworks).
