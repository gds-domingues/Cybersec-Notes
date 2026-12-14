---
tipo: curso
notion_id: 1c3b843c69aa8155b149ed00a938582e
fonte_url: https://app.notion.com/p/1c3b843c69aa8155b149ed00a938582e
titulo_original: Intro to MySQL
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
ultima_edicao_origem: '2025-03-27T17:41:29.710Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/SQL Injection Fundamentals/SQL Injection Notes/Intro to MySQL 1c3b843c69aa8155b149ed00a938582e.md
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
# Intro to MySQL

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#SQL Injection Fundamentals|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Página: 4
Assunto: MySQL

### Introdução ao MySQL e SQL

Este módulo introduz a injeção de SQL através do MySQL, sendo crucial aprender mais sobre MySQL e SQL para entender como as injeções de SQL funcionam e utilizá-las corretamente. Portanto, esta seção abordará alguns dos conceitos básicos e sintaxe do MySQL/SQL, com exemplos usados em bancos de dados MySQL/MariaDB.

### Linguagem de Consulta Estruturada (SQL)

A sintaxe SQL pode diferir de um SGBD para outro, mas todos são obrigados a seguir o padrão ISO para Linguagem de Consulta Estruturada. Aqui, seguiremos a sintaxe MySQL/MariaDB para os exemplos mostrados. SQL pode ser usado para realizar as seguintes ações:

- Recuperar dados
- Atualizar dados
- Deletar dados
- Criar novas tabelas e bancos de dados
- Adicionar/remover usuários
- Atribuir permissões a esses usuários

### Linha de Comando

O utilitário `mysql` é usado para autenticar e interagir com um banco de dados MySQL/MariaDB. A opção `-u` é usada para fornecer o nome de usuário e `-p` para a senha. A opção `-p` deve ser passada vazia, para que seja solicitado que você digite a senha e não a passe diretamente na linha de comando, pois poderia ser armazenada em texto claro no arquivo `bash_history`.

```bash
Gabriel D@htb[/htb]$ mysql -u root -p
Enter password: <senha>
...SNIP...
mysql>
```

Também é possível usar a senha diretamente no comando, embora deva ser evitado para não ser armazenado em logs e no histórico do terminal.

```bash
Gabriel D@htb[/htb]$ mysql -u root -p<senha>
...SNIP...
mysql>
```

### Dica:

Não deve haver espaços entre '-p' e a senha.

### Exemplos:

Os exemplos acima nos logam como o superusuário, ou seja, "root" com a senha "senha", para ter privilégios de executar todos os comandos. Outros usuários de SGBD teriam certos privilégios, aos quais declarações que eles podem executar. Podemos ver quais privilégios temos usando o comando SHOW GRANTS para ser discutido depois.

Quando não especificamos um host, será padrão para o servidor localhost. Podemos especificar um host remoto e porta usando as opções -h e -P.

```bash
Gabriel D@htb[/htb]$ mysql -u root -h docker.hackthebox.eu -P 3306 -p
Enter password:
...SNIP...
mysql>
```

### Nota:

A porta padrão do MySQL/MariaDB é (3306), mas pode ser configurada para outra porta. É especificada usando um `P` maiúsculo, ao contrário do `p` minúsculo usado para senhas.

### Para seguir com os exemplos, tente usar a ferramenta 'mysql' na sua PwnBox para fazer login no SGBD encontrado na questão no final da seção, usando seu IP e porta. Use 'root' para o nome de usuário e 'senha' para a senha.

### Criando um banco de dados

Depois de logar no banco de dados usando o utilitário mysql, podemos começar a usar consultas SQL para interagir com o SGBD. Por exemplo, um novo banco de dados pode ser criado dentro do SGBD MySQL usando a instrução CREATE DATABASE.

```sql
mysql> CREATE DATABASE usuarios;
Query OK, 1 row affected (0.02 sec)
```

O MySQL espera que as consultas na linha de comando sejam terminadas com um ponto e vírgula. O exemplo acima criou um novo banco de dados chamado `usuarios`. Podemos visualizar a lista de bancos de dados com SHOW DATABASES e podemos mudar para o banco de dados `usuarios` com a instrução USE.

```sql
mysql> SHOW DATABASES;
+--------------------+
| Database           |
+--------------------+
| information_schema |
| mysql              |
| performance_schema |
| sys                |
| usuarios           |
+--------------------+
5 rows in set (0.00 sec)

mysql> USE usuarios;
Database changed
```

As declarações SQL não são sensíveis a maiúsculas e minúsculas, o que significa que 'USE usuarios;' e 'use usuarios;' se referem ao mesmo comando. No entanto, o nome do banco de dados é sensível a maiúsculas e minúsculas, então não podemos fazer 'USE USUARIOS;' em vez de 'USE usuarios;'. Portanto, é uma boa prática especificar declarações em maiúsculas para evitar confusão.

