---
tipo: curso
notion_id: 1c3b843c69aa81b0a013df8a728b3bd2
fonte_url: https://app.notion.com/p/1c3b843c69aa81b0a013df8a728b3bd2
titulo_original: Junior Security Analyst Intro
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Frameworks de Defesa Cibernética
- Tópicos
tags_originais:
- Introdução
ultima_edicao_origem: '2025-03-27T17:47:12.837Z'
tags:
- area/blue-team-e-operacoes-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/inteligencia-de-ameacas
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Frameworks de Defesa Cibernética/Tópicos/Junior Security Analyst Intro 1c3b843c69aa81b0a013df8a728b3bd2.md
cobertura_conteudo: completa
responsavel: gds_area_15
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Reconciliar a duplicata com a versão canônica e atualizar referências de carreira e tarefas de SOC.
notion_ids_associados:
- 1c3b843c69aa81c8a6b7de4b557d43de
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa81c8a6b7de4b557d43de
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / Frameworks defensivos
cursos_associados:
- 30 Dias de CyberSec
papel_estudo: aula
curso: Frameworks de Defesa Cibernética
modulo: Aulas e materiais
---
# Junior Security Analyst Intro

[[15 - Blue Team e operações de segurança/Cursos/Frameworks de Defesa Cibernética/00 - Curso - Frameworks de Defesa Cibernética#Aulas e materiais|Frameworks de Defesa Cibernética]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

Tags: Introdução

# Carreira como analista de segurança Jr.

No cargo de Analista de Segurança Júnior, você será um Especialista em Triagem. Passará muito tempo fazendo a triagem ou monitorando os logs de eventos e alertas.

## As responsabilidades de um Analista de Segurança Júnior ou Analista de SOC de Nível 1 incluem:

- Monitorar e investigar os alertas (na maioria das vezes, é um ambiente de operações SOC 24x7)
- Configurar e gerenciar as ferramentas de segurança
- Desenvolver e implementar assinaturas básicas de IDS (Sistema de Detecção de Intrusões)
- Participar de grupos de trabalho e reuniões do SOC
- Criar tickets e escalar os incidentes de segurança para o Nível 2 e o Líder da Equipe, se necessário

## Qualificações necessárias (mais comuns):

- 0-2 anos de experiência com Operações de Segurança
- Compreensão básica de Redes (Modelo OSI (Modelo de Interconexão de Sistemas Abertos) ou Modelo TCP/IP (Modelo de Protocolo de Controle de Transmissão/Protocolo de Internet)), Sistemas Operacionais (Windows, Linux), Aplicações Web. Para aprender mais sobre os modelos OSI e TCP/IP, consulte a Sala de Introdução às Redes.
- Habilidades de script/programação são um diferencial

## Certificação desejada:

- CompTIA Security+

À medida que você progredir e aprimorar suas habilidades como Analista de Segurança Júnior, eventualmente poderá subir para os níveis 2 e 3.

Uma visão geral do Modelo de Três Níveis do Centro de Operações de Segurança (SOC):

![[99 - Anexos/GDS Defence/attachments/5ce6ff7b-2565-4047-b577-d7715f0409e0/image.png]]

## Responda a pergunta abaixo:

### Qual será o seu papel como Analista de Segurança Júnior?

Como Analista de Segurança Júnior, seu papel envolverá principalmente ser um **Triage Specialist**, 

# Security Operations Center (SOC)

## O que exatamente é um SOC?

![[99 - Anexos/GDS Defence/attachments/b181d949-f5f4-48e4-8d2d-47337fcd8ab0/image.png]]

Um **SOC** (Centro de Operações de Segurança) é uma estrutura responsável por investigar, monitorar, prevenir e responder a ameaças no mundo cibernético, funcionando 24 horas por dia, 7 dias por semana. Segundo a definição da McAfee, “as equipes de operações de segurança são encarregadas de monitorar e proteger muitos ativos, como propriedade intelectual, dados de pessoal, sistemas empresariais e a integridade da marca. Como componente de implementação do framework geral de cibersegurança de uma organização, as equipes de operações de segurança atuam como ponto central de colaboração em esforços coordenados para monitorar, avaliar e defender contra ataques cibernéticos”. O número de pessoas em um SOC pode variar de acordo com o tamanho da organização.

![[99 - Anexos/GDS Defence/attachments/bc1202f1-fb54-41b0-bd86-1b07115947a7/image.png]]

## Quais são as responsabilidades do SOC?

### 1. Preparação e Prevenção

Como Analista de Segurança Júnior, é fundamental se manter informado sobre as ameaças cibernéticas atuais. Plataformas como Twitter e Feedly podem ser ótimas fontes para acompanhar as notícias sobre cibersegurança. Detectar e caçar ameaças, trabalhar em um plano de segurança para proteger a organização e estar preparado para o pior cenário são responsabilidades essenciais.

Os métodos de prevenção incluem reunir dados de inteligência sobre as ameaças mais recentes, atores de ameaças e suas **TTPs** (Táticas, Técnicas e Procedimentos). Além disso, procedimentos de manutenção, como atualizar as assinaturas de firewalls, corrigir vulnerabilidades nos sistemas existentes, bloquear ou liberar aplicativos, endereços de e-mail e IPs, fazem parte desse processo.

Para compreender melhor as TTPs, é interessante consultar os alertas da **CISA** (Agência de Segurança Cibernética e Infraestrutura), como o exemplo do APT40 (Ameaça Persistente Avançada da China). Confira mais detalhes no [link](https://us-cert.cisa.gov/ncas/alerts/aa21-200a).

### 2. Monitoramento e Investigação

As equipes de SOC usam ferramentas como **SIEM** (Gerenciamento de Informações e Eventos de Segurança) e **EDR** (Detecção e Resposta de Endpoint) para monitorar atividades suspeitas e maliciosas na rede. Imagine um bombeiro lidando com diferentes alarmes de incêndio: um-alarm, dois-alarm, três-alarm, que classificam a gravidade do incêndio, neste caso, uma ameaça. Como Analista de Segurança, você aprenderá a priorizar alertas com base no nível de severidade: Baixo, Médio, Alto e Crítico. Naturalmente, você deve começar pelos alertas mais críticos e ir gradualmente lidando com os de menor gravidade.

Os Analistas de Segurança Júnior desempenham um papel crucial na investigação. Eles fazem a triagem dos alertas em andamento, explorando e entendendo como um ataque específico funciona, e, se possível, impedindo que algo prejudicial aconteça. Durante a investigação, é importante questionar: "Como? Quando? E por quê?". Os analistas encontram respostas examinando logs de dados e alertas, combinando com o uso de ferramentas open-source, que você terá a oportunidade de explorar mais adiante.

### 3. Resposta

Após a investigação, a equipe do SOC coordena as ações necessárias nos hosts comprometidos. Isso envolve isolar os hosts da rede, encerrar processos maliciosos, deletar arquivos e outras medidas de contenção para mitigar o impacto da ameaça.

# Dia a dia de um analista de segurança da informação Jr.

### Para entender as responsabilidades de trabalho de um Analista de Segurança Júnior (Associado), vamos primeiro mostrar como é um dia na vida desse profissional e por que essa é uma jornada de carreira empolgante.

Estar na linha de frente nem sempre é fácil e pode ser bastante desafiador, já que você lidará com diversas fontes de logs de diferentes ferramentas, as quais explicaremos ao longo deste caminho. Você terá a oportunidade de monitorar o tráfego de rede, incluindo alertas do **IPS** (Sistema de Prevenção de Intrusões) e do **IDS** (Sistema de Detecção de Intrusões), e-mails suspeitos, além de extrair dados forenses para analisar e detectar possíveis ataques. Você também usará inteligência de código aberto para ajudá-lo a tomar decisões adequadas sobre os alertas.

Uma das partes mais emocionantes e gratificantes é quando você conclui o trabalho em um incidente e consegue mitigar a ameaça. A resposta a incidentes pode levar horas, dias ou até semanas; tudo depende da escala do ataque: o atacante conseguiu exfiltrar dados? Quantos dados o atacante conseguiu exfiltrar? O atacante tentou se mover lateralmente para outros hosts? Há muitas perguntas a serem feitas e muito trabalho de detecção, contenção e remediação a ser feito. Vamos guiá-lo pelo conhecimento fundamental que todo Analista de Segurança Júnior (Associado) precisa saber para se tornar um **Defensor de Rede** de sucesso.

A primeira coisa que quase todo Analista de Segurança Júnior faz no início do turno é verificar os tickets para ver se foram gerados novos alertas.

Está pronto para mergulhar um pouco no papel de Analista de Segurança Júnior?

### Responda às perguntas abaixo

Clique no botão verde "View Site" nesta tarefa para abrir o **Static Site Lab** e navegue até a ferramenta de monitoramento de segurança no painel à direita para tentar identificar a atividade suspeita.

**View Site**

*Não é necessário responder aqui.*

### Qual foi o endereço IP malicioso nos alertas?

Aqui, você deve verificar os alertas de segurança na ferramenta e identificar o **endereço IP malicioso** envolvido na atividade suspeita.

### Para quem você escalou o evento associado ao endereço IP malicioso?

Após identificar o IP malicioso, você precisará determinar para qual pessoa ou equipe **escalou o evento** relacionado a esse IP. Normalmente, o procedimento envolve escalar o incidente para um analista de nível superior ou líder da equipe.

### Depois de bloquear o endereço IP malicioso no firewall, que mensagem o ator malicioso deixou para você?

Após **bloquear o endereço IP malicioso** no firewall, você deve investigar se o ator malicioso deixou alguma mensagem para você, algo que pode ser encontrado nos logs ou registros deixados pelo invasor.

# **Perguntas**

**Qual é o papel principal de um Analista de Segurança Júnior?⁠[^origem]⁠**

**Quais são as três principais responsabilidades de um Analista de Segurança Júnior ou Analista de SOC de Nível 1?⁠[^origem]⁠**

**Quantos anos de experiência são geralmente necessários para uma posição de Analista de Segurança Júnior?⁠[^origem]⁠**

**Qual certificação é desejável para um Analista de Segurança Júnior?⁠[^origem]⁠**

**O que significa a sigla SOC e qual é sua função principal?⁠[^origem]⁠**

**Quais são as três principais responsabilidades de um SOC?⁠[^origem]⁠**

**O que significa a sigla TTP no contexto de cibersegurança?⁠[^origem]⁠**

**Quais ferramentas são comumente usadas pelas equipes de SOC para monitorar atividades suspeitas?⁠[^origem]⁠**

**Como os alertas são priorizados por um Analista de Segurança?⁠[^origem]⁠**

**Quais são algumas das ações que um Analista de Segurança pode tomar em hosts comprometidos durante a fase de resposta?⁠[^origem]⁠**

[^origem]: Referência indicada pela [página original do Notion](https://app.notion.com/p/1c3b843c69aa81b0a013df8a728b3bd2). A exportação remetia à própria página.
