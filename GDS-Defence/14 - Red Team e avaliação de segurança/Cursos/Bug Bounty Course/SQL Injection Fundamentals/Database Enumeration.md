---
tipo: curso
notion_id: 1c3b843c69aa8120a680fc866b837f0f
fonte_url: https://app.notion.com/p/1c3b843c69aa8120a680fc866b837f0f
titulo_original: Database Enumeration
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
ultima_edicao_origem: '2025-03-27T17:41:29.709Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/SQL Injection Fundamentals/SQL Injection Notes/Database Enumeration 1c3b843c69aa8120a680fc866b837f0f.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Bug Bounty Course
modulo: SQL Injection Fundamentals
---
# Database Enumeration

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#SQL Injection Fundamentals|Bug Bounty Course]]

Página: 13
Assunto: Exploitations

### Fingerprinting e Enumeração de Banco de Dados MySQL

Nas seções anteriores, aprendemos sobre diferentes consultas SQL no MySQL e injeções de SQL e como usá-las. Nesta seção, usaremos todo esse conhecimento para coletar dados do banco de dados usando consultas SQL dentro das injeções de SQL.

### Fingerprinting do MySQL

Antes de enumerar o banco de dados, geralmente precisamos identificar o tipo de SGBD (Sistema de Gerenciamento de Banco de Dados) com o qual estamos lidando. Isso é importante porque cada SGBD possui consultas diferentes, e saber qual estamos usando nos ajudará a saber quais consultas utilizar.

Como uma suposição inicial, se o servidor web que vemos nas respostas HTTP for Apache ou Nginx, é uma boa suposição que o servidor web está rodando em Linux, então o SGBD provavelmente é MySQL. O mesmo se aplica ao SGBD da Microsoft se o servidor web for IIS, então provavelmente será MSSQL. No entanto, isso é apenas uma suposição, pois muitos outros bancos de dados podem ser usados em qualquer sistema operacional ou servidor web. Portanto, existem diferentes consultas que podemos testar para identificar o tipo de banco de dados com o qual estamos lidando.

Como cobrimos MySQL neste módulo, vamos identificar bancos de dados MySQL. As seguintes consultas e seus resultados nos dirão que estamos lidando com MySQL:

| **Carga Útil** | **Quando Usar** | **Resultado Esperado** | **Resultado Errado** |
| --- | --- | --- | --- |
| `SELECT @@version` | Quando temos saída completa da query | Versão do MySQL 'i.e. 10.3.22-MariaDB-1ubuntu1' | No MSSQL retorna a versão do MSSQL. Erro com outros SGBDs. |
| `SELECT POW(1,1)` | Quando temos apenas saída numérica | 1 | Erro com outros SGBDs |
| `SELECT SLEEP(5)` | Blind/No Output | Atrasa a resposta da página por 5 segundos e retorna 0. | Não atrasa a resposta com outros SGBDs. |

Como vimos no exemplo da seção anterior, quando tentamos `@@version`, obtivemos:

![[99 - Anexos/GDS Defence/attachments/9e1e014a-1704-406f-8982-4da916a7ee14/Screenshot_2024-07-09_17-41-05.png]]

A saída `10.3.22-MariaDB-1ubuntu1` significa que estamos lidando com um SGBD MariaDB semelhante ao MySQL. Como temos saída direta da query, não precisaremos testar as outras cargas úteis. Em vez disso, podemos testá-las e ver o que obtemos.

### Banco de Dados INFORMATION_SCHEMA

Para extrair dados das tabelas usando `UNION SELECT`, precisamos formar corretamente nossas consultas `SELECT`. Para isso, precisamos das seguintes informações:

- Lista de bancos de dados
- Lista de tabelas dentro de cada banco de dados
- Lista de colunas dentro de cada tabela

Com essas informações, podemos formar nossa instrução `SELECT` para obter dados de qualquer coluna em qualquer tabela dentro de qualquer banco de dados no SGBD. É aqui que podemos utilizar o banco de dados `INFORMATION_SCHEMA`.

O banco de dados `INFORMATION_SCHEMA` contém metadados sobre os bancos de dados e tabelas presentes no servidor. Este banco de dados desempenha um papel crucial na exploração de vulnerabilidades de injeção de SQL. Como este é um banco de dados diferente, não podemos chamar suas tabelas diretamente com uma instrução `SELECT`. Se apenas especificarmos o nome de uma tabela para uma instrução `SELECT`, ele procurará tabelas dentro do mesmo banco de dados.

Portanto, para referenciar uma tabela presente em outro banco de dados, podemos usar o operador ponto (`.`). Por exemplo, para selecionar uma tabela `users` presente em um banco de dados chamado `my_database`, podemos usar:

```sql
SELECT * FROM my_database.users;
```

Da mesma forma, podemos olhar para tabelas presentes no banco de dados `INFORMATION_SCHEMA`.

### SCHEMATA

Para iniciar nossa enumeração, devemos descobrir quais bancos de dados estão disponíveis no SGBD. A tabela `SCHEMATA` no banco de dados `INFORMATION_SCHEMA` contém informações sobre todos os bancos de dados no servidor. Ela é usada para obter nomes de bancos de dados para que possamos consultá-los. A coluna `SCHEMA_NAME` contém todos os nomes de bancos de dados atualmente presentes.

Vamos primeiro testar isso em um banco de dados local para ver como a consulta é usada:

```
mysql> SELECT SCHEMA_NAME FROM INFORMATION_SCHEMA.SCHEMATA;

+--------------------+
| SCHEMA_NAME        |
+--------------------+
| mysql              |
| information_schema |
| performance_schema |
| ilfreight          |
| dev                |
+--------------------+
6 rows in set (0.01 sec)
```

