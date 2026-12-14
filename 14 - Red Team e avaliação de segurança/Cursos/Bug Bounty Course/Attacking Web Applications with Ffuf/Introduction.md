---
tipo: curso
notion_id: 1c3b843c69aa816b99c5e6b246e6d0bf
fonte_url: https://app.notion.com/p/1c3b843c69aa816b99c5e6b246e6d0bf
titulo_original: Introduction
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Attacking Web Applications with Ffuf
- Ffuf Notes
tags_originais:
- Introduction
ultima_edicao_origem: '2025-03-27T17:41:19.108Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Attacking Web Applications with Ffuf/Ffuf Notes/Introduction 1c3b843c69aa816b99c5e6b246e6d0bf.md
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
modulo: Attacking Web Applications with Ffuf
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Introduction

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Attacking Web Applications with Ffuf|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Introduction
Página: 1

### Bem-vindo ao Módulo de Ataques a Aplicações Web com Ffuf!

Existem muitas ferramentas e métodos para utilizar em fuzzing/brute-forcing de diretórios e parâmetros. Neste módulo, vamos focar principalmente na ferramenta ffuf para fuzzing web, pois é uma das ferramentas mais comuns e confiáveis disponíveis para essa finalidade.

Os seguintes tópicos serão discutidos:

- Fuzzing para diretórios
- Fuzzing para arquivos e extensões
- Identificação de vhosts ocultos
- Fuzzing para parâmetros PHP
- Fuzzing para valores de parâmetros

Ferramentas como ffuf nos proporcionam uma forma automatizada e prática de fuzzar os componentes individuais de uma aplicação web ou uma página web. Isso significa, por exemplo, que utilizamos uma lista para enviar requisições ao servidor web para verificar se a página com o nome da nossa lista existe no servidor web. Se recebermos um código de resposta 200, então sabemos que essa página existe no servidor web, e podemos analisá-la manualmente.

Espero que este resumo lhe forneça uma visão clara e útil sobre como o ffuf pode ser aplicado efetivamente para fuzzing web.
