---
tipo: índice
notion_id: 1c3b843c69aa81f5a2c6ecd289eea3da
fonte_url: https://app.notion.com/p/1c3b843c69aa81f5a2c6ecd289eea3da
titulo_original: Broken Access Control (IDOR Challenge)
caminho_original:
- GDS Defence
- Cursos
- 30 Dias de CyberSec
- OWASP Top 10
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:45:32.037Z'
tags:
- area/fundamentos-de-seguranca
- tipo/indice
- origem/gds-defence
- tema/seguranca-web
- estudo/aula
estado_importacao: parcial
cobertura_conteudo: a_revisar
responsavel: gds_area_01
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Nota duplicada com outra cópia de mesmo conteúdo; identificar a cópia canônica e confirmar a origem antes de consolidar a cobertura.
areas_de_origem:
- 08 - Segurança de aplicações e produtos
papel_estudo: aula
curso: 30 Dias de CyberSec
modulo: OWASP Top 10
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Broken Access Control (IDOR Challenge)

[[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec#OWASP Top 10|30 Dias de CyberSec]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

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

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81f5a2c6ecd289eea3da)

## Anexos da exportação GDS Defense

![[ 99 - Anexos/GDS Defence/attachments/c868fba9-419e-4237-adec-0fa5a233d3c1/image.png]]
![[ 99 - Anexos/GDS Defence/attachments/685be0cc-6bd3-41a7-b595-4fa48a276d40/image.png]]
![[ 99 - Anexos/GDS Defence/attachments/0098aadb-927f-4cd0-9344-e24651b8d877/image.png]]
![[ 99 - Anexos/GDS Defence/attachments/c057877b-3e6b-4740-a26f-92785a4e7f79/image.png]]
![[ 99 - Anexos/GDS Defence/attachments/0ea83296-5e6f-4376-bfd2-cf279a12fa8a/image.png]]
