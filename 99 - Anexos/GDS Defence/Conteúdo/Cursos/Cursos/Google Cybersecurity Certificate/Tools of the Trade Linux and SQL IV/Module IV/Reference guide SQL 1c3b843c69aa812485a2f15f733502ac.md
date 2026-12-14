# Reference guide: SQL

### **1. Consultar um banco de dados<a name="query-a-database"></a>**

Ao recuperar informações de um banco de dados, são utilizadas palavras-chave como SELECT, FROM e ORDER BY.

- **FROM:** Indica qual tabela consultar; necessário para realizar uma consulta.
    
    ```sql
    FROM employees
    ```
    
    Indica para consultar a tabela de funcionários.
    
- **ORDER BY:** Sequencia os registros retornados por uma consulta com base em uma ou mais colunas especificadas.
    
    ```sql
    ORDER BY department
    ```
    
    Classifica os registros em ordem ascendente pela coluna de departamento; **`ORDER BY department ASC`** também classifica os registros em ordem ascendente pela coluna de departamento.
    
    ```sql
    ORDER BY city DESC
    ```
    
    Classifica os registros em ordem descendente pela coluna de cidade.
    
    ```sql
    ORDER BY country, city
    ```
    
    Classifica os registros em ordem ascendente por várias colunas; primeiro classifica a saída por país e, para registros com o mesmo país, os classifica com base na cidade.
    
- **SELECT:** Indica quais colunas retornar; necessário para realizar uma consulta.
    
    ```sql
    SELECT employee_id
    ```
    
    Retorna a coluna employee_id.
    
    ```sql
    SELECT *
    ```
    
    Retorna todas as colunas de uma tabela.
    

---

### **2. Aplicar filtros às consultas SQL<a name="apply-filters-to-sql-queries"></a>**

A cláusula WHERE e outras palavras-chave e caracteres SQL são usados ao aplicar filtros às consultas SQL.

- **AND:** Especifica que ambas as condições devem ser atendidas simultaneamente em um filtro que contém duas condições.
    
    ```sql
    WHERE region = 5 AND country = 'USA'
    ```
    
    Retorna todos os registros com um valor na coluna de região igual a 5 e um valor na coluna de país igual a 'USA'.
    
- **BETWEEN:** Filtra números ou datas dentro de uma faixa.
    
    ```sql
    WHERE hiredate BETWEEN '2002-01-01' AND '2003-01-01'
    ```
    
    Retorna todos os registros com um valor na coluna de hiredate entre '2002-01-01' e '2003-01-01'.
    
- **= (igual a):** Usado em filtros para retornar apenas os registros que contêm um valor em uma coluna especificada igual a um valor específico.
    
    ```sql
    WHERE birthdate = '1980-05-15'
    ```
    
    Retorna todos os registros com um valor na coluna de birthdate igual a '1980-05-15'.
    
- **> (maior que):** Usado em filtros para retornar apenas os registros que contêm um valor em uma coluna especificada maior que um valor específico.
    
    ```sql
    WHERE birthdate > '1970-01-01'
    ```
    
    Retorna todos os registros com um valor na coluna de birthdate maior que '1970-01-01'.
    
- **>= (maior que ou igual a):** Usado em filtros para retornar apenas os registros que contêm um valor em uma coluna especificada maior ou igual a um valor específico.WHERE birthdate >= '1965-06-30'
    
    ```sql
    
    ```
    
    Retorna todos os registros com um valor na coluna de birthdate maior ou igual a '1965-06-30'.
    
- **< (menor que):** Usado em filtros para retornar apenas os registros que contêm um valor em uma coluna especificada menor que um valor específico.
    
    ```sql
    WHERE date < '2023-01-31'
    ```
    
    Retorna todos os registros com um valor na coluna de date menor que '2023-01-31'.
    
- **<= (menor que ou igual a):** Usado em filtros para retornar apenas os registros que contêm um valor em uma coluna especificada menor ou igual a um valor específico.
    
    ```sql
    WHERE date <= '2020-12-31'
    ```
    
    Retorna todos os registros com um valor na coluna de date menor ou igual a '2020-12-31'.
    
- **LIKE:** Usado com WHERE para pesquisar um padrão em uma coluna.
    
    ```sql
    WHERE title LIKE 'IT%'
    ```
    
    Retorna todos os registros com um valor na coluna de title que corresponde ao padrão 'IT%'.
    
- **NOT:** Nega uma condição.
    
    ```sql
    WHERE NOT country = 'Mexico'
    ```
    
    Retorna todos os registros com um valor na coluna de country que não é 'Mexico'.
    
- **<> (diferente de):** Usado em filtros para retornar apenas os registros que contêm um valor em uma coluna especificada que não é igual a um valor específico; != também usado como operador para não igual a.
    
    ```sql
    WHERE date <> '2023-02-28'
    ```
    
    Retorna todos os registros com um valor na coluna de date que não é igual a '2023-02-28'.
    
    ```sql
    WHERE date != '2023-05-14'
    ```
    
    Retorna todos os registros com um valor na coluna de date que não é igual a '2023-05-14'.
    
