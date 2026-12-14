---
tipo: curso
notion_id: 1c3b843c69aa8132a6caf83e9335b116
fonte_url: https://app.notion.com/p/1c3b843c69aa8132a6caf83e9335b116
titulo_original: Authentication Bypass via Direct Access
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Broken Authentication
- Broken Authentication Notes
tags_originais:
- Authentication Bypasses
ultima_edicao_origem: '2025-03-27T17:41:29.708Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/autenticacao
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Broken Authentication/Broken Authentication Notes/Authentication Bypass via Direct Access 1c3b843c69aa8132a6caf83e9335b116.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 06 - Identidade e acesso
papel_estudo: aula
curso: Bug Bounty Course
modulo: Broken Authentication
areas_relacionadas:
- area/identidade-e-acesso
---
# Authentication Bypass via Direct Access

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Broken Authentication|Bug Bounty Course]]  ·  [[06 - Identidade e acesso/Mapa - Identidade e acesso|Identidade e acesso]]

Tags: Authentication Bypasses
Página: 10

### Contornando Mecanismos de Autenticação: Exemplo de Acesso Direto

Após discutir vários ataques a implementações de autenticação defeituosas, esta seção mostrará vulnerabilidades que permitem a completa ignorância dos mecanismos de autenticação.

### Acesso Direto

A maneira mais direta de contornar verificações de autenticação é solicitar o recurso protegido diretamente a partir de um contexto não autenticado. Um atacante não autenticado pode acessar informações protegidas se a aplicação web não verificar corretamente se a solicitação está autenticada.

Por exemplo, suponha que sabemos que a aplicação web redireciona os usuários para o endpoint `/admin.php` após uma autenticação bem-sucedida, fornecendo informações protegidas apenas para usuários autenticados. Se a aplicação web depender exclusivamente da página de login para autenticar usuários, podemos acessar o recurso protegido diretamente acessando o endpoint `/admin.php`.

Embora esse cenário seja incomum no mundo real, uma ligeira variação ocasionalmente ocorre em aplicações web vulneráveis. Para ilustrar a vulnerabilidade, suponha que uma aplicação web use o seguinte trecho de código PHP para verificar se um usuário está autenticado:

```php
if(!$_SESSION['active']) {
	header("Location: index.php");
}
```

Este código redireciona o usuário para `/index.php` se a sessão não estiver ativa, ou seja, se o usuário não estiver autenticado. No entanto, o script PHP não para a execução, resultando em informações protegidas dentro da página sendo enviadas no corpo da resposta:

![[99 - Anexos/GDS Defence/attachments/15a6f4ea-de17-48cb-a8ec-96b50fad2239/Untitled.png]]

Como podemos ver, toda a página de administração está contida no corpo da resposta. No entanto, se tentarmos acessar a página no nosso navegador, o navegador segue o redirecionamento e exibe o prompt de login em vez da página de administração protegida. Podemos enganar o navegador para exibir a página de administração interceptando a resposta e alterando o código de status de 302 para 200. Para fazer isso, ative o Intercept no Burp. Em seguida, navegue até o endpoint `/admin.php` no navegador. Em seguida, clique com o botão direito na solicitação e selecione `Do intercept > Response to this request` para interceptar a resposta:

![[99 - Anexos/GDS Defence/attachments/b1999657-d038-421d-bf70-aaa9524bdb08/Untitled.png]]

Depois, encaminhe a solicitação clicando em Forward. Como interceptamos a resposta, agora podemos editá-la. Para forçar o navegador a exibir o conteúdo, precisamos alterar o código de status de 302 Found para 200 OK:

![[99 - Anexos/GDS Defence/attachments/39c606db-8135-4d9d-9224-f6d516a118f9/Untitled.png]]

Em seguida, podemos encaminhar a resposta. Se voltarmos à janela do navegador, podemos ver que as informações protegidas são renderizadas:

![[99 - Anexos/GDS Defence/attachments/8c6d3e59-d7de-4361-88b1-4623c7e63190/Untitled.png]]

Para evitar que informações protegidas sejam retornadas no corpo da resposta de redirecionamento, o script PHP precisa encerrar a execução após emitir o redirecionamento:

```php
if(!$_SESSION['active']) {
	header("Location: index.php");
	exit;
}
```
