---
tipo: curso
notion_id: 1c3b843c69aa81398af7c5bcbe9bdd2c
fonte_url: https://app.notion.com/p/1c3b843c69aa81398af7c5bcbe9bdd2c
titulo_original: Query Results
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
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/SQL Injection Fundamentals/SQL Injection Notes/Query Results 1c3b843c69aa81398af7c5bcbe9bdd2c.md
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
modulo: SQL Injection Fundamentals
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Query Results

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#SQL Injection Fundamentals|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Página: 6
Assunto: MySQL

### Controlando a Saída dos Resultados de uma Consulta

Nesta seção, aprenderemos como controlar a saída dos resultados de qualquer consulta.

### Ordenando Resultados

Podemos ordenar os resultados de qualquer consulta usando `ORDER BY` e especificando a coluna para ordenar:

```
mysql> SELECT * FROM logins ORDER BY password;

+----+---------------+------------+---------------------+
| id | username      | password   | date_of_joining     |
+----+---------------+------------+---------------------+
|  2 | administrator | adm1n_p@ss | 2020-07-02 11:30:50 |
|  3 | john          | john123!   | 2020-07-02 11:47:16 |
|  1 | admin         | p@ssw0rd   | 2020-07-02 00:00:00 |
|  4 | tom           | tom123!    | 2020-07-02 11:47:16 |
+----+---------------+------------+---------------------+
4 rows in set (0.00 sec)
```

Por padrão, a ordenação é feita em ordem crescente, mas também podemos ordenar os resultados usando `ASC` ou `DESC`:

```
mysql> SELECT * FROM logins ORDER BY password DESC;

+----+---------------+------------+---------------------+
| id | username      | password   | date_of_joining     |
+----+---------------+------------+---------------------+
|  4 | tom           | tom123!    | 2020-07-02 11:47:16 |
|  1 | admin         | p@ssw0rd   | 2020-07-02 00:00:00 |
|  3 | john          | john123!   | 2020-07-02 11:47:16 |
|  2 | administrator | adm1n_p@ss | 2020-07-02 11:30:50 |
+----+---------------+------------+---------------------+
4 rows in set (0.00 sec)
```

Também é possível ordenar por múltiplas colunas, para ter uma ordenação secundária para valores duplicados em uma coluna:

```
mysql> SELECT * FROM logins ORDER BY password DESC, id ASC;

+----+---------------+-----------------+---------------------+
| id | username      | password        | date_of_joining     |
+----+---------------+-----------------+---------------------+
|  1 | admin         | p@ssw0rd        | 2020-07-02 00:00:00 |
|  2 | administrator | change_password | 2020-07-02 11:30:50 |
|  3 | john          | change_password | 2020-07-02 11:47:16 |
|  4 | tom           | change_password | 2020-07-02 11:50:20 |
+----+---------------+-----------------+---------------------+
4 rows in set (0.00 sec)
```

### Limitando Resultados

Caso nossa consulta retorne um grande número de registros, podemos limitar os resultados ao que queremos apenas, usando `LIMIT` e o número de registros que queremos:

```
mysql> SELECT * FROM logins LIMIT 2;

+----+---------------+------------+---------------------+
| id | username      | password   | date_of_joining     |
+----+---------------+------------+---------------------+
|  1 | admin         | p@ssw0rd   | 2020-07-02 00:00:00 |
|  2 | administrator | adm1n_p@ss | 2020-07-02 11:30:50 |
+----+---------------+------------+---------------------+
2 rows in set (0.00 sec)
```

Se quisermos limitar os resultados com um deslocamento, podemos especificar o deslocamento antes da contagem de limite:

```
mysql> SELECT * FROM logins LIMIT 1, 2;

+----+---------------+------------+---------------------+
| id | username      | password   | date_of_joining     |
+----+---------------+------------+---------------------+
|  2 | administrator | adm1n_p@ss | 2020-07-02 11:30:50 |
|  3 | john          | john123!   | 2020-07-02 11:47:16 |
+----+---------------+------------+---------------------+
2 rows in set (0.00 sec)
```

Nota: o deslocamento marca a ordem do primeiro registro a ser incluído, começando de 0. Para o exemplo acima, ele começa e inclui o segundo registro e retorna dois valores.

### Cláusula WHERE

Para filtrar ou buscar dados específicos, podemos usar condições com a instrução `SELECT` usando a cláusula `WHERE`, para ajustar os resultados:

```sql
SELECT * FROM table_name WHERE <condition>;
```

A consulta acima retornará todos os registros que satisfaçam a condição dada. Vejamos um exemplo:

```
mysql> SELECT * FROM logins where username = 'admin';

+----+----------+----------+---------------------+
| id | username | password | date_of_joining     |
+----+----------+----------+---------------------+
|  1 | admin    | p@ssw0rd | 2020-07-02 00:00:00 |
+----+----------+----------+---------------------+
1 row in set (0.00 sec)
```

O exemplo acima seleciona todos os registros onde o valor de `id` é maior que 1. Como podemos ver, a primeira linha com seu `id` como 1 foi pulada da saída. Podemos fazer algo semelhante para nomes de usuário:

A consulta acima seleciona o registro onde o nome de usuário é `admin`. Podemos usar a instrução `UPDATE` para atualizar certos registros que atendam a uma condição específica.

Nota: Os tipos de dados string e data devem ser cercados por aspas simples (') ou aspas duplas ("), enquanto números podem ser usados diretamente.

### Cláusula LIKE

Outra cláusula SQL útil é `LIKE`, que permite selecionar registros combinando um certo padrão. A consulta abaixo recupera todos os registros com nomes de usuário começando com `admin`:

```
mysql> SELECT * FROM logins where username = 'admin';

+----+----------+----------+---------------------+
| id | username | password | date_of_joining     |
+----+----------+----------+---------------------+
|  1 | admin    | p@ssw0rd | 2020-07-02 00:00:00 |
+----+----------+----------+---------------------+
1 row in set (0.00 sec)
```

O símbolo `%` atua como um curinga e corresponde a todos os caracteres após `admin`. Ele é usado para corresponder a zero ou mais caracteres. Da mesma forma, o símbolo `_` é usado para corresponder exatamente a um caractere. A consulta abaixo corresponde a todos os nomes de usuário com exatamente três caracteres, que neste caso foi `tom`:

```
mysql> SELECT * FROM logins WHERE username like '___';

+----+----------+----------+---------------------+
| id | username | password | date_of_joining     |
+----+----------+----------+---------------------+
|  3 | tom      | tom123!  | 2020-07-02 15:18:56 |
+----+----------+----------+---------------------+
1 row in set (0.01 sec)
```
