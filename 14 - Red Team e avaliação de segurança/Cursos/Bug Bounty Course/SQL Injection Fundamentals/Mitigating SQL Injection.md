---
tipo: curso
notion_id: 1c3b843c69aa817fa351c52cf5747905
fonte_url: https://app.notion.com/p/1c3b843c69aa817fa351c52cf5747905
titulo_original: Mitigating SQL Injection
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
- tema/seguranca-web
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/SQL Injection Fundamentals/SQL Injection Notes/Mitigating SQL Injection 1c3b843c69aa817fa351c52cf5747905.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 08 - Segurança de aplicações e produtos
papel_estudo: aula
curso: Bug Bounty Course
modulo: SQL Injection Fundamentals
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Mitigating SQL Injection

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#SQL Injection Fundamentals|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Página: 16
Assunto: Mitigations

### Mitigando Injeções de SQL

Aprendemos sobre injeções de SQL, por que elas ocorrem e como podemos explorá-las. Também devemos aprender como evitar esses tipos de vulnerabilidades em nosso código e corrigi-las quando encontradas. Vamos examinar alguns exemplos de como a injeção de SQL pode ser mitigada.

### Sanitização de Entrada

Aqui está um trecho de código da seção de bypass de autenticação discutida anteriormente:

```php
<SNIP>
  $username = $_POST['username'];
  $password = $_POST['password'];

  $query = "SELECT * FROM logins WHERE username='". $username. "' AND password = '" . $password . "';" ;
  echo "Executing query: " . $query . "<br /><br />";

  if (!mysqli_query($conn ,$query))
  {
          die('Error: ' . mysqli_error($conn));
  }

  $result = mysqli_query($conn, $query);
  $row = mysqli_fetch_array($result);
<SNIP>
```

Como podemos ver, o script recebe o nome de usuário e senha da requisição POST e os passa diretamente para a consulta. Isso permite que um atacante injete qualquer coisa que deseje e explore a aplicação. A injeção pode ser evitada pela sanitização de qualquer entrada de usuário, tornando as consultas injetadas inúteis. Bibliotecas fornecem várias funções para alcançar isso, um exemplo é a função `mysqli_real_escape_string()`, que escapa caracteres como ' e ", para que não tenham nenhum significado especial.

```php
<SNIP>
$username = mysqli_real_escape_string($conn, $_POST['username']);
$password = mysqli_real_escape_string($conn, $_POST['password']);

$query = "SELECT * FROM logins WHERE username='". $username. "' AND password = '" . $password . "';" ;
echo "Executing query: " . $query . "<br /><br />";
<SNIP>
```

![[99 - Anexos/GDS Defence/attachments/c5adaee8-eddf-494b-918c-4cf7f6932273/Screenshot_2024-07-09_18-06-10.png]]

### Validação de Entrada

A entrada do usuário também pode ser validada com base nos dados usados para consultar, para garantir que corresponda à entrada esperada. Por exemplo, ao aceitar um e-mail como entrada, podemos validar se a entrada está no formato de [...@email.com](mailto:...@email.com), e assim por diante.

Considere o seguinte trecho de código da página de portos, onde usamos injeções UNION:

```php
<?php
if (isset($_GET["port_code"])) {
	$q = "Select * from ports where port_code ilike '%" . $_GET["port_code"] . "%'";
	$result = pg_query($conn,$q);

	if (!$result)
	{
   		die("</table></div><p style='font-size: 15px;'>" . pg_last_error($conn). "</p>");
	}
<SNIP>
?>
```

Vemos que o parâmetro GET `port_code` está sendo usado diretamente na consulta. Já sabemos que um código de porta consiste apenas de letras ou espaços. Podemos restringir a entrada do usuário apenas a esses caracteres, o que impedirá a injeção de consultas. Uma expressão regular pode ser usada para validar a entrada:

```php
<SNIP>
$pattern = "/^[A-Za-z\\s]+$/";
$code = $_GET["port_code"];

if(!preg_match($pattern, $code)) {
  die("</table></div><p style='font-size: 15px;'>Invalid input! Please try again.</p>");
}

$q = "Select * from ports where port_code ilike '%" . $code . "%'";
<SNIP>
```

![[99 - Anexos/GDS Defence/attachments/3fc2b22b-89ad-4817-9a11-45e07c8665e3/Screenshot_2024-07-09_18-08-03.png]]

![[99 - Anexos/GDS Defence/attachments/5bd5bd02-e475-439d-82b7-c59afdee369e/Screenshot_2024-07-09_18-08-26.png]]

### Privilégios do Usuário

Como discutido inicialmente, o software do SGBD permite a criação de usuários com permissões detalhadas. Devemos garantir que o usuário consultando o banco de dados tenha apenas permissões mínimas.

Superusuários e usuários com privilégios administrativos nunca devem ser usados com aplicações web. Essas contas têm acesso a funções e recursos que podem levar à comprometimento do servidor.

### Utilizando Consultas Parametrizadas

Outra maneira de garantir que a entrada seja sanitizada com segurança é usando consultas parametrizadas. Consultas parametrizadas contêm espaços reservados para os dados de entrada, que são então escapados e passados pelos drivers. Em vez de passar diretamente os dados para a consulta SQL, usamos espaços reservados e depois os preenchemos com funções PHP.

Considere o código modificado a seguir:

```
MariaDB [(none)]> CREATE USER 'reader'@'localhost';

Query OK, 0 rows affected (0.002 sec)

MariaDB [(none)]> GRANT SELECT ON ilfreight.ports TO 'reader'@'localhost' IDENTIFIED BY 'p@ssw0Rd!!';

Query OK, 0 rows affected (0.000 sec)
```

```
Gabriel D@htb[/htb]$ mysql -u reader -p

MariaDB [(none)]> use ilfreight;
MariaDB [ilfreight]> SHOW TABLES;

+---------------------+
| Tables_in_ilfreight |
+---------------------+
| ports               |
+---------------------+
1 row in set (0.000 sec)

MariaDB [ilfreight]> SELECT SCHEMA_NAME FROM INFORMATION_SCHEMA.SCHEMATA;

+--------------------+
| SCHEMA_NAME        |
+--------------------+
| information_schema |
| ilfreight          |
+--------------------+
2 rows in set (0.000 sec)

MariaDB [ilfreight]> SELECT * FROM ilfreight.credentials;
ERROR 1142 (42000): SELECT command denied to user 'reader'@'localhost' for table 'credentials'
```

A consulta é modificada para conter dois espaços reservados, marcados com ?, onde o nome de usuário e a senha serão colocados. Em seguida, vinculamos o nome de usuário e a senha à consulta usando a função `mysqli_stmt_bind_param()`. Isso escapará com segurança qualquer aspas e colocará os valores na consulta.

### Firewall de Aplicação Web

Firewalls de Aplicação Web (WAF) são usados para detectar entradas maliciosas e rejeitar quaisquer solicitações HTTP que as contenham. Isso ajuda a prevenir injeções de SQL mesmo quando a lógica da aplicação está com falhas. WAFs podem ser open-source (ModSecurity) ou premium (Cloudflare). A maioria deles tem regras padrão configuradas com base em ataques web comuns. Por exemplo, qualquer solicitação contendo a string `INFORMATION_SCHEMA` seria rejeitada, pois é comumente usada ao explorar injeções de SQL.

### Conclusão

A lista acima não é exaustiva e ainda pode ser possível explorar injeções de SQL com base na lógica da aplicação. Os exemplos de código mostrados são baseados em PHP, mas a lógica se aplica a todas as linguagens e bibliotecas comuns.
