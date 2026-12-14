---
tipo: trabalho-academico
titulo_original: Gestão de segurança e continuidade dos negócios —  AT
arquivo_origem: 99 - Anexos/Gestão_de_segurança_e_continuidade_dos_negócios___AT.zip
sha256_origem: c5dce8b4cf3b658fd761ae77a39659ded9459f02ca0eb3928cc3949687b18d30
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
- area/governanca-riscos-e-conformidade
tags:
- area/continuidade-e-resiliencia
- tipo/trabalho-academico
- origem/anexo
- estudo/trabalho
- tema/continuidade
- tema/gestao-de-riscos
classificacao_revisada: true
cobertura_conteudo: completa
responsavel: gds_area_23
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Cotejar transcrição e bibliografia com o ZIP e hash de origem registrados para confirmar integridade do trabalho.
id_pratica: gds-23-ce40ac3506
titulo_pratica: Gestão de continuidade e risco de terceiros
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/continuidade-e-resiliencia
- area/governanca-riscos-e-conformidade
- area/inteligencia-de-ameacas-e-osint
- area/resposta-a-incidentes
- tema/dfir
- tema/continuidade
- tema/gestao-de-riscos
competencias:
- Avaliar fornecedores
- Definir métricas de risco
pre_requisitos:
- Gestão de contratos
- Continuidade operacional
entrega_esperada: Painel de indicadores de continuidade e roteiro de revisão de um fornecedor fictício.
criterios_avaliacao:
- Distingue indicadores de desempenho, risco e resultado.
- Liga cada limite ultrapassado a uma decisão e ao responsável por ela.
papel_estudo: trabalho
disciplina: Segurança e continuidade dos negócios
etapa: AT
temas_anteriores:
- tema/dfir
areas_importadas:
- area/continuidade-e-resiliencia
- area/governanca-riscos-e-conformidade
- area/inteligencia-de-ameacas-e-osint
- area/resposta-a-incidentes
areas_de_origem:
- 22 - Governança, riscos e conformidade
area_principal: 23 - Continuidade e resiliência
ordem_etapa: 90
---
# Segurança e continuidade dos negócios · AT - Gestão de continuidade e risco de terceiros

[[00 - Início e mapas/Faculdade/Disciplina - Segurança e continuidade dos negócios|Segurança e continuidade dos negócios]]  ·  [[23 - Continuidade e resiliência/Trabalhos acadêmicos/Segurança e continuidade dos negócios/Mapas/Mapa mental - AT - Gestão de continuidade e risco de terceiros|Mapa mental]]

Pacote original: [[99 - Anexos/Gestão_de_segurança_e_continuidade_dos_negócios___AT.zip]]. Arquivos internos: 1. SHA-256: c5dce8b4cf3b658fd761ae77a39659ded9459f02ca0eb3928cc3949687b18d30.

## Mapas relacionados

