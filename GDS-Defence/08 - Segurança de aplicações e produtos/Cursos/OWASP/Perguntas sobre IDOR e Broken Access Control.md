---
tipo: curso
notion_id: 1c3b843c69aa8148a0b2d7411bcdb5f7
fonte_url: https://app.notion.com/p/1c3b843c69aa8148a0b2d7411bcdb5f7
titulo_original: Perguntas sobre IDOR e Broken Access Control
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- OWASP
- Tópicos
- Broken Access Control (IDOR Challenge)
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:42:03.393Z'
tags:
- area/seguranca-de-aplicacoes-e-produtos
- tipo/curso
- origem/gds-defence
- tema/seguranca-web
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/OWASP/Tópicos/Broken Access Control (IDOR Challenge)/Perguntas sobre IDOR e Broken Access Control 1c3b843c69aa8148a0b2d7411bcdb5f7.md
cobertura_conteudo: completa
responsavel: gds_area_08
estado_pendencia: sem_pendencias_identificadas
pendencias: []
notion_ids_associados:
- 1c3b843c69aa819abe62c331e9cd8f55
- 1c3b843c69aa819da333c1d09b681ff9
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa819abe62c331e9cd8f55
- https://app.notion.com/p/1c3b843c69aa819da333c1d09b681ff9
caminhos_notion_associados:
- GDS Defence / Conteúdo / Cursos / Cursos / Uma Semana de CyberSec / Dias / Básico de Pentest Web / OWASP Top 10 / Broken Access Control (IDOR Challenge)
- GDS Defence / Cursos / 30 Dias de CyberSec / OWASP Top 10 / Broken Access Control (IDOR Challenge)
cursos_associados:
- 30 Dias de CyberSec
- Uma Semana de CyberSec
papel_estudo: aula
curso: OWASP
modulo: Aulas e materiais
---
# Perguntas sobre IDOR e Broken Access Control

