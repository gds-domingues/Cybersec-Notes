---
tipo: curso
notion_id: 1c3b843c69aa81648b5fc14e6f45f8a8
fonte_url: https://app.notion.com/p/1c3b843c69aa81648b5fc14e6f45f8a8
titulo_original: Running SQLMap on an HTTP Request
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- SQLMap Essentials
- SQLMap Notes
tags_originais:
- Building Attacks
ultima_edicao_origem: '2025-03-27T17:41:19.187Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/protocolos-de-rede
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/SQLMap Essentials/SQLMap Notes/Running SQLMap on an HTTP Request 1c3b843c69aa81648b5fc14e6f45f8a8.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 02 - Redes e telecomunicações
papel_estudo: aula
curso: Bug Bounty Course
modulo: SQLMap Essentials
areas_relacionadas:
- area/redes-e-telecomunicacoes
---
# Running SQLMap on an HTTP Request

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#SQLMap Essentials|Bug Bounty Course]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

Tags: Building Attacks
Página: 4

**Opções e Comandos do SQLMap**

O SQLMap possui inúmeras opções e switches que podem ser usados para configurar adequadamente a solicitação (HTTP) antes de seu uso.

Em muitos casos, erros simples, como esquecer de fornecer valores adequados de cookies, complicar a configuração com uma linha de comando extensa ou declarar incorretamente dados POST formatados, impedirão a detecção e exploração correta da vulnerabilidade de SQLi potencial.

### Comandos cURL

Uma das melhores e mais fáceis maneiras de configurar corretamente uma solicitação SQLMap contra o alvo específico (ou seja, solicitação web com parâmetros dentro) é utilizando a função Copiar como cURL dentro do painel de desenvolvedor do Chrome, Edge ou Firefox: 

![[99 - Anexos/GDS Defence/attachments/7de9acdd-f214-400e-a540-61ddd61fc11c/Untitled.png]]

Colando o conteúdo da área de transferência (Ctrl-V) na linha de comando e alterando o comando original curl para sqlmap, podemos usar o SQLMap com o comando curl idêntico:

### Executando o SQLMap em uma Solicitação HTTP

```
Gabriel D@htb[/htb]$ sqlmap 'http://www.example.com/?id=1' -H 'User-Agent: Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:80.0) Gecko/20100101 Firefox/80.0' -H 'Accept: image/webp,*/*' -H 'Accept-Language: en-US,en;q=0.5' --compressed -H 'Connection: keep-alive' -H 'DNT: 1'
```

Ao fornecer dados para testes ao SQLMap, deve haver um valor de parâmetro que poderia ser avaliado quanto à vulnerabilidade SQLi ou opções/switches especializados para a localização automática de parâmetros (por exemplo, --crawl, --forms ou -g).

### Solicitações GET/POST

No cenário mais comum, os parâmetros GET são fornecidos com o uso da opção -u/--url, como no exemplo anterior. Quanto ao teste de dados POST, a flag --data pode ser usada da seguinte forma:

### Executando o SQLMap em uma Solicitação HTTP

```
Gabriel D@htb[/htb]$ sqlmap 'http://www.example.com/' --data 'uid=1&name=test'
```

Nesses casos, os parâmetros POST uid e name serão testados quanto à vulnerabilidade SQLi. Por exemplo, se tivermos uma indicação clara de que o parâmetro uid é propenso a uma vulnerabilidade SQLi, poderíamos restringir os testes apenas a este parâmetro usando -p uid. Caso contrário, poderíamos marcá-lo dentro dos dados fornecidos com o uso de um marcador especial * da seguinte forma:

### Executando o SQLMap em uma Solicitação HTTP

```
Gabriel D@htb[/htb]$ sqlmap 'http://www.example.com/' --data 'uid=1*&name=test'
```

### Solicitações HTTP Completas

Se precisarmos especificar uma solicitação HTTP complexa com vários valores de cabeçalho diferentes e um corpo POST longo, podemos usar a flag -r. Com essa opção, o SQLMap é fornecido com o "arquivo de solicitação", contendo toda a solicitação HTTP dentro de um único arquivo textual. Em um cenário comum, tal solicitação HTTP pode ser capturada dentro de um aplicativo proxy especializado (por exemplo, Burp) e escrita no arquivo de solicitação, da seguinte forma:

![[99 - Anexos/GDS Defence/attachments/efc28695-873f-42b7-bbaf-a64f33c87463/Untitled.png]]

**Solicitação burp**

Um exemplo de uma solicitação HTTP capturada com o Burp seria:

```
GET /?id=1 HTTP/1.1
Host: www.example.com
User-Agent: Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:80.0) Gecko/20100101 Firefox/80.0
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8
Accept-Language: en-US,en;q=0.5
Accept-Encoding: gzip, deflate
Connection: close
Upgrade-Insecure-Requests: 1
DNT: 1
If-Modified-Since: Thu, 17 Oct 2019 07:18:26 GMT
If-None-Match: "3147526947"
Cache-Control: max-age=0
```

Podemos copiar manualmente a solicitação HTTP do Burp e escrevê-la em um arquivo, ou clicar com o botão direito na solicitação dentro do Burp e escolher Copiar para arquivo. Outra maneira de capturar a solicitação HTTP completa seria através do uso do navegador, como mencionado anteriormente na seção, e escolher a opção Copiar > Copiar cabeçalhos de solicitação e, em seguida, colar a solicitação em um arquivo.

Para executar o SQLMap com um arquivo de solicitação HTTP, usamos a flag -r da seguinte forma:

### Executando o SQLMap em uma Solicitação HTTP

```
shellCopy code
Gabriel D@htb[/htb]$ sqlmap -r req.txt
        ___
       __H__
 ___ ___["]_____ ___ ___  {1.4.9}
|_ -| . [(]     | .'| . |
|___|_  [.]_|_|_|__,|  _|
      |_|V...       |_|   http://sqlmap.org

shellCopy code
[*] starting @ 14:32:59 /2020-09-11/
[14:32:59] [INFO] parsing HTTP request from 'req.txt'
[14:32:59] [INFO] testing connection to the target URL
[14:32:59] [INFO] testing if the target URL content is stable
[14:33:00] [INFO] target URL content is stable
```

Dica: semelhantemente ao caso com a opção '--data', dentro do arquivo de solicitação salvo, podemos especificar o parâmetro que queremos injetar com um asterisco (*), como '/?id=*'.

### Solicitações SQLMap Personalizadas

Se quisermos criar solicitações complicadas manualmente, há numerosos switches e opções para ajustar o SQLMap.

Por exemplo, se houver uma necessidade de especificar o valor de cookie (sessão) para PHPSESSID=ab4530f4a7d10448457fa8b0eadac29c, a opção --cookie seria usada da seguinte forma:

### Executando o SQLMap em uma Solicitação HTTP

```
Gabriel D@htb[/htb]$ sqlmap ... --cookie='PHPSESSID=ab4530f4a7d10448457fa8b0eadac29c'
```

O mesmo efeito pode ser obtido com o uso da opção -H/--header:

### Executando o SQLMap em uma Solicitação HTTP

```
Gabriel D@htb[/htb]$ sqlmap ... -H='Cookie:PHPSESSID=ab4530f4a7d10448457fa8b0eadac29c'
```

Podemos aplicar o mesmo a opções como --host, --referer, e -A/--user-agent, que são usadas para especificar os mesmos valores dos cabeçalhos HTTP.

Além disso, há um switch --random-agent projetado para selecionar aleatoriamente um valor de cabeçalho User-agent do banco de dados incluído de valores regulares de navegador. Este é um switch importante para lembrar, pois mais e mais soluções de proteção descartam automaticamente todo o tráfego HTTP contendo o valor padrão reconhecível do User-agent do SQLMap (por exemplo, User-agent: sqlmap/1.4.9.12#dev ([http://sqlmap.org](http://sqlmap.org/))). Alternativamente, o switch --mobile pode ser usado para imitar o smartphone usando esse mesmo valor de cabeçalho.

Enquanto o SQLMap, por padrão, direciona apenas os parâmetros HTTP, é possível testar os cabeçalhos quanto à vulnerabilidade SQLi. A maneira mais fácil é especificar a marca de injeção "customizada" após o valor do cabeçalho (por exemplo, --cookie="id=1*"). O mesmo princípio se aplica a qualquer outra parte da solicitação.

Além disso, se quisermos especificar um método HTTP alternativo, diferente de GET e POST (por exemplo, PUT), podemos utilizar a opção --method, da seguinte forma:

### Executando o SQLMap em uma Solicitação HTTP

```
Gabriel D@htb[/htb]$ sqlmap -u www.target.com --data='id=1' --method PUT
```

### Solicitações HTTP Personalizadas

Além do estilo mais comum de corpo POST form-data (por exemplo, id=1), o SQLMap também suporta solicitações HTTP formatadas em JSON (por exemplo, {"id":1}) e XML (por exemplo, <element><id>1</id></element>).

O suporte para esses formatos é implementado de maneira "relaxada"; portanto, não há restrições rígidas sobre como os valores dos parâmetros são armazenados dentro. Caso o corpo POST seja relativamente simples e curto, a opção --data será suficiente.

No entanto, no caso de um corpo POST complexo ou longo, podemos usar novamente a opção -r:

### Executando o SQLMap em uma Solicitação HTTP

```
shellCopy code
Gabriel D@htb[/htb]$ cat req.txt
HTTP / HTTP/1.0
Host: www.example.com

{
  "data": [{
    "type": "articles",
    "id": "1",
    "attributes": {
      "title": "Example JSON",
      "body": "Just an example",
      "created": "2020-05-22T14:56:29.000Z",
      "updated": "2020-05-22T14:56:28.000Z"
    },
    "relationships": {
      "author": {
        "data": {"id": "42", "type": "user"}
      }
    }
  }]
}

```

### Executando o SQLMap em uma Solicitação HTTP

```
shellCopy code
Gabriel D@htb[/htb]$ sqlmap -r req.txt
        ___
       __H__
 ___ ___[(]_____ ___ ___  {1.4.9}
|_ -| . [)]     | .'| . |
|___|_  [']_|_|_|__,|  _|
      |_|V...       |_|   http://sqlmap.org

[*] starting @ 00:03:44 /2020-09-15/
[00:03:44] [INFO] parsing HTTP request from 'req.txt'
JSON data found in HTTP body. Do you want to process it? [Y/n/q]
[00:03:45] [INFO] testing connection to the target URL
[00:03:45] [INFO] testing if the target URL content is stable
[00:03:46] [INFO] testing if HTTP parameter 'JSON type' is dynamic
[00:03:46] [WARNING] HTTP parameter 'JSON type' does not appear to be dynamic
[00:03:46] [WARNING] heuristic (basic) test shows that HTTP parameter 'JSON type' might not be injectable
```
