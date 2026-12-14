---
tipo: curso
notion_id: 1c3b843c69aa81948054db398249e202
fonte_url: https://app.notion.com/p/1c3b843c69aa81948054db398249e202
titulo_original: SQL Statements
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
ultima_edicao_origem: '2025-03-27T17:41:29.710Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/bancos-de-dados
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/SQL Injection Fundamentals/SQL Injection Notes/SQL Statements 1c3b843c69aa81948054db398249e202.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 04 - Programação e automação
papel_estudo: aula
curso: Bug Bounty Course
modulo: SQL Injection Fundamentals
areas_relacionadas:
- area/programacao-e-automacao
---
# SQL Statements

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#SQL Injection Fundamentals|Bug Bounty Course]]  ·  [[04 - Programação e automação/Mapa - Programação e automação|Programação e automação]]

Página: 5
Assunto: MySQL

### Comandos Essenciais SQL

Agora que entendemos como usar o utilitário `mysql` e criar bancos de dados e tabelas, vamos ver alguns dos comandos SQL essenciais e seus usos.

### Comando INSERT

O comando `INSERT` é usado para adicionar novos registros a uma tabela. A sintaxe do comando é a seguinte:

```sql
INSERT INTO table_name VALUES (column1_value, column2_value, column3_value, ...);
```

A sintaxe acima exige que o usuário preencha valores para todas as colunas presentes na tabela.

SQL Statements

```
mysql> INSERT INTO logins VALUES(1, 'admin', 'p@ssw0rd', '2020-07-02');

Query OK, 1 row affected (0.00 sec)
```

O exemplo acima mostra como adicionar um novo login à tabela `logins`, com valores apropriados para cada coluna. No entanto, podemos pular colunas com valores padrão, como `id` e `date_of_joining`. Isso pode ser feito especificando os nomes das colunas para inserir valores seletivamente em uma tabela:

```sql
INSERT INTO table_name(column2, column3, ...) VALUES (column2_value, column3_value, ...);
```

Nota: pular colunas com a restrição `NOT NULL` resultará em um erro, pois é um valor obrigatório.

Podemos fazer o mesmo para inserir valores na tabela `logins`:

```
mysql> INSERT INTO logins(username, password) VALUES('administrator', 'adm1n_p@ss');

Query OK, 1 row affected (0.00 sec)
```

No exemplo acima, inserimos um par `username-password` enquanto pulamos as colunas `id` e `date_of_joining`.

Nota: Os exemplos inserem senhas em texto claro na tabela, apenas para demonstração. Esta é uma prática ruim, pois as senhas devem sempre ser hashadas/criptografadas antes do armazenamento.

Também podemos inserir vários registros de uma vez, separando-os por uma vírgula:

```
mysql> INSERT INTO logins(username, password) VALUES ('john', 'john123!'), ('tom', 'tom123!');

Query OK, 2 rows affected (0.00 sec)
Records: 2  Duplicates: 0  Warnings: 0
```

A consulta acima inseriu dois novos registros de uma vez.

### Comando SELECT

Agora que inserimos dados nas tabelas, vamos ver como recuperar dados com o comando `SELECT`. Este comando também pode ser usado para muitos outros propósitos, que veremos mais adiante. A sintaxe geral para visualizar a tabela inteira é a seguinte:

```sql
SELECT * FROM table_name;
```

O asterisco (`*`) atua como um curinga e seleciona todas as colunas. A palavra-chave `FROM` é usada para indicar a tabela da qual selecionar. É possível visualizar dados presentes em colunas específicas também:

```sql
SELECT column1, column2 FROM table_name;
```

A consulta acima selecionará dados presentes apenas nas colunas `column1` e `column2`.