[[08 - Segurança de aplicações e produtos/Cursos/OWASP/00 - Curso - OWASP#Aulas e materiais|OWASP]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]] · [[01 - Fundamentos de segurança/Cursos/Uma Semana de CyberSec/00 - Curso - Uma Semana de CyberSec|Uma Semana de CyberSec]]

1. O que significa a sigla IDOR?
2. Qual é a definição de IDOR no contexto de segurança da informação?
3. Como uma vulnerabilidade IDOR pode ser explorada em um site bancário?
4. Que tipo de informações um atacante pode obter ao explorar uma vulnerabilidade IDOR?
5. Por que a exposição de referências diretas a objetos não é necessariamente um problema em si?
6. Qual é o verdadeiro problema que leva à vulnerabilidade IDOR?
7. Como um desenvolvedor pode prevenir vulnerabilidades IDOR em suas aplicações?
8. No exemplo dado, qual parâmetro na URL é usado para acessar diferentes contas?
9. Que tipos de "objetos" podem ser referenciados em uma vulnerabilidade IDOR?
10. Como um usuário malicioso poderia explorar a vulnerabilidade IDOR no exemplo da conta bancária?
11. Qual é a relação entre IDOR e controle de acesso quebrado?
12. No desafio prático mencionado, qual foi o nome de usuário utilizado para fazer login?
13. Como o parâmetro "id" foi manipulado para encontrar a flag no desafio?
14. Por que é importante que as aplicações verifiquem se o usuário autenticado tem permissão para acessar os recursos solicitados?
15. Além de contas bancárias, que outros tipos de informações sensíveis podem ser expostas por meio de vulnerabilidades IDOR?

## Respostas

1. O que significa a sigla IDOR?

IDOR significa "Insecure Direct Object References" (Referências Diretas Inseguras a Objetos).

1. Qual é a definição de IDOR no contexto de segurança da informação?

IDOR é uma vulnerabilidade de segurança onde um atacante pode acessar ou manipular recursos ou dados de outros usuários modificando referências a objetos em uma aplicação, geralmente devido à falta de controles de acesso adequados.

1. Como uma vulnerabilidade IDOR pode ser explorada em um site bancário?

Em um site bancário, uma vulnerabilidade IDOR poderia permitir que um atacante acesse ou modifique informações de contas de outros clientes simplesmente alterando identificadores na URL ou em parâmetros de requisição.

1. Que tipo de informações um atacante pode obter ao explorar uma vulnerabilidade IDOR?

Um atacante pode potencialmente obter acesso a dados sensíveis como informações pessoais, detalhes financeiros, histórico de transações ou até mesmo ganhar controle sobre contas de outros usuários.

1. Por que a exposição de referências diretas a objetos não é necessariamente um problema em si?

A exposição de referências diretas a objetos não é inerentemente problemática, desde que haja controles de acesso adequados implementados para garantir que os usuários só possam acessar os recursos aos quais têm permissão.

1. Qual é o verdadeiro problema que leva à vulnerabilidade IDOR?

O verdadeiro problema que leva à vulnerabilidade IDOR é a falta ou falha nos controles de acesso. Quando a aplicação não verifica adequadamente se o usuário tem permissão para acessar o recurso solicitado, a vulnerabilidade IDOR se manifesta.

1. Como um desenvolvedor pode prevenir vulnerabilidades IDOR em suas aplicações?

Desenvolvedores podem prevenir vulnerabilidades IDOR implementando controles de acesso rigorosos, usando referências indiretas a objetos, validando todas as entradas do usuário, e sempre verificando as permissões do usuário antes de permitir o acesso a qualquer recurso.

1. No exemplo dado, qual parâmetro na URL é usado para acessar diferentes contas?

A pergunta menciona um exemplo, mas não há detalhes específicos sobre ele no contexto fornecido. Tipicamente, em casos de IDOR, parâmetros como "id", "user_id", ou "account_number" poderiam ser usados para acessar diferentes contas.

1. Que tipos de "objetos" podem ser referenciados em uma vulnerabilidade IDOR?

Os "objetos" em IDOR podem incluir contas de usuário, registros de banco de dados, arquivos, transações, ou qualquer recurso identificável na aplicação que possa ser acessado diretamente através de um identificador.

1. Como um usuário malicioso poderia explorar a vulnerabilidade IDOR no exemplo da conta bancária?

Um usuário malicioso poderia explorar uma vulnerabilidade IDOR em uma conta bancária alterando o identificador da conta na URL ou nos parâmetros de requisição para acessar ou modificar informações de outras contas sem autorização.

1. Qual é a relação entre IDOR e controle de acesso quebrado?

IDOR é essencialmente um tipo específico de controle de acesso quebrado. Enquanto o controle de acesso quebrado é um termo mais amplo que abrange várias falhas de segurança relacionadas a permissões, IDOR se refere especificamente à falha em restringir o acesso a objetos referenciados diretamente.

1. No desafio prático mencionado, qual foi o nome de usuário utilizado para fazer login?

Não há informações sobre um desafio prático específico no contexto fornecido. Sem mais detalhes, não posso responder a esta pergunta com precisão.

1. Como o parâmetro "id" foi manipulado para encontrar a flag no desafio?

Não há informações sobre um desafio específico ou manipulação de parâmetros "id" no contexto fornecido. Sem mais detalhes, não posso responder a esta pergunta com precisão.

1. Por que é importante que as aplicações verifiquem se o usuário autenticado tem permissão para acessar os recursos solicitados?

É crucial que as aplicações verifiquem as permissões do usuário autenticado para garantir que apenas usuários autorizados possam acessar recursos específicos. Isso previne acesso não autorizado, protege a privacidade dos usuários e mantém a integridade dos dados.

1. Além de contas bancárias, que outros tipos de informações sensíveis podem ser expostas por meio de vulnerabilidades IDOR?

Vulnerabilidades IDOR podem expor diversos tipos de informações sensíveis, incluindo:

- Dados pessoais (nome, endereço, número de telefone, etc.)
- Informações médicas
- Documentos confidenciais de empresas
- Histórico de compras ou pedidos
- Mensagens privadas ou e-mails
- Dados financeiros (além de contas bancárias)
- Informações de cartão de crédito
- Logs de acesso ou atividade do usuário
