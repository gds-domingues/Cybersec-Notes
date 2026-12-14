---
tipo: curso
notion_id: 1c3b843c69aa81df86f5fd01ebc0d9d7
fonte_url: https://app.notion.com/p/1c3b843c69aa81df86f5fd01ebc0d9d7
titulo_original: Introduction
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- SQL Injection Fundamentals
- SQL Injection Notes
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:41:29.711Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/SQL Injection Fundamentals/SQL Injection Notes/Introduction 1c3b843c69aa81df86f5fd01ebc0d9d7.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 08 - Segurança de aplicações e produtos
papel_estudo: aula
curso: Bug Bounty Course
modulo: SQL Injection Fundamentals
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Introduction

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#SQL Injection Fundamentals|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Página: 1
Assunto: Introduction

A maioria das aplicações web modernas utiliza uma estrutura de banco de dados no back-end. Esses bancos de dados são usados para armazenar e recuperar dados relacionados à aplicação web, desde o conteúdo do site até informações e conteúdo dos usuários, entre outros. Para tornar as aplicações web dinâmicas, a aplicação precisa interagir com o banco de dados em tempo real. À medida que requisições HTTP(S) chegam do usuário, o back-end da aplicação web emitirá consultas ao banco de dados para construir a resposta. Essas consultas podem incluir informações da requisição HTTP(S) ou outras informações relevantes.

![[99 - Anexos/GDS Defence/attachments/761c7aaf-1a05-42c9-8106-51ccedab14f0/Screenshot_2024-07-08_23-20-24.png]]

Quando informações fornecidas pelo usuário são usadas para construir a consulta ao banco de dados, usuários mal-intencionados podem enganar a consulta para ser usada de uma maneira diferente do que o programador original pretendia, permitindo que o usuário acesse o banco de dados usando um ataque conhecido como injeção de SQL (SQLi).

Injeção de SQL refere-se a ataques contra bancos de dados relacionais, como MySQL (enquanto injeções contra bancos de dados não relacionais, como MongoDB, são chamadas de injeção NoSQL). Este módulo focará no MySQL para introduzir os conceitos de Injeção de SQL.

### Injeção de SQL (SQLi)

Muitos tipos de vulnerabilidades de injeção são possíveis dentro de aplicações web, como injeção HTTP, injeção de código e injeção de comando. O exemplo mais comum, no entanto, é a injeção de SQL. Uma injeção de SQL ocorre quando um usuário mal-intencionado tenta passar uma entrada que altera a consulta SQL final enviada pela aplicação web ao banco de dados, permitindo que o usuário execute outras consultas SQL não intencionadas diretamente contra o banco de dados.

Existem muitas maneiras de realizar isso. Para fazer uma injeção de SQL funcionar, o atacante deve primeiro injetar código SQL e depois subverter a lógica da aplicação web, alterando a consulta original ou executando uma completamente nova. Primeiro, o atacante tem que injetar código fora dos limites de entrada esperados pelo usuário, para que não seja executado como simples entrada do usuário. No caso mais básico, isso é feito injetando uma aspa simples (') ou uma aspa dupla (") para escapar dos limites de entrada do usuário e injetar dados diretamente na consulta SQL.

Uma vez que o atacante consiga injetar, ele precisa encontrar uma maneira de executar uma consulta SQL diferente. Isso pode ser feito usando código SQL para formar uma consulta que execute tanto a consulta original quanto as novas consultas SQL. Existem muitas maneiras de conseguir isso, como usando consultas empilhadas ou usando consultas Union. Finalmente, para recuperar a saída da nova consulta, precisamos interpretá-la ou capturá-la no front-end da aplicação web.

### Casos de Uso e Impacto

Uma injeção de SQL pode ter um impacto tremendo, especialmente se os privilégios no servidor de back-end e no banco de dados forem muito relaxados.

Primeiro, podemos recuperar informações secretas/sensíveis que não deveriam estar visíveis para nós, como logins e senhas de usuários ou informações de cartão de crédito, que podem ser usadas para outros fins maliciosos. As injeções de SQL causam muitos vazamentos de senhas e dados contra sites, que são então reutilizados para roubar contas de usuários, acessar outros serviços ou realizar outras ações nefastas.

Outro caso de uso da injeção de SQL é subverter a lógica da aplicação web pretendida. O exemplo mais comum disso é contornar o login sem passar um par válido de nome de usuário e senha. Outro exemplo é acessar funcionalidades que estão bloqueadas para usuários específicos, como painéis de administração. Os atacantes também podem ser capazes de ler e escrever arquivos diretamente no servidor de back-end, o que pode, por sua vez, levar à colocação de backdoors no servidor de back-end, ganhando controle direto sobre ele e, eventualmente, tomando o controle de todo o site.

### Prevenção

As injeções de SQL geralmente são causadas por aplicações web mal codificadas ou privilégios de servidor de back-end e bancos de dados mal protegidos. Mais adiante, discutiremos maneiras de reduzir as chances de ser vulnerável a injeções de SQL através de métodos de codificação segura, como sanitização e validação de entrada do usuário e privilégios e controle adequados de usuários de back-end.
