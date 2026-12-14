---
tipo: curso
notion_id: 1c3b843c69aa8193bdabfc0040555a06
fonte_url: https://app.notion.com/p/1c3b843c69aa8193bdabfc0040555a06
titulo_original: Intro to Databases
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
ultima_edicao_origem: '2025-03-27T17:41:29.709Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/SQL Injection Fundamentals/SQL Injection Notes/Intro to Databases 1c3b843c69aa8193bdabfc0040555a06.md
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
# Intro to Databases

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#SQL Injection Fundamentals|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Página: 2
Assunto: Data Bases

Antes de aprendermos sobre injeções de SQL, precisamos aprender mais sobre bancos de dados e Structured Query Language (SQL), que os bancos de dados usarão para realizar as consultas necessárias. Aplicações web utilizam bancos de dados no back-end para armazenar diversos conteúdos e informações relacionadas à aplicação web. Isso pode incluir ativos principais da aplicação web, como imagens e arquivos, conteúdos como postagens e atualizações, ou dados de usuários, como nomes de usuário e senhas.

Existem muitos tipos diferentes de bancos de dados, cada um adequado para um tipo particular de uso. Tradicionalmente, uma aplicação utilizava bancos de dados baseados em arquivos, que eram muito lentos com o aumento de tamanho. Isso levou à adoção dos Sistemas de Gerenciamento de Banco de Dados (DBMS).

### Sistemas de Gerenciamento de Banco de Dados

Um Sistema de Gerenciamento de Banco de Dados (DBMS) ajuda a criar, definir, hospedar e gerenciar bancos de dados. Vários tipos de DBMS foram desenvolvidos ao longo do tempo, como baseados em arquivos, Relacional (RDBMS), NoSQL, baseados em Grafos e Armazenamento Chave/Valor.

Existem várias maneiras de interagir com um DBMS, como ferramentas de linha de comando, interfaces gráficas ou até mesmo APIs (Application Programming Interfaces). DBMS são usados em vários setores, como bancário, financeiro e educacional, para registrar grandes quantidades de dados. Algumas das características essenciais de um DBMS incluem:

| Característica | Descrição |
| --- | --- |
| **Concorrência** | Uma aplicação do mundo real pode ter vários usuários interagindo com ela simultaneamente. Um DBMS garante que essas interações concorrentes tenham sucesso sem corromper ou perder dados. |
| **Consistência** | Com tantas interações concorrentes, o DBMS precisa garantir que os dados permaneçam consistentes e válidos em todo o banco de dados. |
| **Segurança** | O DBMS fornece controles de segurança detalhados por meio de autenticação de usuário e permissões. Isso evita visualização ou edição não autorizada de dados sensíveis. |
| **Confiabilidade** | É fácil fazer backup dos bancos de dados e revertê-los para um estado anterior em caso de perda de dados ou violação. |
| **Linguagem de Consulta Estruturada (SQL)** | O SQL simplifica a interação do usuário com o banco de dados, com uma sintaxe intuitiva que suporta várias operações. |

### Arquitetura

O diagrama abaixo detalha uma arquitetura de duas camadas.

![[99 - Anexos/GDS Defence/attachments/e55a149a-272f-44ba-9bd5-063caba1ddd6/Screenshot_2024-07-08_23-22-47.png]]

O Tier I geralmente consiste em aplicativos do lado do cliente, como sites ou programas GUI. Esses aplicativos consistem em interações de alto nível, como login de usuário ou comentários. Os dados dessas interações são passados para o Tier II por meio de chamadas de API ou outras requisições.

O segundo tier é o middleware, que interpreta esses eventos e os coloca em uma forma necessária pelo DBMS. Finalmente, a camada de aplicação utiliza bibliotecas e drivers específicos, com base no tipo de DBMS, para interagir com eles. O DBMS recebe consultas do segundo tier e executa as operações solicitadas. Essas operações podem incluir inserção, recuperação, exclusão ou atualização de dados. Após o processamento, o DBMS retorna quaisquer dados solicitados ou códigos de erro em caso de consultas inválidas.

É possível hospedar o servidor de aplicação, bem como o DBMS, no mesmo host. No entanto, bancos de dados com grandes quantidades de dados que suportam muitos usuários são normalmente hospedados separadamente para melhorar o desempenho e a escalabilidade.
