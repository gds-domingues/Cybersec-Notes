---
tipo: trabalho-academico
titulo_original: 'Threat Inteligence TP '
arquivo_origem: 99 - Anexos/Threat_Inteligence_TP_.zip
sha256_origem: 0fb32e915d48d29b9539430644bcc878feeb4100b77eddac6667d5301628385f
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
- area/programacao-e-automacao
tags:
- area/inteligencia-de-ameacas-e-osint
- tipo/trabalho-academico
- origem/anexo
- tecnologia/siem
- estudo/trabalho
- tema/inteligencia-de-ameacas
- tema/fontes-abertas
classificacao_revisada: true
cobertura_conteudo: completa
responsavel: gds_area_18
estado_pendencia: sem_pendencias_identificadas
pendencias: []
id_pratica: gds-18-b88e801f57
titulo_pratica: Revisão de fontes e automações de inteligência
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/inteligencia-de-ameacas-e-osint
- area/blue-team-e-operacoes-de-seguranca
- area/resposta-a-incidentes
- area/governanca-riscos-e-conformidade
- tema/siem
- tema/threat-intelligence
- tema/seguranca-web
competencias:
- Avaliar fontes
- Supervisionar automações
pre_requisitos:
- Indicadores de ameaça
- APIs
entrega_esperada: Fluxo de atualização de indicadores com regras para expiração e revisão humana.
criterios_avaliacao:
- Identifica dados duplicados, conflitantes ou desatualizados.
- Define quando suspender uma atualização e registrar a divergência.
papel_estudo: trabalho
disciplina: Inteligência de ameaças
etapa: TP3
temas_anteriores:
- tema/seguranca-web
areas_importadas:
- area/inteligencia-de-ameacas-e-osint
- area/blue-team-e-operacoes-de-seguranca
- area/resposta-a-incidentes
- area/governanca-riscos-e-conformidade
areas_de_origem:
- 04 - Programação e automação
area_principal: 18 - Inteligência de ameaças e OSINT
ordem_etapa: 30
---
# Inteligência de ameaças · TP3 - Revisão de fontes e automações de inteligência

[[00 - Início e mapas/Faculdade/Disciplina - Inteligência de ameaças|Inteligência de ameaças]]  ·  [[18 - Inteligência de ameaças e OSINT/Trabalhos acadêmicos/Inteligência de ameaças/Mapas/Mapa mental - TP3 - Revisão de fontes e automações de inteligência|Mapa mental]]

Pacote original: [[99 - Anexos/Threat_Inteligence_TP_.zip]]. Arquivos internos: 1. SHA-256: 0fb32e915d48d29b9539430644bcc878feeb4100b77eddac6667d5301628385f.

## Mapas relacionados

