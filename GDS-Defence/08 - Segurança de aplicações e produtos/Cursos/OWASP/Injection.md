---
tipo: curso
notion_id: 1c3b843c69aa81d281c5f8ffee7e4529
fonte_url: https://app.notion.com/p/1c3b843c69aa81d281c5f8ffee7e4529
titulo_original: Injection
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
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/OWASP/Tópicos/Injection 1c3b843c69aa81d281c5f8ffee7e4529.md
cobertura_conteudo: completa
responsavel: gds_area_08
estado_pendencia: sem_pendencias_identificadas
pendencias: []
notion_ids_associados:
- 1c3b843c69aa81af9949eaa1d2f0912c
- 1c3b843c69aa81298bafddda3c4b8215
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa81af9949eaa1d2f0912c
- https://app.notion.com/p/1c3b843c69aa81298bafddda3c4b8215
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / OWASP Top 10
- GDS Defence / Conteúdo / Cursos / Cursos / Uma Semana de CyberSec / Dias / Básico de Pentest Web / OWASP Top 10
cursos_associados:
- 30 Dias de CyberSec
- Uma Semana de CyberSec
papel_estudo: aula
curso: OWASP
modulo: Aulas e materiais
---
# Injection

[[08 - Segurança de aplicações e produtos/Cursos/OWASP/00 - Curso - OWASP#Aulas e materiais|OWASP]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]] · [[01 - Fundamentos de segurança/Cursos/Uma Semana de CyberSec/00 - Curso - Uma Semana de CyberSec|Uma Semana de CyberSec]]

Assunto: Injection
Aula: 7
Status: Done
Tipo: Teórico

# Injeção

Falhas de injeção são muito comuns em aplicações hoje em dia. Essas falhas ocorrem porque a aplicação interpreta a entrada controlada pelo usuário como comandos ou parâmetros. Os ataques de injeção dependem das tecnologias utilizadas e de como essas tecnologias interpretam as entradas. Alguns exemplos comuns incluem:

**Injeção de SQL**: Isso ocorre quando a entrada controlada pelo usuário é passada para consultas SQL. Como resultado, um invasor pode inserir consultas SQL para manipular o resultado dessas consultas. Isso pode permitir que o invasor acesse, modifique ou apague informações em um banco de dados quando essa entrada é usada em consultas. Isso significa que o invasor pode roubar informações sensíveis, como dados pessoais e credenciais.

**Injeção de Comandos**: Isso ocorre quando a entrada do usuário é passada para comandos do sistema. Como resultado, um invasor pode executar comandos arbitrários no servidor da aplicação, potencialmente conseguindo acessar sistemas dos usuários.

A principal defesa para evitar ataques de injeção é garantir que a entrada controlada pelo usuário não seja interpretada como consultas ou comandos. Existem diferentes maneiras de fazer isso:

- **Uso de uma lista de permissões**: quando a entrada é enviada para o servidor, ela é comparada com uma lista de entradas ou caracteres seguros. Se a entrada for considerada segura, ela é processada. Caso contrário, ela é rejeitada e a aplicação gera um erro.
- **Remoção de caracteres perigosos**: Se a entrada contiver caracteres perigosos, eles são removidos antes do processamento.

Caractere ou entrada perigosa é qualquer dado que possa alterar a forma como as informações são processadas. Em vez de criar manualmente listas de permissões ou remover entradas, existem várias bibliotecas que podem realizar essas ações para você.

## Responda as perguntas abaixo:

- [ ]  Eu entendi os ataques de Injeção.

## Perguntas Extra

- O que são falhas de injeção em aplicações?
- Como as falhas de injeção ocorrem em sistemas?
- Qual é o impacto potencial de uma injeção de SQL em um banco de dados?
- Como um invasor pode usar a injeção de SQL para roubar informações sensíveis?
- O que acontece em um ataque de injeção de comandos?
- Quais são as consequências de uma injeção de comandos no servidor de uma aplicação?
- Qual é a principal defesa contra ataques de injeção?
- O que é uma "lista de permissões" (allow list) e como ela ajuda a prevenir injeções?
- Como a remoção de caracteres perigosos pode proteger uma aplicação contra injeções?
- O que são "caracteres perigosos" no contexto de injeção?
- Como o uso de bibliotecas pode facilitar a prevenção de ataques de injeção?
- Por que a interpretação de entradas controladas pelo usuário pode ser perigosa para uma aplicação?
- Qual é a diferença entre injeção de SQL e injeção de comandos?
- Como um invasor pode modificar o comportamento de uma aplicação por meio de um ataque de injeção?
- Qual é o efeito de um ataque de injeção bem-sucedido sobre a segurança de dados pessoais e credenciais?