Vemos os bancos de dados `ilfreight` e `dev`.

Nota: Os três primeiros bancos de dados são bancos de dados padrão do MySQL e estão presentes em qualquer servidor, então geralmente os ignoramos durante a enumeração do banco de dados. Às vezes há um quarto banco de dados `sys` também.

Agora, vamos fazer o mesmo usando uma injeção SQL `UNION`, com a seguinte carga útil:

```sql
cn' UNION select 1,schema_name,3,4 from INFORMATION_SCHEMA.SCHEMATA-- -
```

![[99 - Anexos/GDS Defence/attachments/b22b1427-2f48-4a4f-bc38-26acf78e54a3/Screenshot_2024-07-09_17-42-36.png]]

Mais uma vez, vemos dois bancos de dados, `ilfreight` e `dev`, além dos padrão. Vamos descobrir qual banco de dados a aplicação web está usando para recuperar dados de portas. Podemos encontrar o banco de dados atual com a consulta `SELECT database()`. Podemos fazer isso de maneira semelhante a como encontramos a versão do SGBD na seção anterior:

```sql
cn' UNION select 1,database(),2,3-- -
```

![[99 - Anexos/GDS Defence/attachments/3cc7b33a-f694-4b3f-9c53-fa635528ea3c/Screenshot_2024-07-09_17-43-22.png]]

Vemos que o nome do banco de dados é `ilfreight`. No entanto, o outro banco de dados (`dev`) parece interessante. Então, vamos tentar recuperar as tabelas dele.

### TABELAS

Antes de obter dados do banco de dados `dev`, precisamos obter uma lista das tabelas para consultá-las com uma instrução `SELECT`. Para encontrar todas as tabelas dentro de um banco de dados, podemos usar a tabela `TABLES` no banco de dados `INFORMATION_SCHEMA`.

A tabela `TABLES` contém informações sobre todas as tabelas em todo o banco de dados. Esta tabela contém várias colunas, mas estamos interessados nas colunas `TABLE_SCHEMA` e `TABLE_NAME`. A coluna `TABLE_NAME` armazena os nomes das tabelas, enquanto a coluna `TABLE_SCHEMA` aponta para o banco de dados ao qual cada tabela pertence. Isso pode ser feito de maneira semelhante a como encontramos os nomes dos bancos de dados. Por exemplo, podemos usar a seguinte carga útil para encontrar as tabelas dentro do banco de dados `dev`:

```sql
cn' UNION select 1,TABLE_NAME,TABLE_SCHEMA,4 from INFORMATION_SCHEMA.TABLES where table_schema='dev'-- -
```

Note como substituímos os números `2` e `3` por `TABLE_NAME` e `TABLE_SCHEMA`, para obter a saída de ambas as colunas na mesma consulta.

![[99 - Anexos/GDS Defence/attachments/c470ca3a-f1d4-430e-a438-959ba02bb3ea/Screenshot_2024-07-09_17-44-42.png]]

Nota: adicionamos uma condição `(where table_schema='dev')` para retornar apenas tabelas do banco de dados `dev`, caso contrário, obteríamos todas as tabelas em todos os bancos de dados, o que pode ser muitas.

Vemos quatro tabelas no banco de dados `dev`, a saber: `credentials`, `framework`, `pages` e `posts`. Por exemplo, a tabela `credentials` pode conter informações sensíveis para investigarmos.

### COLUNAS

Para obter os dados da tabela `credentials`, primeiro precisamos encontrar os nomes das colunas na tabela, que podem ser encontrados na tabela `COLUMNS` no banco de dados `INFORMATION_SCHEMA`. A tabela `COLUMNS` contém informações sobre todas as colunas presentes em todos os bancos de dados. Isso nos ajuda a encontrar os nomes das colunas para consultar uma tabela. As colunas `COLUMN_NAME`, `TABLE_NAME` e `TABLE_SCHEMA` podem ser usadas para conseguir isso. Como fizemos antes, vamos tentar esta carga útil para encontrar os nomes das colunas na tabela `credentials`:

```sql
cn' UNION select 1,COLUMN_NAME,TABLE_NAME,TABLE_SCHEMA from INFORMATION_SCHEMA.COLUMNS where table_name='credentials'-- -
```

![[99 - Anexos/GDS Defence/attachments/d6a79fd7-41a4-4251-a235-d7a07ab0374a/Screenshot_2024-07-09_17-45-20.png]]

A tabela possui duas colunas chamadas `username` e `password`. Podemos usar essa informação e obter dados da tabela.

### Dados

Agora que temos todas as informações, podemos formar nossa consulta `UNION` para obter dados das colunas `username` e `password` da tabela `credentials` no banco de dados `dev`. Podemos colocar `username` e `password` no lugar das colunas 2 e 3:

```sql
cn' UNION select 1, username, password, 4 from dev.credentials-- -
```

Lembre-se: não se esqueça de usar o operador ponto para se referir ao `credentials` no banco de dados `dev`, pois estamos rodando no banco de dados `ilfreight`, como discutido anteriormente.

![[99 - Anexos/GDS Defence/attachments/0d58d2ce-a48a-4630-b171-4dbd02d06a8f/Screenshot_2024-07-09_17-46-46.png]]

Lembre-se: não se esqueça de usar o operador ponto para se referir ao `credentials` no banco de dados `dev`, pois estamos rodando no banco de dados `ilfreight`, como discutido anteriormente.