```
mysql> SELECT * FROM logins;

+----+---------------+------------+---------------------+
| id | username      | password   | date_of_joining     |
+----+---------------+------------+---------------------+
|  1 | admin         | p@ssw0rd   | 2020-07-02 00:00:00 |
|  2 | administrator | adm1n_p@ss | 2020-07-02 11:30:50 |
|  3 | john          | john123!   | 2020-07-02 11:47:16 |
|  4 | tom           | tom123!    | 2020-07-02 11:47:16 |
+----+---------------+------------+---------------------+
4 rows in set (0.00 sec)

mysql> SELECT username,password FROM logins;

+---------------+------------+
| username      | password   |
+---------------+------------+
| admin         | p@ssw0rd   |
| administrator | adm1n_p@ss |
| john          | john123!   |
| tom           | tom123!    |
+---------------+------------+
4 rows in set (0.00 sec)
```

A primeira consulta no exemplo acima visualiza todos os registros presentes na tabela `logins`. Podemos ver os quatro registros que foram inseridos anteriormente. A segunda consulta seleciona apenas as colunas `username` e `password`, ignorando as outras duas.

### Comando DROP

Podemos usar `DROP` para remover tabelas e bancos de dados do servidor.

```
mysql> DROP TABLE logins;

Query OK, 0 rows affected (0.01 sec)

mysql> SHOW TABLES;

Empty set (0.00 sec)
```

Como podemos ver, a tabela foi removida completamente.

O comando `DROP` excluirá permanentemente e completamente a tabela sem confirmação, portanto, deve ser usado com cautela.

### Comando ALTER

Podemos usar `ALTER` para mudar o nome de qualquer tabela e qualquer um de seus campos ou para excluir ou adicionar uma nova coluna a uma tabela existente. O exemplo abaixo adiciona uma nova coluna `newColumn` à tabela `logins` usando `ADD`:

```
mysql> ALTER TABLE logins ADD newColumn INT;

Query OK, 0 rows affected (0.01 sec)
```

Para renomear uma coluna, podemos usar `RENAME COLUMN`:

```
mysql> ALTER TABLE logins RENAME COLUMN newColumn TO oldColumn;

Query OK, 0 rows affected (0.01 sec)
```

Também podemos alterar o tipo de dado de uma coluna com `MODIFY`:

```
mysql> ALTER TABLE logins MODIFY oldColumn DATE;

Query OK, 0 rows affected (0.01 sec)
```

Finalmente, podemos excluir uma coluna usando `DROP`:

```
mysql> ALTER TABLE logins DROP oldColumn;

Query OK, 0 rows affected (0.01 sec)
```

Podemos usar qualquer uma das instruções acima com qualquer tabela existente, desde que tenhamos privilégios suficientes para fazê-lo.

### Instrução UPDATE

Enquanto `ALTER` é usado para alterar as propriedades de uma tabela, a instrução `UPDATE` pode ser usada para atualizar registros específicos dentro de uma tabela, com base em certas condições. Sua sintaxe geral é:

```sql
UPDATE table_name SET column1=newvalue1, column2=newvalue2, ... WHERE <condition>;
```

Especificamos o nome da tabela, cada coluna e seu novo valor, e a condição para atualizar os registros. Vamos ver um exemplo:

```
mysql> UPDATE logins SET password = 'change_password' WHERE id > 1;

Query OK, 3 rows affected (0.00 sec)
Rows matched: 3  Changed: 3  Warnings: 0

mysql> SELECT * FROM logins;

+----+---------------+-----------------+---------------------+
| id | username      | password        | date_of_joining     |
+----+---------------+-----------------+---------------------+
|  1 | admin         | p@ssw0rd        | 2020-07-02 00:00:00 |
|  2 | administrator | change_password | 2020-07-02 11:30:50 |
|  3 | john          | change_password | 2020-07-02 11:47:16 |
|  4 | tom           | change_password | 2020-07-02 11:47:16 |
+----+---------------+-----------------+---------------------+
4 rows in set (0.00 sec)
```

A consulta acima atualizou todas as senhas em todos os registros onde o `id` era maior que 1.

Nota: devemos especificar a cláusula `WHERE` com `UPDATE`, para especificar quais registros serão atualizados. A cláusula `WHERE` será discutida a seguir.
