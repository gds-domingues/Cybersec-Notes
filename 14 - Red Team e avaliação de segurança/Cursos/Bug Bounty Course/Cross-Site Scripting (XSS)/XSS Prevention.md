---
tipo: curso
notion_id: 1c3b843c69aa81819402dea00acda40b
fonte_url: https://app.notion.com/p/1c3b843c69aa81819402dea00acda40b
titulo_original: XSS Prevention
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
- XSS Prevention
ultima_edicao_origem: '2025-03-27T17:42:03.387Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/seguranca-web
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Cross-Site Scripting (XSS)/XSS Notes/XSS Prevention 1c3b843c69aa81819402dea00acda40b.md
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
# XSS Prevention

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Cross-Site Scripting (XSS)|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: XSS Prevention
Página: 9

### Defesa contra Vulnerabilidades XSS

Até agora, adquirimos um bom entendimento do que é uma vulnerabilidade XSS e seus diferentes tipos, como detectá-las e explorá-las. Concluiremos o módulo aprendendo como defender contra essas vulnerabilidades.

Como discutido anteriormente, as vulnerabilidades XSS estão principalmente ligadas a duas partes da aplicação web: uma fonte, como um campo de entrada de usuário, e um sink que exibe os dados de entrada. Esses são os principais pontos em que devemos focar na segurança, tanto no front-end quanto no back-end.

### Front-end

O front-end da aplicação web é onde a maioria (mas não toda) das entradas de usuário são recebidas, sendo essencial sanitar e validar essas entradas usando JavaScript.

### Validação de Entrada

Por exemplo, no exercício da seção de Descoberta de XSS, vimos que a aplicação web não permite enviar o formulário se o formato do e-mail for inválido. Isso foi feito com o seguinte código JavaScript:

```jsx
function validateEmail(email) {
    const re = /^(([^<>()[\]\\.,;:\s@\"]+(\.[^<>()[\]\\.,;:\s@\"]+)*)|(\".+\"))@((\[[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\])|(([a-zA-Z\-0-9]+\.)+[a-zA-Z]{2,}))$/;
    return re.test($("#login input[name=email]").val());
}
```

Este código testa o campo de entrada de e-mail e retorna true ou false dependendo se corresponde à validação Regex do formato de e-mail.

### Sanitização de Entrada

Além da validação de entrada, devemos garantir que não permitimos a entrada de código JavaScript escapando quaisquer caracteres especiais. Para isso, podemos utilizar a biblioteca DOMPurify em JavaScript:

```jsx
<script type="text/javascript" src="dist/purify.min.js"></script>
let clean = DOMPurify.sanitize(dirty);
```

Isso irá escapar quaisquer caracteres especiais com uma barra invertida `\`, ajudando a garantir que o usuário não envie qualquer entrada com caracteres especiais (como código JavaScript), o que pode prevenir vulnerabilidades como XSS baseado em DOM.

### Uso Direto de Entrada

Finalmente, devemos garantir que nunca usemos entrada de usuário diretamente em certas tags HTML, como `<script></script>`, estilos CSS `<style></style>`, e campos de tag/atributo `<div name='INPUT'></div>`. Além disso, devemos evitar o uso de funções JavaScript que permitem alterar texto bruto de campos HTML, como `innerHTML`, `outerHTML`, `document.write()`, entre outras.

### Back-end

No lado do servidor, também devemos tomar medidas para prevenir vulnerabilidades XSS, como XSS armazenado e refletido, através da sanitização e validação de entrada e saída, configuração do servidor e uso de ferramentas que ajudam a prevenir XSS.

### Validação de Entrada

A validação de entrada no back-end é bastante similar à do front-end, utilizando Regex ou funções de biblioteca para garantir que o campo de entrada é o esperado. Por exemplo, em um back-end PHP, podemos validar um e-mail da seguinte forma:

```php
if (filter_var($_GET['email'], FILTER_VALIDATE_EMAIL)) {
    // fazer a tarefa
} else {
    // rejeitar entrada - não exibir
}
```

Para um back-end NodeJS, podemos usar o mesmo código JavaScript mencionado anteriormente para o front-end.

### Sanitização de Entrada

Quando se trata de sanitização de entrada, o back-end desempenha um papel vital, pois a sanitização de entrada no front-end pode ser facilmente contornada enviando requisições GET ou POST customizadas. Felizmente, existem bibliotecas robustas para várias linguagens de back-end que podem sanitizar adequadamente qualquer entrada de usuário, garantindo que nenhuma injeção ocorra.

Por exemplo, em um back-end PHP, podemos usar a função `addslashes` para sanitizar a entrada do usuário, escapando caracteres especiais com uma barra invertida:

```php
addslashes($_GET['email'])
```

Para um back-end NodeJS, podemos usar a biblioteca DOMPurify assim como fizemos no front-end.

### Codificação de Saída HTML

Outro aspecto importante é a codificação de saída HTML no back-end. Isso significa codificar quaisquer caracteres especiais em seus códigos HTML correspondentes, o que é útil se precisarmos exibir toda a entrada do usuário sem introduzir uma vulnerabilidade XSS. Para um back-end PHP, podemos usar as funções `htmlspecialchars` ou `htmlentities`, que codificam certos caracteres especiais em seus códigos HTML (por exemplo, `<` se torna `&lt;`), permitindo que o navegador os exiba corretamente sem causar injeção.

```php
htmlentities($_GET['email']);
```

Para um back-end NodeJS, podemos usar qualquer biblioteca que faça a codificação HTML, como `html-entities`.

### Configuração do Servidor

Além das medidas acima, existem certas configurações de servidor web que podem ajudar a prevenir ataques XSS, como:

- Usar HTTPS em todo o domínio.
- Utilizar headers de prevenção de XSS.
- Definir o tipo de conteúdo apropriado para a página, como `X-Content-Type-Options=nosniff`.
- Usar políticas de segurança de conteúdo (Content-Security-Policy), como `script-src 'self'`, que permite apenas scripts hospedados localmente.
- Usar flags de cookie HttpOnly e Secure para impedir que JavaScript leia cookies e transmiti-los apenas via HTTPS.

### Conclusão

Ao adotar essas técnicas de prevenção de XSS, podemos reduzir significativamente o risco de vulnerabilidades XSS em nossas aplicações web. No entanto, mesmo após implementar todas essas medidas, é importante praticar as habilidades aprendidas neste módulo e tentar identificar e explorar vulnerabilidades XSS potenciais em quaisquer campos de entrada. Isso nos ajuda a fortalecer ainda mais nossas aplicações web contra essas ameaças e garantir a segurança dos dados dos usuários e a integridade das sessões.
