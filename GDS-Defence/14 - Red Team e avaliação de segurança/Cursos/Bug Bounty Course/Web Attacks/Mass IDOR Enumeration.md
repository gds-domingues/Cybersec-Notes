---
tipo: curso
notion_id: 1c3b843c69aa81bd93aac3d5daee78b6
fonte_url: https://app.notion.com/p/1c3b843c69aa81bd93aac3d5daee78b6
titulo_original: Mass IDOR Enumeration
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Web Attacks
- Web Attacks Notes
tags_originais:
- Insecure Direct Object References (IDOR)
ultima_edicao_origem: '2025-03-27T17:41:10.475Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/seguranca-web
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Web Attacks/Web Attacks Notes/Mass IDOR Enumeration 1c3b843c69aa81bd93aac3d5daee78b6.md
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
modulo: Web Attacks
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Mass IDOR Enumeration

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Web Attacks|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Insecure Direct Object References (IDOR)
Página: 8

### Explorando Vulnerabilidades IDOR

Explorar vulnerabilidades IDOR pode ser fácil em alguns casos, mas muito desafiador em outros. Após identificar um potencial IDOR, podemos começar a testá-lo com técnicas básicas para verificar se ele expõe dados adicionais. Em ataques IDOR avançados, precisamos entender melhor como a aplicação web funciona, como calcula suas referências de objetos e como funciona seu sistema de controle de acesso para realizar ataques avançados que podem não ser exploráveis com técnicas básicas.

Vamos discutir várias técnicas para explorar vulnerabilidades IDOR, desde enumeração básica até coleta em massa de dados e elevação de privilégios de usuário.

### Parâmetros Inseguros

Vamos começar com um exemplo básico que ilustra uma vulnerabilidade IDOR típica. O exercício abaixo é um aplicativo de gerenciamento de funcionários que hospeda registros de funcionários:

![[99 - Anexos/GDS Defence/attachments/8bf2edf9-923d-40bd-8a85-10fc7d76972f/Untitled.png]]

Suponhamos que estamos logados como um funcionário com `uid=1` para simplificar as coisas. Isso exigiria que nos logássemos com credenciais em uma aplicação real, mas o restante do ataque seria o mesmo. Depois de clicar em Documentos, somos redirecionados para:

![[99 - Anexos/GDS Defence/attachments/7328b8eb-e20c-44f2-9070-fe463f6aac73/Untitled.png]]

Quando chegamos à página de Documentos, vemos vários documentos que pertencem ao nosso usuário. Estes podem ser arquivos enviados por nosso usuário ou arquivos definidos para nós por outro departamento (por exemplo, Departamento de RH). Ao verificar os links dos arquivos, vemos que eles têm nomes individuais:

```bash
/documents/Invoice_1_09_2021.pdf
/documents/Report_1_10_2021.pdf
```

Observamos que os arquivos têm um padrão de nome previsível, pois os nomes dos arquivos parecem usar o `uid` do usuário e o mês/ano como parte do nome do arquivo, o que pode nos permitir buscar arquivos para outros usuários. Este é o tipo mais básico de vulnerabilidade IDOR e é chamado de IDOR de arquivo estático. No entanto, para fuzzar arquivos de forma eficaz, precisaríamos supor que todos começam com "Invoice" ou "Report", o que pode revelar alguns arquivos, mas não todos. Portanto, vamos procurar uma vulnerabilidade IDOR mais sólida.

Vemos que a página está definindo nosso `uid` com um parâmetro GET na URL como `documents.php?uid=1`. Se a aplicação web usar esse parâmetro GET `uid` como uma referência direta aos registros dos funcionários que deve exibir, podemos ser capazes de visualizar documentos de outros funcionários simplesmente alterando esse valor. Se o back-end da aplicação web tiver um sistema de controle de acesso adequado, receberemos algum tipo de Acesso Negado. No entanto, dado que a aplicação web passa nosso `uid` em texto claro como uma referência direta, isso pode indicar um design ruim da aplicação web, levando ao acesso arbitrário aos registros dos funcionários.

Quando tentamos alterar o `uid` para `?uid=2`, não notamos diferença na saída da página, pois ainda estamos recebendo a mesma lista de documentos e podemos supor que ainda retorna nossos próprios documentos:

