---
tipo: curso
notion_id: 1c3b843c69aa81739dd7c080d4d549e9
fonte_url: https://app.notion.com/p/1c3b843c69aa81739dd7c080d4d549e9
titulo_original: Page Fuzzing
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
ultima_edicao_origem: '2025-03-27T17:41:19.107Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Attacking Web Applications with Ffuf/Ffuf Notes/Page Fuzzing 1c3b843c69aa81739dd7c080d4d549e9.md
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
# Page Fuzzing

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Attacking Web Applications with Ffuf|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Basic Fuzzing
Página: 4

### Utilizando Ffuf para Fuzzing de Extensões de Páginas

Agora que entendemos o uso básico do ffuf através da utilização de wordlists e palavras-chave, vamos aprender como localizar páginas.

### Extensão Fuzzing

Na seção anterior, descobrimos que tínhamos acesso ao diretório /blog, mas ele retornou uma página vazia e não conseguimos localizar manualmente nenhum link ou página. Portanto, mais uma vez utilizaremos o fuzzing web para ver se o diretório contém páginas ocultas. No entanto, antes de começarmos, precisamos descobrir que tipos de páginas o site utiliza, como .html, .aspx, .php, ou algo diferente.

Uma maneira comum de identificar isso é encontrando o tipo de servidor através dos cabeçalhos de resposta HTTP e adivinhando a extensão. Por exemplo, se o servidor for Apache, a extensão provavelmente será .php, se for IIS, poderá ser .asp ou .aspx, e assim por diante. Este método não é muito prático, então novamente utilizaremos o ffuf para fuzzing da extensão, semelhante ao fuzzing de diretórios. Em vez de colocar a palavra-chave FUZZ onde estaria o nome do diretório, a colocaremos onde estaria a extensão .FUZZ e usaremos uma wordlist para extensões comuns. Podemos utilizar a seguinte wordlist do SecLists para extensões:

```bash
Gabriel D@htb[/htb]$ ffuf -w /opt/useful/SecLists/Discovery/Web-Content/web-extensions.txt:FUZZ <SNIP>
```

Antes de começarmos o fuzzing, precisamos especificar em qual arquivo essa extensão estará no final! Podemos sempre usar duas wordlists e ter uma palavra-chave única para cada uma, e então fazer FUZZ_1.FUZZ_2 para fuzz para ambos. No entanto, há um arquivo que podemos encontrar na maioria dos sites, que é index.*, então o usaremos como nosso arquivo e fuzzaremos as extensões nele.

Nota: A wordlist que escolhemos já contém um ponto (.), então não precisamos adicionar o ponto após "index" em nosso fuzzing.

Agora, podemos rerodar nosso comando, colocando cuidadosamente nossa palavra-chave FUZZ onde a extensão estaria após index:

```bash
Gabriel D@htb[/htb]$ ffuf -w /opt/useful/SecLists/Discovery/Web-Content/web-extensions.txt:FUZZ -u http://SERVER_IP:PORT/blog/indexFUZZ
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
 :: URL              : http://SERVER_IP:PORT/blog/indexFUZZ
 :: Wordlist         : FUZZ: /opt/useful/SecLists/Discovery/Web-Content/web-extensions.txt
 :: Follow redirects : false
 :: Calibration      : false
 :: Timeout          : 10
 :: Threads          : 5
 :: Matcher          : Response status: 200,204,301,302,307,401,403
________________________________________________

.php                    [Status: 200, Size: 0, Words: 1, Lines: 1]
.phps                   [Status: 403, Size: 283, Words: 20, Lines: 10]
:: Progress: [39/39] :: Job [1/1] :: 0 req/sec :: Duration: [0:00:00] :: Errors: 0 :
```

Obtemos alguns hits, mas apenas .php nos dá uma resposta com código 200. Ótimo! Agora sabemos que este site roda em PHP para começar o fuzzing de arquivos PHP.

### Fuzzing de Páginas

Agora utilizaremos o mesmo conceito de palavras-chave que temos usado com o ffuf, usaremos .php como a extensão, colocaremos nossa palavra-chave FUZZ onde o nome do arquivo deveria estar e usaremos a mesma wordlist que usamos para fuzzing de diretórios:

```bash
Gabriel D@htb[/htb]$ ffuf -w /opt/useful/SecLists/Discovery/Web-Content/directory-list-2.3-small.txt:FUZZ -u http://SERVER_IP:PORT/blog/FUZZ.php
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
 :: URL              : http://SERVER_IP:PORT/blog/FUZZ.php
 :: Wordlist         : FUZZ: /opt/useful/SecLists/Discovery/Web-Content/directory-list-2.3-small.txt
 :: Follow redirects : false
 :: Calibration      : false
 :: Timeout          : 10
 :: Threads          : 40
 :: Matcher          : Response status: 200,204,301,302,307,401,403
________________________________________________

index                   [Status: 200, Size: 0, Words: 1, Lines: 1]
REDACTED                [Status: 200, Size: 465, Words: 42, Lines: 15]
:: Progress: [87651/87651] :: Job [1/1] :: 5843 req/sec :: Duration: [0:00:15] :: Errors: 0 ::
```

Obtemos alguns hits; ambos têm um código HTTP 200, o que significa que podemos acessá-los. index.php tem um tamanho de 0, indicando que é uma página vazia, enquanto o outro não tem, o que significa que tem conteúdo. Podemos visitar qualquer uma dessas páginas para verificar isso.

Espero que isso ajude a entender como utilizar efetivamente o ffuf para fuzzing de extensões de páginas e localizar conteúdo em um site.
