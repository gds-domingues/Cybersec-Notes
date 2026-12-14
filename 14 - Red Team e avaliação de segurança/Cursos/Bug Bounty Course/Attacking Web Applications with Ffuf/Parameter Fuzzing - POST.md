---
tipo: curso
notion_id: 1c3b843c69aa81acaeeefe1a02bd0edc
fonte_url: https://app.notion.com/p/1c3b843c69aa81acaeeefe1a02bd0edc
titulo_original: Parameter Fuzzing - POST
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Attacking Web Applications with Ffuf
- Ffuf Notes
tags_originais:
- Parameter Fuzzing
ultima_edicao_origem: '2025-03-27T17:41:19.107Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Attacking Web Applications with Ffuf/Ffuf Notes/Parameter Fuzzing - POST 1c3b843c69aa81acaeeefe1a02bd0edc.md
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
modulo: Attacking Web Applications with Ffuf
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Parameter Fuzzing - POST

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Attacking Web Applications with Ffuf|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Parameter Fuzzing
Página: 11

A principal diferença entre requisições POST e GET é que requisições POST não são passadas na URL e não podem ser simplesmente anexadas após o símbolo ?. Requisições POST são enviadas no campo de dados dentro da requisição HTTP. Confira o módulo de Requisições Web para aprender mais sobre requisições HTTP.

Para fazer fuzzing no campo de dados com o ffuf, podemos usar a flag -d, como vimos anteriormente na saída de ffuf -h. Também precisamos adicionar -X POST para enviar requisições POST.

Dica: Em PHP, dados "POST" no tipo de conteúdo "content-type" só podem aceitar "application/x-www-form-urlencoded". Então, podemos definir isso no "ffuf" com "-H 'Content-Type: application/x-www-form-urlencoded'".

Então, vamos repetir o que fizemos anteriormente, mas colocando nossa palavra-chave FUZZ após a flag -d:

**Fuzzing de Parâmetros - POST**

```
Gabriel D@htb[/htb]$ ffuf -w /opt/useful/SecLists/Discovery/Web-Content/burp-parameter-names.txt:FUZZ -u http://admin.academy.htb:PORT/admin/admin.php -X POST -d 'FUZZ=key' -H 'Content-Type: application/x-www-form-urlencoded' -fs xxx
```

```
        /'___\  /'___\           /'___\
       /\ \__/ /\ \__/  __  __  /\ \__/
       \ \ ,__\\ \ ,__\/\ \/\ \ \ \ ,__\
        \ \ \_/ \ \ \_/\ \ \_\ \ \ \ \_/
         \ \_\   \ \_\  \ \____/  \ \_\
          \/_/    \/_/   \/___/    \/_/

       v1.1.0-git
________________________________________________

 :: Método           : POST
 :: URL              : http://admin.academy.htb:PORT/admin/admin.php
 :: Wordlist         : FUZZ: /opt/useful/SecLists/Discovery/Web-Content/burp-parameter-names.txt
 :: Header           : Content-Type: application/x-www-form-urlencoded
 :: Dados            : FUZZ=key
 :: Seguir redirecionamentos : false
 :: Calibração       : false
 :: Tempo limite     : 10
 :: Threads          : 40
 :: Matcher          : Status de resposta: 200,204,301,302,307,401,403
 :: Filtro           : Tamanho da resposta: xxx
________________________________________________

id                      [Status: xxx, Tamanho: xxx, Palavras: xxx, Linhas: xxx]
<...CORTADO...>
```

Como podemos ver desta vez, obtivemos alguns resultados, o mesmo que obtivemos ao fazer fuzzing com GET e outro parâmetro, que é id. Vamos ver o que obtemos se enviarmos uma requisição POST com o parâmetro id. Podemos fazer isso com o curl, da seguinte maneira:

**Fuzzing de Parâmetros - POST**

```
Gabriel D@htb[/htb]$ curl http://admin.academy.htb:PORT/admin/admin.php -X POST -d 'id=key' -H 'Content-Type: application/x-www-form-urlencoded'
<div class='center'><p>Id inválido!</p></div>
<...CORTADO...>
```
