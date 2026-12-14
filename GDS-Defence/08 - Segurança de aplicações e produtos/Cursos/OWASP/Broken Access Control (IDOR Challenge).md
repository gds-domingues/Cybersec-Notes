---
tipo: índice
notion_id: 1c3b843c69aa811fa29cd5f9a739d373
fonte_url: https://app.notion.com/p/1c3b843c69aa811fa29cd5f9a739d373
titulo_original: Broken Access Control (IDOR Challenge)
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- OWASP
- Tópicos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.932Z'
tags:
- area/seguranca-de-aplicacoes-e-produtos
- tipo/indice
- origem/gds-defence
- tema/seguranca-web
- estudo/aula
estado_importacao: parcial
cobertura_conteudo: a_revisar
responsavel: gds_area_08
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Nota duplicada com outra cópia de mesmo conteúdo; identificar a cópia canônica e confirmar a origem antes de consolidar a cobertura.
papel_estudo: aula
curso: OWASP
modulo: Aulas e materiais
---
# Broken Access Control (IDOR Challenge)

[[08 - Segurança de aplicações e produtos/Cursos/OWASP/00 - Curso - OWASP#Aulas e materiais|OWASP]]

IDOR ou Insecure Direct Object Reference (Referência Direta a Objetos Insegura) refere-se a uma vulnerabilidade de controle de acesso onde você pode acessar recursos que normalmente não deveria ser capaz de ver. Isso ocorre quando o programador expõe uma Referência Direta a Objetos, que é apenas um identificador que se refere a objetos específicos no servidor. Por "objeto", podemos nos referir a um arquivo, um usuário, uma conta bancária em uma aplicação bancária, ou qualquer outra coisa.

Por exemplo, vamos imaginar que estamos fazendo login em nossa conta bancária e, após autenticação correta, somos direcionados para uma URL como esta: [https://bank.thm/account?id=111111](https://bank.thm/account?id=111111). Nessa página, podemos ver todos os nossos detalhes bancários importantes, e o usuário realizaria as operações necessárias e seguiria adiante, sem suspeitar de nada.


No entanto, existe um problema potencialmente grave aqui: qualquer pessoa pode alterar o parâmetro de id para algo como 222222 e, se o site estiver configurado incorretamente, ela poderá acessar as informações bancárias de outra pessoa.


A aplicação expõe uma referência direta a objetos através do parâmetro id na URL, que aponta para contas específicas. Como a aplicação não verifica se o usuário autenticado é o dono da conta referenciada, um atacante pode obter informações sensíveis de outros usuários devido à vulnerabilidade IDOR. Perceba que as referências diretas a objetos não são o problema, mas sim o fato de que a aplicação não valida se o usuário autenticado deveria ter acesso à conta solicitada.

## Responda às perguntas abaixo

### Leia e entenda como IDOR funciona.

- [ ] Marcar como lido

### Inicie a máquina e acesse (IP da Máquina) - Faça login com o usuário root e a senha test1234.

- [ ] Marcar como lido

### Olhe as anotações de outros usuários. Qual é a flag?

Acessando o site com as credenciais


Após o login, percebemos na URL do site id=1 como na imagem a seguir:


Desta forma, podemos perceber que mudando o parâmetro “id” para zero, chegamos na flag:


Questões Extra

[[08 - Segurança de aplicações e produtos/Cursos/OWASP/Perguntas sobre IDOR e Broken Access Control|Perguntas sobre IDOR e Broken Access Control]]

## Propriedades no Notion

- **Assunto** — ["Broken Access Control"]
- **Aula** — 2
- **Status** — Done
- **Tipo** — Prático

[Original no Notion](https://app.notion.com/p/1c3b843c69aa811fa29cd5f9a739d373)

## Anexos da exportação GDS Defense

![[ 99 - Anexos/GDS Defence/attachments/c868fba9-419e-4237-adec-0fa5a233d3c1/image.png]]
![[ 99 - Anexos/GDS Defence/attachments/685be0cc-6bd3-41a7-b595-4fa48a276d40/image.png]]
![[ 99 - Anexos/GDS Defence/attachments/0098aadb-927f-4cd0-9344-e24651b8d877/image.png]]
![[ 99 - Anexos/GDS Defence/attachments/c057877b-3e6b-4740-a26f-92785a4e7f79/image.png]]
![[ 99 - Anexos/GDS Defence/attachments/0ea83296-5e6f-4376-bfd2-cf279a12fa8a/image.png]]
