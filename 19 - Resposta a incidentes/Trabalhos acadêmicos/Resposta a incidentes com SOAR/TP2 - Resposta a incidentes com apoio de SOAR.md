---
tipo: trabalho-academico
titulo_original: Resposta a Incidentes SOAR TP2
arquivo_origem: 99 - Anexos/Resposta_a_Incidentes_SOAR_TP2.zip
sha256_origem: 45477b990bc3caf64767b54c6ed80cc1540d7f6ee95210e8a4d432a8c9bf8b3c
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
- area/blue-team-e-operacoes-de-seguranca
tags:
- area/resposta-a-incidentes
- tipo/trabalho-academico
- origem/anexo
- tecnologia/siem
- estudo/trabalho
- tema/resposta-a-incidentes
classificacao_revisada: true
revisao_tecnica: pendente
revisado_em: null
pendencias: []
cobertura_conteudo: completa
responsavel: gds_area_19
estado_pendencia: em_revisao
id_pratica: gds-19-8be1f049e5
titulo_pratica: Resposta a incidentes com apoio de SOAR
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/resposta-a-incidentes
- area/blue-team-e-operacoes-de-seguranca
- area/engenharia-de-deteccao-e-threat-hunting
- area/inteligencia-de-ameacas-e-osint
- area/forense-digital
- tema/siem
- tema/soar
- tema/dfir
- tema/threat-intelligence
- tema/resposta-a-incidentes
competencias:
- Investigar alertas
- Coordenar resposta
pre_requisitos:
- Triagem de incidentes
- Registro de casos
entrega_esperada: Caso simulado no formato do TheHive com etapas de resposta e responsáveis.
criterios_avaliacao:
- Liga as ações do caso às evidências e ao impacto observado.
- Define quando escalar, quem autoriza a contenção e como encerrar.
papel_estudo: trabalho
disciplina: Resposta a incidentes com SOAR
etapa: TP2
temas_anteriores:
- tema/soar
- tema/dfir
- tema/inteligencia-de-ameacas
areas_importadas:
- area/resposta-a-incidentes
- area/blue-team-e-operacoes-de-seguranca
- area/engenharia-de-deteccao-e-threat-hunting
- area/inteligencia-de-ameacas-e-osint
- area/forense-digital
areas_de_origem:
- 15 - Blue Team e operações de segurança
area_principal: 19 - Resposta a incidentes
ordem_etapa: 20
---
# Resposta a incidentes com SOAR · TP2 - Resposta a incidentes com apoio de SOAR

[[00 - Início e mapas/Faculdade/Disciplina - Resposta a incidentes com SOAR|Resposta a incidentes com SOAR]]  ·  [[19 - Resposta a incidentes/Trabalhos acadêmicos/Resposta a incidentes com SOAR/Mapas/Mapa mental - TP2 - Resposta a incidentes com apoio de SOAR|Mapa mental]]

Pacote original: [[99 - Anexos/Resposta_a_Incidentes_SOAR_TP2.zip]]. Arquivos internos: 1. SHA-256: 45477b990bc3caf64767b54c6ed80cc1540d7f6ee95210e8a4d432a8c9bf8b3c.

## Mapas relacionados

