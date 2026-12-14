---
tipo: curso
notion_id: 1c3b843c69aa8175afb1ddce288d4683
fonte_url: https://app.notion.com/p/1c3b843c69aa8175afb1ddce288d4683
titulo_original: Subverting Query Logic
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- SQL Injection Fundamentals
- SQL Injection Notes
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:41:29.711Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/SQL Injection Fundamentals/SQL Injection Notes/Subverting Query Logic 1c3b843c69aa8175afb1ddce288d4683.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 08 - Segurança de aplicações e produtos
papel_estudo: aula
curso: Bug Bounty Course
modulo: SQL Injection Fundamentals
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Subverting Query Logic

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#SQL Injection Fundamentals|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Página: 9
Assunto: SQL Injections

### Introdução à Injeção de SQL

Agora que temos uma ideia básica de como funcionam as instruções SQL, vamos começar com a injeção de SQL. Antes de começarmos a executar consultas SQL inteiras, aprenderemos primeiro a modificar a consulta original injetando o operador OR e usando comentários SQL para subverter a lógica da consulta original. Um exemplo básico disso é contornar a autenticação da web, que demonstraremos nesta seção.

### Bypass de Autenticação

Considere a seguinte página de login de administrador.

![[99 - Anexos/GDS Defence/attachments/49f122c0-8cda-4765-adfc-98c9dd79de56/Screenshot_2024-07-09_16-54-18.png]]

Podemos fazer login com as credenciais de administrador `admin / p@ssw0rd`.

![[99 - Anexos/GDS Defence/attachments/b354c150-1f57-4f4c-bd5a-b77892b765a0/Screenshot_2024-07-09_16-54-52.png]]

A página também exibe a consulta SQL sendo executada para entender melhor como subverteremos a lógica da consulta. Nosso objetivo é fazer login como usuário administrador sem usar a senha existente. Como podemos ver, a consulta SQL atual sendo executada é:

```sql
SELECT * FROM logins WHERE username='admin' AND password = 'p@ssw0rd';
```

A página recebe as credenciais e usa o operador AND para selecionar registros que correspondam ao nome de usuário e senha fornecidos. Se o banco de dados MySQL retornar registros correspondentes, as credenciais são válidas, então o código PHP avaliaria a tentativa de login como verdadeira. Se a condição for avaliada como verdadeira, o registro de administrador é retornado e nosso login é validado. Vamos ver o que acontece quando inserimos credenciais incorretas.

![[99 - Anexos/GDS Defence/attachments/442ffafb-f142-4040-927b-58931e5b6624/Screenshot_2024-07-09_16-56-16.png]]

Como esperado, o login falhou devido à senha errada, levando a um resultado falso da operação AND.

### Descoberta de SQLi

Antes de começarmos a subverter a lógica da aplicação web e tentar contornar a autenticação, primeiro temos que testar se o formulário de login é vulnerável a injeção de SQL. Para fazer isso, tentaremos adicionar uma das cargas abaixo após nosso nome de usuário e ver se causa algum erro ou muda o comportamento da página:

| Payload | URL Encoded |
| --- | --- |
| `'` | `%27` |
| `"` | `%22` |
| `#` | `%23` |
| `;` | `%3B` |
| `)` | `%29` |

**Nota:** Em alguns casos, podemos ter que usar a versão codificada em URL da carga. Um exemplo disso é quando colocamos nossa carga diretamente na URL, 'ou seja, uma solicitação HTTP GET'.

Então, vamos começar injetando uma única aspa:

![[99 - Anexos/GDS Defence/attachments/ec5f3625-b5b4-4bda-bacd-bbefb4e1dbea/Screenshot_2024-07-09_16-57-48.png]]

Vemos que um erro SQL foi lançado em vez da mensagem "Login Failed". A página lançou um erro porque a consulta resultante foi:

```sql
SELECT * FROM logins WHERE username=''' AND password = 'something';
```

Como discutido na seção anterior, a aspa que inserimos resultou em um número ímpar de aspas, causando um erro de sintaxe. Uma opção seria comentar o restante da consulta e escrever o restante da consulta como parte de nossa injeção para formar uma consulta funcional. Outra opção é usar um número par de aspas dentro de nossa consulta injetada, de modo que a consulta final ainda funcione.

