---
tipo: curso
notion_id: 1c3b843c69aa819986ccd354e7dc15e1
fonte_url: https://app.notion.com/p/1c3b843c69aa819986ccd354e7dc15e1
titulo_original: SQL Operators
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
- tema/bancos-de-dados
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/SQL Injection Fundamentals/SQL Injection Notes/SQL Operators 1c3b843c69aa819986ccd354e7dc15e1.md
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
# SQL Operators

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#SQL Injection Fundamentals|Bug Bounty Course]]  ·  [[04 - Programação e automação/Mapa - Programação e automação|Programação e automação]]

Página: 7
Assunto: MySQL

### Operadores Lógicos em SQL

Às vezes, expressões com uma única condição não são suficientes para satisfazer os requisitos do usuário. Para isso, o SQL suporta Operadores Lógicos para usar várias condições ao mesmo tempo. Os operadores lógicos mais comuns são `AND`, `OR` e `NOT`.

### Operador AND

O operador `AND` recebe duas condições e retorna verdadeiro ou falso com base na sua avaliação:

```sql
condition1 AND condition2
```

O resultado da operação `AND` é verdadeiro se e somente se ambas `condition1` e `condition2` avaliarem como verdadeiro:

```
mysql> SELECT 1 = 1 AND 'test' = 'test';

+---------------------------+
| 1 = 1 AND 'test' = 'test' |
+---------------------------+
|                         1 |
+---------------------------+
1 row in set (0.00 sec)

mysql> SELECT 1 = 1 AND 'test' = 'abc';

+--------------------------+
| 1 = 1 AND 'test' = 'abc' |
+--------------------------+
|                        0 |
+--------------------------+
1 row in set (0.00 sec)
```

Em termos do MySQL, qualquer valor diferente de zero é considerado verdadeiro e geralmente retorna o valor 1 para significar verdadeiro. 0 é considerado falso. Como podemos ver no exemplo acima, a primeira consulta retornou verdadeiro, pois ambas as expressões foram avaliadas como verdadeiras. No entanto, a segunda consulta retornou falso, pois a segunda condição `'test' = 'abc'` é falsa.

### Operador OR

O operador `OR` também recebe duas expressões e retorna verdadeiro quando pelo menos uma delas é avaliada como verdadeira:

```
mysql> SELECT 1 = 1 OR 'test' = 'abc';

+-------------------------+
| 1 = 1 OR 'test' = 'abc' |
+-------------------------+
|                       1 |
+-------------------------+
1 row in set (0.00 sec)

mysql> SELECT 1 = 2 OR 'test' = 'abc';

+-------------------------+
| 1 = 2 OR 'test' = 'abc' |
+-------------------------+
|                       0 |
+-------------------------+
1 row in set (0.00 sec)
```

As consultas acima demonstram como o operador `OR` funciona. A primeira consulta foi avaliada como verdadeira, pois a condição `1 = 1` é verdadeira. A segunda consulta tem duas condições falsas, resultando em saída falsa.

### Operador NOT

O operador `NOT` simplesmente alterna um valor booleano, ou seja, verdadeiro é convertido em falso e vice-versa:

```
mysql> SELECT NOT 1 = 1;

+-----------+
| NOT 1 = 1 |
+-----------+
|         0 |
+-----------+
1 row in set (0.00 sec)

mysql> SELECT NOT 1 = 2;

+-----------+
| NOT 1 = 2 |
+-----------+
|         1 |
+-----------+
1 row in set (0.00 sec)
```

Como visto nos exemplos acima, a primeira consulta resultou em falso porque é o inverso da avaliação de `1 = 1`, que é verdadeiro, então seu inverso é falso. Por outro lado, a segunda consulta retornou verdadeiro, pois o inverso de `1 = 2`, que é falso, é verdadeiro.

### Operadores Simbólicos

Os operadores `AND`, `OR` e `NOT` também podem ser representados como `&&`, `||` e `!`, respectivamente. Abaixo estão os mesmos exemplos anteriores, usando os operadores simbólicos:

```
mysql> SELECT 1 = 1 && 'test' = 'abc';

+-------------------------+
| 1 = 1 && 'test' = 'abc' |
+-------------------------+
|                       0 |
+-------------------------+
1 row in set, 1 warning (0.00 sec)

mysql> SELECT 1 = 1 || 'test' = 'abc';

+-------------------------+
| 1 = 1 || 'test' = 'abc' |
+-------------------------+
|                       1 |
+-------------------------+
1 row in set, 1 warning (0.00 sec)

mysql> SELECT 1 != 1;

+--------+
| 1 != 1 |
+--------+
|      0 |
+--------+
1 row in set (0.00 sec)
```

### Operadores em Consultas

Vamos ver como esses operadores podem ser usados em consultas. A consulta a seguir lista todos os registros onde o nome de usuário não é `john`:

```
mysql> SELECT * FROM logins WHERE username != 'john';

+----+---------------+------------+---------------------+
| id | username      | password   | date_of_joining     |
+----+---------------+------------+---------------------+
|  1 | admin         | p@ssw0rd   | 2020-07-02 00:00:00 |
|  2 | administrator | adm1n_p@ss | 2020-07-02 11:30:50 |
|  4 | tom           | tom123!    | 2020-07-02 11:47:16 |
+----+---------------+------------+---------------------+
3 rows in set (0.00 sec)
```

A próxima consulta seleciona usuários que têm seu `id` maior que 1 e o nome de usuário diferente de `john`:

```
mysql> SELECT * FROM logins WHERE username != 'john' AND id > 1;

+----+---------------+------------+---------------------+
| id | username      | password   | date_of_joining     |
+----+---------------+------------+---------------------+
|  2 | administrator | adm1n_p@ss | 2020-07-02 11:30:50 |
|  4 | tom           | tom123!    | 2020-07-02 11:47:16 |
+----+---------------+------------+---------------------+
2 rows in set (0.00 sec)
```

### Precedência de Operadores Múltiplos

O SQL suporta várias outras operações, como adição, divisão, bem como operações bitwise. Assim, uma consulta pode ter várias expressões com várias operações ao mesmo tempo. A ordem dessas operações é decidida pela precedência dos operadores.

Aqui está uma lista de operações comuns e sua precedência, conforme visto na documentação do MariaDB:

1. Divisão (/), Multiplicação (*) e Módulo (%)
2. Adição (+) e subtração (-)
3. Comparação (=, >, <, <=, >=, !=, LIKE)
4. NOT (!)
5. AND (&&)
6. OR (||)

As operações no topo são avaliadas antes das que estão no final da lista. Vejamos um exemplo:

```sql
SELECT * FROM logins WHERE username != 'tom' AND id > 3 - 2;
```

A consulta tem quatro operações: `!=`, `AND`, `>`, e `-`. A partir da precedência dos operadores, sabemos que a subtração vem primeiro, então ela primeiro avaliará `3 - 2` para 1:

```sql
SELECT * FROM logins WHERE username != 'tom' AND id > 1;
```

Em seguida, temos duas operações de comparação, `>` e `!=`. Ambas têm a mesma precedência e serão avaliadas juntas. Portanto, retornará todos os registros onde o nome de usuário não é `tom` e todos os registros onde o `id` é maior que 1, e então aplicará `AND` para retornar todos os registros com ambas essas condições:

```
mysql> select * from logins where username != 'tom' AND id > 3 - 2;

+----+---------------+------------+---------------------+
| id | username      | password   | date_of_joining     |
+----+---------------+------------+---------------------+
|  2 | administrator | adm1n_p@ss | 2020-07-03 12:03:53 |
|  3 | john          | john123!   | 2020-07-03 12:03:57 |
+----+---------------+------------+---------------------+
2 rows in set (0.00 sec)
```

Veremos alguns outros cenários de precedência de operadores nas próximas seções.
