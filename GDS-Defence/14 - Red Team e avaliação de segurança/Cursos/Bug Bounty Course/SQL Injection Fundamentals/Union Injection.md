---
tipo: curso
notion_id: 1c3b843c69aa81cd8f81f5a43160ed45
fonte_url: https://app.notion.com/p/1c3b843c69aa81cd8f81f5a43160ed45
titulo_original: Union Injection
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
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/SQL Injection Fundamentals/SQL Injection Notes/Union Injection 1c3b843c69aa81cd8f81f5a43160ed45.md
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
# Union Injection

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#SQL Injection Fundamentals|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Página: 12
Assunto: SQL Injections

### Utilizando a Cláusula UNION em Injeções de SQL

Agora que sabemos como a cláusula UNION funciona e como usá-la, vamos aprender a utilizá-la em nossas injeções de SQL. Vamos tomar o seguinte exemplo:
[Imagem citada na nota original, mas ausente na exportação de anexos.]
Identificamos uma potencial injeção de SQL nos parâmetros de busca. Aplicamos os passos de descoberta de SQLi injetando uma única aspa (`'`), e obtemos um erro:

![[99 - Anexos/GDS Defence/attachments/c03895bb-d989-4135-94e4-0aeb5b3c6f30/Screenshot_2024-07-09_17-29-45.png]]

Como causamos um erro, isso pode significar que a página é vulnerável a injeção de SQL. Este cenário é ideal para exploração através de injeção baseada em UNION, pois podemos ver os resultados de nossas consultas.

### Detectar o Número de Colunas

Antes de prosseguir e explorar consultas baseadas em UNION, precisamos encontrar o número de colunas selecionadas pelo servidor. Existem dois métodos para detectar o número de colunas:

- Usando ORDER BY
- Usando UNION

### Usando ORDER BY

A primeira maneira de detectar o número de colunas é através da função ORDER BY, que discutimos anteriormente. Temos que injetar uma consulta que ordena os resultados por uma coluna que especificamos, 'ou seja, coluna 1, coluna 2, e assim por diante', até obtermos um erro dizendo que a coluna especificada não existe.

Por exemplo, podemos começar com `ORDER BY 1`, ordenar pela primeira coluna e ter sucesso, já que a tabela deve ter pelo menos uma coluna. Então faremos `ORDER BY 2` e depois `ORDER BY 3` até chegarmos a um número que retorna um erro, ou a página não mostra nenhuma saída, o que significa que esse número de coluna não existe. A última coluna bem-sucedida em que conseguimos ordenar nos dá o número total de colunas.

Se falharmos em `ORDER BY 4`, isso significa que a tabela tem três colunas, que é o número de colunas que conseguimos ordenar com sucesso. Vamos voltar ao nosso exemplo anterior e tentar o mesmo, com a seguinte carga útil:

```sql
' order by 1-- -
```

Lembrete: Estamos adicionando um traço extra (`-`) no final, para mostrar que há um espaço após (`--`).

Como vemos, obtemos um resultado normal:

![[99 - Anexos/GDS Defence/attachments/0188dc40-f9f4-4496-8c3f-2bdc126d8e3a/Screenshot_2024-07-09_17-31-15.png]]

Em seguida, vamos tentar ordenar pela segunda coluna, com a seguinte carga útil:

```sql
' order by 2-- -
```

Ainda obtemos os resultados. Notamos que eles estão ordenados de forma diferente, como esperado:

![[99 - Anexos/GDS Defence/attachments/39ba8920-d48e-4090-b01f-30c1f7a499c9/Screenshot_2024-07-09_17-32-03.png]]

Fazemos o mesmo para a coluna 3 e 4 e obtemos os resultados de volta. No entanto, quando tentamos `ORDER BY` na coluna 5, obtemos o seguinte erro:

![[99 - Anexos/GDS Defence/attachments/4144776d-a6a0-443e-8ce3-17998b494af5/Screenshot_2024-07-09_17-32-35.png]]

Isso significa que esta tabela tem exatamente 4 colunas.

### Usando UNION

O outro método é tentar uma injeção UNION com um número diferente de colunas até conseguirmos obter os resultados de volta. O primeiro método sempre retorna os resultados até encontrarmos um erro, enquanto este método sempre dá um erro até conseguirmos um sucesso. Podemos começar injetando uma consulta UNION com 3 colunas:

```sql
cn' UNION select 1,2,3-- -
```

Recebemos um erro dizendo que o número de colunas não corresponde:

Então, vamos tentar com quatro colunas e ver a resposta:

Então, vamos tentar com quatro colunas e ver a resposta:

```sql
cn' UNION select 1,2,3,4-- -
```

![[99 - Anexos/GDS Defence/attachments/7a7710fc-9b3e-45fa-9ad3-908bf2f4d8a1/Screenshot_2024-07-09_17-33-30.png]]

Desta vez, obtemos os resultados com sucesso, significando mais uma vez que a tabela tem 4 colunas. Podemos usar qualquer um dos métodos para determinar o número de colunas. Uma vez que sabemos o número de colunas, sabemos como formar nossa carga útil e podemos prosseguir para o próximo passo.

### Localização da Injeção

Enquanto uma consulta pode retornar várias colunas, a aplicação web pode exibir apenas algumas delas. Então, se injetarmos nossa consulta em uma coluna que não é exibida na página, não obteremos sua saída. Por isso, precisamos determinar quais colunas são exibidas na página, para determinar onde colocar nossa injeção. No exemplo anterior, enquanto a consulta injetada retornou 1, 2, 3 e 4, vimos apenas 2, 3 e 4 exibidos de volta para nós na página como dados de saída:

![[99 - Anexos/GDS Defence/attachments/7699bc93-1439-4794-bbba-229074bedaba/Screenshot_2024-07-09_17-34-57.png]]

É muito comum que nem todas as colunas sejam exibidas de volta para o usuário. Por exemplo, o campo ID é frequentemente usado para vincular diferentes tabelas, mas o usuário não precisa vê-lo. Isso nos diz que as colunas 2, 3 e 4 são exibidas para colocar nossa injeção em qualquer uma delas. Não podemos colocar nossa injeção no início, ou sua saída não será exibida.

Este é o benefício de usar números como nossos dados falsos, pois facilita o rastreamento de quais colunas são exibidas, para que saibamos em qual coluna colocar nossa consulta. Para testar se podemos obter dados reais do banco de dados 'em vez de apenas números', podemos usar a consulta SQL `@@version` como teste e colocá-la na segunda coluna em vez do número 2:

```sql
cn' UNION select 1,@@version,3,4-- -
```

![[99 - Anexos/GDS Defence/attachments/8750d3d6-2d44-41a5-bcdd-c3e1c86e8e34/Screenshot_2024-07-09_17-37-10.png]]

Como podemos ver, podemos obter a versão do banco de dados exibida. Agora sabemos como formar nossas cargas úteis de injeção SQL UNION para obter com sucesso a saída de nossa consulta impressa na página. Na próxima seção, discutiremos como enumerar o banco de dados e obter dados de outras tabelas e bancos de dados.
