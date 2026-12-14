---
tipo: curso
notion_id: 1c3b843c69aa817c9e8cc38c80a70b5e
fonte_url: https://app.notion.com/p/1c3b843c69aa817c9e8cc38c80a70b5e
titulo_original: Databases
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Introduction to Web Applications
- Intro Web Application Notes
tags_originais:
- Back End Components
ultima_edicao_origem: '2025-03-27T17:42:17.389Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Introduction to Web Applications/Intro Web Application Notes/Databases 1c3b843c69aa817c9e8cc38c80a70b5e.md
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
modulo: Introduction to Web Applications
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Databases

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Introduction to Web Applications|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Back End Components
Página: 13

Web applications utilizam bancos de dados back-end para armazenar vários conteúdos e informações relacionadas à aplicação da web. Isso pode incluir ativos essenciais da aplicação da web, como imagens e arquivos, conteúdo da aplicação da web, como posts e atualizações, ou dados do usuário, como nomes de usuário e senhas. Isso permite que as aplicações da web armazenem e recuperem dados facilmente e rapidamente, além de possibilitar conteúdo dinâmico que é diferente para cada usuário.

Existem muitos tipos diferentes de bancos de dados, cada um adequado para um tipo específico de uso. A maioria dos desenvolvedores procura determinadas características em um banco de dados, como velocidade para armazenar e recuperar dados, tamanho para armazenar grandes quantidades de dados, escalabilidade à medida que a aplicação da web cresce e custo.

**Relacional (SQL)**
Bancos de dados relacionais (SQL) armazenam seus dados em tabelas, linhas e colunas. Cada tabela pode ter chaves únicas, que podem vincular tabelas entre si e criar relacionamentos entre elas.

Por exemplo, podemos ter uma tabela de usuários em um banco de dados relacional contendo colunas como id, nome de usuário, primeiro nome, último nome, etc. O id pode ser usado como chave da tabela. Outra tabela, posts, pode conter posts feitos por todos os usuários, com colunas como id, user_id, data, conteúdo, etc.

![[99 - Anexos/GDS Defence/attachments/dfda5fac-62cb-4aac-a459-757ef9182f98/Untitled.png]]

Podemos vincular o id da tabela de usuários ao user_id na tabela de posts para recuperar facilmente os detalhes do usuário para cada post, sem precisar armazenar todos os detalhes do usuário com cada post.

Uma tabela pode ter mais de uma chave, pois outra coluna pode ser usada como chave para vincular a outra tabela. Por exemplo, a coluna id pode ser usada como chave para vincular a tabela de posts a outra tabela contendo comentários, cada um pertencendo a um determinado post, e assim por diante.

O relacionamento entre tabelas dentro de um banco de dados é chamado de Schema.

Desta forma, usando bancos de dados relacionais, torna-se muito rápido e fácil recuperar todos os dados sobre um determinado elemento de todos os bancos de dados. Por exemplo, podemos recuperar todos os detalhes vinculados a um determinado usuário de todas as tabelas com uma única consulta. Isso torna os bancos de dados relacionais muito rápidos e confiáveis para grandes conjuntos de dados que têm uma estrutura e design claros. Os bancos de dados também tornam a gestão de dados muito eficiente.

Alguns dos bancos de dados relacionais mais comuns incluem:

