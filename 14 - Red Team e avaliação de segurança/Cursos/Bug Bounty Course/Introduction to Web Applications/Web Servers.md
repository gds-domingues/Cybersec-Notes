---
tipo: curso
notion_id: 1c3b843c69aa8180931cec9670c4a7ea
fonte_url: https://app.notion.com/p/1c3b843c69aa8180931cec9670c4a7ea
titulo_original: Web Servers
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
- Back End Components
ultima_edicao_origem: '2025-03-27T17:42:17.389Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Introduction to Web Applications/Intro Web Application Notes/Web Servers 1c3b843c69aa8180931cec9670c4a7ea.md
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
# Web Servers

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Introduction to Web Applications|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Back End Components
Página: 12

Um servidor web é uma aplicação que roda no servidor back-end, responsável por lidar com todo o tráfego HTTP vindo do navegador do lado do cliente, roteá-lo para as páginas solicitadas e, por fim, responder ao navegador do lado do cliente. Os servidores web geralmente rodam nas portas TCP 80 ou 443 e são responsáveis por conectar os usuários finais a várias partes da aplicação da web, além de lidar com suas diversas respostas.

**Fluxo de Trabalho**
Um servidor web típico aceita solicitações HTTP do lado do cliente e responde com diferentes códigos e respostas HTTP, como um código 200 OK para uma solicitação bem-sucedida, um código 404 NOT FOUND ao solicitar páginas que não existem, código 403 FORBIDDEN ao solicitar acesso a páginas restritas, e assim por diante.

Aqui estão alguns dos códigos de resposta HTTP mais comuns:

| **Code** | **Description** |
| --- | --- |
| **Successful responses** |  |
| `200 OK` | The request has succeeded |
| **Redirection messages** |  |
| `301 Moved Permanently` | The URL of the requested resource has been changed permanently |
| `302 Found` | The URL of the requested resource has been changed temporarily |
| **Client error responses** |  |
| `400 Bad Request` | The server could not understand the request due to invalid syntax |
| `401 Unauthorized` | Unauthenticated attempt to access page |
| `403 Forbidden` | The client does not have access rights to the content |
| `404 Not Found` | The server can not find the requested resource |
| `405 Method Not Allowed` | The request method is known by the server but has been disabled and cannot be used |
| `408 Request Timeout` | This response is sent on an idle connection by some servers, even without any previous request by the client |
| **Server error responses** |  |
| `500 Internal Server Error` | The server has encountered a situation it doesn't know how to handle |
| `502 Bad Gateway` | The server, while working as a gateway to get a response needed to handle the request, received an invalid response |
| `504 Gateway Timeout` | The server is acting as a gateway and cannot get a response in time |

Os servidores web também aceitam vários tipos de entrada de usuário dentro das solicitações HTTP, incluindo texto, JSON e até dados binários (por exemplo, para uploads de arquivos). Uma vez que um servidor web recebe uma solicitação da web, é então responsável por roteá-la para seu destino, executar quaisquer processos necessários para essa solicitação e retornar a resposta ao usuário no lado do cliente. As páginas e arquivos que o servidor web processa e roteia o tráfego são os arquivos principais da aplicação da web.

**Exemplo**
O seguinte é um exemplo de solicitação de uma página em um terminal Linux usando o utilitário cURL, e recebendo a resposta do servidor enquanto usa a flag -I, que exibe os cabeçalhos:

```bash
Gabriel D@htb[/htb]$ curl -I https://academy.hackthebox.com

HTTP/2 200
date: Tue, 15 Dec 2020 19:54:29 GMT
content-type: text/html; charset=UTF-8
```

Enquanto este exemplo de comando cURL nos mostra o código fonte da página:

```bash
Gabriel D@htb[/htb]$ curl https://academy.hackthebox.com

<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<title>Cyber Security Training : HTB Academy</title>
<meta name="viewport" content="width=device-width, initial-scale=1.0">
```

**Apache**

![[99 - Anexos/GDS Defence/attachments/9ea9d20d-f5d9-42fb-a45c-89e3e8584391/Untitled.png]]

O Apache é o servidor web mais comum na internet, hospedando mais de 40% de todos os sites da internet. O Apache geralmente vem pré-instalado na maioria das distribuições Linux e também pode ser instalado em servidores Windows e macOS.

**NGINX**

![[99 - Anexos/GDS Defence/attachments/9f784711-0212-4abc-966c-be1d7cbea808/Untitled.png]]

O NGINX é o segundo servidor web mais comum na internet, hospedando aproximadamente 30% de todos os sites da internet. O NGINX se concentra em servir muitas solicitações web simultâneas com carga de memória e CPU relativamente baixa, utilizando uma arquitetura assíncrona para fazê-lo.

**IIS**

![[99 - Anexos/GDS Defence/attachments/ace459de-8e55-4823-bcf4-c07c3699aa8c/Untitled.png]]

O IIS (Internet Information Services) é o terceiro servidor web mais comum na internet, hospedando cerca de 15% de todos os sites da web da internet. O IIS é desenvolvido e mantido pela Microsoft e é usado principalmente para hospedar aplicativos da web desenvolvidos para o framework Microsoft .NET.

Além desses 3 servidores web, existem muitos outros comumente usados, como o Apache Tomcat para aplicativos da web Java e o Node.JS para aplicativos da web desenvolvidos usando JavaScript no back-end.
