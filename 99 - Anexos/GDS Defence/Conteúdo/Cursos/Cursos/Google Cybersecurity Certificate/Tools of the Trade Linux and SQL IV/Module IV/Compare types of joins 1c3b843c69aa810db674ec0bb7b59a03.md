# Compare types of joins

O primeiro tipo de junção que você pode realizar é uma junção interna. INNER JOIN retorna linhas que correspondem em uma coluna especificada que existe em mais de uma tabela.

![Untitled](../../../../../../../attachments/84a2737e-9c8d-4688-95e2-58d8a23b700d/Untitled.png)

*Diagrama de Venn com dois círculos rotulados "tabela da esquerda" e "tabela da direita". A interseção está destacada.*

- Retorna apenas as linhas onde há uma correspondência, mas, como outros tipos de junções, retorna todas as colunas especificadas de todas as tabelas unidas.
- Se a consulta junta duas tabelas com SELECT *, todas as colunas em ambas as tabelas são retornadas.

**Observação:** Se uma coluna existir em ambas as tabelas, ela é retornada duas vezes quando SELECT * é usado.

### **Sintaxe de uma Junção Interna**

Para escrever uma consulta usando INNER JOIN, você pode usar a seguinte sintaxe:

```sql
SELECT *
FROM employees
INNER JOIN machines ON employees.device_id = machines.device_id;
```

- Deve especificar as duas tabelas a serem unidas, incluindo a primeira ou tabela da esquerda após FROM e a segunda ou tabela da direita após INNER JOIN.
- Após o nome da tabela da direita, use a palavra-chave ON e o operador = para indicar a coluna pela qual está unindo as tabelas.
- É importante que você especifique tanto os nomes da tabela quanto da coluna nesta parte da junção, colocando um ponto (.) entre a tabela e a coluna.
- Além de selecionar todas as colunas, você pode selecionar apenas colunas específicas. Por exemplo, se deseja que a junção retorne apenas as colunas username, operating_system e device_id, pode escrever esta consulta:

```sql
SELECT username, operating_system, employees.device_id
FROM employees
INNER JOIN machines ON employees.device_id = machines.device_id;
```

**Observação:** Na consulta de exemplo, username e operating_system aparecem apenas em uma das duas tabelas, então são escritos apenas com o nome da coluna. Por outro lado, como device_id aparece em ambas as tabelas, é necessário indicar qual delas retornar especificando tanto o nome da tabela quanto o nome da coluna (employees.device_id).

### **Junções Externas**

**Junções à Esquerda (Left Joins)**

- Ao unir duas tabelas, LEFT JOIN retorna todos os registros da primeira tabela, mas apenas as linhas da segunda tabela que correspondem em uma coluna especificada.

![Untitled](../../../../../../../attachments/f1eb3ec0-6116-40ae-8d8e-16356656ce50/Untitled.png)

*Diagrama de Venn com dois círculos rotulados "tabela da esquerda" e "tabela da direita". O círculo da esquerda e a interseção estão destacados.*

- A sintaxe para usar LEFT JOIN é demonstrada na seguinte consulta:

```sql
SELECT * FROM employees
LEFT JOIN machines ON employees.device_id = machines.device_id;
```

- Assim como em todas as junções, você deve especificar a primeira ou tabela da esquerda como a tabela que vem após FROM e a segunda ou tabela da direita como a tabela que vem após LEFT JOIN. Na consulta de exemplo, porque employees é a tabela da esquerda, todos os seus registros são retornados. Somente os registros que correspondem na coluna device_id são retornados da tabela da direita, machines.

**Junções à Direita (Right Joins)**

- Ao unir duas tabelas, RIGHT JOIN retorna todos os registros da segunda tabela, mas apenas as linhas da primeira tabela que correspondem em uma coluna especificada.

![Untitled](../../../../../../../attachments/e8cf5390-7c9e-4a1d-a5e5-1591e29ba8b7/Untitled.png)

*Diagrama de Venn com dois círculos rotulados "tabela da esquerda" e "tabela da direita". O círculo da direita e a interseção estão destacados.*

- A seguinte consulta demonstra a sintaxe para RIGHT JOIN:

```sql
SELECT * FROM employees
RIGHT JOIN machines ON employees.device_id = machines.device_id;
```

- RIGHT JOIN tem a mesma sintaxe que LEFT JOIN, sendo a única diferença que a palavra-chave RIGHT JOIN instrui o SQL a produzir uma saída diferente. A consulta retorna todos os registros de machines, que é a segunda ou tabela da direita. Somente os registros correspondentes são retornados de employees, que é a primeira ou tabela da esquerda.

**Observação:** Você pode usar LEFT JOIN e RIGHT JOIN e obter exatamente os mesmos resultados se usar as tabelas na ordem inversa. A seguinte consulta RIGHT JOIN retorna exatamente o mesmo resultado que a consulta LEFT JOIN demonstrada na seção anterior:

```sql
SELECT * FROM machines
RIGHT JOIN employees ON employees.device_id = machines.device_id;
```

Tudo o que você precisa fazer é trocar a ordem das tabelas que aparecem antes e depois da palavra-chave usada para a junção, e você terá trocado as tabelas da esquerda e da direita.

**Junção Externa Completa (Full Outer Join)**

- FULL OUTER JOIN retorna todos os registros de ambas as tabelas. Pode ser pensado como uma forma de mesclar completamente duas tabelas.

![Untitled](../../../../../../../attachments/6615f86a-9faf-457f-9fc8-64c9e1c4b216/Untitled.png)

*Diagrama de Venn com dois círculos rotulados "tabela da esquerda" e "tabela da direita". Ambos os círculos estão destacados.*

- Você pode revisar a sintaxe para usar FULL OUTER JOIN na seguinte consulta:

```sql
SELECT * FROM employees
FULL OUTER JOIN machines ON employees.device_id = machines.device_id;
```

- Os resultados de uma consulta FULL OUTER JOIN incluem todos os registros de ambas as tabelas. Semelhante a INNER JOIN, a ordem das tabelas não altera os resultados da consulta.

### **Principais Conclusões**

- Ao trabalhar em SQL, existem várias maneiras de unir tabelas. Todas as junções retornam os registros que correspondem em uma coluna especificada.
- INNER JOIN retornará apenas esses registros. As junções externas também