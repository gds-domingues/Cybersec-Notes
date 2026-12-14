# Cryptographic Failures (Desafio)

Assunto: Cryptographic Failures
Aula: 6
Status: Done
Tipo: Prático

### Colocando em Prática o que Você Aprendeu

Agora é hora de aplicar o que você aprendeu! Para este desafio, conecte-se à aplicação web no endereço [http://(Machine IP):81/](http://10.10.44.127:81/).

### Próximas Ações:

1. **Explorar a Aplicação Web:**
    - Navegue pelo site e observe as informações disponíveis.
2. **Dica do Desenvolvedor:**
    - O desenvolvedor deixou uma nota indicando que há dados sensíveis em um diretório específico.

## Responda as perguntas a seguir:

### Qual é o nome do diretório mencionado?

Sabendo que há diretórios que possuem arquivos sensíveis, optei por usar o dirbuster com uma lista pequena de diretórios que foi o suficiente para encontrarmos o diretório **/assets** 

![image.png](../../../../../../attachments/731f95fb-d497-4f99-b6d8-d97506236a23/image.png)

### Navegue até o diretório mencionado. Qual arquivo parece ter informações relevantes?

Aparentemente encontramos o banco de dados da aplicação que estamos explorando: **webapp.db**

![image.png](../../../../../../attachments/8b9d6c11-2214-4a05-bc8b-d436cbb6ff78/image.png)

### Use o material complementar. Qual a Hash do usuário administrador?

Baixando o arquivo webapp.db, podemos usar o comando “sqlite3 webapp.db” para analisarmos o conteúdo do DataBase.

Em seguida com o console do sqlite3 digitamos “.dump” para mostrar o conteúdo da DB, que nos mostra que a hash do usuário admin é: “6eea9b7ef19179a06954edd0f6c05ceb”. Como pode ser visto na imagem a seguir do processo completo:

![image.png](../../../../../../attachments/34eed0c8-1053-4244-af9a-edcd34ba7cb5/image.png)

### Quebre a Hash. Qual a senha do admin

Como visto anteriormente, apenas jogamos a hash no site CrackStation e obtivemos a senha do admin

### Logue como admin. Qual a Flag?

Ao analisarmos possíveis diretórios na primeira parte, encontramos uma página /login.php para um possível login no site com nossas credenciais. Então acessamos o site:

![image.png](../../../../../../attachments/9932f7ad-f4e4-4489-bb14-d3b7c55faac7/image.png)

Encontramos a página de login e agora podemos colocar nosso usuário “admin” e a senha “qwertyuiop” para acessar o sistema e estamos logados

![image.png](../../../../../../attachments/9ff05402-8f9a-4390-9f6d-0b89248866e0/image.png)