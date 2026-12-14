---
tipo: curso
notion_id: 1c3b843c69aa8104835cfa9bc9d5dacd
fonte_url: https://app.notion.com/p/1c3b843c69aa8104835cfa9bc9d5dacd
titulo_original: Intro to SQL Injections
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
- tema/bancos-de-dados
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/SQL Injection Fundamentals/SQL Injection Notes/Intro to SQL Injections 1c3b843c69aa8104835cfa9bc9d5dacd.md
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
# Intro to SQL Injections

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#SQL Injection Fundamentals|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Página: 8
Assunto: SQL Injections

### Introdução à Injeção de SQL

Agora que temos uma ideia geral de como funcionam as consultas MySQL e SQL, vamos aprender sobre injeções de SQL.

### Uso de SQL em Aplicações Web

Primeiro, vamos ver como as aplicações web usam bancos de dados MySQL, neste caso, para armazenar e recuperar dados. Uma vez que um SGBD é instalado e configurado no servidor de back-end e está funcionando, as aplicações web podem começar a utilizá-lo para armazenar e recuperar dados.

Por exemplo, dentro de uma aplicação web PHP, podemos nos conectar ao nosso banco de dados e começar a usar o banco de dados MySQL através da sintaxe MySQL, diretamente no PHP, da seguinte forma:

```php
$conn = new mysqli("localhost", "root", "password", "users");
$query = "select * from logins";
$result = $conn->query($query);

```

Então, a saída da consulta será armazenada em `$result`, e podemos imprimi-la na página ou usá-la de qualquer outra forma. O código PHP abaixo imprimirá todos os resultados retornados da consulta SQL em novas linhas:

```php
while($row = $result->fetch_assoc() ){
	echo $row["name"]."<br>";
}

```

As aplicações web também geralmente usam a entrada do usuário ao recuperar dados. Por exemplo, quando um usuário usa a função de busca para procurar outros usuários, sua entrada de busca é passada para a aplicação web, que usa a entrada para buscar nos bancos de dados:

```php
$searchInput =  $_POST['findUser'];
$query = "select * from logins where username like '%$searchInput'";
$result = $conn->query($query);

```

Se usarmos a entrada do usuário dentro de uma consulta SQL, e se não for codificada de forma segura, pode causar uma variedade de problemas, como vulnerabilidades de injeção de SQL.

### O Que é uma Injeção?

No exemplo acima, aceitamos a entrada do usuário e a passamos diretamente para a consulta SQL sem sanitização.

Sanitização refere-se à remoção de quaisquer caracteres especiais na entrada do usuário, a fim de interromper qualquer tentativa de injeção.