### Injeção de OR

Precisaríamos que a consulta sempre retornasse verdadeira, independentemente do nome de usuário e senha inseridos, para contornar a autenticação. Para fazer isso, podemos abusar do operador OR em nossa injeção de SQL.

Como discutido anteriormente, a documentação do MySQL para precedência de operações afirma que o operador AND seria avaliado antes do operador OR. Isso significa que, se houver pelo menos uma condição TRUE em toda a consulta junto com um operador OR, toda a consulta será avaliada como TRUE, pois o operador OR retorna TRUE se um de seus operandos for TRUE.

Um exemplo de uma condição que sempre retornará verdadeira é `'1'='1'`. No entanto, para manter a consulta SQL funcional e manter um número par de aspas, em vez de usar `('1'='1')`, removeremos a última aspa e usaremos `('1'='1)`, de modo que a aspa simples restante da consulta original estaria em seu lugar.

Então, se injetarmos a condição abaixo e tivermos um operador OR entre ela e a condição original, ela deve sempre retornar verdadeiro:

```sql
admin' or '1'='1
```

A consulta final deve ser a seguinte:

```sql
SELECT * FROM logins WHERE username='admin' or '1'='1' AND password = 'something';
```

Isso significa o seguinte:

- Se o nome de usuário for admin
- OU
- Se 1=1 retornar verdadeiro 'o que sempre retorna verdadeiro'
- E
- Se a senha for algo
    
    ![[99 - Anexos/GDS Defence/attachments/4ad87838-e8ca-41d8-ab9e-488ea28abbce/Screenshot_2024-07-09_16-59-37.png]]
    

O operador AND será avaliado primeiro, e retornará falso. Em seguida, o operador OR será avaliado, e se qualquer uma das declarações for verdadeira, retornará verdadeiro. Como 1=1 sempre retorna verdadeiro, essa consulta retornará verdadeiro e nos concederá acesso.

**Nota:** A carga que usamos acima é uma das muitas cargas de bypass de autenticação que podemos usar para subverter a lógica de autenticação. Você pode encontrar uma lista abrangente de cargas de bypass de autenticação de SQLi no PayloadAllTheThings, cada uma das quais funciona em um determinado tipo de consultas SQL.

### Bypass de Autenticação com Operador OR

Vamos tentar isso como o nome de usuário e ver a resposta.

![[99 - Anexos/GDS Defence/attachments/47cd9016-852b-45fd-acc3-c48fda5b4b11/Screenshot_2024-07-09_17-02-04.png]]

Conseguimos fazer login com sucesso como administrador. No entanto, e se não soubéssemos um nome de usuário válido? Vamos tentar a mesma solicitação com um nome de usuário diferente desta vez.

![[99 - Anexos/GDS Defence/attachments/7a478ba4-1ff7-4b02-8baa-716413bc9a50/Screenshot_2024-07-09_17-03-13.png]]

O login falhou porque `notAdmin` não existe na tabela e resultou em uma consulta falsa no geral.

![[99 - Anexos/GDS Defence/attachments/6b7dfdd5-1bed-434a-901e-7d8212f46e54/Screenshot_2024-07-09_17-03-52.png]]

Para fazer login com sucesso novamente, precisaremos de uma consulta verdadeira no geral. Isso pode ser alcançado injetando uma condição OR no campo de senha, para que sempre retorne verdadeiro. Vamos tentar `something' or '1'='1` como a senha.

![[99 - Anexos/GDS Defence/attachments/270cea2c-c15a-45a3-806f-ef6e3c796e85/Screenshot_2024-07-09_17-04-28.png]]

A condição OR adicional resultou em uma consulta verdadeira no geral, pois a cláusula WHERE retorna tudo na tabela, e o usuário presente na primeira linha é logado. Neste caso, como ambas as condições retornarão verdadeiro, não precisamos fornecer um nome de usuário e senha de teste e podemos começar diretamente com a injeção de `'` e fazer login com apenas `' or '1' = '1`.

![[99 - Anexos/GDS Defence/attachments/02c923c5-1975-4533-a60d-afb43ee9bee7/Screenshot_2024-07-09_17-05-11.png]]

Isso funciona porque a consulta é avaliada como verdadeira, independentemente do nome de usuário ou senha.