![[99 - Anexos/GDS Defence/attachments/ec409671-abc1-4427-b91e-dcb2404739c7/Untitled.png]]

No entanto, devemos estar atentos aos detalhes da página durante qualquer teste de penetração web e sempre manter um olho no código-fonte e no tamanho da página. Se olharmos para os arquivos vinculados, ou se clicarmos neles para visualizá-los, notaremos que são, de fato, arquivos diferentes, que parecem ser os documentos pertencentes ao funcionário com `uid=2`:

```bash
/documents/Invoice_2_08_2020.pdf
/documents/Report_2_12_2020.pdf
```

Esse é um erro comum encontrado em aplicações web com vulnerabilidades IDOR, pois colocam o parâmetro que controla quais documentos de usuários mostrar sob nosso controle enquanto não têm um sistema de controle de acesso no back-end. Outro exemplo é usar um parâmetro de filtro para exibir apenas documentos de um usuário específico (por exemplo, `uid_filter=1`), que também pode ser manipulado para mostrar documentos de outros usuários ou até mesmo completamente removido para mostrar todos os documentos de uma vez.

### Enumeração em Massa

Podemos tentar acessar manualmente outros documentos de funcionários com `uid=3`, `uid=4`, e assim por diante. No entanto, acessar arquivos manualmente não é eficiente em um ambiente real com centenas ou milhares de funcionários. Portanto, podemos usar uma ferramenta como Burp Intruder ou ZAP Fuzzer para recuperar todos os arquivos ou escrever um pequeno script bash para baixar todos os arquivos, que é o que faremos.

Podemos clicar em [CTRL+SHIFT+C] no Firefox para habilitar o inspetor de elementos e, em seguida, clicar em qualquer um dos links para visualizar seu código-fonte HTML, obtendo o seguinte:

```html
<li class='pure-tree_link'><a href='/documents/Invoice_3_06_2020.pdf' target='_blank'>Invoice</a></li>
<li class='pure-tree_link'><a href='/documents/Report_3_01_2020.pdf' target='_blank'>Report</a></li>
```

Podemos escolher qualquer palavra única para conseguir buscar o link do arquivo. No nosso caso, vemos que cada link começa com `<li class='pure-tree_link'>`, então podemos usar `curl` para a página e buscar por essa linha, como segue:

```bash
$ curl -s "http://SERVER_IP:PORT/documents.php?uid=1" | grep "<li class='pure-tree_link'>"
```

```php
<li class='pure-tree_link'><a href='/documents/Invoice_3_06_2020.pdf' target='_blank'>Invoice</a></li>
<li class='pure-tree_link'><a href='/documents/Report_3_01_2020.pdf' target='_blank'>Report</a></li>
```

Como podemos ver, conseguimos capturar os links dos documentos com sucesso. Agora, podemos usar comandos bash específicos para remover as partes extras e obter apenas os links dos documentos na saída. No entanto, é uma prática melhor usar um padrão Regex que corresponda às strings entre `/document` e `.pdf`, o que podemos usar com `grep` para obter apenas os links dos documentos, como segue:

```bash
$ curl -s "http://SERVER_IP:PORT/documents.php?uid=3" | grep -oP "\/documents.*?.pdf"
```

```bash
/documents/Invoice_3_06_2020.pdf
/documents/Report_3_01_2020.pdf
```

Agora, podemos usar um loop simples para iterar sobre o parâmetro `uid` e retornar o documento de todos os funcionários, e então usar `wget` para baixar cada link de documento:

```bash
#!/bin/bash

url="http://SERVER_IP:PORT"

for i in {1..10}; do
        for link in $(curl -s "$url/documents.php?uid=$i" | grep -oP "\/documents.*?.pdf"); do
                wget -q $url/$link
        done
done
```

Quando executamos o script, ele baixará todos os documentos de todos os funcionários com `uids` entre 1 e 10, explorando assim com sucesso a vulnerabilidade IDOR para enumerar em massa os documentos de todos os funcionários. Este script é um exemplo de como podemos atingir o mesmo objetivo. Experimente usar uma ferramenta como Burp Intruder ou ZAP Fuzzer, ou escreva outro script Bash ou PowerShell para baixar todos os documentos.
