---
tipo: curso
notion_id: 1c3b843c69aa81eca7a1cd0ce0e8ca9d
fonte_url: https://app.notion.com/p/1c3b843c69aa81eca7a1cd0ce0e8ca9d
titulo_original: Identification and Authentication Failures (Prática)
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- OWASP
- Tópicos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.930Z'
tags:
- area/seguranca-de-aplicacoes-e-produtos
- tipo/curso
- origem/gds-defence
- tema/autenticacao
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/OWASP/Tópicos/Identification and Authentication Failures (Prátic 1c3b843c69aa81eca7a1cd0ce0e8ca9d.md
cobertura_conteudo: completa
responsavel: gds_area_08
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
notion_ids_associados:
- 1c3b843c69aa81209fd8cf5c9266d9af
- 1c3b843c69aa810c8568fa86610207cf
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa81209fd8cf5c9266d9af
- https://app.notion.com/p/1c3b843c69aa810c8568fa86610207cf
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / OWASP Top 10
- GDS Defence / Conteúdo / Cursos / Cursos / Uma Semana de CyberSec / Dias / Básico de Pentest Web / OWASP Top 10
areas_de_origem:
- 06 - Identidade e acesso
cursos_associados:
- 30 Dias de CyberSec
- Uma Semana de CyberSec
papel_estudo: aula
curso: OWASP
modulo: Aulas e materiais
areas_relacionadas:
- area/identidade-e-acesso
---
# Identification and Authentication Failures (Prática)

[[08 - Segurança de aplicações e produtos/Cursos/OWASP/00 - Curso - OWASP#Aulas e materiais|OWASP]]  ·  [[06 - Identidade e acesso/Mapa - Identidade e acesso|Identidade e acesso]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]] · [[01 - Fundamentos de segurança/Cursos/Uma Semana de CyberSec/00 - Curso - Uma Semana de CyberSec|Uma Semana de CyberSec]]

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

![[99 - Anexos/GDS Defence/attachments/53ef3fe1-96e0-4cb2-aa9f-6f7085e02019/image.png]]

agora vamos tentar registrar como o usuário “ darren” (sem as aspas e um espaço antes do nome)

![[99 - Anexos/GDS Defence/attachments/c9b239da-11cd-41d0-aa69-90510597b15c/image.png]]

Repare que demos um espaço antes do nome, com isso, conseguimos nos registrar com sucesso:

![[99 - Anexos/GDS Defence/attachments/921b0386-c9cd-405a-8d75-7df10cb26f33/image.png]]

Agora podemos logar em nossa conta e acessar as informações do darren obtendo nossa primeira flag: 

![[99 - Anexos/GDS Defence/attachments/b29a0d4f-cfd3-47dc-aa56-faf1dfd939db/image.png]]

### Qual a flag encontrada na conta do arthur?

Agora tente repetir o processo com de login com o usuário arthur, vou deixar como lição, até pq voces precisam terminar terminar essa sala :)