A injeção ocorre quando uma aplicação interpreta erroneamente a entrada do usuário como código real em vez de uma string, alterando o fluxo de código e executando-o. Isso pode ocorrer escapando dos limites da entrada do usuário injetando um caractere especial como ('), e então escrevendo código para ser executado, como código JavaScript ou SQL em injeções de SQL. A menos que a entrada do usuário seja sanitizada, é muito provável que o código injetado seja executado e executado.

### Injeção de SQL

Uma injeção de SQL ocorre quando a entrada do usuário é inserida na string da consulta SQL sem sanitizar ou filtrar adequadamente a entrada. O exemplo anterior mostrou como a entrada do usuário pode ser usada dentro de uma consulta SQL, e não usou nenhuma forma de sanitização de entrada:

```php
$searchInput =  $_POST['findUser'];
$query = "select * from logins where username like '%$searchInput'";
$result = $conn->query($query);

```

Em casos típicos, o `searchInput` seria inserido para completar a consulta, retornando o resultado esperado. Qualquer entrada que digitarmos entra na seguinte consulta SQL:

```sql
select * from logins where username like '%$searchInput'

```

Portanto, se digitarmos `admin`, torna-se `'%admin'`. Neste caso, se escrevermos qualquer código SQL, ele seria considerado apenas como um termo de busca. Por exemplo, se digitarmos `SHOW DATABASES;`, seria executado como `'%SHOW DATABASES;'`. A aplicação web procurará por nomes de usuário semelhantes a `SHOW DATABASES;`. No entanto, como não há sanitização, neste caso, podemos adicionar uma única aspa (') que terminará o campo de entrada do usuário e, depois disso, podemos escrever código SQL real. Por exemplo, se procurarmos `1'; DROP TABLE users;`, a entrada de busca seria:

```php
'%1'; DROP TABLE users;'

```

Observe como adicionamos uma aspa simples (') após "1", para escapar dos limites da entrada do usuário em `('%$searchInput')`.

Então, a consulta SQL final executada seria a seguinte:

```sql
select * from logins where username like '%1'; DROP TABLE users;'

```

Como podemos ver pela realce de sintaxe, podemos escapar dos limites da consulta original e fazer com que nossa nova consulta injetada também seja executada. Uma vez que a consulta é executada, a tabela `users` será deletada.

**Nota:** No exemplo acima, por questão de simplicidade, adicionamos outra consulta SQL após um ponto e vírgula (;). Embora isso não seja possível com MySQL, é possível com MSSQL e PostgreSQL. Nas próximas seções, discutiremos os métodos reais de injetar consultas SQL em MySQL.

### Erros de Sintaxe

O exemplo anterior de injeção de SQL retornaria um erro:

```php
Error: near line 1: near "'": syntax error

```

Isso se deve ao último caractere final, onde temos uma única aspa extra (') que não está fechada, o que causa um erro de sintaxe SQL quando executado:

```sql
select * from logins where username like '%1'; DROP TABLE users;'

```

Neste caso, tínhamos apenas um caractere final, já que nossa entrada da consulta de busca estava próxima ao final da consulta SQL. No entanto, a entrada do usuário geralmente vai no meio da consulta SQL, e o restante da consulta SQL original vem depois dela.

Para ter uma injeção bem-sucedida, devemos garantir que a consulta SQL modificada ainda seja válida e não tenha erros de sintaxe após nossa injeção. Na maioria dos casos, não teríamos acesso ao código-fonte para encontrar a consulta SQL original e desenvolver uma injeção SQL adequada para fazer uma consulta SQL válida. Então, como poderíamos injetar na consulta SQL com sucesso?

Uma resposta é usar comentários, e discutiremos isso em uma seção posterior. Outra é fazer a sintaxe da consulta funcionar passando múltiplas aspas simples, como discutiremos a seguir (').

Agora que entendemos o básico das injeções de SQL, vamos começar a aprender alguns usos práticos.

### Tipos de Injeções de SQL

As injeções de SQL são categorizadas com base em como e onde recuperamos sua saída.

![[99 - Anexos/GDS Defence/attachments/95208634-dfae-4254-87cd-2378bdb45ae8/Screenshot_2024-07-09_16-51-23.png]]

Em casos simples, a saída de ambas as consultas, a original e a nova, pode ser impressa diretamente na interface, e podemos lê-la diretamente. Isso é conhecido como injeção de SQL In-band, e tem dois tipos: baseada em união (Union Based) e baseada em erro (Error Based).

Com a injeção de SQL baseada em união (Union Based), podemos ter que especificar a localização exata, 'ou seja, coluna', que podemos ler, para que a consulta direcione a saída a ser impressa lá. Quanto à injeção de SQL baseada em erro (Error Based), ela é usada quando podemos obter os erros do PHP ou SQL na interface, e assim podemos intencionalmente causar um erro de SQL que retorna a saída da nossa consulta.

Em casos mais complicados, podemos não obter a saída impressa, então podemos utilizar a lógica SQL para recuperar a saída caractere por caractere. Isso é conhecido como injeção de SQL cega (Blind SQL injection), e também tem dois tipos: baseada em booleano (Boolean Based) e baseada em tempo (Time Based).

Com a injeção de SQL baseada em booleano (Boolean Based), podemos usar declarações condicionais SQL para controlar se a página retorna alguma saída ou não, 'ou seja, resposta da consulta original', se nossa declaração condicional retornar verdadeiro. Quanto às injeções de SQL baseadas em tempo (Time Based), usamos declarações condicionais SQL que atrasam a resposta da página se a declaração condicional retornar verdadeiro usando a função `Sleep()`.

Finalmente, em alguns casos, podemos não ter acesso direto à saída, então podemos ter que direcionar a saída para um local remoto, 'ou seja, registro DNS', e então tentar recuperá-la de lá. Isso é conhecido como injeção de SQL fora de banda (Out-of-band SQL injection).

Neste módulo, focaremos apenas na introdução às injeções de SQL através do aprendizado sobre a injeção de SQL baseada em união (Union Based SQL injection).