### Tabelas

O SGBD armazena dados na forma de tabelas. Uma tabela é composta por linhas horizontais e colunas verticais. A interseção de uma linha e uma coluna é chamada de célula. Cada tabela é criada com um conjunto fixo de colunas, onde cada coluna é de um tipo de dado específico.

Um tipo de dado define que tipo de valor é mantido por uma coluna. Exemplos comuns são números, strings, data, hora e dados binários. Pode haver tipos de dados específicos para SGBD também. Uma lista completa de tipos de dados no MySQL pode ser encontrada aqui. Por exemplo, vamos criar uma tabela chamada `logins` para armazenar dados de usuário, usando a consulta SQL CREATE TABLE:

```sql
CREATE TABLE logins (
    id INT,
    username VARCHAR(100),
    password VARCHAR(100),
    date_of_joining DATETIME
);
```

Como podemos ver, a consulta CREATE TABLE especifica primeiro o nome da tabela e então (dentro de parênteses) especificamos cada coluna pelo nome e seu tipo de dados, todos separados por vírgula. Após o nome e o tipo, podemos especificar propriedades específicas, como discutido posteriormente.

```sql
mysql> CREATE TABLE logins (
    ->     id INT,
    ->     username VARCHAR(100),
    ->     password VARCHAR(100),
    ->     date_of_joining DATETIME
    -> );
Query OK, 0 rows affected (0.03 sec)
```

As consultas SQL acima criam uma tabela chamada `logins` com quatro colunas. A primeira coluna, `id`, é um número inteiro. As duas seguintes colunas, `username` e `password`, são strings de até 100 caracteres cada. Qualquer entrada mais longa resultará em um erro. A coluna `date_of_joining`, do tipo DATETIME, armazena a data em que um registro foi adicionado.

```sql
mysql> SHOW TABLES;
+-----------------+
| Tables_in_usuarios |
+-----------------+
| logins          |
+-----------------+
1 row in set (0.00 sec)
```

Uma lista de tabelas no banco de dados atual pode ser obtida usando a instrução SHOW TABLES. Além disso, a palavra-chave DESCRIBE é usada para listar a estrutura da tabela com seus campos e tipos de dados.

```sql
mysql> DESCRIBE logins;
+-----------------+--------------+
| Field           | Type         |
+-----------------+--------------+
| id              | int          |
| username        | varchar(100) |
| password        | varchar(100) |
| date_of_joining | datetime     |
+-----------------+--------------+
4 rows in set (0.00 sec)
```

### Propriedades da Tabela

Dentro da consulta CREATE TABLE, existem muitas propriedades que podem ser definidas para a tabela e cada coluna. Por exemplo, podemos definir a coluna `id` para auto-incrementar usando a palavra-chave AUTO_INCREMENT, que incrementa automaticamente o `id` em um a cada vez que um novo item é adicionado à tabela:

```sql
id INT NOT NULL AUTO_INCREMENT,
```

A restrição NOT NULL garante que uma coluna específica nunca seja deixada em branco, ou seja, é um campo obrigatório. Também podemos usar a restrição UNIQUE para garantir que os itens inseridos sejam sempre únicos. Por exemplo, se a usarmos com a coluna `username`, podemos garantir que nenhum dois usuários terá o mesmo nome de usuário:

```sql
username VARCHAR(100) UNIQUE NOT NULL,
```

Outra palavra-chave importante é DEFAULT, que é usada para especificar o valor padrão. Por exemplo, dentro da coluna `date_of_joining`, podemos definir o valor padrão como NOW(), que no MySQL retorna a data e hora atuais:

```sql
date_of_joining DATETIME DEFAULT NOW(),
```

Finalmente, uma das propriedades mais importantes é PRIMARY KEY, que podemos usar para identificar exclusivamente cada registro na tabela, referindo-se a todos os dados de um registro dentro de uma tabela para bancos de dados relacionais, como discutido anteriormente na seção anterior. Podemos fazer da coluna `id` a PRIMARY KEY para esta tabela:

```sql
PRIMARY KEY (id)
```

A consulta final CREATE TABLE será a seguinte:

```sql
CREATE TABLE logins (
    id INT NOT NULL AUTO_INCREMENT,
    username VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(100) NOT NULL,
    date_of_joining DATETIME DEFAULT NOW(),
    PRIMARY KEY (id)
);
```

### Nota:

Permita de 10 a 15 segundos para que os servidores nas perguntas possam ser iniciados, para permitir tempo suficiente para o Apache/MySQL iniciar e executar.
