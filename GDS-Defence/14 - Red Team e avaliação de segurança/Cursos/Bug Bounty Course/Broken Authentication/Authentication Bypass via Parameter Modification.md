---
tipo: curso
notion_id: 1c3b843c69aa81bfbca3c328abdea759
fonte_url: https://app.notion.com/p/1c3b843c69aa81bfbca3c328abdea759
titulo_original: Authentication Bypass via Parameter Modification
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Broken Authentication
- Broken Authentication Notes
tags_originais:
- Authentication Bypasses
ultima_edicao_origem: '2025-03-27T17:41:29.707Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/autenticacao
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Broken Authentication/Broken Authentication Notes/Authentication Bypass via Parameter Modification 1c3b843c69aa81bfbca3c328abdea759.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 06 - Identidade e acesso
papel_estudo: aula
curso: Bug Bounty Course
modulo: Broken Authentication
areas_relacionadas:
- area/identidade-e-acesso
---
# Authentication Bypass via Parameter Modification

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Broken Authentication|Bug Bounty Course]]  ·  [[06 - Identidade e acesso/Mapa - Identidade e acesso|Identidade e acesso]]

Tags: Authentication Bypasses
Página: 11

### Contornando Autenticação: Modificação de Parâmetros HTTP

Uma implementação de autenticação pode ser defeituosa se depender da presença ou valor de um parâmetro HTTP, introduzindo vulnerabilidades de autenticação. Como na seção anterior, tais vulnerabilidades podem levar a contornos de autenticação e autorização, permitindo escalonamento de privilégios.

Esse tipo de vulnerabilidade está intimamente relacionado a problemas de autorização, como vulnerabilidades de Referência Direta de Objetos Inseguros (IDOR), que são cobertas com mais detalhes no módulo de Ataques Web.

### Modificação de Parâmetros

Vamos analisar nossa aplicação web alvo. Desta vez, temos credenciais para o usuário `htb-stdnt`. Após fazer login, somos redirecionados para `/admin.php?user_id=183`:

![[99 - Anexos/GDS Defence/attachments/233c52f6-e491-4456-b723-779e4af40821/Untitled.png]]

No nosso navegador, podemos ver que aparentemente estamos sem privilégios, pois só conseguimos ver uma parte dos dados disponíveis:

![[99 - Anexos/GDS Defence/attachments/65352606-862f-4b3d-b4a4-42ef1a591fd6/Untitled.png]]

Para investigar o propósito do parâmetro `user_id`, vamos removê-lo da nossa solicitação para `/admin.php`. Ao fazer isso, somos redirecionados de volta para a tela de login em `/index.php`, mesmo que nossa sessão fornecida no cookie `PHPSESSID` ainda seja válida:

![[99 - Anexos/GDS Defence/attachments/fcc65f55-de48-4d14-ba44-5d17308690a4/Untitled.png]]

Assim, podemos assumir que o parâmetro `user_id` está relacionado à autenticação. Podemos contornar completamente a autenticação acessando diretamente a URL `/admin.php?user_id=183`:

![[99 - Anexos/GDS Defence/attachments/38fd5fdd-e66e-4c50-a233-7bbebc41ee4a/Untitled.png]]

Com base no nome do parâmetro `user_id`, podemos inferir que o parâmetro especifica o ID do usuário que está acessando a página. Se conseguirmos adivinhar ou fazer brute-force no ID de um administrador, poderemos acessar a página com privilégios administrativos, revelando assim as informações do admin. Podemos usar as técnicas discutidas nas seções de Ataques de Força Bruta para obter um ID de administrador. Depois disso, podemos obter privilégios administrativos especificando o ID do usuário administrador no parâmetro `user_id`.

### Observação Final

Note que muitas vulnerabilidades mais avançadas também podem levar a um contorno de autenticação, que não foram cobertas neste módulo, mas são abordadas em módulos mais avançados. Por exemplo, o Type Juggling levando a um contorno de autenticação é coberto no módulo de Ataques Whitebox, como diferentes vulnerabilidades de injeção podem levar a um contorno de autenticação é coberto nos módulos de Ataques de Injeção e Fundamentos de SQL Injection, e bugs de lógica que podem levar a um contorno de autenticação são cobertos no módulo de Bugs de Lógica de Parâmetros.
