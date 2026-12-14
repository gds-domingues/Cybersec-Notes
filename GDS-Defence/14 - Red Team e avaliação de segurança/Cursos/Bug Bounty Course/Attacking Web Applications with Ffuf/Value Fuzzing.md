---
tipo: curso
notion_id: 1c3b843c69aa8103bd3bfa29f665e001
fonte_url: https://app.notion.com/p/1c3b843c69aa8103bd3bfa29f665e001
titulo_original: Value Fuzzing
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
ultima_edicao_origem: '2025-03-27T17:41:19.108Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Attacking Web Applications with Ffuf/Ffuf Notes/Value Fuzzing 1c3b843c69aa8103bd3bfa29f665e001.md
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
# Value Fuzzing

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Attacking Web Applications with Ffuf|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Parameter Fuzzing
Página: 12

Depois de fazer fuzzing em um parâmetro funcional, agora precisamos fazer fuzzing no valor correto que retornará o conteúdo da bandeira que precisamos. Esta seção discutirá o fuzzing para valores de parâmetros, que deve ser bastante semelhante ao fuzzing para parâmetros, uma vez que desenvolvemos nossa lista de palavras.

Lista de Palavras Personalizada
Quando se trata de fuzzing para valores de parâmetros, nem sempre encontramos uma lista de palavras pré-feita que funcione para nós, pois cada parâmetro espera um tipo específico de valor.

Para alguns parâmetros, como nomes de usuário, podemos encontrar uma lista de palavras pré-feita para potenciais nomes de usuário, ou podemos criar a nossa própria com base nos usuários que podem estar utilizando o site. Para tais casos, podemos procurar várias listas de palavras no diretório seclists e tentar encontrar uma que contenha valores correspondentes ao parâmetro que estamos mirando. Em outros casos, como parâmetros personalizados, podemos ter que desenvolver nossa própria lista de palavras. Neste caso, podemos supor que o parâmetro id pode aceitar um tipo de entrada numérica. Esses ids podem estar em um formato personalizado, ou podem ser sequenciais, como de 1 a 1000 ou de 1 a 1000000, e assim por diante. Vamos começar com uma lista de palavras contendo todos os números de 1 a 1000.

Existem muitas maneiras de criar esta lista de palavras, desde digitar manualmente os IDs em um arquivo, até escrever um script usando Bash ou Python. A forma mais simples é usar o seguinte comando em Bash que escreve todos os números de 1 a 1000 em um arquivo:

**Fuzzing de Valores**

```
Gabriel D@htb[/htb]$ for i in $(seq 1 1000); do echo $i >> ids.txt; done
```

Depois de executar nosso comando, nossa lista de palavras estará pronta:

**Fuzzing de Valores**

```
Gabriel D@htb[/htb]$ cat ids.txt

1
2
3
4
5
6
<...CORTADO...>
```

Agora podemos prosseguir para o fuzzing dos valores.

**Fuzzing de Valores**

```
Gabriel D@htb[/htb]$ ffuf -w ids.txt:FUZZ -u http://admin.academy.htb:PORT/admin/admin.php -X POST -d 'id=FUZZ' -H 'Content-Type: application/x-www-form-urlencoded' -fs xxx
```

```
        /'___\  /'___\           /'___\
       /\ \__/ /\ \__/  __  __  /\ \__/
       \ \ ,__\\ \ ,__\/\ \/\ \ \ \ ,__\
        \ \ \_/ \ \ \_/\ \ \_\ \ \ \ \_/
         \ \_\   \ \_\  \ \____/  \ \_\
          \/_/    \/_/   \/___/    \/_/

       v1.0.2
________________________________________________

 :: Método           : POST
 :: URL              : http://admin.academy.htb:30794/admin/admin.php
 :: Cabeçalho        : Content-Type: application/x-www-form-urlencoded
 :: Dados            : id=FUZZ
 :: Seguir redirecionamentos : false
 :: Calibração       : false
 :: Tempo limite     : 10
 :: Threads          : 40
 :: Matcher          : Status de resposta: 200,204,301,302,307,401,403
 :: Filtro           : Tamanho da resposta: xxx
________________________________________________

<...CORTADO...>                      [Status: xxx, Tamanho: xxx, Palavras: xxx, Linhas: xxx]
```

Vemos que obtivemos um acerto imediato. Finalmente, podemos enviar outra requisição POST usando curl, como fizemos na seção anterior, usar o valor de id que acabamos de encontrar, e obter a bandeira.
