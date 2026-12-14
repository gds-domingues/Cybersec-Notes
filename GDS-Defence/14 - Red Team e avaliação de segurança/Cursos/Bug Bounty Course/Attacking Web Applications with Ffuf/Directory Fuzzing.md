---
tipo: curso
notion_id: 1c3b843c69aa8185bc7ed633de6c89e3
fonte_url: https://app.notion.com/p/1c3b843c69aa8185bc7ed633de6c89e3
titulo_original: Directory Fuzzing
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Attacking Web Applications with Ffuf/Ffuf Notes/Directory Fuzzing 1c3b843c69aa8185bc7ed633de6c89e3.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 08 - Segurança de aplicações e produtos
papel_estudo: aula
curso: Bug Bounty Course
modulo: Attacking Web Applications with Ffuf
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Directory Fuzzing

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Attacking Web Applications with Ffuf|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Basic Fuzzing
Página: 3

### Utilizando Ffuf para Fuzzing de Diretórios Web

Agora que entendemos o conceito de Fuzzing Web e conhecemos nossa wordlist, estamos prontos para começar a usar o ffuf para encontrar diretórios de websites.

### Ffuf

O ffuf está pré-instalado em sua instância PwnBox. Se você deseja usá-lo em sua própria máquina, pode instalar com "apt install ffuf -y" ou baixá-lo e usá-lo de seu repositório GitHub. Como novo usuário dessa ferramenta, começaremos emitindo o comando ffuf -h para ver como as ferramentas podem ser utilizadas:

```bash
Gabriel D@htb[/htb]$ ffuf -h
```

```sql
HTTP OPTIONS:
  -H               Header `"Name: Value"`, separated by colon. Multiple -H flags are accepted.
  -X               HTTP method to use (default: GET)
  -b               Cookie data `"NAME1=VALUE1; NAME2=VALUE2"` for copy as curl functionality.
  -d               POST data
  -recursion       Scan recursively. Only FUZZ keyword is supported, and URL (-u) has to end in it. (default: false)
  -recursion-depth Maximum recursion depth. (default: 0)
  -u               Target URL
...SNIP...

MATCHER OPTIONS:
  -mc              Match HTTP status codes, or "all" for everything. (default: 200,204,301,302,307,401,403)
  -ms              Match HTTP response size
...SNIP...

FILTER OPTIONS:
  -fc              Filter HTTP status codes from response. Comma separated list of codes and ranges
  -fs              Filter HTTP response size. Comma separated list of sizes and ranges
...SNIP...

INPUT OPTIONS:
...SNIP...
  -w               Wordlist file path and (optional) keyword separated by colon. eg. '/path/to/wordlist:KEYWORD'

OUTPUT OPTIONS:
  -o               Write output to file
...SNIP...

EXAMPLE USAGE:
  Fuzz file paths from wordlist.txt, match all responses but filter out those with content-size 42.
  Colored, verbose output.
    ffuf -w wordlist.txt -u https://example.org/FUZZ -mc all -fs 42 -c -v
...SNIP...
```

Como podemos ver, a saída de ajuda é extensa, então mantivemos apenas as opções que podem se tornar relevantes para nós neste módulo.

### Fuzzing de Diretórios

Conforme podemos ver no exemplo acima, as duas opções principais são -w para wordlists e -u para a URL. Podemos atribuir uma wordlist a uma palavra-chave para nos referirmos a ela onde queremos fuzzar. Por exemplo, podemos escolher nossa wordlist e atribuir a palavra-chave FUZZ adicionando

depois dela:

```bash
Gabriel D@htb[/htb]$ ffuf -w /opt/useful/SecLists/Discovery/Web-Content/directory-list-2.3-small.txt:FUZZ
```

Agora, para fuzzar diretórios da web, podemos colocar a palavra-chave FUZZ onde o diretório estaria dentro de nossa URL, com:

```bash
Gabriel D@htb[/htb]$ ffuf -w <SNIP> -u http://SERVER_IP:PORT/FUZZ
```

Agora, vamos iniciar nosso alvo na questão abaixo e executar nosso comando final nele:

```bash
Gabriel D@htb[/htb]$ ffuf -w /opt/useful/SecLists/Discovery/Web-Content/directory-list-2.3-small.txt:FUZZ -u http://SERVER_IP:PORT/FUZZ
```

```yaml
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
 :: Follow redirects : false
 :: Calibration      : false
 :: Timeout          : 10
 :: Threads          : 40
 :: Matcher          : Response status: 200,204,301,302,307,401,403
________________________________________________

<SNIP>
blog                    [Status: 301, Size: 326, Words: 20, Lines: 10]
:: Progress: [87651/87651] :: Job [1/1] :: 9739 req/sec :: Duration: [0:00:09] :: Errors: 0 ::
```

Vemos que o ffuf testou quase 90 mil URLs em menos de 10 segundos. Essa velocidade pode variar dependendo da sua velocidade de internet e ping se você estiver usando o ffuf em sua máquina, mas ainda assim deve ser extremamente rápida.

Podemos até acelerá-la se estivermos com pressa, aumentando o número de threads para 200, por exemplo, com -t 200, mas isso não é recomendado, especialmente ao ser usado em um site remoto, pois pode causar interrupções e até negação de serviço, ou derrubar sua conexão com a internet em casos graves. Obtemos alguns resultados e podemos visitar um deles para verificar se ele existe:

```arduino
http://SERVER_IP:PORT/blog
```

![[99 - Anexos/GDS Defence/attachments/00e5d0dc-3f76-4b16-8c01-ba4d7a75ee68/Untitled.png]]

Recebemos uma página vazia, indicando que o diretório não possui uma página dedicada, mas também mostra que temos acesso a ele, pois não recebemos um código HTTP 404 Not Found ou 403 Access Denied. Na próxima seção, procuraremos páginas sob este diretório para ver se ele está realmente vazio ou possui arquivos e páginas ocultas.

Espero que isso ajude a entender como utilizar efetivamente o ffuf para encontrar diretórios de websites através de fuzzing.
