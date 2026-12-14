---
tipo: curso
notion_id: 1c3b843c69aa8123aa57e206e19ca86c
fonte_url: https://app.notion.com/p/1c3b843c69aa8123aa57e206e19ca86c
titulo_original: Handling SQLMap Errors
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
ultima_edicao_origem: '2025-03-27T17:41:19.189Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/SQLMap Essentials/SQLMap Notes/Handling SQLMap Errors 1c3b843c69aa8123aa57e206e19ca86c.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Bug Bounty Course
modulo: SQLMap Essentials
---
# Handling SQLMap Errors

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#SQLMap Essentials|Bug Bounty Course]]

Tags: Building Attacks
Página: 5

Podemos enfrentar diversos problemas ao configurar o SQLMap ou ao usá-lo com solicitações HTTP. Nesta seção, discutiremos os mecanismos recomendados para encontrar a causa e corrigi-la adequadamente.

### Exibir Erros

O primeiro passo geralmente é ativar a opção `--parse-errors`, para analisar e exibir as mensagens de erro do DBMS (se houver) como parte da execução do programa:

### Lidando com Erros do SQLMap

```
...SNIP...
[16:09:20] [INFO] testing if GET parameter 'id' is dynamic
[16:09:20] [INFO] GET parameter 'id' appears to be dynamic
[16:09:20] [WARNING] parsed DBMS error message: 'SQLSTATE[42000]: Syntax error or access violation: 1064 You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near '))"',),)((' at line 1'
[16:09:20] [INFO] heuristic (basic) test shows that GET parameter 'id' might be injectable (possible DBMS: 'MySQL')
[16:09:20] [WARNING] parsed DBMS error message: 'SQLSTATE[42000]: Syntax error or access violation: 1064 You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version for the right syntax to use near ''YzDZJELylInm' at line 1'
...SNIP...
```

Com esta opção, o SQLMap imprimirá automaticamente o erro do DBMS, proporcionando clareza sobre qual é o problema para que possamos corrigi-lo adequadamente.

### Armazenar o Tráfego

A opção `-t` armazena o conteúdo completo do tráfego em um arquivo de saída:

### Lidando com Erros do SQLMap

```
Gabriel D@htb[/htb]$ sqlmap -u "http://www.target.com/vuln.php?id=1" --batch -t /tmp/traffic.txt

Gabriel D@htb[/htb]$ cat /tmp/traffic.txt
HTTP request [#1]:
GET /?id=1 HTTP/1.1
Host: www.example.com
Cache-control: no-cache
Accept-encoding: gzip,deflate
Accept: */*
User-agent: sqlmap/1.4.9 (http://sqlmap.org)
Connection: close

HTTP response [#1] (200 OK):
Date: Thu, 24 Sep 2020 14:12:50 GMT
Server: Apache/2.4.41 (Ubuntu)
Vary: Accept-Encoding
Content-Encoding: gzip
Content-Length: 914
Connection: close
Content-Type: text/html; charset=UTF-8
URI: http://www.example.com:80/?id=1

<!DOCTYPE html>
<html lang="en">
...SNIP...
```

Como podemos ver na saída acima, o arquivo `/tmp/traffic.txt` agora contém todas as solicitações HTTP enviadas e recebidas. Podemos investigar manualmente essas solicitações para verificar onde o problema está ocorrendo.

### Saída Verbose

Outra flag útil é a opção `-v`, que aumenta o nível de verbosidade da saída do console:

### Lidando com Erros do SQLMap

```
Gabriel D@htb[/htb]$ sqlmap -u "http://www.target.com/vuln.php?id=1" -v 6 --batch
        ___
       __H__
 ___ ___[,]_____ ___ ___  {1.4.9}
|_ -| . [(]     | .'| . |
|___|_  [(]_|_|_|__,|  _|
      |_|V...       |_|   http://sqlmap.org

[*] starting @ 16:17:40 /2020-09-24/
[16:17:40] [DEBUG] cleaning up configuration parameters
[16:17:40] [DEBUG] setting the HTTP timeout
[16:17:40] [DEBUG] setting the HTTP User-Agent header
[16:17:40] [DEBUG] creating HTTP requests opener object
[16:17:40] [DEBUG] resolving hostname 'www.example.com'
[16:17:40] [INFO] testing connection to the target URL
[16:17:40] [TRAFFIC OUT] HTTP request [#1]:
GET /?id=1 HTTP/1.1
Host: www.example.com
Cache-control: no-cache
Accept-encoding: gzip,deflate
Accept: */*
User-agent: sqlmap/1.4.9 (http://sqlmap.org)
Connection: close

[16:17:40] [DEBUG] declared web page charset 'utf-8'
[16:17:40] [TRAFFIC IN] HTTP response [#1] (200 OK):
Date: Thu, 24 Sep 2020 14:17:40 GMT
Server: Apache/2.4.41 (Ubuntu)
Vary: Accept-Encoding
Content-Encoding: gzip
Content-Length: 914
Connection: close
Content-Type: text/html; charset=UTF-8
URI: http://www.example.com:80/?id=1

<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, shrink-to-fit=no">
  <meta name="description" content="">
  <meta name="author" content="">
  <link href="vendor/bootstrap/css/bootstrap.min.css" rel="stylesheet">
  <title>SQLMap Essentials - Case1</title>
</head>
<body>
...SNIP...
```

Como podemos ver, a opção `-v 6` imprimirá diretamente todos os erros e a solicitação HTTP completa no terminal, permitindo acompanhar tudo o que o SQLMap está fazendo em tempo real.

### Usando Proxy

Finalmente, podemos utilizar a opção `--proxy` para redirecionar todo o tráfego através de um proxy (MiTM) (por exemplo, Burp). Isso roteará todo o tráfego do SQLMap através do Burp, permitindo que investiguemos manualmente todas as solicitações, repitamos-as e utilizemos todos os recursos do Burp com essas solicitações:

```
Gabriel D@htb[/htb]$ sqlmap -u "http://www.target.com/vuln.php?id=1" --proxy="http://127.0.0.1:8080" --batch
```

Assim, podemos monitorar e manipular o tráfego para identificar e corrigir problemas mais facilmente.

![[99 - Anexos/GDS Defence/attachments/b4bfc3d6-97c5-4dd2-98be-0505ca7f4879/Untitled.png]]