- Área principal · [[18 - Inteligência de ameaças e OSINT/Mapa - Inteligência de ameaças e OSINT|Inteligência de ameaças e OSINT]]
- Conexões · [[04 - Programação e automação/Mapa - Programação e automação|Programação e automação]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Threat_Inteligence_TP_. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Threat_Inteligence_TP_/main.tex (7100 bytes, SHA-256 2f12dc253abb53ef211ce05e82f0248d0735f36dfe134e0e97aeaef31e2d50a4)

## main.tex

\titleGM % Título gerado pelo comando personalizado
 % Geração automática do índice

% ==============================
% Automação, Playbooks, Feeds e Integração via API no MISP
% ==============================

## Criação e Teste de Playbooks no MISP

Nesta etapa, foram desenvolvidos cinco playbooks distintos utilizando a funcionalidade de *Workflow* do MISP, com o objetivo de automatizar ações recorrentes no ciclo de vida dos eventos de Threat Intelligence.

### Playbooks Desenvolvidos

tabular|p3cm|p10cm|
\hline
**Playbook** & **Descrição da Automação** 

\hline
Playbook 1 & Adiciona automaticamente a tag TLP:AMBER a eventos classificados como phishing. 

\hline
Playbook 2 & Cria um atributo do tipo ip-dst quando um domínio malicioso é detectado no evento. 

\hline
Playbook 3 & Envia uma notificação interna quando um evento recebe uma tag MITRE ATT\&CK crítica. 

\hline
Playbook 4 & Move o evento para outra organização fictícia quando marcado como compartilhável. 

\hline
Playbook 5 & Reclassifica automaticamente eventos antigos como *Low Confidence*. 

\hline
tabular

### Testes e Validação

Cada playbook foi testado com eventos reais ou fictícios previamente criados no ambiente de laboratório. O comportamento esperado foi validado observando:

    
- Aplicação correta de tags;
    
- Criação automática de atributos;
    
- Registro de notificações;
    
- Alteração de classificação e organização.

**Espaço reservado para imagens ilustrativas dos workflows configurados.**

### Simulação de Cenários Reais

Esses playbooks simulam situações comuns em um SOC, como triagem automática de alertas, padronização de classificação e disseminação rápida de informações relevantes para outras equipes.

% ==============================
% Parte 2 – Automatizando Ingestão com Feeds
% ==============================

## Automatização de Ingestão com Feeds Públicos

Foram ativados e sincronizados cinco feeds públicos disponíveis no MISP, permitindo a ingestão automatizada de indicadores de ameaça.

### Feeds Ativados

    
- CIRCL OSINT Feed;
    
- Abuse.ch;
    
- URLHaus;
    
- MISP Project Feed;
    
- Sigma Rules Feed.

### Análise dos Dados Recebidos

Após a sincronização manual, foram analisados eventos e atributos recebidos de cada feed.

tabular|p3cm|p3cm|p6cm|
\hline
**Feed** & **Tipo de Atributo** & **Origem / Utilidade** 

\hline
CIRCL & IP & Infraestruturas maliciosas conhecidas 

\hline
Abuse.ch & Hash & Amostras de malware ativas 

\hline
URLHaus & URL & Endpoints de C2 e download 

\hline
MISP Project & Domínio & Indicadores genéricos validados 

\hline
Sigma & Regra & Detecção de comportamento em SIEM 

\hline
tabular

Esses dados são úteis para enriquecer eventos internos, melhorar a detecção e apoiar respostas preventivas.

**Espaço reservado para imagens da tela de feeds e atributos recebidos.**

% ==============================
% Parte 3 – Consumo da API do MISP
% ==============================

## Consumo da API do MISP

Foi gerada uma chave de API associada ao usuário analista, permitindo a interação programática com a plataforma.

### Chamadas Realizadas

Foram executadas cinco chamadas distintas à API do MISP, utilizando curl:

    
- Busca de eventos por tag;
    
- Adição de novo atributo a um evento;
    
- Modificação de evento existente;
    
- Consulta de logs de sincronização;
    
- Listagem de feeds ativos.

**Espaço reservado para inclusão dos comandos utilizados via API.**

### Dificuldades Encontradas

As principais dificuldades estiveram relacionadas à correta formatação do JSON e aos níveis de permissão associados à chave de API, reforçando a importância de documentação e controle de acesso.

% ==============================
% Parte 4 – Automação Avançada com a API do MISP
% ==============================

## Automatizações com a API do MISP

Foram desenvolvidas duas automações simples utilizando a API:

### Automação 1 – Exportação de Indicadores

Indicadores de um evento específico foram coletados automaticamente e exportados para um arquivo externo, simulando integração com firewall ou SIEM.

### Automação 2 – Atualização e Alerta

Eventos críticos foram monitorados e, ao receberem novos atributos, dispararam alertas automáticos para a equipe de resposta a incidentes.

### Aplicação em um SOC

Essas automações podem ser utilizadas em um SOC para:

    
- Resposta mais rápida a incidentes;
    
- Redução de tarefas manuais repetitivas;
    
- Integração do MISP com ferramentas de defesa.

% ==============================
% Reflexão Final
% ==============================

## Reflexão sobre Automação no MISP

A automação no MISP demonstra grande valor ao transformar a plataforma em um componente ativo do ecossistema de segurança. Playbooks, feeds e integrações via API permitem escalabilidade, consistência e agilidade, reforçando o papel do analista não apenas como operador, mas como curador e estrategista de Threat Intelligence.
