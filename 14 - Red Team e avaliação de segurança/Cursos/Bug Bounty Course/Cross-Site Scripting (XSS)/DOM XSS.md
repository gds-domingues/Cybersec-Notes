---
tipo: curso
notion_id: 1c3b843c69aa81fd9cb6defcf5d769cd
fonte_url: https://app.notion.com/p/1c3b843c69aa81fd9cb6defcf5d769cd
titulo_original: DOM XSS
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Cross-Site Scripting (XSS)/XSS Notes/DOM XSS 1c3b843c69aa81fd9cb6defcf5d769cd.md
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
# DOM XSS

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Cross-Site Scripting (XSS)|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: XSS Basics
Página: 4

**O terceiro e último tipo de XSS é outro tipo Não-Persistente chamado XSS baseado em DOM. Enquanto o XSS refletido envia os dados de entrada para o servidor back-end através de solicitações HTTP, o XSS baseado em DOM é completamente processado no lado do cliente através do JavaScript. O XSS baseado em DOM ocorre quando o JavaScript é usado para alterar a fonte da página através do Document Object Model (DOM).**

Podemos executar o servidor abaixo para ver um exemplo de uma aplicação web vulnerável a XSS baseado em DOM. Podemos tentar adicionar um item de teste e ver que a aplicação web é semelhante às aplicações de Lista de Tarefas que usamos anteriormente:

![[99 - Anexos/GDS Defence/attachments/4f98f7d4-1b34-4a83-8ae2-7bf4cfea8b5d/Untitled.png]]

No entanto, se abrirmos a aba Network nas Ferramentas de Desenvolvedor do Firefox e adicionarmos novamente o item de teste, perceberemos que nenhuma solicitação HTTP está sendo feita:

![[99 - Anexos/GDS Defence/attachments/935a5b59-50a5-40af-8400-8084af2a6140/Untitled.png]]

Vemos que o parâmetro de entrada na URL está usando um símbolo de hashtag (#) para o item que adicionamos, o que significa que este é um parâmetro do lado do cliente que é completamente processado no navegador. Isso indica que a entrada está sendo processada no lado do cliente através do JavaScript e nunca chega ao back-end; portanto, é um XSS baseado em DOM.

Além disso, se olharmos o código-fonte da página pressionando [CTRL+U], notaremos que nossa string de teste não está em lugar nenhum. Isso ocorre porque o código JavaScript está atualizando a página quando clicamos no botão Add, que é após o código-fonte da página ser recuperado pelo nosso navegador, então o código-fonte base não mostrará nossa entrada, e se atualizarmos a página, ela não será mantida (ou seja, Não-Persistente). Ainda podemos visualizar o código-fonte renderizado com a ferramenta Web Inspector clicando em [CTRL+SHIFT+C]:

![[99 - Anexos/GDS Defence/attachments/6135f7c3-f634-4ddb-ab15-3ec8ca1026ed/Untitled.png]]

### **Fonte e Destino**

Para entender melhor a natureza da vulnerabilidade XSS baseada em DOM, devemos entender o conceito de Fonte e Destino do objeto exibido na página. A Fonte é o objeto JavaScript que recebe a entrada do usuário, e pode ser qualquer parâmetro de entrada, como um parâmetro de URL ou um campo de entrada, como vimos acima.

Por outro lado, o Destino é a função que escreve a entrada do usuário para um objeto DOM na página. Se a função Destino não sanitizar adequadamente a entrada do usuário, ela será vulnerável a um ataque XSS. Algumas das funções JavaScript comumente usadas para escrever em objetos DOM são:

- `document.write()`
- `DOM.innerHTML`
- `DOM.outerHTML`

Além disso, algumas das funções da biblioteca jQuery que escrevem em objetos DOM são:

- `add()`
- `after()`
- `append()`

Se uma função Destino escreve a entrada exata sem qualquer sanitização (como as funções acima), e nenhum outro meio de sanitização foi usado, então sabemos que a página deve ser vulnerável a XSS.

Podemos olhar o código-fonte da aplicação web de Lista de Tarefas e verificar `script.js`, e veremos que a Fonte está sendo retirada do parâmetro `task=`:

```jsx
var pos = document.URL.indexOf("task=");
var task = document.URL.substring(pos + 5, document.URL.length);
```

Logo abaixo dessas linhas, vemos que a página usa a função `innerHTML` para escrever a variável `task` no DOM `todo`:

```jsx
document.getElementById("todo").innerHTML = "<b>Next Task:</b> " + decodeURIComponent(task)
```

Portanto, podemos ver que podemos controlar a entrada e a saída não está sendo sanitizada, então essa página deve ser vulnerável a XSS baseado em DOM.

### **Ataques DOM**

Se tentarmos a carga útil de XSS que usamos anteriormente, veremos que ela não será executada. Isso ocorre porque a função `innerHTML` não permite o uso de tags `<script>` dentro dela como uma medida de segurança. Ainda assim, existem muitas outras cargas úteis de XSS que podemos usar que não contêm tags `<script>`, como a seguinte carga útil de XSS:

```html
<img src="" onerror=alert(window.origin)>
```

A linha acima cria um novo objeto de imagem HTML, que possui um atributo `onerror` que pode executar código JavaScript quando a imagem não é encontrada. Então, como fornecemos um link de imagem vazio (""), nosso código deve ser sempre executado sem precisar usar tags `<script>`:

![[99 - Anexos/GDS Defence/attachments/a67a37bf-4c8f-4c0b-a827-7dbd15d67dcd/Untitled.png]]

Para alvejar um usuário com essa vulnerabilidade XSS baseada em DOM, podemos novamente copiar a URL do navegador e compartilhá-la com eles, e uma vez que eles a visitem, o código JavaScript será executado. Ambas essas cargas úteis estão entre as cargas úteis de XSS mais básicas. Existem muitos casos em que podemos precisar usar várias cargas úteis, dependendo da segurança da aplicação web e do navegador, que discutiremos na próxima seção.
