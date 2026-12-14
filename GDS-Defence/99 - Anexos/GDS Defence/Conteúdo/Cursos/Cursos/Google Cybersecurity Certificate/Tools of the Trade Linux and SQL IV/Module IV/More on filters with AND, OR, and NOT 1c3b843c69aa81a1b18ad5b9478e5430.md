# More on filters with AND, OR, and NOT

### **Introdução**

Os operadores lógicos **AND**, **OR** e **NOT** permitem que você filtre suas consultas para retornar informações específicas que auxiliarão em seu trabalho como analista de segurança. Todos eles são considerados operadores lógicos.

### **Operador AND**

- **AND** é utilizado para filtrar com base em duas condições. Ele especifica que ambas as condições devem ser atendidas simultaneamente.

### Exemplo de Uso

```sql
SELECT firstname, lastname, email, country, supportrepid
FROM customers
WHERE supportrepid = 5 AND country = 'USA';
```

- Essa consulta retorna quatro linhas de informações sobre os clientes que atendem a ambas as condições especificadas.
- Pode ser usado, por exemplo, para encontrar contas de clientes gerenciadas por um representante de suporte com ID 5 e localizadas nos EUA.

### **Operador OR**

- **OR** também conecta duas condições, mas especifica que qualquer uma das condições pode ser atendida. Retorna resultados em que a primeira condição, a segunda condição ou ambas são atendidas.

### Exemplo de Uso

```sql
SELECT firstname, lastname, email, country
FROM customers
WHERE country = 'Canada' OR country = 'USA';
```

- Esta consulta retorna todos os clientes nos EUA ou no Canadá.
- Mesmo que ambas as condições se baseiem na mesma coluna, é necessário escrever ambas as condições completas.

### **Operador NOT**

- Ao contrário dos dois operadores anteriores, o operador **NOT** funciona apenas em uma única condição, não em várias. Ele nega uma condição.

### Exemplo de Uso

```sql
SELECT firstname, lastname, email, country
FROM customers
WHERE NOT country = 'USA';
```

- Retorna todas as entradas em que os clientes não são dos EUA.
- Outra forma de encontrar valores que não são iguais a um determinado valor é usando os operadores **<>** ou **!=**.

### **Combinação de Operadores Lógicos**

- Operadores lógicos podem ser combinados em filtros para criar consultas ainda mais específicas.

### Exemplo de Uso

```sql
SELECT firstname, lastname, email, country
FROM customers
WHERE NOT country = 'Canada' AND NOT country = 'USA';
```

- Retorna clientes em todos os países, exceto no Canadá e nos EUA.

### **Principais Conclusões**

- Operadores lógicos permitem criar filtros mais específicos direcionados às informações relacionadas à segurança necessárias.
- O operador **AND** exige que duas condições sejam verdadeiras simultaneamente, o operador **OR** exige que uma ou ambas as condições sejam verdadeiras, e o operador **NOT** nega uma condição.
- Operadores lógicos podem ser combinados para criar consultas ainda mais específicas.