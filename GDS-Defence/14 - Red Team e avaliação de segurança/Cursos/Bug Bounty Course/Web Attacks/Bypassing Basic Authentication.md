---
tipo: curso
notion_id: 1c3b843c69aa811888bdc73d6c796a7e
fonte_url: https://app.notion.com/p/1c3b843c69aa811888bdc73d6c796a7e
titulo_original: Bypassing Basic Authentication
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Web Attacks
- Web Attacks Notes
tags_originais:
- HTTP Verb Tampering
ultima_edicao_origem: '2025-03-27T17:41:10.475Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/autenticacao
- tema/protocolos-de-rede
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Web Attacks/Web Attacks Notes/Bypassing Basic Authentication 1c3b843c69aa811888bdc73d6c796a7e.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 06 - Identidade e acesso
papel_estudo: aula
curso: Bug Bounty Course
modulo: Web Attacks
areas_relacionadas:
- area/identidade-e-acesso
---
# Bypassing Basic Authentication

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Web Attacks|Bug Bounty Course]]  ·  [[06 - Identidade e acesso/Mapa - Identidade e acesso|Identidade e acesso]]

Tags: HTTP Verb Tampering
Página: 3

### Explorando Vulnerabilidades de Manipulação de Verbos HTTP

Explorar vulnerabilidades de Manipulação de Verbos HTTP é geralmente um processo relativamente simples. Precisamos apenas tentar métodos HTTP alternativos para ver como eles são tratados pelo servidor web e pela aplicação web. Embora muitas ferramentas automatizadas de escaneamento de vulnerabilidades possam identificar consistentemente vulnerabilidades de Manipulação de Verbos HTTP causadas por configurações inseguras do servidor, elas geralmente não identificam vulnerabilidades de Manipulação de Verbos HTTP causadas por codificação insegura. Isso ocorre porque o primeiro tipo pode ser facilmente identificado uma vez que contornamos uma página de autenticação, enquanto o outro requer testes ativos para verificar se podemos contornar os filtros de segurança em vigor.

### Tipo 1: Configurações Inseguras do Servidor Web

O primeiro tipo de vulnerabilidade de Manipulação de Verbos HTTP é causado principalmente por Configurações Inseguras do Servidor Web, e explorar essa vulnerabilidade pode permitir que contornemos o prompt de Autenticação HTTP Básica em certas páginas.

**Identificação**

Ao começar o exercício no final desta seção, veremos que temos uma aplicação web de Gerenciador de Arquivos básica, onde podemos adicionar novos arquivos digitando seus nomes e pressionando enter:

![[99 - Anexos/GDS Defence/attachments/784ea885-2f79-4814-a559-7e4e5e223e66/Untitled.png]]

No entanto, se tentarmos excluir todos os arquivos clicando no botão vermelho "Reset", veremos que essa funcionalidade parece ser restrita apenas a usuários autenticados, pois recebemos o seguinte prompt de Autenticação HTTP Básica:

![[99 - Anexos/GDS Defence/attachments/15a2ebe2-2bd6-484e-a4aa-1e0bd8270732/Untitled.png]]

Como não temos credenciais, receberemos uma página 401 Unauthorized:

![[99 - Anexos/GDS Defence/attachments/9f0060cd-2fbf-4ff6-a0d5-b2d4697789ca/Untitled.png]]

Então, vamos ver se podemos contornar isso com um ataque de Manipulação de Verbos HTTP. Para fazer isso, precisamos identificar quais páginas são restritas por essa autenticação. Se examinarmos a solicitação HTTP após clicar no botão "Reset" ou observar o URL para o qual o botão navega após clicá-lo, veremos que está em `/admin/reset.php`. Então, ou o diretório `/admin` está restrito a usuários autenticados, ou apenas a página `/admin/reset.php` está. Podemos confirmar isso visitando o diretório `/admin`, e de fato recebemos um prompt para fazer login novamente. Isso significa que o diretório completo `/admin` está restrito.

**Exploração**

Para tentar explorar a página, precisamos identificar o método de solicitação HTTP usado pela aplicação web. Podemos interceptar a solicitação no Burp Suite e examiná-la:

![[99 - Anexos/GDS Defence/attachments/490d20a8-1102-4cab-96ef-615740e63254/Untitled.png]]

Como a página usa uma solicitação GET, podemos enviar uma solicitação POST e ver se a página web permite solicitações POST (ou seja, se a autenticação cobre solicitações POST). Para fazer isso, podemos clicar com o botão direito na solicitação interceptada no Burp e selecionar "Change Request Method", e isso automaticamente mudará a solicitação para uma solicitação POST:

![[99 - Anexos/GDS Defence/attachments/fc6a5530-3d08-4978-8fbb-2a9cecd7706e/Untitled.png]]

Uma vez feito isso, podemos clicar em "Forward" e examinar a página em nosso navegador. Infelizmente, ainda somos solicitados a fazer login e receberemos uma página 401 Unauthorized se não fornecermos as credenciais:

![[99 - Anexos/GDS Defence/attachments/afe28468-2d28-480c-a8db-3edf11824df5/Untitled.png]]

Portanto, parece que as configurações do servidor web cobrem tanto solicitações GET quanto POST. No entanto, como aprendemos anteriormente, podemos utilizar muitos outros métodos HTTP, sendo o método HEAD o mais notável, que é idêntico a uma solicitação GET, mas não retorna o corpo na resposta HTTP. Se isso for bem-sucedido, podemos não receber nenhuma saída, mas a funcionalidade de reset ainda deve ser executada, que é nosso principal alvo.

Para verificar se o servidor aceita solicitações HEAD, podemos enviar uma solicitação OPTIONS para ele e ver quais métodos HTTP são aceitos, conforme segue:

**Contornando a Autenticação Básica**

```bash
curl -i -X OPTIONS http://SERVER_IP:PORT/
```

```makefile
HTTP/1.1 200 OK
Date:
Server: Apache/2.4.41 (Ubuntu)
Allow: POST,OPTIONS,HEAD,GET
Content-Length: 0
Content-Type: httpd/unix-director
```

Como podemos ver, a resposta mostra `Allow: POST,OPTIONS,HEAD,GET`, o que significa que o servidor web realmente aceita solicitações HEAD, que é a configuração padrão para muitos servidores web. Então, vamos tentar interceptar a solicitação de reset novamente e, desta vez, usar uma solicitação HEAD para ver como o servidor web lida com isso:

![[99 - Anexos/GDS Defence/attachments/96a31212-0e4a-46bf-b17d-e96306c9b6aa/Untitled.png]]

Depois de mudar de POST para HEAD e encaminhar a solicitação, veremos que não somos mais solicitados a fazer login ou recebemos uma página 401 Unauthorized e obtemos uma saída vazia, como esperado com uma solicitação HEAD. Se voltarmos para a aplicação de Gerenciador de Arquivos, veremos que todos os arquivos foram de fato excluídos, o que significa que conseguimos acionar a funcionalidade de Reset com sucesso sem ter acesso administrativo ou credenciais:

![[99 - Anexos/GDS Defence/attachments/e6e970ae-9473-4974-91e5-7cb17284943e/Untitled.png]]

Tente testar outros métodos HTTP e veja quais conseguem contornar o prompt de autenticação com sucesso.
