# Identification and Authentication Failures (Prática)

Assunto: Identification and Authentication Failures
Aula: 15
Status: Done
Tipo: Prático

Vamos entender de forma didática o conteúdo deste exemplo, focando em uma falha lógica dentro do mecanismo de autenticação.

Muitas vezes, os desenvolvedores esquecem de **sanitizar** (limpar ou validar) as entradas fornecidas pelos usuários (como o nome de usuário e a senha) no código de suas aplicações, o que pode deixá-las vulneráveis a ataques, como **SQL injection**. No entanto, aqui vamos nos concentrar em uma vulnerabilidade que ocorre por um erro do desenvolvedor, mas que é muito fácil de explorar: a **re-registro de um usuário existente**.

## Entendendo a vulnerabilidade

Vamos entender isso com um exemplo. Imagine que já existe um usuário registrado com o nome "admin" e queremos acessar a conta dele. O que podemos fazer é tentar registrar esse mesmo nome de usuário, mas com uma pequena modificação. Podemos inserir " admin" (com um espaço antes do nome, sem as aspas). Agora, quando você insere esse valor no campo de nome de usuário, preenche os outros dados requeridos (como email ou senha) e envia as informações, um novo usuário será registrado, mas com os mesmos direitos da conta "admin".

Esse novo usuário, que você acabou de registrar, poderá ver todo o conteúdo que seria exibido para o usuário "admin". Ou seja, você terá acesso aos dados do usuário original, devido a essa falha.

## Exemplo prático

Para ver isso em ação, visite o endereço **http://MACHINE_IP:8088** e tente registrar o nome de usuário "darren". Você verá que o sistema dirá que esse nome de usuário já existe. Então, tente registrar " darren" (com o espaço no início). Após isso, você verá que conseguiu se logar e pode ver o conteúdo que pertence apenas à conta de "darren", que, no nosso caso, é a flag que você precisa recuperar.

## Resumo

- O problema aqui é uma falha na sanitização de entradas, onde pequenas variações como espaços não são tratadas corretamente.
- Isso permite que você registre um novo usuário com um nome de usuário quase idêntico a um existente e, por causa de um erro no código, esse novo usuário ganha os mesmos privilégios do original.

Essa vulnerabilidade é um exemplo de como uma falha simples pode ter um impacto grave na segurança de uma aplicação.

## Responda as perguntas abaixo:

### Qual é a flag que você encontrou na conta de darren?

Bom, aqui vamos seguir apenas o que nos foi dito, tentaremos logar como “darren” apenas para visualizarmos nossa mensagem de erro:

![image.png](../../../../../../attachments/53ef3fe1-96e0-4cb2-aa9f-6f7085e02019/image.png)

agora vamos tentar registrar como o usuário “ darren” (sem as aspas e um espaço antes do nome)

![image.png](../../../../../../attachments/c9b239da-11cd-41d0-aa69-90510597b15c/image.png)

Repare que demos um espaço antes do nome, com isso, conseguimos nos registrar com sucesso:

![image.png](../../../../../../attachments/921b0386-c9cd-405a-8d75-7df10cb26f33/image.png)

Agora podemos logar em nossa conta e acessar as informações do darren obtendo nossa primeira flag: 

![image.png](../../../../../../attachments/b29a0d4f-cfd3-47dc-aa56-faf1dfd939db/image.png)

### Qual a flag encontrada na conta do arthur?

Agora tente repetir o processo com de login com o usuário arthur, vou deixar como lição, até pq voces precisam terminar terminar essa sala :)