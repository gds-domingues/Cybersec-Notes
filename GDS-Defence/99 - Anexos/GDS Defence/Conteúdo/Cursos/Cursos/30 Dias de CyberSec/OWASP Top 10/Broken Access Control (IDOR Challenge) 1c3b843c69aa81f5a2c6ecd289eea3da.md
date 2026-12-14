# Broken Access Control (IDOR Challenge)

Assunto: Broken Access Control
Aula: 2
Status: Done
Tipo: Prático

IDOR ou Insecure Direct Object Reference (Referência Direta a Objetos Insegura) refere-se a uma vulnerabilidade de controle de acesso onde você pode acessar recursos que normalmente não deveria ser capaz de ver. Isso ocorre quando o programador expõe uma Referência Direta a Objetos, que é apenas um identificador que se refere a objetos específicos no servidor. Por "objeto", podemos nos referir a um arquivo, um usuário, uma conta bancária em uma aplicação bancária, ou qualquer outra coisa.

Por exemplo, vamos imaginar que estamos fazendo login em nossa conta bancária e, após autenticação correta, somos direcionados para uma URL como esta: [https://bank.thm/account?id=111111](https://bank.thm/account?id=111111). Nessa página, podemos ver todos os nossos detalhes bancários importantes, e o usuário realizaria as operações necessárias e seguiria adiante, sem suspeitar de nada.

![image.png](../../../../../../attachments/c868fba9-419e-4237-adec-0fa5a233d3c1/image.png)

No entanto, existe um problema potencialmente grave aqui: qualquer pessoa pode alterar o parâmetro de id para algo como 222222 e, se o site estiver configurado incorretamente, ela poderá acessar as informações bancárias de outra pessoa.

![image.png](../../../../../../attachments/685be0cc-6bd3-41a7-b595-4fa48a276d40/image.png)

A aplicação expõe uma referência direta a objetos através do parâmetro id na URL, que aponta para contas específicas. Como a aplicação não verifica se o usuário autenticado é o dono da conta referenciada, um atacante pode obter informações sensíveis de outros usuários devido à vulnerabilidade IDOR. Perceba que as referências diretas a objetos não são o problema, mas sim o fato de que a aplicação não valida se o usuário autenticado deveria ter acesso à conta solicitada.

## Responda às perguntas abaixo

### Leia e entenda como IDOR funciona.

- [ ]  Marcar como lido

### Inicie a máquina e acesse (IP da Máquina) - Faça login com o usuário root e a senha test1234.

- [ ]  Marcar como lido

### Olhe as anotações de outros usuários. Qual é a flag?

Acessando o site com as credenciais

![image.png](../../../../../../attachments/0098aadb-927f-4cd0-9344-e24651b8d877/image.png)

Após o login, percebemos na URL do site id=1 como na imagem a seguir:

![image.png](../../../../../../attachments/c057877b-3e6b-4740-a26f-92785a4e7f79/image.png)

Desta forma, podemos perceber que mudando o parâmetro “id” para zero, chegamos na flag:

![image.png](../../../../../../attachments/0ea83296-5e6f-4376-bfd2-cf279a12fa8a/image.png)

## Questões Extra

[Perguntas sobre IDOR e Broken Access Control](Broken%20Access%20Control%20(IDOR%20Challenge)/Perguntas%20sobre%20IDOR%20e%20Broken%20Access%20Control%201c3b843c69aa819da333c1d09b681ff9.md)