# Vulnerable and Outdated Components - Lab

Assunto: Vulnerable and Outdated Components
Aula: 13
Status: Done
Tipo: Prático

Navegue para o endereço [http://<IP_MAQUINA>:84](http://10.10.227.65:84/) onde você encontrará uma aplicação vulnerável. Todas as informações que você precisa para explorá-la podem ser encontradas online.

Primeiramente acessamos a página indicada e nos deparamos com a seguinte interface:

![image.png](../../../../../../attachments/a75d906c-c7c8-44f1-a27b-1f9f49fd1bf0/image.png)

Vamos explorar o site em busca de informações relevantes que possam nos nortear para algum possível exploit.

Inicialmente sabemos que se trata de uma loja de livros, e clicando em qualquer uma de suas páginas sempre nos deparamos com um link “Admin Login 2017”

![image.png](../../../../../../attachments/4668048b-f9fb-49b3-9a5d-38a5906a07f6/image.png)

Também é possível notar o nome no cabeçalho do site “CSE Bookstore”, quem sabe não podemos encontrar algo no [www.exploit-db.com](http://www.exploit-db.com) relacionado a bookstore

Com uma simples pesquisa por “bookstore” no site, encontramos algumas vulnerabilidades promissoras:

![image.png](../../../../../../attachments/bcdfcc27-1cc8-4bd1-ac8e-57772ced65b6/image.png)

Como visto anteriormente, temos uma página de admin, podemos tentar usar algo como injeção SQL ou authentication bypass para explorar o alvo. Como temos um campo de login e senha, tentarei primeiro o “CSE Bookstore 1.0 - Authentication Bypass” para tentarmos explorar uma falha de autenticação e logarmos no sistema. 

Para isso, primeiramente iremos baixar o exploit

![image.png](../../../../../../attachments/6a01477b-a64d-460a-9dc4-a0ebea6b6627/image.png)

Alternativamente podemos usar o burp com a funcionalidade do repeater para fazer a interceptação e reprodução do request malicioso

![image.png](../../../../../../attachments/fd80082a-bbd2-45c0-b89b-0feb8a892f1d/image.png)

Assim como demonstrado no arquivo, então partiu burp.

OBS: certifique-se que a caixa “intercept” do porxy esteja ativada para capturarmos os requerimento.

Agora vamos capturar a request:

![image.png](../../../../../../attachments/2e71fa83-9fbf-4ce2-b6df-4bc73d38cdff/image.png)

Com o request capturado, podemos envia-lo ao repeater para fazermos nossas alterações na requisição e logar no sistema

![image.png](../../../../../../attachments/8558f930-f38d-44f5-bfe0-29b1a8c5c39c/image.png)

Como indicado no exploit que encontramos, vamos alterar os parametros “name” e “pass” conforme visto anteriormente:

![image.png](../../../../../../attachments/444bd4b0-77eb-419e-a701-3a5122fe6294/image.png)

Parece que tivemos sucesso no request e podemos dar um follow redirection para continuarmos o processo de login

![image.png](../../../../../../attachments/6af99be9-f1bb-49f4-ac0f-bad3d08740a6/image.png)

Agora, visitamos o site logado para ver o que encontramos.

Aparentemente não conseguimos encontrar algum endpoint que nos levasse ao nosso objetivo, portanto tentaremos uma abordagem mais técnica.

Usando o searchsploit, encontrei outro exploit que possa nos ajudar a encontrar a flag desejada o “Unauthenticated Remote Code Execution” um arquivo em python que podemos editar e executar para tentarmos executar comandos a fim de encontrar nossa flag:
Então baixamos nosso novo exploit:

![image.png](../../../../../../attachments/27d94cb8-4aa8-48fc-a61e-d12dbb31b72a/image.png)

Precisamos apenas executar nosso código como na imagem a seguir:

![image.png](../../../../../../attachments/a9a2826c-f57d-4c77-b73a-96e7acd5f8af/image.png)

executando um simples comando cat, temos acesso a nossa flag:

![image.png](../../../../../../attachments/3db5429b-5e72-4ebf-981f-667d7854f716/image.png)