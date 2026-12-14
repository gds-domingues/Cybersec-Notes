---
tipo: curso
notion_id: 1c3b843c69aa81fe99efe5d9358b0269
fonte_url: https://app.notion.com/p/1c3b843c69aa81fe99efe5d9358b0269
titulo_original: Parameter Fuzzing - GET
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Attacking Web Applications with Ffuf/Ffuf Notes/Parameter Fuzzing - GET 1c3b843c69aa81fe99efe5d9358b0269.md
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
# Parameter Fuzzing - GET

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Attacking Web Applications with Ffuf|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Parameter Fuzzing
Página: 10

Se executarmos uma varredura recursiva com ffuf em admin.academy.htb, deveríamos encontrar 

![[99 - Anexos/GDS Defence/attachments/09bd3939-c91a-4e4b-8ba5-328fbe6817da/Untitled.png]]

Se tentarmos acessar esta página, veremos o seguinte:

[http://admin.academy.htb:PORT/admin/admin.php](http://admin.academy.htb:PORT/admin/admin.php)

Isso indica que deve haver algo que identifica os usuários para verificar se têm acesso para ler a bandeira. Não fizemos login, nem temos qualquer cookie que possa ser verificado no backend. Portanto, talvez haja uma chave que possamos passar para a página para ler a bandeira. Tais chaves geralmente são passadas como parâmetro, usando uma requisição HTTP GET ou POST. Esta seção discutirá como fazer fuzzing para esses parâmetros até identificarmos um parâmetro que possa ser aceito pela página.

Dica: Fazer fuzzing em parâmetros pode expor parâmetros não publicados que são acessíveis publicamente. Tais parâmetros tendem a ser menos testados e menos seguros, então é importante testá-los para as vulnerabilidades web que discutimos em outros módulos.

**Fuzzing de Requisição GET**

Assim como fizemos fuzzing em várias partes de um site, usaremos o ffuf para enumerar parâmetros. Vamos começar fazendo fuzzing para requisições GET, que geralmente são passadas imediatamente após a URL, com um símbolo ?, como:

http://admin.academy.htb:PORT/admin/admin.php?param1=chave.

Portanto, tudo o que precisamos fazer é substituir param1 no exemplo acima por FUZZ e executar nossa varredura novamente. Antes de começarmos, no entanto, precisamos escolher uma wordlist apropriada. Novamente, o SecLists tem exatamente isso em /opt/useful/SecLists/Discovery/Web-Content/burp-parameter-names.txt. Com isso, podemos executar nossa varredura.

Mais uma vez, receberemos muitos resultados, então filtraremos o tamanho padrão da resposta que estamos recebendo.

**Fuzzing de Parâmetros - GET**

```
Gabriel D@htb[/htb]$ ffuf -w /opt/useful/SecLists/Discovery/Web-Content/burp-parameter-names.txt:FUZZ -u http://admin.academy.htb:PORT/admin/admin.php?FUZZ=key -fs xxx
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
 :: URL              : http://admin.academy.htb:PORT/admin/admin.php?FUZZ=key
 :: Wordlist         : FUZZ: /opt/useful/SecLists/Discovery/Web-Content/burp-parameter-names.txt
 :: Seguir redirecionamentos : false
 :: Calibração       : false
 :: Tempo limite     : 10
 :: Threads          : 40
 :: Matcher          : Status de resposta: 200,204,301,302,307,401,403
 :: Filtro           : Tamanho da resposta: xxx
________________________________________________

<...CORTADO...>                    [Status: xxx, Tamanho: xxx, Palavras: xxx, Linhas: xxx]
```

Obtemos um retorno positivo. Vamos tentar visitar a página e adicionar este parâmetro GET, e ver se agora conseguimos ler a bandeira:

![[99 - Anexos/GDS Defence/attachments/aa4d70b7-031f-42e3-8182-70d980ffb8e3/Untitled.png]]

Como podemos ver, o único retorno que obtivemos foi marcado como obsoleto e parece não estar mais em uso.
