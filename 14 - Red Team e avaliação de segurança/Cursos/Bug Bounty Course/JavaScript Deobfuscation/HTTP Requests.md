---
tipo: curso
notion_id: 1c3b843c69aa8121abfbda0abda4e4d6
fonte_url: https://app.notion.com/p/1c3b843c69aa8121abfbda0abda4e4d6
titulo_original: HTTP Requests
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- JavaScript Deobfuscation
- Java Deobfuscation Notes
tags_originais:
- Examples
ultima_edicao_origem: '2025-03-27T17:42:17.388Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/protocolos-de-rede
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/JavaScript Deobfuscation/Java Deobfuscation Notes/HTTP Requests 1c3b843c69aa8121abfbda0abda4e4d6.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 02 - Redes e telecomunicações
papel_estudo: aula
curso: Bug Bounty Course
modulo: JavaScript Deobfuscation
areas_relacionadas:
- area/redes-e-telecomunicacoes
---
# HTTP Requests

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#JavaScript Deobfuscation|Bug Bounty Course]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

Tags: Examples
Página: 8

**Na seção anterior, descobrimos que a função principal de** `secret.js` **está enviando uma requisição POST vazia para** `/serial.php`. **Nesta seção, tentaremos fazer o mesmo usando o** `cURL` **para enviar uma requisição POST para** `/serial.php`. **Para aprender mais sobre** `cURL` **e requisições web, você pode conferir o módulo** *Web Requests*.

**cURL**

`cURL` **é uma poderosa ferramenta de linha de comando usada em distribuições Linux, macOS e até mesmo nas versões mais recentes do Windows PowerShell. Podemos solicitar qualquer site simplesmente fornecendo sua URL, e obteremos o conteúdo em formato de texto, como segue:** **Requisições HTTP**

```
Gabriel D@htb[/htb]$ curl http://SERVER_IP:PORT/

</html>
<!DOCTYPE html>

<head>
    <title>Secret Serial Generator</title>
    <style>
        *,
        html {
            margin: 0;
            padding: 0;
            border: 0;
...SNIP...
        <h1>Secret Serial Generator</h1>
        <p>This page generates secret serials!</p>
    </div>
</body>

</html
```

**Este é o mesmo HTML que analisamos quando verificamos o código-fonte na primeira seção.** **Requisição POST**

**Para enviar uma requisição POST, devemos adicionar a flag** `-X POST` **ao nosso comando, e isso enviará uma requisição POST:** **Requisições HTTP**

```
Gabriel D@htb[/htb]$ curl -s http://SERVER_IP:PORT/ -X POST
```

**Dica: Adicionamos a flag** `-s` **para reduzir a desordem na resposta com dados desnecessários**

**No entanto, requisições POST geralmente contêm dados POST. Para enviar dados, podemos usar a flag** `-d "param1=sample"` **e incluir nossos dados para cada parâmetro, como segue:** **Requisições HTTP**

```
Gabriel D@htb[/htb]$ curl -s http://SERVER_IP:PORT/ -X POST -d "param1=sample"
```

**Agora que sabemos como usar** `cURL` **para enviar requisições POST básicas, na próxima seção, utilizaremos isso para replicar o que o** `server.js` **está fazendo para entender melhor seu propósito.**
