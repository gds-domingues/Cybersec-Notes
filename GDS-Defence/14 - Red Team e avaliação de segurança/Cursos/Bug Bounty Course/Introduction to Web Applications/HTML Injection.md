---
tipo: curso
notion_id: 1c3b843c69aa81c29f01c676c10255ff
fonte_url: https://app.notion.com/p/1c3b843c69aa81c29f01c676c10255ff
titulo_original: ' HTML Injection'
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
ultima_edicao_origem: '2025-03-27T17:42:17.389Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Introduction to Web Applications/Intro Web Application Notes/HTML Injection 1c3b843c69aa81c29f01c676c10255ff.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 08 - Segurança de aplicações e produtos
papel_estudo: aula
curso: Bug Bounty Course
modulo: Introduction to Web Applications
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# HTML Injection

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Introduction to Web Applications|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Front End Vulnerabillities
Página: 8

Outro aspecto importante da segurança de front-end é validar e sanitizar a entrada de usuário aceita. Em muitos casos, a validação e sanitização da entrada de usuário são realizadas no backend. No entanto, em alguns casos, a entrada do usuário nunca chegaria ao backend e é completamente processada e renderizada no front-end. Portanto, é crítico validar e sanitizar a entrada de usuário tanto no front-end quanto no back-end.

A injeção de HTML ocorre quando a entrada de usuário não filtrada é exibida na página. Isso pode ser feito através da recuperação de código previamente enviado, como recuperar um comentário de usuário do banco de dados do backend, ou exibindo diretamente a entrada de usuário não filtrada através do JavaScript no front-end.

Quando um usuário tem controle completo sobre como sua entrada será exibida, eles podem enviar código HTML e o navegador pode exibi-lo como parte da página. Isso pode incluir um código HTML malicioso, como um formulário de login externo, que pode ser usado para enganar os usuários a fazer login enquanto na verdade envia suas credenciais de login para um servidor malicioso para serem coletadas para outros ataques.

Outro exemplo de Injeção de HTML é a desfiguração de página da web. Isso consiste em injetar novo código HTML para alterar a aparência da página da web, inserir anúncios maliciosos ou até mesmo alterar completamente a página. Esse tipo de ataque pode resultar em danos graves à reputação da empresa que hospeda o aplicativo da web.

Exemplo
O seguinte exemplo é uma página da web muito básica com um único botão "Clique para inserir seu nome". Quando clicamos no botão, ele nos solicita inserir nosso nome e, em seguida, exibe nosso nome como "Seu nome é ...":

![[99 - Anexos/GDS Defence/attachments/1cfef91e-a421-4da8-9f16-f8003d355985/Untitled.png]]

Se não houver sanitização de entrada, isso é potencialmente um alvo fácil para ataques de Injeção de HTML e Cross-Site Scripting (XSS). Analisamos o código-fonte da página e não vemos nenhuma sanitização de entrada em vigor, pois a página aceita a entrada do usuário e a exibe diretamente:

```html
<!DOCTYPE html>
<html>

<body>
    <button onclick="inputFunction()">Clique para inserir seu nome</button>
    <p id="output"></p>

    <script>
        function inputFunction() {
            var input = prompt("Por favor, insira seu nome", "");

            if (input != null) {
                document.getElementById("output").innerHTML = "Seu nome é " + input;
            }
        }
    </script>
</body>

</html>
```

Para testar a Injeção de HTML, podemos simplesmente inserir um pequeno trecho de código HTML como nosso nome e ver se ele é exibido como parte da página. Vamos testar o seguinte código, que muda a imagem de fundo da página da web:

```html
<style> body { background-image: url('https://academy.hackthebox.com/images/logo.svg'); } </style>
```

Depois de inseri-lo, vemos que a imagem de fundo da página da web muda instantaneamente:

![[99 - Anexos/GDS Defence/attachments/143888f8-9ff6-4160-94c6-b8058824a7d7/Untitled.png]]

Neste exemplo, como tudo está sendo realizado no front-end, atualizar a página da web redefiniria tudo de volta ao normal.
