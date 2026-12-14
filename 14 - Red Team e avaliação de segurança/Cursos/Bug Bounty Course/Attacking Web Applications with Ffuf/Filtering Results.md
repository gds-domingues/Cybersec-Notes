---
tipo: curso
notion_id: 1c3b843c69aa81a89e75f6d41bbdd8a8
fonte_url: https://app.notion.com/p/1c3b843c69aa81a89e75f6d41bbdd8a8
titulo_original: Filtering Results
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
- Domain Fuzzing
ultima_edicao_origem: '2025-03-27T17:41:19.108Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Attacking Web Applications with Ffuf/Ffuf Notes/Filtering Results 1c3b843c69aa81a89e75f6d41bbdd8a8.md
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
# Filtering Results

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Attacking Web Applications with Ffuf|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Domain Fuzzing
Página: 9

Até agora, não estávamos aplicando nenhum filtro ao nosso ffuf, e os resultados são automaticamente filtrados por padrão pelo seu código HTTP, que filtra o código 404 NOT FOUND e mantém o restante. No entanto, como vimos em nossa execução anterior do ffuf, podemos obter muitas respostas com código 200. Portanto, neste caso, precisaremos filtrar os resultados com base em outro fator, que aprenderemos nesta seção.

**Filtragem**

Ffuf oferece a opção de corresponder ou filtrar um código HTTP específico, tamanho da resposta ou quantidade de palavras. Podemos ver isso com `ffuf -h`:

```
  Filtrando Resultados
Gabriel D@htb[/htb]$ ffuf -h
...CORTADO...
OPÇÕES DE MATCHER:
  -mc              Correspondência de códigos de status HTTP, ou "all" para tudo. (padrão: 200,204,301,302,307,401,403)
  -ml              Correspondência de quantidade de linhas na resposta
  -mr              Correspondência de expressão regular
  -ms              Correspondência de tamanho de resposta HTTP
  -mw              Correspondência de quantidade de palavras na resposta

OPÇÕES DE FILTRO:
  -fc              Filtra códigos de status HTTP da resposta. Lista separada por vírgulas de códigos e intervalos
  -fl              Filtra por quantidade de linhas na resposta. Lista separada por vírgulas de contagens de linhas e intervalos
  -fr              Filtra por expressão regular
  -fs              Filtra por tamanho de resposta HTTP. Lista separada por vírgulas de tamanhos e intervalos
  -fw              Filtra por quantidade de palavras na resposta. Lista separada por vírgulas de contagens de palavras e intervalos
...CORTADO...
```

Neste caso, não podemos usar a correspondência, pois não sabemos qual seria o tamanho da resposta dos outros VHosts. Sabemos o tamanho da resposta dos resultados incorretos, que, como visto no teste acima, é 900, e podemos filtrá-lo com `-fs 900`. Agora, vamos repetir o mesmo comando anterior, adicionando essa flag acima, e ver o que obtemos:

```
  Filtrando Resultados
Gabriel D@htb[/htb]$ ffuf -w /opt/useful/SecLists/Discovery/DNS/subdomains-top1million-5000.txt:FUZZ -u http://academy.htb:PORT/ -H 'Host: FUZZ.academy.htb' -fs 900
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

 :: Método           : GET
 :: URL              : http://academy.htb:PORT/
 :: Wordlist         : FUZZ: /opt/useful/SecLists/Discovery/DNS/subdomains-top1million-5000.txt
 :: Header           : Host: FUZZ.academy.htb
 :: Seguir redirecionamentos : false
 :: Calibração       : false
 :: Tempo limite     : 10
 :: Threads          : 40
 :: Matcher          : Status de resposta: 200,204,301,302,307,401,403
 :: Filtro           : Tamanho da resposta: 900
________________________________________________

<...CORTADO...>
admin                   [Status: 200, Tamanho: 0, Palavras: 1, Linhas: 1]
:: Progresso: [4997/4997] :: Trabalho [1/1] :: 1249 req/seg :: Duração: [0:00:04] :: Erros: 0 ::
```

Podemos verificar isso visitando a página e verificando se conseguimos nos conectar

https://admin.academy.htb:PORT/

Nota 1: Não se esqueça de adicionar "admin.academy.htb" ao "/etc/hosts".

Nota 2: Se seu exercício foi reiniciado, verifique se ainda tem a porta correta ao visitar o website.

Vemos que podemos acessar a página, mas recebemos uma página vazia, ao contrário do que obtivemos com academy.htb, confirmando assim que este é de fato um VHost diferente. Podemos até visitar https://admin.academy.htb:PORT/blog/index.php e veremos que receberemos um 404 PÁGINA NÃO ENCONTRADA, confirmando que estamos agora em um VHost diferente.

Tente executar uma varredura recursiva em admin.academy.htb e veja quais páginas você consegue ident
