---
tipo: curso
notion_id: 1c3b843c69aa81538d1afe68e68bb503
fonte_url: https://app.notion.com/p/1c3b843c69aa81538d1afe68e68bb503
titulo_original: Query a database
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- 'Tools of the Trade: Linux and SQL IV'
- Module IV
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:00.831Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/sistemas-operacionais
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_16
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 04 - Programação e automação
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 04 - Linux e SQL · Módulo IV
areas_relacionadas:
- area/programacao-e-automacao
---
# Query a database

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#04 - Linux e SQL · Módulo IV|Google Cybersecurity Certificate]]  ·  [[04 - Programação e automação/Mapa - Programação e automação|Programação e automação]]

<b>Consulta Básica em SQL</b>

### <b>Palavras-chave Essenciais</b>

- <b>SELECT</b> e <b>FROM</b> são as duas palavras-chave essenciais em qualquer consulta SQL.
- Você as usará sempre que quiser consultar um banco de dados SQL.
- Usadas em conjunto, ajudam o SQL a identificar quais dados você precisa de um banco de dados e de qual tabela está retornando esses dados.

### <b>Exemplo de Consulta SQL</b>

O vídeo demonstrou a seguinte consulta SQL:

```sql
SELECT employee_id, device_id
FROM employees;
```

Nas leituras e questionários, este curso utiliza um banco de dados de exemplo chamado Chinook para executar consultas. Esse banco de dados inclui dados que poderiam ser criados em uma empresa de mídia digital. Um analista de segurança nesta empresa pode precisar consultar esses dados.

### <b>Exemplo de Consulta na Tabela de Clientes</b>

Você pode executar a seguinte consulta para obter dados da tabela de clientes do banco de dados Chinook:

```sql
SELECT customerid, city, country
FROM customers;
```

### <b>SELECT: Indicando Colunas</b>

- A palavra-chave <b>SELECT</b> indica quais colunas retornar.
- Por exemplo, você pode retornar a coluna <b><code>customerid</code></b> do banco de dados Chinook com <b><code>SELECT customerid</code></b>.
- Selecionar várias colunas é possível separando-as por vírgula, como em <b><code>SELECT customerid, city</code></b>.
- Para retornar todas as colunas em uma tabela, use <b><code>SELECT *</code></b>. Cuidado ao usar isso com bancos de dados grandes, pois pode tornar a saída difícil de entender e lenta para ser executada.

### <b>FROM: Indicando Tabela</b>

- A palavra-chave <b>FROM</b> sempre acompanha <b>SELECT</b> e indica de qual tabela fazer a consulta.
- Coloque-a após <b>SELECT</b>, muitas vezes em uma nova linha, e siga com o nome da tabela que está consultando.
- Para encerrar a consulta, adicione um ponto e vírgula (;) no final.

### <b>ORDER BY: Organizando Resultados</b>

- As tabelas de banco de dados são frequentemente complexas, e a palavra-chave <b>ORDER BY</b> é essencial para organizar os dados extraídos.

### Ordenando em Ordem Crescente

```sql
SELECT customerid, city, country
FROM customers
ORDER BY city;
```

- <b>ORDER BY</b> organiza os registros com base na coluna especificada, por padrão, em ordem crescente.
- Se a coluna contiver dados numéricos, os classifica do menor para o maior.
- Se a coluna contiver caracteres alfabéticos, como a coluna <b><code>city</code></b>, ordena os registros do início do alfabeto até o final.

### Ordenando em Ordem Decrescente

```sql
SELECT customerid, city, country
FROM customers
ORDER BY city DESC;
```

- Use <b>ORDER BY</b> com a palavra-chave <b>DESC</b> para ordenar em ordem decrescente.
- Isso classifica números do maior para o menor ou, alfabeticamente, de Z para A.

### Ordenação com Múltiplas Colunas

```sql
SELECT customerid, city, country
FROM customers
ORDER BY country, city;
```

- Escolha várias colunas para ordenar, como primeiro por país e depois por cidade.

### <b>Principais Conclusões</b>

- <b>SELECT</b> e <b>FROM</b> são palavras-chave essenciais em consultas SQL, indicando as colunas a serem retornadas e a tabela a ser consultada.
- <b>ORDER BY</b> é crucial para organizar a saída da consulta.
- Essas habilidades fundamentais em SQL serão fundamentais à medida que você avançar para consultas mais avançadas.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81538d1afe68e68bb503)