- Área principal · [[23 - Continuidade e resiliência/Mapa - Continuidade e resiliência|Continuidade e resiliência]]
- Conexões · [[22 - Governança, riscos e conformidade/Mapa - Governança, riscos e conformidade|Governança, riscos e conformidade]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Gestão_de_segurança_e_continuidade_dos_negócios___AT. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Gestão_de_segurança_e_continuidade_dos_negócios___AT/main.tex (25366 bytes, SHA-256 4d6767391582af9f3f5e880d73fc86e4bc73ffa046f47d5e8a88b64c7a530af6)

## main.tex

\titleGM % Título gerado pelo comando personalizado
 % Geração automática do índice

## Parte 1 - Conceitos Fundamentais sobre Ameaças Cibernéticas

## Qual a diferença entre ameaças internas e externas à segurança da informação? Forneça exemplos reais de incidentes que ilustrem essas ameaças.

Ameaças internas são originadas por pessoas que possuem acesso legítimo aos sistemas e dados da organização, como funcionários, terceirizados ou parceiros de negócios. Já as ameaças externas provêm de agentes não autorizados fora do perímetro organizacional, como hackers, grupos de cibercriminosos e atacantes patrocinados por Estados-nação.

**Exemplo de ameaça interna:** O caso da Edward Snowden, ex-colaborador da NSA (Agência de Segurança Nacional dos EUA), que divulgou documentos classificados demonstrando práticas de vigilância em massa. O incidente expôs falhas de controle de acesso e políticas de segregação de funções.

**Exemplo de ameaça externa:** O ataque cibernético ao sistema da Equifax em 2017, onde dados pessoais de cerca de 147 milhões de pessoas foram comprometidos devido à exploração de uma vulnerabilidade no Apache Struts.

As normas ISO/IEC 27001 e ISO/IEC 27005 orientam na identificação e avaliação desses riscos, recomendando a implementação de controles técnicos e administrativos apropriados.

## Quais são os principais agentes de ameaça cibernética? Compare suas motivações e capacidades técnicas.

Os principais agentes de ameaça incluem:

    
- **Cibercriminosos:** Motivados financeiramente, buscam roubo de dados, fraudes ou extorsões por meio de ransomware. Possuem alta capacidade técnica e acesso a ferramentas sofisticadas.
    
    
- **Hacktivistas:** Movidos por ideologias ou causas políticas, visam desfigurar sites, expor dados ou gerar impacto reputacional.
    
    
- **Atores patrocinados por Estados-nação:** Realizam espionagem cibernética, sabotagem ou coleta de inteligência. Detêm vastos recursos e expertise técnica, representando alto risco para infraestruturas críticas.
    
    
- **Insiders maliciosos:** Funcionários ou ex-funcionários com acesso privilegiado e motivações pessoais, como vingança ou lucro. Podem causar danos significativos com poucos recursos.
    
    
- **Script kiddies:** Atores com pouca experiência, que utilizam ferramentas prontas encontradas na internet, geralmente com motivações recreativas.

O NIST SP 800-30 e a ISO/IEC 27005 classificam e avaliam essas ameaças considerando tanto o impacto quanto a probabilidade.

## Como ataques persistentes avançados (APT) podem comprometer a segurança de uma organização? Dê exemplos de ataques reais e suas consequências.

Ataques Persistentes Avançados (APT) são ações coordenadas, geralmente conduzidas por atores com alta capacidade técnica e recursos substanciais. Esses ataques são caracterizados por sua persistência, sigilo e foco em alvos específicos. Utilizam múltiplos vetores e etapas, como engenharia social, malware, movimentação lateral e exfiltração de dados.

**Exemplo:** O ataque APT conhecido como *Stuxnet*, atribuído aos Estados Unidos e Israel, comprometeu sistemas de controle industrial no Irã e causou danos significativos a centrífugas nucleares.

**Outro exemplo:** O APT29 (Cozy Bear), grupo ligado ao governo russo, esteve envolvido em ataques a organizações governamentais e à campanha eleitoral dos EUA em 2016.

As normas ISO/IEC 27035 e ISO/IEC 27001 sugerem processos de resposta a incidentes, detecção precoce, e estratégias de defesa em profundidade para mitigar esse tipo de ameaça.

## Quais são os vetores mais comuns de ataque cibernético? Como as empresas podem se proteger contra ameaças vindas de e-mails, redes sem fio, mídias removíveis e acesso físico?

**Vetores comuns:**

    
- **E-mail:** Phishing, spear phishing e malwares embutidos em anexos.
    
- **Redes sem fio:** Ataques como Evil Twin, escuta de tráfego (sniffing) e acesso não autorizado por falhas de configuração.
    
- **Mídias removíveis:** Disseminação de malwares por USBs ou discos externos.
    
- **Acesso físico:** Roubo de equipamentos, espionagem ou sabotagem física.

**Medidas de proteção:**

    
- **E-mails:** Filtros anti-spam, autenticação SPF/DKIM/DMARC, treinamento de usuários.
    
- **Redes sem fio:** Criptografia WPA3, segmentação de redes, autenticação multifator.
    
- **Mídias removíveis:** Desativação automática de portas USB, uso de soluções DLP (Data Loss Prevention).
    
- **Acesso físico:** Controles de acesso físico, câmeras de vigilância, políticas de segurança perimetral.

As normas ISO/IEC 27001 (controles A.9 e A.13) e NIST SP 800-53 fornecem diretrizes específicas para proteger esses vetores.

## O que são indicadores de comprometimento (IoCs) e como podem ser utilizados para detectar ameaças cibernéticas? Cite ferramentas que ajudam na identificação de IoCs.

**Indicadores de Comprometimento (IoCs)** são evidências forenses de que uma rede, sistema ou dispositivo pode ter sido comprometido. Exemplos incluem endereços IP maliciosos, hashes de arquivos, domínios suspeitos, assinaturas de malware ou comportamento anômalo em logs.

**Utilização:** IoCs são empregados por ferramentas de detecção de ameaças e SIEMs (Security Information and Event Management) para identificar atividades maliciosas. A detecção rápida baseada em IoCs permite ações de contenção e remediação.

**Ferramentas:**

    
- **MISP (Malware Information Sharing Platform):** Plataforma colaborativa para compartilhamento de IoCs.
    
- **YARA:** Ferramenta de identificação de malwares com base em regras.
    
- **OSSEC e Wazuh:** Sistemas de detecção de intrusão baseados em host.
    
- **AlienVault OSSIM, Splunk, QRadar:** Plataformas SIEM que analisam e correlacionam IoCs.

A ISO/IEC 27035 trata do uso de IoCs em processos de detecção e resposta a incidentes. O NIST CSF também recomenda sua utilização contínua no processo de monitoramento.

## Parte 2 - Gestão de Segurança e Estratégias

## Como a inteligência de ameaças pode ser usada para prevenir ataques cibernéticos? Quais são as principais fontes de inteligência que uma organização pode utilizar?

A inteligência de ameaças (Threat Intelligence) é o processo de coleta, análise e disseminação de informações sobre ameaças atuais e emergentes. Seu objetivo é antecipar ataques, identificar vulnerabilidades e fortalecer a postura de segurança.

**Aplicações:**

    
- Identificação proativa de IoCs e TTPs (táticas, técnicas e procedimentos) dos atacantes.
    
- Enriquecimento de alertas de segurança com contexto relevante.
    
- Suporte à tomada de decisão no SOC (Security Operations Center) e na gestão de riscos.

**Principais fontes de inteligência:**

    
- **Fontes abertas (OSINT):** Blogs especializados, fóruns, feeds públicos de IoCs (como AbuseIPDB, CIRCL, etc.).
    
- **Fontes comerciais:** Serviços como FireEye, Recorded Future, Mandiant, que oferecem inteligência sob demanda.
    
- **Compartilhamento colaborativo:** Plataformas como MISP e ISACs (Information Sharing and Analysis Centers).
    
- **Fontes internas:** Logs de rede, incidentes passados e sensores próprios.

A ISO/IEC 27010 fornece diretrizes para o intercâmbio de informações de segurança, enquanto o NIST SP 800-150 trata especificamente da gestão de inteligência contra ameaças.

## Quais são as etapas do gerenciamento de riscos na segurança da informação? Como elas contribuem para a mitigação de ameaças cibernéticas?

O gerenciamento de riscos é o processo estruturado para identificar, avaliar, tratar e monitorar riscos que possam afetar a segurança da informação. Seguindo a ISO/IEC 27005 e o NIST SP 800-30, as etapas são:

    
- **Contextualização:** Definição do escopo, ativos críticos e critérios de risco.
    
- **Identificação de riscos:** Levantamento de ameaças, vulnerabilidades e possíveis impactos.
    
- **Análise de riscos:** Avaliação da probabilidade e impacto de cada risco.
    
- **Avaliação de riscos:** Priorização dos riscos com base em critérios definidos.
    
- **Tratamento de riscos:** Decisão sobre aceitar, mitigar, transferir ou evitar os riscos.
    
- **Monitoramento e revisão:** Reavaliação contínua do ambiente e eficácia dos controles implementados.

Cada etapa contribui para tornar os riscos compreensíveis, tratáveis e monitoráveis, reduzindo a exposição a incidentes cibernéticos.

## Defina e compare KPIs, KRIs e KGIs no contexto da segurança da informação. Como essas métricas podem ser aplicadas para avaliar a eficácia de um programa de segurança?

**KPI (Key Performance Indicator):** Métrica que avalia o desempenho de processos. Exemplo: tempo médio para aplicar patches de segurança.

**KRI (Key Risk Indicator):** Métrica que antecipa a possibilidade de um risco se materializar. Exemplo: número de dispositivos sem antivírus atualizado.

**KGI (Key Goal Indicator):** Métrica que mostra se os objetivos estratégicos estão sendo alcançados. Exemplo: porcentagem de conformidade com a ISO/IEC 27001.

**Comparação:**

    
- KPIs monitoram eficiência operacional.
    
- KRIs monitoram exposição a riscos.
    
- KGIs monitoram resultados estratégicos.

Essas métricas são fundamentais para a gestão baseada em dados. Elas permitem a avaliação contínua da maturidade do programa de segurança, ajudam na priorização de recursos e comprovam valor aos stakeholders. A ISO/IEC 27004 trata especificamente da medição da eficácia dos controles de segurança.

## Como a conformidade com normas como a ISO 27001 pode fortalecer a segurança da informação? Quais os principais desafios para a certificação?

A conformidade com a ISO/IEC 27001 estrutura e formaliza a gestão da segurança da informação, por meio da implementação de um SGSI (Sistema de Gestão de Segurança da Informação). Seus benefícios incluem:

    
- Padronização de controles técnicos e administrativos.
    
- Redução de riscos e incidentes.
    
- Aumento da confiança de clientes, parceiros e órgãos reguladores.
    
- Suporte à conformidade com outras leis como LGPD, GDPR e NIST.

**Desafios para a certificação:**

    
- **Cultura organizacional:** Adoção efetiva das políticas e procedimentos por todos os colaboradores.
    
- **Recursos:** Necessidade de investimento em tempo, pessoal e ferramentas.
    
- **Documentação:** Exigência de registros detalhados e manutenção contínua.
    
- **Auditorias:** Preparação para auditorias internas e externas periódicas.

A certificação exige compromisso de longo prazo com a melhoria contínua e é frequentemente integrada com outras normas como ISO/IEC 27701 (privacidade da informação) e ISO/IEC 22301 (continuidade de negócios).

## De que maneira o monitoramento contínuo pode ajudar na identificação e resposta a ameaças cibernéticas? Quais ferramentas e técnicas são mais eficazes para esse processo?

O monitoramento contínuo consiste na observação em tempo real (ou quase real) de eventos, sistemas e comportamentos para detectar anomalias ou ameaças cibernéticas.

**Benefícios:**

    
- Identificação precoce de ataques.
    
- Redução do tempo de resposta e contenção.
    
- Detecção de comportamentos anômalos que podem indicar comprometimento.

**Ferramentas e técnicas:**

    
- **SIEMs (ex: Splunk, QRadar, ELK Stack):** Correlacionam e analisam eventos de segurança.
    
- **EDR/XDR (ex: CrowdStrike, SentinelOne):** Monitoram e respondem a ameaças em endpoints.
    
- **NDR (Network Detection and Response):** Focam na visibilidade da rede.
    
- **UEBA (User and Entity Behavior Analytics):** Identificam desvios comportamentais.
    
- **SOAR (Security Orchestration, Automation and Response):** Automatizam respostas a incidentes.

O NIST SP 800-137 (Information Security Continuous Monitoring - ISCM) e a ISO/IEC 27035 oferecem diretrizes específicas para a implementação de um programa de monitoramento eficaz e integrado.

## Parte 3 - Estudos de Caso e Aplicações Práticas

## Durante uma auditoria, foi identificado que os funcionários de uma empresa não seguem as políticas de segurança da informação. Como você estruturaria um plano de treinamento e conscientização para mitigar esse problema?

A falta de adesão às políticas de segurança por parte dos funcionários é um risco crítico identificado tanto pela ISO/IEC 27002 quanto pela NIST SP 800-50 (Building an Information Technology Security Awareness and Training Program). Um plano eficaz de treinamento deve contemplar:

**1. Diagnóstico e Planejamento:**

    
- Avaliação do nível atual de conscientização.
    
- Segmentação do público por áreas e funções.

**2. Conteúdo Personalizado:**

    
- Temas como engenharia social, uso seguro de senhas, classificação da informação, dispositivos móveis, etc.
    
- Exemplos práticos e simulações de ameaças reais.

**3. Múltiplos formatos:**

    
- Treinamentos presenciais e online.
    
- Pílulas de conhecimento e campanhas periódicas.

**4. Avaliação e Melhoria Contínua:**

    
- Aplicação de quizzes e simulações (ex: phishing simulado).
    
- KPIs de aderência e engajamento.

A ISO/IEC 27001 requer que a organização assegure que todos os colaboradores estejam cientes da importância da segurança da informação, tornando o treinamento um pilar essencial do SGSI.

## Uma organização terceiriza parte de seus serviços de TI para um fornecedor externo. Como garantir que esses fornecedores sigam as diretrizes de segurança estabelecidas?

O relacionamento com terceiros deve ser formalizado e gerido conforme a ISO/IEC 27036 (Segurança da informação na relação com fornecedores) e ISO/IEC 27001, além de princípios da NIST SP 800-161.

**1. Seleção e Avaliação:**

    
- Avaliar o histórico de segurança do fornecedor.
    
- Solicitar certificações como ISO/IEC 27001 ou SOC 2.

**2. Contratualização de Requisitos:**

    
- Incluir cláusulas específicas sobre confidencialidade, privacidade, resposta a incidentes e direito de auditoria.
    
- Garantir aderência à LGPD e GDPR no tratamento de dados pessoais.

**3. Monitoramento Contínuo:**

    
- Auditorias periódicas e relatórios de conformidade.
    
- Avaliação de KPIs e SLAs relacionados à segurança.

**4. Gestão de Riscos de Terceiros:**

    
- Integração com o processo de gerenciamento de riscos.
    
- Uso de ferramentas de TPRM (Third Party Risk Management).

## Um ataque de ransomware foi detectado em uma empresa. Quais ações imediatas devem ser tomadas para conter o ataque, mitigar os danos e prevenir novas ocorrências?

A resposta a incidentes de ransomware deve seguir as diretrizes do NIST SP 800-61r2 (Computer Security Incident Handling Guide) e ISO/IEC 27035. As etapas incluem:

**1. Contenção imediata:**

    
- Isolar os sistemas afetados da rede.
    
- Interromper conexões externas (VPN, RDP, etc.).

**2. Identificação e Análise:**

    
- Verificar a extensão do comprometimento.
    
- Identificar a variante do ransomware e os IoCs.

**3. Erradicação e Recuperação:**

    
- Eliminar o malware e restaurar sistemas a partir de backups íntegros.
    
- Reforçar credenciais e aplicar patches.

**4. Comunicação:**

    
- Notificar as autoridades e os titulares de dados (conforme LGPD e GDPR).
    
- Comunicar stakeholders internos e externos.

**5. Prevenção futura:**

    
- Reforçar políticas de backup.
    
- Implementar EDR e treinamento contra phishing.
    
- Revisar o plano de resposta a incidentes.

## Uma análise de risco identificou que a organização está vulnerável a ataques de phishing. Como desenvolver um plano para reduzir esse risco?

Um plano de mitigação contra phishing deve abordar pessoas, processos e tecnologia:

**1. Treinamento e Conscientização:**

    
- Campanhas educativas contínuas com simulações.
    
- Orientação sobre como identificar e reportar mensagens suspeitas.

**2. Controles Técnicos:**

    
- Implementar SPF, DKIM e DMARC para autenticação de e-mails.
    
- Uso de filtros antiphishing e soluções de sandboxing.
    
- Ativação de autenticação multifator (MFA).

**3. Processos:**

    
- Criação de canal de denúncia interno.
    
- Resposta rápida a eventos de phishing detectados.

**4. Monitoramento e Melhoria Contínua:**

    
- Coleta de métricas (ex: taxa de cliques em phishing simulado).
    
- Ajustes constantes nas regras de filtragem.

A ISO/IEC 27002 recomenda controles específicos para proteção contra engenharia social, enquanto a NIST SP 800-177 aborda boas práticas para segurança de e-mail.

## Durante uma revisão de segurança, foi descoberto que a empresa não possui um sistema eficaz para monitorar ameaças emergentes. Como você estruturaria um programa de inteligência de ameaças para essa organização?

A criação de um programa de Threat Intelligence deve seguir os princípios da ISO/IEC 27010 e NIST SP 800-150. A estrutura sugerida é:

**1. Definição de objetivos:**

    
- Identificar os tipos de ameaças mais relevantes ao negócio.
    
- Priorizar ativos críticos.

**2. Fontes de coleta:**

    
- OSINT, feeds comerciais, ISACs, CERTs e logs internos.
    
- Parcerias com setores estratégicos e órgãos de segurança.

**3. Análise e Enriquecimento:**

    
- Classificação de IoCs e correlação com eventos locais.
    
- Uso de frameworks como MITRE ATT\&CK.

**4. Disseminação e Resposta:**

    
- Compartilhamento de relatórios e alertas com áreas técnicas e executivas.
    
- Integração com SIEMs, EDRs e planos de resposta a incidentes.

**5. Melhoria Contínua:**

    
- Reavaliação periódica das fontes e das capacidades de análise.
    
- Indicadores de desempenho e lições aprendidas.

## Uma organização deseja alinhar seu programa de segurança da informação com seus objetivos de negócios. Quais são os passos necessários para garantir esse alinhamento e como ele pode impactar a tomada de decisões estratégicas?

O alinhamento entre segurança da informação e objetivos de negócio é uma exigência implícita da ISO/IEC 27001 e fortemente recomendado pelo COBIT e NIST Cybersecurity Framework. Os passos incluem:

**1. Entendimento do negócio:**

    
- Mapear processos críticos, requisitos legais e expectativas dos stakeholders.
    
- Identificar os riscos que impactam diretamente os objetivos estratégicos.

**2. Governança e Integração:**

    
- Incluir a segurança da informação no planejamento corporativo.
    
- Estabelecer uma governança com envolvimento da alta direção.

**3. Métricas orientadas a valor:**

    
- Definir KPIs, KRIs e KGIs que demonstrem a contribuição da segurança.
    
- Priorizar projetos de segurança com base em ROI e risco residual.

**4. Comunicação estratégica:**

    
- Traduzir riscos técnicos em impactos financeiros e reputacionais.
    
- Demonstrar como a segurança possibilita inovação e continuidade.

**Impacto na tomada de decisão:**

    
- Redução de riscos operacionais.
    
- Aumento da resiliência e vantagem competitiva.
    
- Apoio à transformação digital segura.

thebibliography99

iso27001
ABNT NBR ISO/IEC 27001:2022. *Tecnologia da informação — Técnicas de segurança — Sistemas de gestão de segurança da informação — Requisitos*.

iso27002
ABNT NBR ISO/IEC 27002:2022. *Tecnologia da informação — Técnicas de segurança — Código de prática para controles de segurança da informação*.

iso27005
ISO/IEC 27005:2022. *Information technology — Security techniques — Information security risk management*.

iso27035
ISO/IEC 27035-1:2016. *Information technology — Security techniques — Information security incident management — Part 1: Principles of incident management*.

iso27036
ISO/IEC 27036:2013. *Information security for supplier relationships*.

iso27010
ISO/IEC 27010:2015. *Information security management for inter-sector and inter-organizational communications*.

nist80061
NIST Special Publication 800-61 Revision 2. *Computer Security Incident Handling Guide*. Gaithersburg: National Institute of Standards and Technology (NIST), 2012.

nist80050
NIST Special Publication 800-50. *Building an Information Technology Security Awareness and Training Program*. 2003.

nist80030
NIST Special Publication 800-30 Revision 1. *Guide for Conducting Risk Assessments*. 2012.

nist800150
NIST Special Publication 800-150. *Guide to Cyber Threat Information Sharing*. 2016.

nist800161
NIST Special Publication 800-161 Revision 1. *Cybersecurity Supply Chain Risk Management Practices for Systems and Organizations*. 2022.

nistframework
NIST Cybersecurity Framework 2.0. *Framework for Improving Critical Infrastructure Cybersecurity*. 2024.

lgpd
Lei Geral de Proteção de Dados Pessoais – LGPD (Lei nº 13.709/2018). *Presidência da República Federativa do Brasil*.

gdpr
General Data Protection Regulation – GDPR. *Regulation (EU) 2016/679 of the European Parliament and of the Council*. 2016.

mitreattack
MITRE ATT\&CK Framework. *https://attack.mitre.org/*. Acesso em: 2025.

cobit
ISACA. *COBIT 2019 Framework: Governance and Management Objectives*. ISACA, 2019.

thebibliography