| **Type** | **Description** |
| --- | --- |
| [MySQL](https://en.wikipedia.org/wiki/MySQL) | The most commonly used database around the internet. It is an open-source database and can be used completely free of charge |
| [MSSQL](https://en.wikipedia.org/wiki/Microsoft_SQL_Server) | Microsoft's implementation of a relational database. Widely used with Windows Servers and IIS web servers |
| [Oracle](https://en.wikipedia.org/wiki/Oracle_Database) | A very reliable database for big businesses, and is frequently updated with innovative database solutions to make it faster and more reliable. It can be costly, even for big businesses |
| [PostgreSQL](https://en.wikipedia.org/wiki/PostgreSQL) | Another free and open-source relational database. It is designed to be easily extensible, enabling adding advanced new features without needing a major change to the initial database design |

**Não Relacional (NoSQL)**
Um banco de dados não relacional não utiliza tabelas, linhas, colunas, chaves primárias, relacionamentos ou schemas. Em vez disso, um banco de dados NoSQL armazena dados usando vários modelos de armazenamento, dependendo do tipo de dados armazenados.

Devido à falta de uma estrutura definida para o banco de dados, os bancos de dados NoSQL são muito escaláveis e flexíveis. Ao lidar com conjuntos de dados que não estão muito bem definidos e estruturados, um banco de dados NoSQL seria a melhor escolha para armazenar nossos dados.

Existem 4 modelos de armazenamento comuns para bancos de dados NoSQL:

- **Chave-Valor**
- **Baseado em Documentos**
- **Ampla Coluna**
- **Grafo**

Cada um dos modelos acima tem uma maneira diferente de armazenar dados. Por exemplo, o modelo Chave-Valor geralmente armazena dados em JSON ou XML, e tem uma chave para cada par, armazenando todos os seus dados como seu valor.

![[99 - Anexos/GDS Defence/attachments/c07014d2-e9db-4030-ba42-ad5766c99057/Untitled.png]]

O modelo baseado em Documentos armazena dados em objetos JSON complexos e cada objeto tem metadados específicos ao armazenar o restante dos dados de forma semelhante ao modelo Chave-Valor.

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

Alguns dos bancos de dados NoSQL mais comuns incluem:

| **Type** | **Description** |
| --- | --- |
| [MongoDB](https://en.wikipedia.org/wiki/MongoDB) | The most common `NoSQL` database. It is free and open-source, uses the `Document-Based` model, and stores data in `JSON` objects |
| [ElasticSearch](https://en.wikipedia.org/wiki/Elasticsearch) | Another free and open-source `NoSQL` database. It is optimized for storing and analyzing huge datasets. As its name suggests, searching for data within this database is very fast and efficient |
| [Apache Cassandra](https://en.wikipedia.org/wiki/Apache_Cassandra) | Also free and open-source. It is very scalable and is optimized for gracefully handling faulty values |

**Uso em Aplicações Web**
A maioria das linguagens e frameworks modernos de desenvolvimento web facilita a integração, o armazenamento e a recuperação de dados de vários tipos de banco de dados. Mas primeiro, o banco de dados precisa ser instalado e configurado no servidor back-end, e assim que estiver em funcionamento, as aplicações web podem começar a utilizá-lo para armazenar e recuperar dados.

Por exemplo, dentro de uma aplicação da web PHP, uma vez que o MySQL esteja em funcionamento, podemos nos conectar ao servidor do banco de dados com:

```php
$conn = new mysqli("localhost", "usuário", "senha");
```

Em seguida, podemos criar um novo banco de dados com:

```php
$sql = "CREATE DATABASE banco_de_dados1";
$conn->query($sql)
```

Depois disso, podemos nos conectar ao nosso novo banco de dados e começar a usar o banco de dados MySQL através da sintaxe MySQL, diretamente dentro do PHP, da seguinte maneira:

```php
$conn = new mysqli("localhost", "usuário", "senha", "banco_de_dados1");
$query = "select * from tabela_1";
$result = $conn->query($query);
```

As aplicações web geralmente usam entrada do usuário ao recuperar dados. Por exemplo, quando um usuário usa a função de pesquisa para procurar outros usuários, sua entrada de pesquisa é passada para a aplicação web, que usa a entrada para pesquisar nos bancos de dados.

```php
$searchInput =  $_POST['encontrarUsuario'];
$query = "select * from usuarios where nome like '%$searchInput%'";
$result = $conn->query($query);
```

Por fim, a aplicação web envia o resultado de volta para o usuário:

```php
while($row = $result->fetch_assoc() ){
	echo $row["nome"]."<br>";
}
```

Este exemplo básico nos mostra como é fácil utilizar bancos de dados. No entanto, se não codificado com segurança, o código do banco de dados pode levar a uma variedade de problemas, como vulnerabilidades de Injeção SQL.
