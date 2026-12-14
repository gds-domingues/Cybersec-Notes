---
tipo: curso
notion_id: 1c3b843c69aa81a1b18ad5b9478e5430
fonte_url: https://app.notion.com/p/1c3b843c69aa81a1b18ad5b9478e5430
titulo_original: More on filters with AND, OR, and NOT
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
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 04 - Programação e automação
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 04 - Linux e SQL · Módulo IV
areas_relacionadas:
- area/programacao-e-automacao
---
# More on filters with AND, OR, and NOT

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#04 - Linux e SQL · Módulo IV|Google Cybersecurity Certificate]]  ·  [[04 - Programação e automação/Mapa - Programação e automação|Programação e automação]]

### <b>Introdução</b>

Os operadores lógicos <b>AND</b>, <b>OR</b> e <b>NOT</b> permitem que você filtre suas consultas para retornar informações específicas que auxiliarão em seu trabalho como analista de segurança. Todos eles são considerados operadores lógicos.

### <b>Operador AND</b>

- <b>AND</b> é utilizado para filtrar com base em duas condições. Ele especifica que ambas as condições devem ser atendidas simultaneamente.

### Exemplo de Uso

```sql
SELECT firstname, lastname, email, country, supportrepid
FROM customers
WHERE supportrepid = 5 AND country = 'USA';
```

- Essa consulta retorna quatro linhas de informações sobre os clientes que atendem a ambas as condições especificadas.
- Pode ser usado, por exemplo, para encontrar contas de clientes gerenciadas por um representante de suporte com ID 5 e localizadas nos EUA.

### <b>Operador OR</b>

- <b>OR</b> também conecta duas condições, mas especifica que qualquer uma das condições pode ser atendida. Retorna resultados em que a primeira condição, a segunda condição ou ambas são atendidas.

### Exemplo de Uso

```sql
SELECT firstname, lastname, email, country
FROM customers
WHERE country = 'Canada' OR country = 'USA';
```

- Esta consulta retorna todos os clientes nos EUA ou no Canadá.
- Mesmo que ambas as condições se baseiem na mesma coluna, é necessário escrever ambas as condições completas.

### <b>Operador NOT</b>

- Ao contrário dos dois operadores anteriores, o operador <b>NOT</b> funciona apenas em uma única condição, não em várias. Ele nega uma condição.

### Exemplo de Uso

```sql
SELECT firstname, lastname, email, country
FROM customers
WHERE NOT country = 'USA';
```

- Retorna todas as entradas em que os clientes não são dos EUA.
- Outra forma de encontrar valores que não são iguais a um determinado valor é usando os operadores <b>\<></b> ou <b>!=</b>.

### <b>Combinação de Operadores Lógicos</b>

- Operadores lógicos podem ser combinados em filtros para criar consultas ainda mais específicas.

### Exemplo de Uso

```sql
SELECT firstname, lastname, email, country
FROM customers
WHERE NOT country = 'Canada' AND NOT country = 'USA';
```

- Retorna clientes em todos os países, exceto no Canadá e nos EUA.

### <b>Principais Conclusões</b>

- Operadores lógicos permitem criar filtros mais específicos direcionados às informações relacionadas à segurança necessárias.
- O operador <b>AND</b> exige que duas condições sejam verdadeiras simultaneamente, o operador <b>OR</b> exige que uma ou ambas as condições sejam verdadeiras, e o operador <b>NOT</b> nega uma condição.
- Operadores lógicos podem ser combinados para criar consultas ainda mais específicas.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81a1b18ad5b9478e5430)
