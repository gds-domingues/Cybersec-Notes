---
tipo: curso
notion_id: 1c3b843c69aa818bac2fd7a9cf6ade40
fonte_url: https://app.notion.com/p/1c3b843c69aa818bac2fd7a9cf6ade40
titulo_original: Recursive Fuzzing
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
- Basic Fuzzing
ultima_edicao_origem: '2025-03-27T17:41:19.108Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Attacking Web Applications with Ffuf/Ffuf Notes/Recursive Fuzzing 1c3b843c69aa818bac2fd7a9cf6ade40.md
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
# Recursive Fuzzing

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Attacking Web Applications with Ffuf|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Basic Fuzzing
Página: 5

### Utilizando Ffuf para Fuzzing Recursivo

Até agora, estivemos fuzzing para diretórios e, em seguida, navegando nestes diretórios para fuzzing de arquivos. No entanto, se tivéssemos dezenas de diretórios, cada um com seus próprios subdiretórios e arquivos, isso levaria muito tempo para ser concluído. Para automatizar isso, vamos utilizar o que é conhecido como fuzzing recursivo.

### Flags Recursivas

Quando escaneamos de forma recursiva, ele automaticamente inicia outro scan em quaisquer diretórios recém-identificados que possam ter em suas páginas até que tenha fuzzed o site principal e todos os seus subdiretórios.

Alguns sites podem ter uma grande árvore de subdiretórios, como /login/user/content/uploads/...etc, e isso expandirá a árvore de escaneamento e pode levar muito tempo para escaneá-los todos. É por isso que sempre é aconselhável especificar uma profundidade para nosso scan recursivo, para que não escaneie diretórios mais profundos do que essa profundidade. Depois de fuzzar os primeiros diretórios, podemos escolher os diretórios mais interessantes e rodar outro scan para direcionar melhor nosso escaneamento.

No ffuf, podemos habilitar o escaneamento recursivo com a flag -recursion e podemos especificar a profundidade com a flag -recursion-depth. Se especificarmos -recursion-depth 1, ele fuzzará apenas os diretórios principais e seus subdiretórios diretos. Se forem identificados quaisquer sub-subdiretórios (como /login/user), ele não os fuzzará para páginas. Ao usar recursão no ffuf, podemos especificar nossa extensão com -e .php.

Nota: ainda podemos usar `.php` como nossa extensão de página, já que essas extensões são geralmente em toda parte no site.

Finalmente, também adicionaremos a flag -v para imprimir as URLs completas. Caso contrário, pode ser difícil determinar qual arquivo .php está sob qual diretório.

### Escaneamento Recursivo

Vamos repetir o primeiro comando que usamos, adicionando as flags de recursão a ele enquanto especificamos .php como nossa extensão, e ver quais resultados obtemos:

```bash
Gabriel D@htb[/htb]$ ffuf -w /opt/useful/SecLists/Discovery/Web-Content/directory-list-2.3-small.txt:FUZZ -u http://SERVER_IP:PORT/FUZZ -recursion -recursion-depth 1 -e .php -v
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

 :: Method           : GET
 :: URL              : http://SERVER_IP:PORT/FUZZ
 :: Wordlist         : FUZZ: /opt/useful/SecLists/Discovery/Web-Content/directory-list-2.3-small.txt
 :: Extensions       : .php
 :: Follow redirects : false
 :: Calibration      : false
 :: Timeout          : 10
 :: Threads          : 40
 :: Matcher          : Response status: 200,204,301,302,307,401,403
________________________________________________

[Status: 200, Size: 986, Words: 423, Lines: 56] | URL | http://SERVER_IP:PORT/
    * FUZZ:

[INFO] Adding a new job to the queue: http://SERVER_IP:PORT/forum/FUZZ
[Status: 200, Size: 986, Words: 423, Lines: 56] | URL | http://SERVER_IP:PORT/index.php
    * FUZZ: index.php

[Status: 301, Size: 326, Words: 20, Lines: 10] | URL | http://SERVER_IP:PORT/blog | --> | http://SERVER_IP:PORT/blog/
    * FUZZ: blog

<...SNIP...>
[Status: 200, Size: 0, Words: 1, Lines: 1] | URL | http://SERVER_IP:PORT/blog/index.php
    * FUZZ: index.php

[Status: 200, Size: 0, Words: 1, Lines: 1] | URL | http://SERVER_IP:PORT/blog/
    * FUZZ:

<...SNIP...>
```

Desta vez, vemos que o scan demorou muito mais, enviou quase seis vezes mais requisições e a wordlist dobrou de tamanho (uma vez com .php e uma vez sem). Ainda assim, obtivemos um grande número de resultados, incluindo todos os resultados que identificamos anteriormente, tudo com uma única linha de comando.

Espero que isso ajude a entender como usar o ffuf para fuzzing recursivo e automatizar a descoberta de diretórios e arquivos em um site.
