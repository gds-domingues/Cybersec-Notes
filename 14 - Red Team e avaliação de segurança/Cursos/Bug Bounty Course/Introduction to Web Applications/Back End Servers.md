---
tipo: curso
notion_id: 1c3b843c69aa8135be02fb7d62957d1a
fonte_url: https://app.notion.com/p/1c3b843c69aa8135be02fb7d62957d1a
titulo_original: ' Back End Servers'
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Introduction to Web Applications
- Intro Web Application Notes
tags_originais:
- Back End Components
ultima_edicao_origem: '2025-03-27T17:42:17.390Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Introduction to Web Applications/Intro Web Application Notes/Back End Servers 1c3b843c69aa8135be02fb7d62957d1a.md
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
modulo: Introduction to Web Applications
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Back End Servers

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Introduction to Web Applications|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Back End Components
Página: 11

Um servidor back-end é o hardware e o sistema operacional nos bastidores que hospeda todas as aplicações necessárias para executar o aplicativo da web. É o sistema real que executa todos os processos e realiza todas as tarefas que compõem o aplicativo da web inteiro. O servidor back-end se encaixaria na camada de acesso a dados.

**Software**
O servidor back-end contém os outros 3 componentes do back-end:

- Servidor Web
- Banco de Dados
- Framework de Desenvolvimento

Outros componentes de software no servidor back-end podem incluir hipervisores, containers e WAFs.

Existem muitas combinações populares de "stacks" para servidores back-end, que contêm um conjunto específico de componentes back-end. Alguns exemplos comuns incluem:

| **Combinations** | **Components** |
| --- | --- |
| [LAMP](https://en.wikipedia.org/wiki/LAMP_(software_bundle)) | `Linux`, `Apache`, `MySQL`, and `PHP`. |
| [WAMP](https://en.wikipedia.org/wiki/LAMP_(software_bundle)#WAMP) | `Windows`, `Apache`, `MySQL`, and `PHP`. |
| [WINS](https://en.wikipedia.org/wiki/Solution_stack) | `Windows`, `IIS`, `.NET`, and `SQL Server` |
| [MAMP](https://en.wikipedia.org/wiki/MAMP) | `macOS`, `Apache`, `MySQL`, and `PHP`. |
| [XAMPP](https://en.wikipedia.org/wiki/XAMPP) | Cross-Platform, `Apache`, `MySQL`, and `PHP/PERL`. |

Podemos encontrar uma lista abrangente de Pilhas de Soluções Web neste [artigo](https://en.wikipedia.org/wiki/Solution_stack).

**Hardware**
O servidor back-end contém todo o hardware necessário. As capacidades de potência e desempenho desse hardware determinam o quão estável e responsivo será o aplicativo da web. Como discutido anteriormente na seção de Arquitetura, muitas arquiteturas, especialmente para aplicativos da web enormes, são projetadas para distribuir sua carga em muitos servidores back-end que trabalham coletivamente para realizar as mesmas tarefas e entregar o aplicativo da web ao usuário final. Os aplicativos da web não precisam ser executados diretamente em um único servidor back-end, mas podem utilizar centros de dados e serviços de hospedagem em nuvem que fornecem hosts virtuais para o aplicativo da web.
