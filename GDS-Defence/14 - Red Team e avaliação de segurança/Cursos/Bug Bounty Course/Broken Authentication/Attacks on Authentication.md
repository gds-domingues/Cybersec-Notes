---
tipo: curso
notion_id: 1c3b843c69aa817580c5dfadcdc79f03
fonte_url: https://app.notion.com/p/1c3b843c69aa817580c5dfadcdc79f03
titulo_original: Attacks on Authentication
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
- Introduction
ultima_edicao_origem: '2025-03-27T17:41:29.708Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/autenticacao
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Broken Authentication/Broken Authentication Notes/Attacks on Authentication 1c3b843c69aa817580c5dfadcdc79f03.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 06 - Identidade e acesso
papel_estudo: aula
curso: Bug Bounty Course
modulo: Broken Authentication
areas_relacionadas:
- area/identidade-e-acesso
---
# Attacks on Authentication

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Broken Authentication|Bug Bounty Course]]  ·  [[06 - Identidade e acesso/Mapa - Identidade e acesso|Identidade e acesso]]

Tags: Introduction
Página: 2

### Ataques a Métodos de Autenticação

A seguir, categorizamos os ataques em métodos de autenticação com base nas três categorias discutidas anteriormente:

### Ataques à Autenticação Baseada em Conhecimento

**Autenticação baseada em conhecimento** é prevalente e relativamente fácil de atacar. Esta forma de autenticação depende de informações pessoais estáticas que podem ser obtidas, adivinhadas ou forçadas. À medida que as ameaças cibernéticas evoluem, os atacantes se tornaram adeptos de explorar as fraquezas desses sistemas através de diversos métodos, incluindo:

- **Engenharia Social**: Manipulação de indivíduos para obter informações pessoais.
- **Violação de Dados**: Acesso não autorizado a informações pessoais armazenadas em bancos de dados comprometidos.

**Métodos de Ataque Comuns:**

- **Força Bruta**: Tentativa de todas as combinações possíveis de senhas até encontrar a correta.
- **Phishing**: Obtenção de informações pessoais sensíveis através de enganações, como emails falsos.
- **Ataques de Dicionário**: Uso de listas de senhas comuns para tentar comprometer contas.

### Ataques à Autenticação Baseada em Propriedade

**Autenticação baseada em propriedade** oferece vantagens significativas contra muitas ameaças cibernéticas comuns, como phishing ou ataques de adivinhação de senhas. Os métodos de autenticação baseados na posse de um objeto físico, como tokens de hardware ou cartões inteligentes, são inerentemente mais seguros. Isso ocorre porque itens físicos são mais difíceis de adquirir ou replicar em comparação com informações que podem ser obtidas por meio de phishing ou vazamentos de dados.

**Desafios e Vulnerabilidades:**

- **Ataques Físicos**: Roubo ou clonagem do objeto de autenticação (ex.: cartões NFC em locais públicos).
- **Ataques Criptográficos**: Exploração de falhas nos algoritmos usados pelos dispositivos.

**Desafios de Implementação:**

- **Custo e Logística**: Distribuição e gerenciamento de tokens físicos pode ser caro e complicado, especialmente em grandes implantações.

### Ataques à Autenticação Baseada em Inerência

**Autenticação baseada em inerência** oferece conveniência e facilidade de uso, já que os usuários não precisam lembrar senhas complexas ou carregar tokens físicos. Eles simplesmente fornecem dados biométricos, como impressões digitais ou reconhecimento facial, para obter acesso. Isso melhora a experiência do usuário e reduz a probabilidade de brechas de segurança resultantes de senhas fracas ou tokens roubados.

**Preocupações e Vulnerabilidades:**

- **Comprometimento Irreversível**: Dados biométricos não podem ser alterados se expostos. Por exemplo, um ataque em 2019 comprometeu impressões digitais e padrões faciais de um sistema de fechaduras inteligentes biométricas, expondo essas informações junto com outros dados sensíveis.
- **Privacidade e Segurança dos Dados**: Sistemas biométricos devem lidar com preocupações sobre privacidade e segurança dos dados, além de possíveis preconceitos em algoritmos de reconhecimento biométrico.

**Prevenção e Mitigação:**

- **Criptografia**: Proteção dos dados biométricos através de algoritmos criptográficos robustos.
- **Monitoramento e Auditoria**: Implementação de medidas para detectar e responder a tentativas de acesso não autorizado.

### Conclusão

Cada tipo de autenticação tem suas próprias vantagens e desafios. Compreender as diferentes formas de autenticação e suas vulnerabilidades é crucial para testar e melhorar a segurança dos sistemas. A eficácia da autenticação depende não apenas do método usado, mas também da implementação e das práticas de segurança associadas.
