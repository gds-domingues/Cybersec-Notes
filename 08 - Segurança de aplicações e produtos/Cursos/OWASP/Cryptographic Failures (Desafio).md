---
tipo: curso
notion_id: 1c3b843c69aa81f1a0e6cef83e068ad5
fonte_url: https://app.notion.com/p/1c3b843c69aa81f1a0e6cef83e068ad5
titulo_original: Cryptographic Failures (Desafio)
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
- tipo/curso
- origem/gds-defence
- tema/criptografia
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/OWASP/Tópicos/Cryptographic Failures (Desafio) 1c3b843c69aa81f1a0e6cef83e068ad5.md
cobertura_conteudo: completa
responsavel: gds_area_08
estado_pendencia: sem_pendencias_identificadas
pendencias: []
notion_ids_associados:
- 1c3b843c69aa81409f71d80008d575f2
- 1c3b843c69aa814da6b1d397531ed9e6
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa81409f71d80008d575f2
- https://app.notion.com/p/1c3b843c69aa814da6b1d397531ed9e6
caminhos_notion_associados:
- GDS Defence / Conteúdo / Cursos / Cursos / Uma Semana de CyberSec / Dias / Básico de Pentest Web / OWASP Top 10
- GDS Defence / Cursos / 30 Dias de CyberSec / OWASP Top 10
areas_de_origem:
- 07 - Criptografia e confiança digital
cursos_associados:
- 30 Dias de CyberSec
- Uma Semana de CyberSec
papel_estudo: aula
curso: OWASP
modulo: Aulas e materiais
areas_relacionadas:
- area/criptografia-e-confianca-digital
---
# Cryptographic Failures (Desafio)

[[08 - Segurança de aplicações e produtos/Cursos/OWASP/00 - Curso - OWASP#Aulas e materiais|OWASP]]  ·  [[07 - Criptografia e confiança digital/Mapa - Criptografia e confiança digital|Criptografia e confiança digital]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]] · [[01 - Fundamentos de segurança/Cursos/Uma Semana de CyberSec/00 - Curso - Uma Semana de CyberSec|Uma Semana de CyberSec]]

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

![[99 - Anexos/GDS Defence/attachments/731f95fb-d497-4f99-b6d8-d97506236a23/image.png]]

### Navegue até o diretório mencionado. Qual arquivo parece ter informações relevantes?

Aparentemente encontramos o banco de dados da aplicação que estamos explorando: **webapp.db**

![[99 - Anexos/GDS Defence/attachments/8b9d6c11-2214-4a05-bc8b-d436cbb6ff78/image.png]]

### Use o material complementar. Qual a Hash do usuário administrador?

Baixando o arquivo webapp.db, podemos usar o comando “sqlite3 webapp.db” para analisarmos o conteúdo do DataBase.

Em seguida com o console do sqlite3 digitamos “.dump” para mostrar o conteúdo da DB, que nos mostra que a hash do usuário admin é: “6eea9b7ef19179a06954edd0f6c05ceb”. Como pode ser visto na imagem a seguir do processo completo:

![[99 - Anexos/GDS Defence/attachments/34eed0c8-1053-4244-af9a-edcd34ba7cb5/image.png]]

### Quebre a Hash. Qual a senha do admin

Como visto anteriormente, apenas jogamos a hash no site CrackStation e obtivemos a senha do admin

### Logue como admin. Qual a Flag?

Ao analisarmos possíveis diretórios na primeira parte, encontramos uma página /login.php para um possível login no site com nossas credenciais. Então acessamos o site:

![[99 - Anexos/GDS Defence/attachments/9932f7ad-f4e4-4489-bb14-d3b7c55faac7/image.png]]

Encontramos a página de login e agora podemos colocar nosso usuário “admin” e a senha “qwertyuiop” para acessar o sistema e estamos logados

![[99 - Anexos/GDS Defence/attachments/9ff05402-8f9a-4390-9f6d-0b89248866e0/image.png]]
