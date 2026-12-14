# Using Comments

Página: 10
Assunto: SQL Injections

### Subverter a Lógica de Consultas SQL Avançadas Usando Comentários

Nesta seção, aprenderemos a usar comentários para subverter a lógica de consultas SQL mais avançadas e obter uma consulta SQL funcional para contornar o processo de autenticação de login.

### Comentários

Assim como em qualquer outra linguagem, o SQL também permite o uso de comentários. Os comentários são usados para documentar consultas ou ignorar uma determinada parte da consulta. Podemos usar dois tipos de comentários de linha com MySQL: `--` e `#`, além de um comentário em linha `/**/` (embora este não seja normalmente usado em injeções SQL). O `--` pode ser usado da seguinte forma:

```
mysql> SELECT username FROM logins; -- Selects usernames from the logins table

+---------------+
| username      |
+---------------+
| admin         |
| administrator |
| john          |
| tom           |
+---------------+
4 rows in set (0.00 sec)
```

**Nota:** Em SQL, usar apenas dois traços não é suficiente para iniciar um comentário. Portanto, deve haver um espaço em branco após eles, para que o comentário comece com `--` (com um espaço no final). Às vezes, isso é codificado em URL como `--+`, pois espaços em URLs são codificados como `+`. Para deixar claro, adicionaremos outro `-` no final `-- -`, para mostrar o uso de um espaço.

O símbolo `#` também pode ser usado.

```
mysql> SELECT * FROM logins WHERE username = 'admin'; # You can place anything here AND password = 'something'

+----+----------+----------+---------------------+
| id | username | password | date_of_joining     |
+----+----------+----------+---------------------+
|  1 | admin    | p@ssw0rd | 2020-07-02 00:00:00 |
+----+----------+----------+---------------------+
1 row in set (0.00 sec)
```

**Dica:** Se você estiver inserindo sua carga útil na URL dentro de um navegador, um símbolo `#` geralmente é considerado uma tag e não será passado como parte da URL. Para usar `#` como um comentário dentro de um navegador, podemos usar `%23`, que é um símbolo `#` codificado em URL.

O servidor ignorará a parte da consulta com `AND password = 'something'` durante a avaliação.

### Contorno de Autenticação com Comentários

Voltemos ao nosso exemplo anterior e injetemos `admin'--` como nosso nome de usuário. A consulta final será:

```sql
SELECT * FROM logins WHERE username='admin'-- ' AND password = 'something';
```

Como podemos ver na realce de sintaxe, o nome de usuário agora é `admin`, e o restante da consulta agora é ignorado como um comentário. Dessa forma, podemos garantir que a consulta não tenha problemas de sintaxe.

Vamos tentar usar isso na página de login e fazer login com o nome de usuário `admin'--` e qualquer coisa como senha:

![Screenshot_2024-07-09_17-08-59.png](../../../../../../../../attachments/1a29cd8c-761f-4f32-9348-ef5166fcee78/Screenshot_2024-07-09_17-08-59.png)

Como vemos, conseguimos contornar a autenticação, pois a nova consulta modificada verifica apenas o nome de usuário, sem outras condições.

### Outro Exemplo

O SQL suporta o uso de parênteses se a aplicação precisar verificar determinadas condições antes de outras. Expressões dentro dos parênteses têm precedência sobre outros operadores e são avaliadas primeiro. Vejamos um cenário como este:

![Screenshot_2024-07-09_17-10-08.png](../../../../../../../../attachments/a94049ab-bbf7-4dbb-bdb7-49361271320d/Screenshot_2024-07-09_17-10-08.png)

A consulta acima garante que o ID do usuário seja sempre maior que 1, o que impedirá que qualquer pessoa faça login como administrador. Além disso, também vemos que a senha foi convertida em hash antes de ser usada na consulta. Isso nos impedirá de injetar através do campo de senha porque a entrada é transformada em um hash.

Vamos tentar fazer login com credenciais válidas `admin / p@ssw0rd` para ver a resposta.

![Screenshot_2024-07-09_17-11-11.png](../../../../../../../../attachments/07bbd666-9223-4e55-9a9a-dfb85ac3482c/Screenshot_2024-07-09_17-11-11.png)

Como esperado, o login falhou, embora tenhamos fornecido credenciais válidas, porque o ID do administrador é igual a 1. Então, vamos tentar fazer login com as credenciais de outro usuário, como `tom`.

![Screenshot_2024-07-09_17-11-54.png](../../../../../../../../attachments/12441689-5c39-4c2e-b88b-7c8306f31bf1/Screenshot_2024-07-09_17-11-54.png)

Fazer login como o usuário com um ID diferente de 1 foi bem-sucedido. Então, como podemos fazer login como administrador? Sabemos pela seção anterior sobre comentários que podemos usá-los para comentar o restante da consulta. Então, vamos tentar usar `admin'--` como nome de usuário.

![Screenshot_2024-07-09_17-12-51.png](../../../../../../../../attachments/bf3ac34f-5df9-46d1-bc42-0694b1afc783/Screenshot_2024-07-09_17-12-51.png)

O login falhou devido a um erro de sintaxe, pois um parêntese aberto não foi balanceado por um parêntese fechado. Para executar a consulta com sucesso, teremos que adicionar um parêntese de fechamento. Vamos tentar usar o nome de usuário `admin')--` para fechar e comentar o restante.

![Screenshot_2024-07-09_17-13-45.png](../../../../../../../../attachments/64bcfd20-4a65-4629-b399-bdb79a2efbee/Screenshot_2024-07-09_17-13-45.png)

A consulta foi bem-sucedida e fizemos login como administrador. A consulta final, como resultado de nossa entrada, é:

```sql
SELECT * FROM logins where (username='admin')
```