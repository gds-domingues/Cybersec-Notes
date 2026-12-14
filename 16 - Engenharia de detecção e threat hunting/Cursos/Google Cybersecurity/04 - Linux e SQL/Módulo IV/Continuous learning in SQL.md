---
tipo: curso
notion_id: 1c3b843c69aa8137a745c4dd077ebfe7
fonte_url: https://app.notion.com/p/1c3b843c69aa8137a745c4dd077ebfe7
titulo_original: Continuous learning in SQL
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
- tema/bancos-de-dados
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Google Cybersecurity Certificate/Tools of the Trade Linux and SQL IV/Module IV/Continuous learning in SQL 1c3b843c69aa8137a745c4dd077ebfe7.md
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
# Continuous learning in SQL

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#04 - Linux e SQL · Módulo IV|Google Cybersecurity Certificate]]  ·  [[04 - Programação e automação/Mapa - Programação e automação|Programação e automação]]

**Funções de Agregação em SQL**

### **Introdução**

Você explorou muito sobre SQL, incluindo a aplicação de filtros às consultas SQL e a junção de várias tabelas em uma única consulta. Ainda há mais que você pode fazer com SQL. Esta leitura explorará um exemplo de algo novo que você pode adicionar ao seu conjunto de ferramentas SQL: funções de agregação. Em seguida, você se concentrará em como pode continuar aprendendo sobre este e outros tópicos de SQL por conta própria.

### **Funções de Agregação**

Em SQL, funções de agregação são aquelas que realizam um cálculo sobre vários pontos de dados e retornam o resultado do cálculo. Os dados reais não são retornados.

Existem várias funções de agregação que realizam diferentes cálculos:

- **COUNT:** Retorna um número único que representa a quantidade de linhas retornadas pela sua consulta.
- **AVG:** Retorna um número único que representa a média dos dados numéricos em uma coluna.
- **SUM:** Retorna um número único que representa a soma dos dados numéricos em uma coluna.

### **Sintaxe das Funções de Agregação**

Para usar uma função de agregação, coloque a palavra-chave dela após a palavra-chave SELECT e, em parênteses, indique a coluna na qual deseja realizar o cálculo.

Por exemplo, ao trabalhar com a tabela de clientes, você pode usar funções de agregação para resumir informações importantes sobre a tabela. Se deseja saber quantos clientes existem no total, pode usar a função COUNT em qualquer coluna, e o SQL retornará o número total de registros, excluindo valores NULOS. Você pode executar esta consulta e explorar sua saída:

```sql
SELECT COUNT(firstname)
FROM customers;
```

O resultado é uma tabela com uma coluna intitulada COUNT(firstname) e uma linha que indica a contagem.

Se deseja encontrar o número de clientes de um país específico, pode adicionar um filtro à sua consulta:

```sql
SELECT COUNT(firstname)
FROM customers
WHERE country = 'USA';
```

Com esse filtro, a contagem é menor, pois inclui apenas os registros em que a coluna de país contém o valor 'USA'.

Existem muitas outras funções de agregação em SQL. A sintaxe de colocá-las após SELECT é exatamente a mesma da função COUNT.

### **Continuando a Aprender SQL**

SQL é uma linguagem de consulta amplamente utilizada, com muitas mais palavras-chave e aplicações. Você pode continuar aprendendo mais sobre funções de agregação e outros aspectos do uso do SQL por conta própria.

O mais importante é abordar novas tarefas com curiosidade e disposição para encontrar novas maneiras de aplicar o SQL ao seu trabalho como analista de segurança. Identifique os resultados de dados de que você precisa e tente usar o SQL para obter esses resultados.

Felizmente, o SQL é uma das ferramentas mais importantes para trabalhar com bancos de dados e analisar dados, então você encontrará muito suporte ao tentar aprender SQL online. Primeiro, tente pesquisar os conceitos que você já aprendeu e praticou para encontrar recursos que tenham explicações precisas e fáceis de seguir. Quando identificar esses recursos, pode usá-los para expandir seu conhecimento.

Continuar sua experiência prática com o SQL também é importante. Você também pode procurar novos bancos de dados que permitam que você execute consultas SQL usando o que aprendeu.

### **Principais Conclusões**

- Funções de agregação como COUNT, SUM e AVG permitem que você trabalhe com SQL de maneiras novas.
- Existem muitos outros aspectos adicionais do SQL que podem ser úteis para você como analista.
- Ao continuar explorando o SQL por conta própria, você pode expandir as maneiras de aplicar o SQL em um contexto de cibersegurança.
