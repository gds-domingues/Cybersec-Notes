---
tipo: curso
notion_id: 1c3b843c69aa818a8ba6f2882de87a09
fonte_url: https://app.notion.com/p/1c3b843c69aa818a8ba6f2882de87a09
titulo_original: Types of Databases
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/SQL Injection Fundamentals/SQL Injection Notes/Types of Databases 1c3b843c69aa818a8ba6f2882de87a09.md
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
# Types of Databases

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#SQL Injection Fundamentals|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Página: 3
Assunto: Data Bases

### Bancos de Dados

Os bancos de dados, em geral, são categorizados em Bancos de Dados Relacionais e Bancos de Dados Não Relacionais. Apenas os Bancos de Dados Relacionais utilizam SQL, enquanto os Bancos de Dados Não Relacionais utilizam uma variedade de métodos para comunicações.

### Bancos de Dados Relacionais

Um banco de dados relacional é o tipo mais comum de banco de dados. Ele usa um esquema, um template, para ditar a estrutura de dados armazenada no banco de dados. Por exemplo, podemos imaginar uma empresa que vende produtos para seus clientes tendo alguma forma de conhecimento armazenado sobre para onde esses produtos vão, para quem e em que quantidade. No entanto, isso geralmente é feito no back-end e sem informações óbvias no front-end. Diferentes tipos de bancos de dados relacionais podem ser usados para cada abordagem. Por exemplo, a primeira tabela pode armazenar e exibir informações básicas dos clientes, a segunda o número de produtos vendidos e seu custo, e a terceira tabela para enumerar quem comprou esses produtos e com quais dados de pagamento.

As tabelas em um banco de dados relacional são associadas a chaves que fornecem um resumo rápido do banco de dados ou acesso à linha ou coluna específica quando dados específicos precisam ser revisados. Essas tabelas, também chamadas de entidades, estão todas relacionadas umas às outras. Por exemplo, a tabela de informações do cliente pode fornecer a cada cliente um ID específico que pode indicar tudo o que precisamos saber sobre aquele cliente, como endereço, nome e informações de contato. Além disso, a tabela de descrição do produto pode atribuir um ID específico a cada produto. A tabela que armazena todos os pedidos precisaria apenas registrar esses IDs e suas quantidades. Qualquer alteração nessas tabelas afetará todas elas, mas de maneira previsível e sistemática.

No entanto, ao processar um banco de dados integrado, é necessário um conceito para vincular uma tabela a outra usando sua chave, chamado de sistema de gerenciamento de banco de dados relacional (RDBMS). Muitas empresas que inicialmente usam conceitos diferentes estão migrando para o conceito de RDBMS porque esse conceito é fácil de aprender, usar e entender. Inicialmente, esse conceito era usado apenas por grandes empresas. No entanto, muitos tipos de bancos de dados agora implementam o conceito de RDBMS, como Microsoft Access, MySQL, SQL Server, Oracle, PostgreSQL, entre outros.

Por exemplo, podemos ter uma tabela de usuários em um banco de dados relacional contendo colunas como id, username, first_name, last_name, entre outras. O id pode ser usado como a chave da tabela. Outra tabela, posts, pode conter postagens feitas por todos os usuários, com colunas como id, user_id, date, content, e assim por diante.

![[99 - Anexos/GDS Defence/attachments/bd6e3a27-a1af-4304-a833-d99ad7463669/Screenshot_2024-07-08_23-29-48.png]]

Podemos vincular o id da tabela de usuários ao user_id na tabela de posts para recuperar os detalhes do usuário para cada post sem armazenar todos os detalhes do usuário com cada post. Uma tabela pode ter mais de uma chave, pois outra coluna pode ser usada como uma chave para vincular a outra tabela. Assim, por exemplo, a coluna id pode ser usada como uma chave para vincular a tabela de posts a outra tabela contendo comentários, cada um dos quais pertence a um post específico, e assim por diante.

O relacionamento entre tabelas dentro de um banco de dados é chamado de Esquema.

Dessa forma, ao usar bancos de dados relacionais, torna-se rápido e fácil recuperar todos os dados sobre um determinado elemento de todos os bancos de dados. Assim, por exemplo, podemos recuperar todos os detalhes vinculados a um usuário específico de todas as tabelas com uma única consulta. Isso torna os bancos de dados relacionais muito rápidos e confiáveis para grandes conjuntos de dados com estrutura clara e design eficiente de gerenciamento de dados. O exemplo mais comum de bancos de dados relacionais é o MySQL, que será abordado neste módulo.

### Bancos de Dados Não Relacionais

Um banco de dados não relacional (também chamado de banco de dados NoSQL) não usa tabelas, linhas e colunas, ou chaves primárias, relacionamentos ou esquemas. Em vez disso, um banco de dados NoSQL armazena dados usando vários modelos de armazenamento, dependendo do tipo de dados armazenados. Devido à falta de uma estrutura definida para o banco de dados, os bancos de dados NoSQL são muito escaláveis e flexíveis. Portanto, ao lidar com conjuntos de dados que não são muito bem definidos e estruturados, um banco de dados NoSQL seria a melhor escolha para armazenar esses dados. Existem quatro modelos de armazenamento comuns para bancos de dados NoSQL:

- Chave-Valor
- Baseado em Documentos
- Coluna Larga
- Grafo

Cada um dos modelos acima tem uma maneira diferente de armazenar dados. Por exemplo, o modelo Chave-Valor geralmente armazena dados em JSON ou XML, e tem uma chave para cada par, e armazena todos os seus dados como seu valor.
[Imagem citada na nota original, mas ausente na exportação de anexos.]
O exemplo acima pode ser representado usando JSON como:

```json
{
  "100001": {
    "date": "01-01-2021",
    "content": "Welcome to this web application."
  },
  "100002": {
    "date": "02-01-2021",
    "content": "This is the first post on this web app."
  },
  "100003": {
    "date": "02-01-2021",
    "content": "Reminder: Tomorrow is the ..."
  }
}

```

Parece semelhante a um item de dicionário em linguagens como Python ou PHP (ou seja, {'chave':'valor'}), onde a chave geralmente é uma string e o valor pode ser uma string, dicionário ou qualquer objeto de classe.

O exemplo mais comum de um banco de dados NoSQL é o MongoDB.

Os Bancos de Dados Não Relacionais têm um método diferente para injeção, conhecido como injeções NoSQL. As injeções SQL são completamente diferentes das injeções NoSQL. As injeções NoSQL serão abordadas em um módulo posterior.
