# Query a database

**Consulta Básica em SQL**

### **Palavras-chave Essenciais**

- **SELECT** e **FROM** são as duas palavras-chave essenciais em qualquer consulta SQL.
- Você as usará sempre que quiser consultar um banco de dados SQL.
- Usadas em conjunto, ajudam o SQL a identificar quais dados você precisa de um banco de dados e de qual tabela está retornando esses dados.

### **Exemplo de Consulta SQL**

O vídeo demonstrou a seguinte consulta SQL:

```sql
SELECT employee_id, device_id
FROM employees;
```

Nas leituras e questionários, este curso utiliza um banco de dados de exemplo chamado Chinook para executar consultas. Esse banco de dados inclui dados que poderiam ser criados em uma empresa de mídia digital. Um analista de segurança nesta empresa pode precisar consultar esses dados.

### **Exemplo de Consulta na Tabela de Clientes**

Você pode executar a seguinte consulta para obter dados da tabela de clientes do banco de dados Chinook:

```sql
SELECT customerid, city, country
FROM customers;
```

### **SELECT: Indicando Colunas**

- A palavra-chave **SELECT** indica quais colunas retornar.
- Por exemplo, você pode retornar a coluna **`customerid`** do banco de dados Chinook com **`SELECT customerid`**.
- Selecionar várias colunas é possível separando-as por vírgula, como em **`SELECT customerid, city`**.
- Para retornar todas as colunas em uma tabela, use **`SELECT *`**. Cuidado ao usar isso com bancos de dados grandes, pois pode tornar a saída difícil de entender e lenta para ser executada.

### **FROM: Indicando Tabela**

- A palavra-chave **FROM** sempre acompanha **SELECT** e indica de qual tabela fazer a consulta.
- Coloque-a após **SELECT**, muitas vezes em uma nova linha, e siga com o nome da tabela que está consultando.
- Para encerrar a consulta, adicione um ponto e vírgula (;) no final.

### **ORDER BY: Organizando Resultados**

- As tabelas de banco de dados são frequentemente complexas, e a palavra-chave **ORDER BY** é essencial para organizar os dados extraídos.

### Ordenando em Ordem Crescente

```sql
SELECT customerid, city, country
FROM customers
ORDER BY city;
```

- **ORDER BY** organiza os registros com base na coluna especificada, por padrão, em ordem crescente.
- Se a coluna contiver dados numéricos, os classifica do menor para o maior.
- Se a coluna contiver caracteres alfabéticos, como a coluna **`city`**, ordena os registros do início do alfabeto até o final.

### Ordenando em Ordem Decrescente

```sql
SELECT customerid, city, country
FROM customers
ORDER BY city DESC;
```

- Use **ORDER BY** com a palavra-chave **DESC** para ordenar em ordem decrescente.
- Isso classifica números do maior para o menor ou, alfabeticamente, de Z para A.

### Ordenação com Múltiplas Colunas

```sql
SELECT customerid, city, country
FROM customers
ORDER BY country, city;
```

- Escolha várias colunas para ordenar, como primeiro por país e depois por cidade.

### **Principais Conclusões**

- **SELECT** e **FROM** são palavras-chave essenciais em consultas SQL, indicando as colunas a serem retornadas e a tabela a ser consultada.
- **ORDER BY** é crucial para organizar a saída da consulta.
- Essas habilidades fundamentais em SQL serão fundamentais à medida que você avançar para consultas mais avançadas.