- Área principal · [[19 - Resposta a incidentes/Mapa - Resposta a incidentes|Resposta a incidentes]]
- Conexões · [[15 - Blue Team e operações de segurança/Mapa - Blue Team e operações de segurança|Blue Team e operações de segurança]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Resposta_a_Incidentes_SOAR_TP2. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Resposta_a_Incidentes_SOAR_TP2/main.tex (7670 bytes, SHA-256 3468c94fbacbaec812eb8007c7c64c4eb9318b991ed3b762bdcfcf253336e750)

## main.tex

\titleGM % Título gerado pelo comando personalizado
 % Geração automática do índice

## Parte 1 -- Explorando os Serviços de um SOC Maduro

### Visão geral da interface do TheHive

A interface do TheHive apresenta uma organização orientada à gestão do ciclo completo de incidentes de segurança. Seus menus e seções permitem a visualização, criação e acompanhamento de casos, tarefas, alertas, observáveis e integrações externas, refletindo práticas consolidadas de um SOC maduro.

Ao explorar o ambiente, observa-se que a ferramenta atua como núcleo operacional para coordenação de atividades de resposta a incidentes, centralizando informações técnicas, decisões analíticas e registros históricos.

### Mapeamento das funcionalidades aos serviços de um SOC

As funcionalidades do TheHive podem ser associadas aos principais serviços de um SOC da seguinte forma:

    
- **Monitoramento e detecção**: integração com fontes externas de alertas, como SIEMs, EDRs e feeds de Threat Intelligence, permitindo a ingestão de eventos que originam casos.
    
- **Resposta a incidentes**: criação de casos, definição de severidade, atribuição de tarefas, acompanhamento de status e registro de ações tomadas.
    
- **Análise forense**: suporte ao registro de observáveis, anexação de evidências, comentários analíticos e integração com ferramentas de análise via Cortex.
    
- **Gestão de casos e relatórios**: histórico completo dos incidentes, linha do tempo de ações, categorização e possibilidade de geração de relatórios.
    
- **Integração com fontes externas**: conectores com plataformas como MISP, Cortex e serviços de enriquecimento, ampliando o contexto analítico.

### Reflexão sobre maturidade do ambiente

Embora o TheHive disponibilize essas funcionalidades, sua efetividade depende de configurações adicionais, como integração com fontes reais de alertas, definição clara de fluxos de resposta, automações configuradas e uso consistente de taxonomias e classificações. Sem esses elementos, a ferramenta tende a operar apenas como um repositório manual de casos, limitando seu valor operacional.

## Parte 2 -- Infraestrutura do TheHive: Conectores e Suporte

### Serviços de banco de dados e indexação

O TheHive depende de serviços de persistência e indexação para operar de forma confiável e escalável. Foram configurados conectores com banco de dados relacional e serviço de indexação, como PostgreSQL e Elasticsearch, responsáveis pelo armazenamento estruturado e pela busca eficiente de casos, alertas e observáveis.

Esses serviços garantem desempenho adequado, integridade dos dados e capacidade de crescimento do ambiente.

### Serviços auxiliares

Além dos serviços principais, foram configurados componentes auxiliares, incluindo:

    
- Notificações por e-mail para alertas e atualizações de casos;
    
- Exportação ou encaminhamento de logs para sistemas externos;
    
- Rotinas de backup automáticas ou manuais da base de dados.

Os arquivos de configuração ajustados foram devidamente registrados, e cada serviço contribui para a resiliência do SOC ao reduzir riscos de indisponibilidade, perda de dados ou falhas operacionais.

## Parte 3 -- Infraestrutura do TheHive: Segurança e Operação

### Boas práticas de segurança aplicadas

Foram aplicadas boas práticas essenciais para a segurança operacional do TheHive, incluindo:

    
- Criação e separação de usuários com papéis distintos, como analistas e gestores;
    
- Configuração de autenticação com credenciais fortes e políticas adequadas;
    
- Restrição de acesso à interface do TheHive por critérios de rede, quando aplicável.

### Riscos mitigados

Essas medidas contribuem para mitigar riscos como acesso não autorizado, abuso de privilégios, vazamento de informações sensíveis e comprometimento da integridade dos casos. A proteção do próprio ambiente do SOC é fundamental para garantir confiança nos dados analisados e nas decisões tomadas.

### Proteção dos dados e operações do SOC

A proteção dos dados do SOC envolve controle de acesso rigoroso, segmentação de funções, auditoria de ações dos usuários, backups regulares e monitoramento contínuo da própria infraestrutura de segurança.

## Parte 4 -- Processo de Resposta e Automação

### Criação de um caso simulado

Foi criado um caso simulado no TheHive representando um incidente fictício, como uma campanha de phishing. O caso incluiu definição de título, gravidade, tipo de incidente e status inicial, refletindo práticas recomendadas de classificação.

### Fluxo básico de resposta

O fluxo de resposta definido contemplou:

    
- Criação e atribuição de tarefas a analistas responsáveis;
    
- Estabelecimento de um cronograma de resposta;
    
- Registro das ações realizadas e decisões tomadas ao longo do incidente.

### Relação com automação

O fluxo definido demonstra como a automação pode apoiar a resposta a incidentes, especialmente em tarefas repetitivas, enriquecimento de dados e notificações. No entanto, decisões analíticas, validação de contexto e ações estratégicas continuam dependendo da intervenção humana, evidenciando a necessidade de equilíbrio entre automação e análise especializada.

## Considerações sobre Maturidade do SOC

Cada etapa apresentada contribui diretamente para a maturidade do SOC, reforçando a importância de processos bem definidos, infraestrutura resiliente, segurança operacional e uso adequado de automação. O TheHive, quando corretamente configurado e integrado, atua como um elemento central para a eficiência, rastreabilidade e melhoria contínua das operações de segurança.

## Conexões com a trilha de investigação de alertas

- Playbooks SIEM e SOAR
- [[19 - Resposta a incidentes/Resposta a incidentes/UFSCar - gov-seguranca-triagem-de-incidentes|Triagem de incidentes]]