- **OR:** Especifica que qualquer condição pode ser atendida em um filtro que contém duas condições.
    
    ```sql
    WHERE country = 'Canada' OR country = 'USA'
    ```
    
    Retorna todos os registros com um valor na coluna de country de 'Canada' ou 'USA'.
    
- **% (sinal de porcentagem):** Substitui qualquer número de outros caracteres; usado como um curinga em um padrão que segue o LIKE.
    
    ```sql
    'a%'
    ```
    
    Representa um padrão que consiste na letra 'a' seguida por zero ou mais caracteres.
    
    ```sql
    '%a'
    ```
    
    Representa um padrão que consiste em zero ou mais caracteres seguidos pela letra 'a'.
    
    ```sql
    '%a%'
    ```
    
    Representa um padrão que consiste na letra 'a' cercada por zero ou mais caracteres de cada lado.
    
- **_ (sublinhado):** Substitui um outro caractere; usado como um curinga em um padrão que segue o LIKE.
    
    ```sql
    'a_'
    ```
    
    Representa um padrão que consiste na letra 'a' seguida por um caractere.
    
    ```sql
    'a__'
    ```
    
    Representa um padrão que consiste na letra 'a' seguida por dois caracteres.
    
    ```sql
    '_a'
    ```
    
    Representa um padrão que consiste em um caractere seguido pela letra 'a'.
    
    ```sql
    '_a_'
    ```
    
    Representa um padrão que consiste na letra 'a' cercada por um caractere de cada lado.
    
- **WHERE:** Indica a condição para um filtro; deve ser usada para começar um filtro.
    
    ```sql
    WHERE title = 'IT Staff'
    ```
    
    Retorna todos os registros que contêm 'IT Staff' na coluna de title; WHERE é colocado antes da condição de title = 'IT Staff' para criar o filtro.
    

---

### **3. Juntar tabelas<a name="join-tables"></a>**

As seguintes palavras-chave SQL são usadas para juntar tabelas.

- **FULL OUTER JOIN:** Retorna todos os registros de ambas as tabelas; a coluna usada para unir as tabelas é especificada após o FULL OUTER JOIN com uma sintaxe que inclui ON e igual a (=).
    
    ```sql
    SELECT *
    FROM employees
    FULL OUTER JOIN machines ON employees.device_id =
    machines.device_id;
    ```
    
    Retorna todos os registros da tabela de funcionários e da tabela de máquinas; usa a coluna device_id para unir as duas tabelas.
    
- **INNER JOIN:** Retorna registros que correspondem em uma coluna especificada que existe em mais de uma tabela; a coluna usada para unir as tabelas é especificada após o INNER JOIN com uma sintaxe que inclui ON e igual a (=).
    
    ```sql
    SELECT *
    FROM employees
    INNER JOIN machines ON employees.device_id =
    machines.device_id;
    ```
    
    Retorna todos os registros que têm um valor na coluna device_id na tabela de funcionários que corresponde a um valor na coluna device_id na tabela de máquinas.
    
- **LEFT JOIN:** Retorna todos os registros da primeira tabela, mas apenas os registros da segunda tabela que correspondem em uma coluna especificada; a primeira (ou à esquerda) tabela aparece diretamente após a palavra-chave FROM; a coluna usada para unir as tabelas é especificada após o LEFT JOIN com uma sintaxe que inclui ON e igual a (=).
    
    ```sql
    SELECT *
    FROM employees
    LEFT JOIN machines ON employees.device_id =
    machines.device_id;
    ```
    
    Retorna todos os registros da tabela de funcionários, mas apenas os registros da tabela de máquinas que têm um valor na coluna device_id que corresponde a um valor na coluna device_id na tabela de funcionários.
    
- **RIGHT JOIN:** Retorna todos os registros da segunda tabela, mas apenas os registros da primeira tabela que correspondem em uma coluna especificada; a segunda (ou à direita) tabela aparece diretamente após a palavra-chave RIGHT JOIN; a coluna usada para unir as tabelas é especificada após o RIGHT JOIN com uma sintaxe que inclui ON e igual a (=).
    
    ```sql
    SELECT *
    FROM employees
    RIGHT JOIN machines ON employees.device_id =
    machines.device_id;
    ```
    
    Retorna todos os registros da tabela de máquinas, mas apenas os registros da tabela de funcionários que têm um valor na coluna device_id que corresponde a um valor na coluna device_id na tabela de máquinas.
    

---

### **4. Realizar cálculos<a name="perform-calculations"></a>**

As seguintes palavras-chave SQL são funções de agregação e são úteis ao realizar cálculos.

- **AVG:** Retorna um único número que representa a média dos dados numéricos em uma coluna; colocada após SELECT.
    
    ```sql
    SELECT AVG(height)
    ```
    
    Retorna a altura média de todos os registros que têm um valor na coluna de altura.
    
- **COUNT:** Retorna um único número que representa o número de registros retornados de uma consulta; colocada após SELECT.
    
    ```sql
    SELECT COUNT(firstname)
    ```
    
    Retorna o número de registros que têm um valor na coluna de firstname.
    
- **SUM:** Retorna um único número que representa a soma dos dados numéricos em uma coluna; colocada após SELECT.
    
    ```sql
    SELECT SUM(cost)
    ```
    
    Retorna a soma dos custos de todos os registros que têm um valor na coluna de custo.