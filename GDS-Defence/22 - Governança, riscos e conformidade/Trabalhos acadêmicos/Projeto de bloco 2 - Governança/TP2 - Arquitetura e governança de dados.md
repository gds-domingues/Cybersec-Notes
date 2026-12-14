---
tipo: trabalho-academico
titulo_original: Projeto de Bloco 2 —  TP2
arquivo_origem: 99 - Anexos/Projeto_de_Bloco_2___TP2.zip
sha256_origem: 77ab072b7220990988e565d84a7e773ee324045b9d6f7202f8e43585c12dacbd
estado_documento: material-importado
quantidade_arquivos: 3
areas_relacionadas:
- area/arquitetura-e-engenharia-de-seguranca
- area/seguranca-de-dados-e-privacidade
tags:
- area/governanca-riscos-e-conformidade
- tipo/trabalho-academico
- origem/anexo
- tecnologia/siem
- estudo/trabalho
- tema/risco-e-governanca
- tema/privacidade
classificacao_revisada: true
cobertura_conteudo: completa
responsavel: gds_area_22
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Cotejar a conversão com o ZIP/PDF original e verificar se tabelas, figuras, código e entregáveis foram preservados.
id_pratica: gds-22-7f4dbf01cb
titulo_pratica: Arquitetura e governança de dados
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/governanca-riscos-e-conformidade
- area/seguranca-de-dados-e-privacidade
- area/continuidade-e-resiliencia
- area/inteligencia-de-ameacas-e-osint
- tema/siem
- tema/privacidade
- tema/seguranca-web
competencias:
- Mapear ativos
- Gerir metadados
pre_requisitos:
- Modelagem de dados
- Classificação da informação
entrega_esperada: Diagrama de arquitetura com catálogo dos dados críticos e responsáveis.
criterios_avaliacao:
- Identifica origem, transformação e destino dos dados prioritários.
- Associa regras de qualidade e acesso a evidências de controle.
papel_estudo: trabalho
disciplina: Projeto de bloco 2 - Governança
etapa: TP2
temas_anteriores:
- tema/seguranca-web
areas_importadas:
- area/governanca-riscos-e-conformidade
- area/seguranca-de-dados-e-privacidade
- area/continuidade-e-resiliencia
- area/inteligencia-de-ameacas-e-osint
areas_de_origem:
- 05 - Arquitetura e engenharia de segurança
- 11 - Segurança de dados e privacidade
area_principal: 22 - Governança, riscos e conformidade
ordem_etapa: 20
---
# Projeto de bloco 2 - Governança · TP2 - Arquitetura e governança de dados

[[00 - Início e mapas/Faculdade/Disciplina - Projeto de bloco 2 - Governança|Projeto de bloco 2 - Governança]]  ·  [[22 - Governança, riscos e conformidade/Trabalhos acadêmicos/Projeto de bloco 2 - Governança/Mapas/Mapa mental - TP2 - Arquitetura e governança de dados|Mapa mental]]

Pacote original: [[99 - Anexos/Projeto_de_Bloco_2___TP2.zip]]. Arquivos internos: 3. SHA-256: 77ab072b7220990988e565d84a7e773ee324045b9d6f7202f8e43585c12dacbd.

## Mapas relacionados

- Área principal · [[22 - Governança, riscos e conformidade/Mapa - Governança, riscos e conformidade|Governança, riscos e conformidade]]
- Conexões · [[05 - Arquitetura e engenharia de segurança/Mapa - Arquitetura e engenharia de segurança|Arquitetura e engenharia de segurança]]  ·  [[11 - Segurança de dados e privacidade/Mapa - Segurança de dados e privacidade|Segurança de dados e privacidade]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Projeto_de_Bloco_2___TP2. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Projeto_de_Bloco_2___TP2/main.tex (7002 bytes, SHA-256 bc8dbbb7387b04595d077fab66fbfb27b30cf318f1f55e396ca33e7d06c597a1)
- tableConvert.com_n9u3rn.tex → 99 - Anexos/Extraídos/Projeto_de_Bloco_2___TP2/tableConvert.com_n9u3rn.tex (130596 bytes, SHA-256 8f6410c4810c19fd80cacc27f0645c5682fcf389dad21934f9e0c1cac2c61498)
- CSET+Export+-+ACET+00000+033125.tex → 99 - Anexos/Extraídos/Projeto_de_Bloco_2___TP2/CSET+Export+-+ACET+00000+033125.tex (583765 bytes, SHA-256 888e5bff16b6a72de26d530200216002e8f784a091b9fca8a76a1745c88fe0db)

## main.tex

\titleGM % Título gerado pelo comando personalizado
 % Geração automática do índice

## Introdução
Este estudo de caso aborda a aplicação de princípios de governança em segurança da informação no contexto de uma empresa de consultoria especializada em ativos digitais e criptomoedas. Com a crescente complexidade e criticidade dos ativos digitais, torna-se essencial garantir a proteção, rastreabilidade e integridade dos dados operacionais e estratégicos da empresa.

## Contexto da Empresa

### Perfil
A empresa alvo do estudo é uma consultoria de médio porte com foco em estratégias de investimento em criptomoedas, análise de blockchain e serviços de segurança para transações digitais. A empresa atua globalmente e armazena informações sensíveis de clientes, além de manter sistemas internos altamente dependentes de dados estruturados e não estruturados.

### Objetivo do Projeto
Desenvolver uma estratégia abrangente de segurança da informação e governança de dados, que cubra desde a identificação de ameaças e vulnerabilidades até a implementação de uma arquitetura de dados robusta, com ênfase em metadados, linhagem de dados e conformidade regulatória.

## Análise de Ameaças e Vulnerabilidades

### Metodologia Utilizada
Foram utilizadas as metodologias:

    
- **OWASP Risk Assessment Framework**
    
- **NIST SP 800-30 (Risk Assessment)**
    
- **ISO/IEC 27005:2018**

### Ameaças Identificadas

    
- Ataques de ransomware visando carteiras digitais.
    
- Exfiltração de dados sensíveis via APIs mal configuradas.
    
- Comprometimento de credenciais administrativas em ambientes em nuvem.

### Vulnerabilidades Críticas

    
- Ausência de autenticação multifator em painéis administrativos.
    
- Armazenamento de chaves privadas sem criptografia adequada.
    
- Falta de segregação de dados em ambientes de teste e produção.

## Proposta de Arquitetura de Dados

### Princípios da Arquitetura
A arquitetura de dados proposta é baseada em:

    
- **Confidencialidade, Integridade e Disponibilidade (CIA)**
    
- **Zero Trust Architecture**
    
- **Data-Centric Security Model**

### Componentes da Arquitetura

    
- **Data Lake** segmentado com controle de acesso baseado em funções (RBAC).
    
- **Data Catalog** com classificação automatizada de sensibilidade dos dados.
    
- **ETL seguro** com verificação de integridade e logs assinados digitalmente.

## Gerenciamento de Metadados

### Objetivos

    
- Garantir a governança sobre os ativos de dados.
    
- Proporcionar rastreabilidade e reprodutibilidade das análises.

### Implementação

    
- Ferramenta de gerenciamento de metadados baseada em Apache Atlas.
    
- Integração com serviços de nuvem (AWS Glue, Azure Purview).
    
- Monitoramento contínuo de alterações em dicionários de dados.

## Linhagem de Dados (Data Lineage)

### Importância
A linhagem de dados permite:

    
- Rastrear a origem e o destino de dados críticos.
    
- Detectar inconsistências na transformação de dados.
    
- Demonstrar conformidade durante auditorias.

### Ferramentas Utilizadas

    
- Apache Atlas para visualização de dependências.
    
- OpenLineage integrado a pipelines de dados com Apache Airflow.

## Gestão de Programas de Segurança

### Governança e Políticas

    
- Implementação da ISO/IEC 27001:2022 como base.
    
- Criação de comitê interno de segurança e privacidade.
    
- Política de classificação e manuseio de dados sensíveis.

### Educação e Conscientização

    
- Treinamentos mensais sobre boas práticas de segurança.
    
- Simulações de phishing e campanhas de conscientização.

## Conformidade Regulatória

### Leis e Normas Aplicadas

    
- Lei Geral de Proteção de Dados (LGPD).
    
- General Data Protection Regulation (GDPR).
    
- Requisitos da SEC e FINRA (caso EUA).

### Práticas Implementadas

    
- Registro de consentimento e base legal de tratamento.
    
- Anonimização de dados em ambientes não produtivos.
    
- Auditorias periódicas e relatórios de impacto à proteção de dados.

## Resultados Obtidos

    
- Redução de 90\% nas falhas de conformidade em auditorias internas.
    
- Detecção e mitigação de ameaças em tempo real com SIEM.
    
- Aumento da maturidade em governança de dados e segurança da informação.

## Conclusão
O estudo de caso evidenciou a importância de uma abordagem integrada para governança e segurança da informação em ambientes de alta complexidade como os de consultoria em criptomoedas. A implementação de uma arquitetura de dados segura, aliada à rastreabilidade e à conformidade regulatória, posicionou a empresa de forma resiliente frente aos desafios do setor.

## Respostas das perguntas do Assessment

Encontra-se no arquivo excel junto do trabalho

## tableConvert.com_n9u3rn.tex

table[!ht]
    \centering
    tabular|l|l|l|l|l|l|l|l|l|l|l|l|l|l|l|
    \hline
        Question\_Id & Question\_Group\_Heading & Simple\_Question & Requirement\_Title & Answer\_Text & Mark\_For\_Review & Is\_Question & Is\_Requirement & Is\_Maturity & Is\_Component & Is\_Framework & Answer\_Id & Comment & Alternate\_Justification & Component\_Guid 
 \hline
        172 &   & Designated members of management are held accountable by the board or an appropriate board committee for implementing and managing the information security and business continuity programs. &   & Y & False & False & False & True & False & False & 10210 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        173 &   & Information security risks are discussed in management meetings when prompted by highly visible cyber events or regulatory alerts. &   & Y & False & False & False & True & False & False & 10211 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        174 &   & Management provides a written report on the overall status of the information security and business continuity programs to the board or an appropriate board committee at least annually. &   & Y & False & False & False & True & False & False & 10212 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        175 &   & The budgeting process includes information security related expenses and tools. &   & Y & False & False & False & True & False & False & 10213 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        176 &   & Management considers the risks posed by other critical infrastructures (e.g., telecommunications, energy) to the institution. &   & Y & False & False & False & True & False & False & 10214 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        177 &   & At least annually, the board or an appropriate board committee reviews 

and approves the institution񳠣ybersecurity program. &   & Y & False & False & False & True & False & False & 10215 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        178 &   & Management is responsible for ensuring compliance with legal and regulatory requirements related to cybersecurity. &   & Y & False & False & False & True & False & False & 10216 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        179 &   & Cybersecurity tools and staff are requested through the budget process. &   & Y & False & False & False & True & False & False & 10217 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        180 &   & There is a process to formally discuss and estimate potential expenses associated with cybersecurity incidents as part of the budgeting process. &   & Y & False & False & False & True & False & False & 10218 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        181 &   & The board or an appropriate board committee has cybersecurity expertise or engages experts to assist with oversight responsibilities. &   & Y & False & False & False & True & False & False & 10219 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        182 &   & The standard board meeting package includes reports and metrics that go beyond events and incidents to address threat intelligence trends and the institution񳠳ecurity posture. &   & Y & False & False & False & True & False & False & 10220 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        183 &   & The institution has a cyber risk appetite statement approved by the board or an appropriate board committee. &   & Y & False & False & False & True & False & False & 10221 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        184 &   & Cyber risks that exceed the risk appetite are escalated to management. &   & Y & False & False & False & True & False & False & 10222 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        185 &   & The board or an appropriate board committee ensures management񳠡nnual cybersecurity self-assessment evaluates the institution񳠡bility to meet its cyber risk management standards. &   & Y & False & False & False & True & False & False & 10223 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        186 &   & The board or an appropriate board committee reviews and approves management񳠰rioritization and resource allocation decisions based on the results of the cyber assessments. &   & Y & False & False & False & True & False & False & 10224 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        187 &   & The board or an appropriate board committee ensures management takes appropriate actions to address changing cyber risks or significant cybersecurity issues. &   & Y & False & False & False & True & False & False & 10225 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        188 &   & The budget process for requesting additional cybersecurity staff and tools is integrated into business units񠢵dget processes. &   & Y & False & False & False & True & False & False & 10226 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        189 &   & The board or board committee approved cyber risk appetite statement is part of the enterprise-wide risk appetite statement. &   & Y & False & False & False & True & False & False & 10227 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        190 &   & Management has a formal process to continuously improve cybersecurity oversight. &   & Y & False & False & False & True & False & False & 10228 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        191 &   & The budget process for requesting additional cybersecurity staff and tools maps current resources and tools to the cybersecurity strategy. &   & Y & False & False & False & True & False & False & 10229 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        192 &   & Management and the board or an appropriate board committee hold business units accountable for effectively managing all cyber risks associated with their activities. &   & Y & False & False & False & True & False & False & 10230 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        193 &   & Management identifies root cause(s) when cyber-attacks result in material loss. &   & Y & False & False & False & True & False & False & 10231 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        194 &   & The board or an appropriate board committee ensures that management񳠡ctions consider the cyber risks that the institution poses to the financial sector. &   & NA & False & False & False & True & False & False & 10232 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        195 &   & The board or an appropriate board committee discusses ways for management to develop cybersecurity improvements that may be adopted sector-wide. &   & Y & False & False & False & True & False & False & 10233 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        196 &   & The board or an appropriate board committee verifies that management񳠡ctions consider the cyber risks that the institution poses to other critical infrastructures (e.g., telecommunications, energy). &   & Y & False & False & False & True & False & False & 10234 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        197 &   & The institution has an information security strategy that integrates technology, policies, procedures, and training to mitigate risk. &   & Y & False & False & False & True & False & False & 10235 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        198 &   & The institution has policies commensurate with its risk and complexity that address the concepts of information technology risk management. &   & Y & False & False & False & True & False & False & 10236 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        199 &   & The institution has policies commensurate with its risk and complexity that address the concepts of threat information sharing. &   & Y & False & False & False & True & False & False & 10237 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        200 &   & The institution has board-approved policies commensurate with its risk and complexity that address information security. &   & Y & False & False & False & True & False & False & 10238 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        201 &   & The institution has policies commensurate with its risk and complexity that address the concepts of external dependency or third-party management. &   & Y & False & False & False & True & False & False & 10239 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        202 &   & The institution has policies commensurate with its risk and complexity that address the concepts of incident response and resilience. &   & Y & False & False & False & True & False & False & 10240 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        203 &   & All elements of the information security program are coordinated enterprise-wide. &   & Y & False & False & False & True & False & False & 10241 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        204 &   & The institution augmented its information security strategy to incorporate cybersecurity and resilience. &   & Y & False & False & False & True & False & False & 10242 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        205 &   & The institution has a formal cybersecurity program that is based on technology and security industry standards or benchmarks. &   & Y & False & False & False & True & False & False & 10243 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        206 &   & A formal process is in place to update policies as the institution񳠩nherent risk profile changes. &   & Y & False & False & False & True & False & False & 10244 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        207 &   & The institution has a comprehensive set of policies commensurate with its risk and complexity that address the concepts of threat intelligence. &   & NA & False & False & False & True & False & False & 10245 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        208 &   & Management periodically reviews the cybersecurity strategy to address evolving cyber threats and changes to the institution񳠩nherent risk profile. &   & N & False & False & False & True & False & False & 10246 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        209 &   & The cybersecurity strategy is incorporated into, or conceptually fits within, the institution񳠥nterprise-wide risk management strategy. &   & Y & False & False & False & True & False & False & 10247 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        210 &   & Management links strategic cybersecurity objectives to tactical goals. &   & Y & False & False & False & True & False & False & 10248 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        211 &   & A formal process is in place to cross-reference and simultaneously update all policies related to cyber risks across business lines. &   & N & False & False & False & True & False & False & 10249 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        212 &   & The cybersecurity strategy outlines the institution񳠦uture state of cybersecurity with short-term and long-term perspectives. &   & N & False & False & False & True & False & False & 10250 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        213 &   & Industry-recognized cybersecurity standards are used as sources during the analysis of cybersecurity program gaps. &   & N & False & False & False & True & False & False & 10251 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        214 &   & The cybersecurity strategy identifies and communicates the institution񳠲ole as a component of critical infrastructure in the financial services industry. &   & N & False & False & False & True & False & False & 10252 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        215 &   & The risk appetite is informed by the institution񳠲ole in critical infrastructure. &   & N & False & False & False & True & False & False & 10253 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        216 &   & Management is continuously improving the existing cybersecurity program to adapt as the desired cybersecurity target state changes. &   & N & False & False & False & True & False & False & 10254 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        217 &   & The cybersecurity strategy identifies and communicates the institution's role as it relates to other critical infrastructures. &   & N & False & False & False & True & False & False & 10255 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        218 &   & An inventory of organizational assets (e.g., hardware, software, data, and systems hosted externally) is maintained. &   & Y & False & False & False & True & False & False & 10256 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        219 &   & Organizational assets (e.g., hardware, systems, data, and applications) are prioritized for protection based on the data classification and business value. &   & Y & False & False & False & True & False & False & 10257 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        220 &   & Management assigns accountability for maintaining an inventory of organizational assets. &   & Y & False & False & False & True & False & False & 10258 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        221 &   & A change management process is in place to request and approve changes to systems configurations, hardware, software, applications, and security tools. &   & Y & False & False & False & True & False & False & 10259 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        222 &   & The asset inventory, including identification of critical assets, is updated at least annually to address new, relocated, re-purposed, and sunset assets. &   & Y & False & False & False & True & False & False & 10260 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        223 &   & The institution has a documented asset life-cycle process that considers whether assets to be acquired have appropriate security safeguards. &   & Y & False & False & False & True & False & False & 10261 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        224 &   & The institution proactively manages system EOL (e.g., replacement) to limit security risks. &   & Y & False & False & False & True & False & False & 10262 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        225 &   & Changes are formally approved by an individual or committee with appropriate authority and with separation of duties. &   & Y & False & False & False & True & False & False & 10263 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        226 &   & Baseline configurations cannot be altered without a formal change request, documented approval, and an assessment of security implications. &   & N & False & False & False & True & False & False & 10264 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        227 &   & A formal IT change management process requires cybersecurity risk to be evaluated during the analysis, approval, testing, and reporting of changes. &   & N & False & False & False & True & False & False & 10265 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        228 &   & Supply chain risk is reviewed before the acquisition of mission-critical information systems including system components. &   & N & False & False & False & True & False & False & 10266 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        229 &   & Automated tools enable tracking, updating, asset prioritizing, and custom reporting of the asset inventory. &   & N & False & False & False & True & False & False & 10267 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        230 &   & Automated processes are in place to detect and block unauthorized changes to software and hardware. &   & Y & False & False & False & True & False & False & 10268 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        231 &   & The change management system uses thresholds to determine when a risk assessment of the impact of the change is required. &   & N & False & False & False & True & False & False & 10269 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        232 &   & A formal change management function governs decentralized or highly distributed change requests and identifies and measures security risks that may cause increased exposure to cyber-attack. &   & Y & False & False & False & True & False & False & 10270 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        233 &   & Comprehensive automated enterprise tools are implemented to detect and block unauthorized changes to software and hardware. &   & Y & False & False & False & True & False & False & 10271 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        234 &   & An information security and business continuity risk management function(s) exists within the institution. &   & Y & False & False & False & True & False & False & 10272 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        235 &   & The risk management program incorporates cyber risk identification, measurement, mitigation, monitoring, and reporting. &   & Y & False & False & False & True & False & False & 10273 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        236 &   & Management reviews and uses the results of audits to improve existing cybersecurity policies, procedures, and controls. &   & Y & False & False & False & True & False & False & 10274 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        237 &   & Management monitors moderate and high residual risk issues from the cybersecurity risk assessment until items are addressed. &   & Y & False & False & False & True & False & False & 10275 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        238 &   & The cybersecurity function has a clear reporting line that does not present a conflict of interest. &   & Y & False & False & False & True & False & False & 10276 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        239 &   & The risk management program specifically addresses cyber risks beyond the boundaries of the technological impacts (e.g., financial, strategic, regulatory, compliance). &   & Y & False & False & False & True & False & False & 10277 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        240 &   & Benchmarks or target performance metrics have been established for showing improvements or regressions of the security posture over time. &   & Y & False & False & False & True & False & False & 10278 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        241 &   & Management uses the results of independent audits and reviews to improve cybersecurity. &   & N & False & False & False & True & False & False & 10279 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        242 &   & There is a process to analyze and assign potential losses and related expenses, by cost center, associated with cybersecurity incidents. &   & N & False & False & False & True & False & False & 10280 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        243 &   & Cybersecurity metrics are used to facilitate strategic decision-making and funding in areas of need. &   & N & False & False & False & True & False & False & 10281 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        244 &   & Independent risk management sets and monitors cyber-related risk limits for business units. &   & N & False & False & False & True & False & False & 10282 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        245 &   & Independent risk management staff escalates to management and the board or an appropriate board committee significant discrepancies from business unit񳠡ssessments of cyber-related risk. &   & N & False & False & False & True & False & False & 10283 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        246 &   & A process is in place to analyze the financial impact cyber incidents have on the institution񳠣apital. &   & N & False & False & False & True & False & False & 10284 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        247 &   & The cyber risk data aggregation and real-time reporting capabilities support the institution񳠯ngoing reporting needs, particularly during cyber incidents. &   & N & False & False & False & True & False & False & 10285 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        248 &   & The risk management function identifies and analyzes commonalities in cyber events that occur both at the institution and across other sectors to enable more predictive risk management. &   & N & False & False & False & True & False & False & 10286 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        249 &   & A process is in place to analyze the financial impact that a cyber incident at the institution may have across the financial sector. &   & N & False & False & False & True & False & False & 10287 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        250 &   & A risk assessment focused on safeguarding customer information identifies reasonable and foreseeable internal and external threats, the likelihood and potential damage of threats, and the sufficiency of policies, procedures, and customer information systems. &   & Y & False & False & False & True & False & False & 10288 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        251 &   & The risk assessment identifies internet-based systems and high-risk transactions that warrant additional authentication controls. &   & Y & False & False & False & True & False & False & 10289 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        252 &   & The risk assessment is updated to address new technologies, products, services, and connections before deployment. &   & Y & False & False & False & True & False & False & 10290 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        253 &   & Risk assessments are used to identify the cybersecurity risks stemming from new products, services, or relationships. &   & Y & False & False & False & True & False & False & 10291 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        254 &   & The focus of the risk assessment has expanded beyond customer information to address all information assets. &   & Y & False & False & False & True & False & False & 10292 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        255 &   & The risk assessment considers the risk of using EOL software and hardware components. &   & Y & False & False & False & True & False & False & 10293 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        256 &   & The risk assessment is adjusted to consider widely known risks or risk management practices. &   & Y & False & False & False & True & False & False & 10294 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        257 &   & An enterprise-wide risk management function incorporates cyber threat analysis and specific risk exposure as part of the enterprise risk assessment. &   & Y & False & False & False & True & False & False & 10295 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        258 &   & The risk assessment is updated in real time as changes to the risk profile occur, new applicable standards are released or updated, and new exposures are anticipated. &   & Y & False & False & False & True & False & False & 10296 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        259 &   & The institution uses information from risk assessments to predict threats and drive real-time responses. &   & Y & False & False & False & True & False & False & 10297 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        260 &   & Advanced or automated analytics offer predictive information and real-time risk metrics. &   & Y & False & False & False & True & False & False & 10298 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        261 &   & Independent audit or review evaluates policies, procedures, and controls across the institution for significant risks and control issues associated with the institution's operations, including risks in new products, emerging technologies, and information systems. &   & Y & False & False & False & True & False & False & 10299 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        262 &   & The independent audit function validates controls related to the storage or transmission of confidential data. &   & Y & False & False & False & True & False & False & 10300 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        263 &   & Logging practices are independently reviewed periodically to ensure appropriate log management (e.g., access controls, retention, and maintenance). &   & Y & False & False & False & True & False & False & 10301 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        264 &   & Issues and corrective actions from internal audits and independent testing/assessments are formally tracked to ensure procedures and control lapses are resolved in a timely manner. &   & Y & False & False & False & True & False & False & 10302 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        265 &   & The independent audit function validates that the risk management function is commensurate with the institution񳠲isk and complexity. &   & Y & False & False & False & True & False & False & 10303 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        266 &   & The independent audit function validates that the institution񳠴hreat information sharing is commensurate with the institution񳠲isk and complexity. &   & Y & False & False & False & True & False & False & 10304 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        267 &   & The independent audit function validates that the institution񳠣ybersecurity controls function is commensurate with the institution񳠲isk and complexity. &   & Y & False & False & False & True & False & False & 10305 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        268 &   & The independent audit function validates that the institution񳠴hird-party relationship management is commensurate with the institution񳠲isk and complexity. &   & Y & False & False & False & True & False & False & 10306 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        269 &   & The independent audit function validates that the institution񳠩ncident response program and resilience are commensurate with the institution񳠲isk and complexity. &   & N & False & False & False & True & False & False & 10307 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        270 &   & A formal process is in place for the independent audit function to update its procedures based on changes to the institution񳠩nherent risk profile. &   & N & False & False & False & True & False & False & 10308 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        271 &   & The independent audit function validates that the institution񳠴hreat intelligence and collaboration are commensurate with the institution񳠲isk and complexity. &   & N & False & False & False & True & False & False & 10309 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        272 &   & The independent audit function regularly reviews management񳠣yber risk appetite statement. &   & N & False & False & False & True & False & False & 10310 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        273 &   & Independent audits or reviews are used to identify gaps in existing security capabilities and expertise. &   & NA & False & False & False & True & False & False & 10311 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        274 &   & A formal process is in place for the independent audit function to update its procedures based on changes to the evolving threat landscape across the sector. &   & NA & False & False & False & True & False & False & 10312 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        275 &   & The independent audit function regularly reviews the institution񳠣yber risk appetite statement in comparison to assessment results and incorporates gaps into the audit strategy. &   & NA & False & False & False & True & False & False & 10313 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        276 &   & Independent audits or reviews are used to identify cybersecurity weaknesses, root causes, and the potential impact to business units. &   & NA & False & False & False & True & False & False & 10314 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        277 &   & A formal process is in place for the independent audit function to update its procedures based on changes to the evolving threat landscape across other sectors the institution depends upon. &   & NA & False & False & False & True & False & False & 10315 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        278 &   & The independent audit function uses sophisticated data mining tools to perform continuous monitoring of cybersecurity processes or controls. &   & N & False & False & False & True & False & False & 10316 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        279 &   & Information security roles and responsibilities have been identified. &   & Y & False & False & False & True & False & False & 10317 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        280 &   & Processes are in place to identify additional expertise needed to improve information security defenses. &   & Y & False & False & False & True & False & False & 10318 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        281 &   & A formal process is used to identify cybersecurity tools and expertise that may be needed. &   & Y & False & False & False & True & False & False & 10319 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        282 &   & Management with appropriate knowledge and experience leads the institution's cybersecurity efforts. &   & Y & False & False & False & True & False & False & 10320 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        283 &   & Staff with cybersecurity responsibilities have the requisite qualifications to perform the necessary tasks of the position. &   & Y & False & False & False & True & False & False & 10321 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        284 &   & Employment candidates, contractors, and third parties are subject to background verification proportional to the confidentiality of the data accessed, business requirements, and acceptable risk. &   & Y & False & False & False & True & False & False & 10322 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        285 &   & The institution has a program for talent recruitment, retention, and succession planning for the cybersecurity and resilience staffs. &   & Y & False & False & False & True & False & False & 10323 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        286 &   & The institution benchmarks its cybersecurity staffing against peers to identify whether its recruitment, retention, and succession planning are commensurate. &   & Y & False & False & False & True & False & False & 10324 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        287 &   & Dedicated cybersecurity staff develops, or contributes to developing, integrated enterprise-level security and cyber defense strategies. &   & Y & False & False & False & True & False & False & 10325 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        288 &   & The institution actively partners with industry associations and academia to inform curricula based on future cybersecurity staffing needs of the industry. &   & Y & False & False & False & True & False & False & 10326 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        289 &   & Annual information security training is provided. &   & Y & False & False & False & True & False & False & 10327 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        290 &   & Annual information security training includes incident response, current cyber threats (e.g., phishing, spear phishing, social engineering, and mobile security), and emerging issues. &   & Y & False & False & False & True & False & False & 10328 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        291 &   & Situational awareness materials are made available to employees when prompted by highly visible cyber events or by regulatory alerts. &   & Y & False & False & False & True & False & False & 10329 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        292 &   & Customer awareness materials are readily available (e.g., DHS񠃹bersecurity Awareness Month materials). &   & Y & False & False & False & True & False & False & 10330 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        293 &   & The institution has a program for continuing cybersecurity training and skill development for cybersecurity staff. &   & Y & False & False & False & True & False & False & 10331 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        294 &   & Management is provided cybersecurity training relevant to their job responsibilities. &   & Y & False & False & False & True & False & False & 10332 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        295 &   & Employees with privileged account permissions receive additional cybersecurity training commensurate with their levels of responsibility. &   & Y & False & False & False & True & False & False & 10333 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        296 &   & Business units are provided cybersecurity training relevant to their particular business risks. &   & Y & False & False & False & True & False & False & 10334 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        297 &   & The institution validates the effectiveness of training (e.g., social engineering or phishing tests). &   & Y & False & False & False & True & False & False & 10335 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        298 &   & Management incorporates lessons learned from social engineering and phishing exercises to improve the employee awareness programs. &   & Y & False & False & False & True & False & False & 10336 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        299 &   & Cybersecurity awareness information is provided to retail customers and commercial clients at least annually. &   & Y & False & False & False & True & False & False & 10337 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        300 &   & Business units are provided cybersecurity training relevant to their particular business risks, over and above what is required of the institution as a whole. &   & Y & False & False & False & True & False & False & 10338 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        301 &   & The institution routinely updates its training to security staff to adapt to new threats. &   & Y & False & False & False & True & False & False & 10339 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        302 &   & Independent directors are provided with cybersecurity training that addresses how complex products, services, and lines of business affect the institution's cyber risk. &   & Y & False & False & False & True & False & False & 10340 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        303 &   & Key performance indicators are used to determine whether training and awareness programs positively influence behavior. &   & Y & False & False & False & True & False & False & 10341 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        304 &   & Management holds employees accountable for complying with the information security program. &   & Y & False & False & False & True & False & False & 10342 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        305 &   & The institution has formal standards of conduct that hold all employees accountable for complying with cybersecurity policies and procedures. &   & Y & False & False & False & True & False & False & 10343 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        306 &   & Cyber risks are actively discussed at business unit meetings. &   & Y & False & False & False & True & False & False & 10344 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        307 &   & Employees have a clear understanding of how to identify and escalate potential cybersecurity issues. &   & Y & False & False & False & True & False & False & 10345 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        308 &   & Management ensures performance plans are tied to compliance with cybersecurity policies and standards in order to hold employees accountable. &   & Y & False & False & False & True & False & False & 10346 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        309 &   & The risk culture requires formal consideration of cyber risks in all business decisions. &   & Y & False & False & False & True & False & False & 10347 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        310 &   & Cyber risk reporting is presented and discussed at the independent risk management meetings. &   & Y & False & False & False & True & False & False & 10348 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        311 &   & Management ensures continuous improvement of cyber risk cultural awareness. &   & Y & False & False & False & True & False & False & 10349 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        312 &   & The institution leads efforts to promote cybersecurity culture across the sector and to other sectors that they depend upon. &   & Y & False & False & False & True & False & False & 10350 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        313 &   & The institution belongs or subscribes to a threat and vulnerability information sharing source(s) that provides information on threats (e.g., Financial Services Information Sharing and Analysis Center [FS-ISAC], U.S. Computer Emergency Readiness Team [US-CERT]). &   & Y & False & False & False & True & False & False & 10351 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        314 &   & Threat information is used to monitor threats and vulnerabilities. &   & Y & False & False & False & True & False & False & 10352 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        315 &   & Threat information is used to enhance internal risk management and controls. &   & Y & False & False & False & True & False & False & 10353 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        316 &   & Threat information received by the institution includes analysis of tactics, patterns, and risk mitigation recommendations. &   & Y & False & False & False & True & False & False & 10354 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        317 &   & A formal threat intelligence program is implemented and includes subscription to threat feeds from external providers and internal sources. &   & Y & False & False & False & True & False & False & 10355 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        318 &   & Protocols are implemented for collecting information from industry peers and government. &   & Y & False & False & False & True & False & False & 10356 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        319 &   & A read-only, central repository of cyber threat intelligence is maintained. &   & N & False & False & False & True & False & False & 10357 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        320 &   & A cyber intelligence model is used for gathering threat information. &   & N & False & False & False & True & False & False & 10358 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        321 &   & Threat intelligence is automatically received from multiple sources in real time. &   & NA & False & False & False & True & False & False & 10359 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        322 &   & The institution񳠴hreat intelligence includes information related to geopolitical events that could increase cybersecurity threat levels. &   & N & False & False & False & True & False & False & 10360 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        323 &   & A threat analysis system automatically correlates threat data to specific risks and then takes risk-based automated actions while alerting management. &   & N & False & False & False & True & False & False & 10361 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        324 &   & The institution is investing in the development of new threat intelligence and collaboration mechanisms (e.g., technologies, business processes) that will transform how information is gathered and shared. &   & N & False & False & False & True & False & False & 10362 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        325 &   & Audit log records and other security event logs are reviewed and retained in a secure manner. &   & Y & False & False & False & True & False & False & 10363 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        326 &   & Computer event logs are used for investigations once an event has occurred. &   & Y & False & False & False & True & False & False & 10364 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        327 &   & A process is implemented to monitor threat information to discover emerging threats. &   & Y & False & False & False & True & False & False & 10365 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        328 &   & The threat information and analysis process is assigned to a specific group or individual. &   & Y & False & False & False & True & False & False & 10366 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        329 &   & Security processes and technology are centralized and coordinated in a Security Operations Center (SOC) or equivalent. &   & Y & False & False & False & True & False & False & 10367 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        330 &   & Monitoring systems operate continuously with adequate support for efficient incident handling. &   & Y & False & False & False & True & False & False & 10368 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        331 &   & A threat intelligence team is in place that evaluates threat intelligence from multiple sources for credibility, relevance, and exposure. &   & Y & False & False & False & True & False & False & 10369 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        332 &   & A profile is created for each threat that identifies the likely intent, capability, and target of the threat. &   & Y & False & False & False & True & False & False & 10370 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        333 &   & Threat information sources that address all components of the threat profile are prioritized and monitored. &   & N & False & False & False & True & False & False & 10371 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        334 &   & Threat intelligence is analyzed to develop cyber threat summaries including risks to the institution and specific actions for the institution to consider. &   & NA & False & False & False & True & False & False & 10372 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        335 &   & A dedicated cyber threat identification and analysis committee or team exists to centralize and coordinate initiatives and communications. &   & NA & False & False & False & True & False & False & 10373 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        336 &   & Formal processes have been defined to resolve potential conflicts in information received from sharing and analysis centers or other sources. &   & N & False & False & False & True & False & False & 10374 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        337 &   & Emerging internal and external threat intelligence and correlated log analysis are used to predict future attacks. &   & N & False & False & False & True & False & False & 10375 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        338 &   & Threat intelligence is viewed within the context of the institution's risk profile and risk appetite to prioritize mitigating actions in anticipation of threats. &   & N & False & False & False & True & False & False & 10376 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        339 &   & Threat intelligence is used to update architecture and configuration standards. &   & N & False & False & False & True & False & False & 10377 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        340 &   & The institution uses multiple sources of intelligence, correlated log analysis, alerts, internal traffic flows, and geopolitical events to predict potential future attacks and attack trends. &   & N & False & False & False & True & False & False & 10378 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        341 &   & Highest risk scenarios are used to predict threats against specific business targets. &   & N & False & False & False & True & False & False & 10379 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        342 &   & IT systems automatically detect configuration weaknesses based on threat intelligence and alert management so actions can be prioritized. &   & N & False & False & False & True & False & False & 10380 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        343 &   & Information security threats are gathered and shared with applicable internal employees. &   & Y & False & False & False & True & False & False & 10381 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        344 &   & Contact information for law enforcement and the regulator(s) is maintained and updated regularly. &   & Y & False & False & False & True & False & False & 10382 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        345 &   & Information about threats is shared with law enforcement and regulators when required or prompted. &   & Y & False & False & False & True & False & False & 10383 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        346 &   & A formal and secure process is in place to share threat and vulnerability information with other entities. &   & Y & False & False & False & True & False & False & 10384 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        347 &   & A representative from the institution participates in law enforcement or information-sharing organization meetings. &   & Y & False & False & False & True & False & False & 10385 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        348 &   & A formal protocol is in place for sharing threat, vulnerability, and incident information to employees based on their specific job function. &   & Y & False & False & False & True & False & False & 10386 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        349 &   & Information-sharing agreements are used as needed or required to facilitate sharing threat information with other financial sector organizations or third parties. &   & Y & False & False & False & True & False & False & 10387 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        350 &   & Information is shared proactively with the industry, law enforcement, regulators, and information-sharing forums. &   & NA & False & False & False & True & False & False & 10388 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        351 &   & A process is in place to communicate and collaborate with the public sector regarding cyber threats. &   & NA & False & False & False & True & False & False & 10389 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        352 &   & Management communicates threat intelligence with business risk context and specific risk management recommendations to the business units. &   & N & False & False & False & True & False & False & 10390 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        353 &   & Relationships exist with employees of peer institutions for sharing cyber threat intelligence. &   & N & False & False & False & True & False & False & 10391 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        354 &   & A network of trust relationships (formal and/or informal) has been established to evaluate information about cyber threats. &   & N & False & False & False & True & False & False & 10392 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        355 &   & A mechanism is in place for sharing cyber threat intelligence with business units in real time including the potential financial and operational impact of inaction. &   & N & False & False & False & True & False & False & 10393 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        356 &   & A system automatically informs management of the level of business risk specific to the institution and the progress of recommended steps taken to mitigate the risks. &   & N & False & False & False & True & False & False & 10394 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        357 &   & The institution is leading efforts to create new sector-wide information- sharing channels to address gaps in external-facing information-sharing mechanisms. &   & N & False & False & False & True & False & False & 10395 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        358 &   & Network perimeter defense tools (e.g., border router and firewall) are used. &   & Y & False & False & False & True & False & False & 10396 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        359 &   & Systems that are accessed from the Internet or by external parties are protected by firewalls or other similar devices. &   & Y & False & False & False & True & False & False & 10397 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        360 &   & All ports are monitored. &   & Y & False & False & False & True & False & False & 10398 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        361 &   & Up to date antivirus and anti-malware tools are used. &   & Y & False & False & False & True & False & False & 10399 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        362 &   & Systems configurations (for servers, desktops, routers, etc.) follow industry standards and are enforced. &   & Y & False & False & False & True & False & False & 10400 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        363 &   & Ports, functions, protocols and services are prohibited if no longer needed for business purposes. &   & Y & False & False & False & True & False & False & 10401 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        364 &   & Access to make changes to systems configurations (including virtual machines and hypervisors) is controlled and monitored. &   & Y & False & False & False & True & False & False & 10402 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        365 &   & Programs that can override system, object, network, virtual machine, and application controls are restricted. &   & N & False & False & False & True & False & False & 10403 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        366 &   & System sessions are locked after a pre-defined period of inactivity and are terminated after pre-defined conditions are met. &   & N & False & False & False & True & False & False & 10404 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        367 &   & Wireless network environments require security settings with strong encryption for authentication and transmission. (*N/A if there are no wireless networks.) &   & N & False & False & False & True & False & False & 10405 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        368 &   & There is a firewall at each Internet connection and between any Demilitarized Zone (DMZ) and internal network(s). &   & N & False & False & False & True & False & False & 10406 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        369 &   & Antivirus and intrusion detection/prevention systems (IDS/IPS) detect and block actual and attempted attacks or intrusions. &   & NA & False & False & False & True & False & False & 10407 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        370 &   & Technical controls prevent unauthorized devices, including rogue wireless access devices and removable media, from connecting to the internal network(s). &   & NA & False & False & False & True & False & False & 10408 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        371 &   & A risk-based solution is in place at the institution or Internet hosting provider to mitigate disruptive cyber-attacks (e.g., DDoS attacks). &   & N & False & False & False & True & False & False & 10409 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        372 &   & Guest wireless networks are fully segregated from the internal network(s). (*N/A if there are no wireless networks.) &   & N & False & False & False & True & False & False & 10410 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        373 &   & Domain Name System Security Extensions (DNSSEC) is deployed across the enterprise. &   & Y & False & False & False & True & False & False & 10411 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        374 &   & Critical systems supported by legacy technologies are regularly reviewed to identify for potential vulnerabilities, upgrade opportunities, or new defense layers. &   & Y & False & False & False & True & False & False & 10412 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        375 &   & Controls for unsupported systems are implemented and tested. &   & N & False & False & False & True & False & False & 10413 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        376 &   & The enterprise network is segmented in multiple, separate trust/security zones with defense-in-depth strategies (e.g., logical network segmentation, hard backups, air-gapping) to mitigate attacks. &   & N & False & False & False & True & False & False & 10414 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        377 &   & Security controls are used for remote access to all administrative consoles, including restricted virtual systems. &   & N & False & False & False & True & False & False & 10415 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        378 &   & Wireless network environments have perimeter firewalls that are implemented and configured to restrict unauthorized traffic. (*N/A if there are no wireless networks.) &   & N & False & False & False & True & False & False & 10416 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        379 &   & Wireless networks use strong encryption with encryption keys that are changed frequently. (*N/A if there are no wireless networks.) &   & N & False & False & False & True & False & False & 10417 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        380 &   & The broadcast range of the wireless network(s) is confined to institution-controlled boundaries. (*N/A if there are no wireless networks.) &   & Y & False & False & False & True & False & False & 10418 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        381 &   & Technical measures are in place to prevent the execution of unauthorized code on institution owned or managed devices, network infrastructure, and systems components. &   & Y & False & False & False & True & False & False & 10419 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        382 &   & Network environments and virtual instances are designed and configured to restrict and monitor traffic between trusted and untrusted zones. &   & NA & False & False & False & True & False & False & 10420 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        383 &   & Only one primary function is permitted per server to prevent functions that require different security levels from co-existing on the same server. &   & N & False & False & False & True & False & False & 10421 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        384 &   & Anti-spoofing measures are in place to detect and block forged source IP addresses from entering the network. &   & NA & False & False & False & True & False & False & 10422 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        385 &   & The institution risk scores all of its infrastructure assets and updates in real time based on threats, vulnerabilities, or operational changes. &   & Y & False & False & False & True & False & False & 10423 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        386 &   & Automated controls are put in place based on risk scores to infrastructure assets, including automatically disconnecting affected assets. &   & N & False & False & False & True & False & False & 10424 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        387 &   & The institution proactively seeks to identify control gaps that may be used as part of a zero-day attack. &   & N & False & False & False & True & False & False & 10425 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        388 &   & Public-facing servers are routinely rotated and restored to a known clean state to limit the window of time a system is exposed to potential threats. &   & N & False & False & False & True & False & False & 10426 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        389 &   & Employee access is granted to systems and confidential data based on job responsibilities and the principles of least privilege. &   & Y & False & False & False & True & False & False & 10427 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        390 &   & Employee access to systems and confidential data provides for separation of duties. &   & Y & False & False & False & True & False & False & 10428 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        391 &   & Elevated privileges (e.g., administrator privileges) are limited and tightly controlled (e.g., assigned to individuals, not shared, and require stronger password controls). &   & Y & False & False & False & True & False & False & 10429 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        392 &   & User access reviews are performed periodically for all systems and applications based on the risk to the application or system. &   & Y & False & False & False & True & False & False & 10430 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        393 &   & Changes to physical and logical user access, including those that result from voluntary and involuntary terminations, are submitted to and approved by appropriate personnel. &   & Y & False & False & False & True & False & False & 10431 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        394 &   & Identification and authentication are required and managed for access to systems, applications, and hardware. &   & N & False & False & False & True & False & False & 10432 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        395 &   & Access controls include password complexity and limits to password attempts and reuse. &   & Y & False & False & False & True & False & False & 10433 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        396 &   & All default passwords and unnecessary default accounts are changed before system implementation. &   & Y & False & False & False & True & False & False & 10434 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        397 &   & Customer access to Internet-based products or services requires authentication controls (e.g., layered controls, multifactor) that are commensurate with the risk. &   & Y & False & False & False & True & False & False & 10435 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        398 &   & Production and non-production environments are segregated to prevent unauthorized access or changes to information assets. (*N/A if no production environment exists at the institution or the institution񳠴hird party.) &   & N & False & False & False & True & False & False & 10436 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        399 &   & Physical security controls are used to prevent unauthorized access to information systems and telecommunication systems. &   & N & False & False & False & True & False & False & 10437 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        400 &   & All passwords are encrypted in storage and in transit. &   & Y & False & False & False & True & False & False & 10438 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        401 &   & Confidential data are encrypted when transmitted across public or untrusted networks (e.g., Internet). &   & Y & False & False & False & True & False & False & 10439 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        402 &   & Mobile devices (e.g., laptops, tablets, and removable media) are encrypted if used to store confidential data. (*N/A if mobile devices are not used.) &   & Y & False & False & False & True & False & False & 10440 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        403 &   & Remote access to critical systems by employees, contractors, and third parties uses encrypted connections and multifactor authentication. &   & N & False & False & False & True & False & False & 10441 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        404 &   & Administrative, physical, or technical controls are in place to prevent users without administrative responsibilities from installing unauthorized software. &   & N & False & False & False & True & False & False & 10442 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        405 &   & Customer service (e.g., the call center) utilizes formal procedures to authenticate customers commensurate with the risk of the transaction or request. &   & Y & False & False & False & True & False & False & 10443 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        406 &   & Data is disposed of or destroyed according to documented requirements and within expected time frames. &   & Y & False & False & False & True & False & False & 10444 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        407 &   & Changes to user access permissions trigger automated notices to appropriate personnel. &   & N & False & False & False & True & False & False & 10445 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        408 &   & Administrators have two accounts: one for administrative use and one for general purpose, non-administrative tasks. &   & Y & False & False & False & True & False & False & 10446 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        409 &   & Use of customer data in non-production environments complies with legal, regulatory, and internal policy requirements for concealing or removing of sensitive data elements. &   & N & False & False & False & True & False & False & 10447 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        410 &   & Physical access to high-risk or confidential systems is restricted, logged, and unauthorized access is blocked. &   & N & False & False & False & True & False & False & 10448 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        411 &   & Controls are in place to prevent unauthorized access to cryptographic keys. &   & N & False & False & False & True & False & False & 10449 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        412 &   & The institution has implemented tools to prevent unauthorized access to or exfiltration of confidential data. &   & N & False & False & False & True & False & False & 10450 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        413 &   & Controls are in place to prevent unauthorized escalation of user privileges. &   & N & False & False & False & True & False & False & 10451 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        414 &   & Access controls are in place for database administrators to prevent unauthorized downloading or transmission of confidential data. &   & N & False & False & False & True & False & False & 10452 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        415 &   & All physical and logical access is removed immediately upon notification of involuntary termination and within 24 hours of an employee񳠶oluntary departure. &   & N & False & False & False & True & False & False & 10453 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        416 &   & Multifactor authentication and/or layered controls have been implemented to secure all third-party access to the institution's network and/or systems and applications. &   & N & False & False & False & True & False & False & 10454 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        417 &   & Multifactor authentication (e.g., tokens, digital certificates) techniques are used for employee access to high-risk systems as identified in the risk assessment(s). (*N/A if no high risk systems.) &   & N & False & False & False & True & False & False & 10455 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        418 &   & Confidential data are encrypted in transit across private connections (e.g., frame relay and T1) and within the institution񳠴rusted zones. &   & N & False & False & False & True & False & False & 10456 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        419 &   & Controls are in place to prevent unauthorized access to collaborative computing devices and applications (e.g., networked white boards, cameras, microphones, online applications such as instant messaging and document sharing). (* N/A if collaborative computing devices are not used.) &   & N & False & False & False & True & False & False & 10457 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        420 &   & Encryption of select data at rest is determined by the institution񳠤ata classification and risk assessment. &   & Y & False & False & False & True & False & False & 10458 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        421 &   & Customer authentication for high-risk transactions includes methods to prevent malware and man-in-the-middle attacks (e.g., using visual transaction signing). &   & Y & False & False & False & True & False & False & 10459 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        422 &   & Adaptive access controls de-provision or isolate an employee, third-party, or customer credentials to minimize potential damage if malicious behavior is suspected. &   & Y & False & False & False & True & False & False & 10460 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        423 &   & Unstructured confidential data are tracked and secured through an identity-aware, cross-platform storage system that protects against internal threats, monitors user access, and tracks changes. &   & Y & False & False & False & True & False & False & 10461 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        424 &   & Tokenization is used to substitute unique values for confidential information (e.g., virtual credit card). &   & N & False & False & False & True & False & False & 10462 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        425 &   & The institution is leading efforts to create new technologies and processes for managing customer, employee, and third-party authentication and access. &   & Y & False & False & False & True & False & False & 10463 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        426 &   & Real-time risk mitigation is taken based on automated risk scoring of user credentials. &   & N & False & False & False & True & False & False & 10464 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        427 &   & Controls are in place to restrict the use of removable media to authorized personnel. &   & Y & False & False & False & True & False & False & 10465 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        428 &   & Tools automatically block attempted access from unpatched employee and third-party devices. &   & Y & False & False & False & True & False & False & 10466 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        429 &   & Tools automatically block attempted access by unregistered devices to internal networks. &   & Y & False & False & False & True & False & False & 10467 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        430 &   & The institution has controls to prevent the unauthorized addition of new connections. &   & Y & False & False & False & True & False & False & 10468 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        431 &   & Controls are in place to prevent unauthorized individuals from copying confidential data to removable media. &   & Y & False & False & False & True & False & False & 10469 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        432 &   & Antivirus and anti-malware tools are deployed on end-point devices (e.g., workstations, laptops, and mobile devices). &   & Y & False & False & False & True & False & False & 10470 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        433 &   & Mobile devices with access to the institution񳠤ata are centrally managed for antivirus and patch deployment. (*N/A if mobile devices are not used.) &   & N & False & False & False & True & False & False & 10471 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        434 &   & The institution wipes data remotely on mobile devices when a device is missing or stolen. (*N/A if mobile devices are not used.) &   & N & False & False & False & True & False & False & 10472 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        435 &   & Data loss prevention controls or devices are implemented for inbound and outbound communications (e.g., e-mail, FTP, Telnet, prevention of large file transfers). &   & N & False & False & False & True & False & False & 10473 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        436 &   & Mobile device management includes integrity scanning (e.g., jailbreak/rooted detection). (*N/A if mobile devices are not used.) &   & N & False & False & False & True & False & False & 10474 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        437 &   & Mobile devices connecting to the corporate network for storing and accessing company information allow for remote software version/patch validation. (*N/A if mobile devices are not used.) &   & N & False & False & False & True & False & False & 10475 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        438 &   & Employees񠡮d third parties񠤥vices (including mobile) without the latest security patches are quarantined and patched before the device is granted access to the network. &   & N & False & False & False & True & False & False & 10476 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        439 &   & Confidential data and applications on mobile devices are only accessible via a secure, isolated sandbox or a secure container. &   & N & False & False & False & True & False & False & 10477 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        440 &   & A centralized end-point management tool provides fully integrated patch, configuration, and vulnerability management, while also being able to detect malware upon arrival to prevent an exploit. &   & N & False & False & False & True & False & False & 10478 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        441 &   & Developers working for the institution follow secure program coding practices, as part of a system development life cycle (SDLC), that meet industry standards. &   & Y & False & False & False & True & False & False & 10479 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        442 &   & The security controls of internally developed software are periodically reviewed and tested. (*N/A if there is no software development.) &   & Y & False & False & False & True & False & False & 10480 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        443 &   & The security controls in internally developed software code are independently reviewed before migrating the code to production. (*N/A if there is no software development.) &   & Y & False & False & False & True & False & False & 10481 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        444 &   & Intellectual property and production code are held in escrow. (*N/A if there is no production code to hold in escrow.) &   & Y & False & False & False & True & False & False & 10482 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        445 &   & Security testing occurs at all post-design phases of the SDLC for all applications, including mobile applications. (*N/A if there is no software development.) &   & Y & False & False & False & True & False & False & 10483 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        446 &   & Processes are in place to mitigate vulnerabilities identified as part of the secure development of systems and applications. &   & N & False & False & False & True & False & False & 10484 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        447 &   & The security of applications, including Web-based applications connected to the Internet, is tested against known types of cyber-attacks (e.g., SQL injection, cross-site scripting, buffer overflow) before implementation or following significant changes. &   & N & False & False & False & True & False & False & 10485 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        448 &   & Software code executables and scripts are digitally signed to confirm the software author and guarantee that the code has not been altered or corrupted. &   & N & False & False & False & True & False & False & 10486 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        449 &   & A risk-based, independent information assurance function evaluates the security of internal applications. &   & Y & False & False & False & True & False & False & 10487 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        450 &   & Vulnerabilities identified through a static code analysis are remediated before implementing newly developed or changed applications into production. &   & Y & False & False & False & True & False & False & 10488 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        451 &   & All interdependencies between applications and services have been identified. &   & N & False & False & False & True & False & False & 10489 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        452 &   & The security controls in internally developed software code are independently reviewed before migrating the code to production. &   & N & False & False & False & True & False & False & 10490 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        453 &   & Software code is actively scanned by automated tools in the development environment so that security weaknesses can be resolved immediately during the design phase. &   & N & False & False & False & True & False & False & 10491 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        454 &   & Independent testing (including penetration testing and vulnerability scanning) is conducted according to the risk assessment for external-facing systems and the internal network. &   & Y & False & False & False & True & False & False & 10492 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        455 &   & Antivirus and anti-malware tools are used to detect attacks. &   & Y & False & False & False & True & False & False & 10493 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        456 &   & Firewall rules are audited or verified at least quarterly. &   & Y & False & False & False & True & False & False & 10494 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        457 &   & E-mail protection mechanisms are used to filter for common cyber threats (e.g., attached malware or malicious links). &   & Y & False & False & False & True & False & False & 10495 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        458 &   & Independent penetration testing of network boundary and critical Web-facing applications is performed routinely to identify security control gaps. &   & N & False & False & False & True & False & False & 10496 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        459 &   & Independent penetration testing is performed on Internet-facing applications or systems before they are launched or undergo significant change. &   & N & False & False & False & True & False & False & 10497 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        460 &   & Antivirus and anti-malware tools are updated automatically. &   & N & False & False & False & True & False & False & 10498 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        461 &   & Firewall rules are updated routinely. &   & NA & False & False & False & True & False & False & 10499 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        462 &   & Vulnerability scanning is conducted and analyzed before deployment/redeployment of new/existing devices. &   & NA & False & False & False & True & False & False & 10500 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        463 &   & Processes are in place to monitor potential insider activity that could lead to data theft or destruction. &   & N & False & False & False & True & False & False & 10501 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        464 &   & Audit or risk management resources review the penetration testing scope and results to help determine the need for rotating companies based on the quality of the work. &   & NA & False & False & False & True & False & False & 10502 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        465 &   & E-mails and attachments are automatically scanned to detect malware and are blocked when malware is present. &   & N & False & False & False & True & False & False & 10503 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        466 &   & Weekly vulnerability scanning is rotated among environments to scan all environments throughout the year. &   & Y & False & False & False & True & False & False & 10504 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        467 &   & Penetration tests include cyber-attack simulations and/or real-world tactics and techniques such as red team testing to detect control gaps in employee behavior, security defenses, policies, and resources. &   & Y & False & False & False & True & False & False & 10505 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        468 &   & Automated tool(s) proactively identifies high-risk behavior signaling an employee who may pose an insider threat. &   & N & False & False & False & True & False & False & 10506 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        469 &   & User tasks and content (e.g., opening an e-mail attachment) are automatically isolated in a secure container or virtual environment so that malware can be analyzed but cannot access vital data, end-point operating systems, or applications on the institution񳠮etwork. &   & N & False & False & False & True & False & False & 10507 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        470 &   & Vulnerability scanning is performed on a weekly basis across all environments. &   & Y & False & False & False & True & False & False & 10508 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        471 &   & The institution is able to detect anomalous activities through monitoring across the environment. &   & Y & False & False & False & True & False & False & 10509 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        472 &   & Customer transactions generating anomalous activity alerts are monitored and reviewed. &   & Y & False & False & False & True & False & False & 10510 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        473 &   & Logs of physical and/or logical access are reviewed following events. &   & Y & False & False & False & True & False & False & 10511 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        474 &   & Access to critical systems by third parties is monitored for unauthorized or unusual activity. &   & N & False & False & False & True & False & False & 10512 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        475 &   & Elevated privileges are monitored. &   & N & False & False & False & True & False & False & 10513 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        476 &   & Systems are in place to detect anomalous behavior automatically during customer, employee, and third-party authentication. &   & N & False & False & False & True & False & False & 10514 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        477 &   & Security logs are reviewed regularly. &   & N & False & False & False & True & False & False & 10515 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        478 &   & Logs provide traceability for all system access by individual users. &   & Y & False & False & False & True & False & False & 10516 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        479 &   & Thresholds have been established to determine activity within logs that would warrant management response. &   & Y & False & False & False & True & False & False & 10517 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        480 &   & Online customer transactions are actively monitored for anomalous behavior. &   & Y & False & False & False & True & False & False & 10518 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        481 &   & Tools to detect unauthorized data mining are used. &   & Y & False & False & False & True & False & False & 10519 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        482 &   & Tools actively monitor security logs for anomalous behavior and alert within established parameters. &   & Y & False & False & False & True & False & False & 10520 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        483 &   & Audit logs are backed up to a centralized log server or media that is difficult to alter. &   & Y & False & False & False & True & False & False & 10521 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        484 &   & Thresholds for security logging are evaluated periodically. &   & Y & False & False & False & True & False & False & 10522 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        485 &   & Anomalous activity and other network and system alerts are correlated across business units to detect and prevent multifaceted attacks (e.g., simultaneous account takeover and DDoS attack). &   & Y & False & False & False & True & False & False & 10523 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        486 &   & An automated tool triggers system and/or fraud alerts when customer logins occur within a short period of time but from physically distant IP locations. &   & Y & False & False & False & True & False & False & 10524 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        487 &   & External transfers from customer accounts generate alerts and require review and authorization if anomalous behavior is detected. &   & Y & False & False & False & True & False & False & 10525 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        488 &   & A system is in place to monitor and analyze employee behavior (network use patterns, work hours, and known devices) to alert on anomalous activities. &   & N & False & False & False & True & False & False & 10526 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        489 &   & An automated tool(s) is in place to detect and prevent data mining by insider threats. &   & N & False & False & False & True & False & False & 10527 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        490 &   & Tags on fictitious confidential data or files are used to provide advanced alerts of potential malicious activity when the data is accessed. &   & N & False & False & False & True & False & False & 10528 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        491 &   & The institution has a mechanism for real-time automated risk scoring of threats. &   & N & False & False & False & True & False & False & 10529 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        492 &   & The institution is developing new technologies that will detect potential insider threats and block activity in real time. &   & N & False & False & False & True & False & False & 10530 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        493 &   & A normal network activity baseline is established. &   & Y & False & False & False & True & False & False & 10531 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        494 &   & Mechanisms (e.g., antivirus alerts, log event alerts) are in place to alert management to potential attacks. &   & Y & False & False & False & True & False & False & 10532 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        495 &   & Processes are in place to monitor for the presence of unauthorized users, devices, connections, and software. &   & Y & False & False & False & True & False & False & 10533 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        496 &   & Responsibilities for monitoring and reporting suspicious systems activity have been assigned. &   & Y & False & False & False & True & False & False & 10534 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        497 &   & The physical environment is monitored to detect potential unauthorized access. &   & Y & False & False & False & True & False & False & 10535 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        498 &   & A process is in place to correlate event information from multiple sources (e.g., network, application, or firewall). &   & Y & False & False & False & True & False & False & 10536 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        499 &   & Controls or tools (e.g., data loss prevention) are in place to detect potential unauthorized or unintentional transmissions of confidential data. &   & Y & False & False & False & True & False & False & 10537 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        500 &   & Event detection processes are proven reliable. &   & Y & False & False & False & True & False & False & 10538 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        501 &   & Specialized security monitoring is used for critical assets throughout the infrastructure. &   & Y & False & False & False & True & False & False & 10539 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        502 &   & Automated tools detect unauthorized changes to critical system files, firewalls, IPS, IDS, or other security devices. &   & Y & False & False & False & True & False & False & 10540 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        503 &   & Real-time network monitoring and detection is implemented and incorporates sector-wide event information. &   & Y & False & False & False & True & False & False & 10541 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        504 &   & Real-time alerts are automatically sent when unauthorized software, hardware, or changes occur. &   & NA & False & False & False & True & False & False & 10542 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        505 &   & Tools are in place to actively correlate event information from multiple sources and send alerts based on established parameters. &   & N & False & False & False & True & False & False & 10543 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        506 &   & The institution is leading efforts to develop event detection systems that will correlate in real time when events are about to occur. &   & N & False & False & False & True & False & False & 10544 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        507 &   & The institution is leading the development effort to design new technologies that will detect potential insider threats and block activity in real time. &   & N & False & False & False & True & False & False & 10545 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        508 &   & A patch management program is implemented and ensures that software and firmware patches are applied in a timely manner. &   & Y & False & False & False & True & False & False & 10546 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        509 &   & Patches are tested before being applied to systems and/or software. &   & Y & False & False & False & True & False & False & 10547 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        510 &   & Patch management reports are reviewed and reflect missing security patches. &   & Y & False & False & False & True & False & False & 10548 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        511 &   & A formal process is in place to acquire, test, and deploy software patches based on criticality. &   & NA & False & False & False & True & False & False & 10549 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        512 &   & Systems are configured to retrieve patches automatically. &   & NA & False & False & False & True & False & False & 10550 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        513 &   & Operational impact is evaluated before deploying security patches. &   & N & False & False & False & True & False & False & 10551 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        514 &   & An automated tool(s) is used to identify missing security patches as well as the number of days since each patch became available. &   & NA & False & False & False & True & False & False & 10552 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        515 &   & Missing patches across all environments are prioritized and tracked. &   & N & False & False & False & True & False & False & 10553 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        516 &   & Patches for high-risk vulnerabilities are tested and applied when released or the risk is accepted and accountability assigned. &   & NA & False & False & False & True & False & False & 10554 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        517 &   & Patch monitoring software is installed on all servers to identify any missing patches for the operating system software, middleware, database, and other key software. &   & N & False & False & False & True & False & False & 10555 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        518 &   & The institution monitors patch management reports to ensure security patches are tested and implemented within aggressive time frames (e.g., 0-30 days). &   & Y & False & False & False & True & False & False & 10556 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        519 &   & The institution develops security patches or bug fixes or contributes to open source code development for systems it uses. &   & Y & False & False & False & True & False & False & 10557 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        520 &   & Segregated or separate systems are in place that mirror production systems allowing for rapid testing and implementation of patches and provide for rapid fallback when needed. &   & N & False & False & False & True & False & False & 10558 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        521 &   & Issues identified in assessments are prioritized and resolved based on criticality and within the time frames established in the response to the assessment report. &   & Y & False & False & False & True & False & False & 10559 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        522 &   & Data is destroyed or wiped on hardware and portable/mobile media when a device is missing, stolen, or no longer needed. &   & Y & False & False & False & True & False & False & 10560 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        523 &   & Formal processes are in place to resolve weaknesses identified during penetration testing. &   & Y & False & False & False & True & False & False & 10561 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        524 &   & Remediation efforts are confirmed by conducting a follow-up vulnerability scan. &   & N & False & False & False & True & False & False & 10562 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        525 &   & Penetration testing is repeated to confirm that medium- and high-risk, exploitable vulnerabilities have been resolved. &   & N & False & False & False & True & False & False & 10563 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        526 &   & Security investigations, forensic analysis, and remediation are performed by qualified staff or third parties. &   & Y & False & False & False & True & False & False & 10564 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        527 &   & Generally accepted and appropriate forensic procedures, including chain of custody, are used to gather and present evidence to support potential legal action. &   & Y & False & False & False & True & False & False & 10565 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        528 &   & The maintenance and repair of organizational assets are performed by authorized individuals with approved and controlled tools. &   & N & False & False & False & True & False & False & 10566 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        529 &   & The maintenance and repair of organizational assets are logged in a timely manner. &   & Y & False & False & False & True & False & False & 10567 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        530 &   & All medium and high risk issues identified in penetration testing, vulnerability scanning, and other independent testing are escalated to the board or an appropriate board committee for risk acceptance if not resolved in a timely manner. &   & N & False & False & False & True & False & False & 10568 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        531 &   & The institution is developing technologies that will remediate systems damaged by zero-day attacks to maintain current recovery time objectives. &   & Y & False & False & False & True & False & False & 10569 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        532 &   & The critical business processes that are dependent on external connectivity have been identified. &   & N & False & False & False & True & False & False & 10570 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        533 &   & The institution ensures that third-party connections are authorized. &   & N & False & False & False & True & False & False & 10571 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        534 &   & A network diagram is in place and identifies all external connections. &   & Y & False & False & False & True & False & False & 10572 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        535 &   & Data flow diagrams are in place and document information flow to external parties. &   & Y & False & False & False & True & False & False & 10573 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        536 &   & Critical business processes have been mapped to the supporting external connections. &   & Y & False & False & False & True & False & False & 10574 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        537 &   & The network diagram is updated when connections with third parties change or at least annually. &   & Y & False & False & False & True & False & False & 10575 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        538 &   & Network and systems diagrams are stored in a secure manner with proper restrictions on access. &   & Y & False & False & False & True & False & False & 10576 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        539 &   & Controls for primary and backup third-party connections are monitored and tested on a regular basis. &   & Y & False & False & False & True & False & False & 10577 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        540 &   & A validated asset inventory is used to create comprehensive diagrams depicting data repositories, data flow, infrastructure, and connectivity. &   & Y & False & False & False & True & False & False & 10578 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        541 &   & Security controls are designed and verified to detect and prevent intrusions from third-party connections. &   & N & False & False & False & True & False & False & 10579 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        542 &   & Monitoring controls cover all external connections (e.g., third-party service providers, business partners, customers). &   & N & False & False & False & True & False & False & 10580 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        543 &   & Monitoring controls cover all internal network-to-network connections. &   & Y & False & False & False & True & False & False & 10581 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        544 &   & The security architecture is validated and documented before network connection infrastructure changes. &   & Y & False & False & False & True & False & False & 10582 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        545 &   & The institution works closely with third-party service providers to maintain and improve the security of external connections. &   & Y & False & False & False & True & False & False & 10583 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        546 &   & Diagram(s) of external connections is interactive, shows real-time changes to the network connection infrastructure, new connections, and volume fluctuations, and alerts when risks arise. &   & N & False & False & False & True & False & False & 10584 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        547 &   & The institution's connections can be segmented or severed instantaneously to prevent contagion from cyber-attacks. &   & N & False & False & False & True & False & False & 10585 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        548 &   & Risk-based due diligence is performed on prospective third parties before contracts are signed, including reviews of their background, reputation, financial condition, stability, and security controls. &   & Y & False & False & False & True & False & False & 10586 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        549 &   & A list of third-party service providers is maintained. &   & NA & False & False & False & True & False & False & 10587 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        550 &   & A risk assessment is conducted to identify criticality of service providers. &   & Y & False & False & False & True & False & False & 10588 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        551 &   & A formal process exists to analyze assessments of third-party cybersecurity controls. &   & NA & False & False & False & True & False & False & 10589 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        552 &   & The board or an appropriate board committee reviews a summary of due diligence results including management񳠲ecommendations to use third parties that will affect the institution񳠩nherent risk profile. &   & Y & False & False & False & True & False & False & 10590 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        553 &   & A process is in place to confirm that the institution񳠴hird-party service providers conduct due diligence of their third parties (e.g., subcontractors). &   & Y & False & False & False & True & False & False & 10591 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        554 &   & Pre-contract, physical site visits of high-risk vendors are conducted by the institution or by a qualified third party. &   & N & False & False & False & True & False & False & 10592 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        555 &   & A continuous process improvement program is in place for third-party due diligence activity. &   & Y & False & False & False & True & False & False & 10593 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        556 &   & Audits of high-risk vendors are conducted on an annual basis. &   & N & False & False & False & True & False & False & 10594 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        557 &   & The institution promotes sector-wide efforts to build due diligence mechanisms that lead to in-depth and efficient security and resilience reviews. &   & Y & False & False & False & True & False & False & 10595 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        558 &   & The institution is leading efforts to develop new auditable processes and for conducting due diligence and ongoing monitoring of cybersecurity risks posed by third parties. &   & N & False & False & False & True & False & False & 10596 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        559 &   & Formal contracts that address relevant security and privacy requirements are in place for all third parties that process, store, or transmit confidential data or provide critical services. &   & N & False & False & False & True & False & False & 10597 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        560 &   & Contracts acknowledge that the third party is responsible for the security of the institution񳠣onfidential data that it possesses, stores, processes, or transmits. &   & Y & False & False & False & True & False & False & 10598 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        561 &   & Contracts stipulate that the third-party security controls are regularly reviewed and validated by an independent party. &   & N & False & False & False & True & False & False & 10599 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        562 &   & Contracts identify the recourse available to the institution should the third party fail to meet defined security requirements. &   & Y & False & False & False & True & False & False & 10600 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        563 &   & Contracts establish responsibilities for responding to security incidents. &   & Y & False & False & False & True & False & False & 10601 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        564 &   & Contracts specify the security requirements for the return or destruction of data upon contract termination. &   & N & False & False & False & True & False & False & 10602 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        565 &   & Responsibilities for managing devices (e.g., firewalls, routers) that secure connections with third parties are formally documented in the contract. &   & Y & False & False & False & True & False & False & 10603 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        566 &   & Responsibility for notification of direct and indirect security incidents and vulnerabilities is documented in contracts or service-level agreements (SLAs). &   & N & False & False & False & True & False & False & 10604 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        567 &   & Contracts stipulate geographic limits on where data can be stored or transmitted. &   & Y & False & False & False & True & False & False & 10605 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        568 &   & Third-party SLAs or similar means are in place that require timely notification of security events. &   & Y & False & False & False & True & False & False & 10606 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        569 &   & Contracts require third-party service provider񳠳ecurity policies meet or 

exceed those of the institution. &   & N & False & False & False & True & False & False & 10607 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        570 &   & A third-party termination/exit strategy has been established and validated with management. &   & N & False & False & False & True & False & False & 10608 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        571 &   & The institution promotes a sector-wide effort to influence contractual requirements for critical third parties to the industry. &   & N & False & False & False & True & False & False & 10609 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        572 &   & The third-party risk assessment is updated regularly. &   & Y & False & False & False & True & False & False & 10610 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        573 &   & Audits, assessments, and operational performance reports are obtained and reviewed regularly validating security controls for critical third parties. &   & Y & False & False & False & True & False & False & 10611 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        574 &   & Ongoing monitoring practices include reviewing critical third-parties񠲥silience plans. &   & N & False & False & False & True & False & False & 10612 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        575 &   & A process to identify new third-party relationships is in place, including identifying new relationships that were established without formal approval. &   & NA & False & False & False & True & False & False & 10613 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        576 &   & A formal program assigns responsibility for ongoing oversight of third- party access. &   & NA & False & False & False & True & False & False & 10614 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        577 &   & Monitoring of third parties is scaled, in terms of depth and frequency, according to the risk of the third parties. &   & N & False & False & False & True & False & False & 10615 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        578 &   & Automated reminders or ticklers are in place to identify when required third-party information needs to be obtained or analyzed. &   & Y & False & False & False & True & False & False & 10616 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        579 &   & Third-party employee access to the institution's confidential data are tracked actively based on the principles of least privilege. &   & N & False & False & False & True & False & False & 10617 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        580 &   & Periodic on-site assessments of high-risk vendors are conducted to ensure appropriate security controls are in place. &   & Y & False & False & False & True & False & False & 10618 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        581 &   & Third-party employee access to confidential data on third-party hosted systems is tracked actively via automated reports and alerts. &   & Y & False & False & False & True & False & False & 10619 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        582 &   & The institution is leading efforts to develop new auditable processes for ongoing monitoring of cybersecurity risks posed by third parties. &   & N & False & False & False & True & False & False & 10620 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        583 &   & The institution has documented how it will react and respond to cyber incidents. &   & Y & False & False & False & True & False & False & 10621 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        584 &   & Communication channels exist to provide employees a means for reporting information security events in a timely manner. &   & N & False & False & False & True & False & False & 10622 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        585 &   & Roles and responsibilities for incident response team members are defined. &   & Y & False & False & False & True & False & False & 10623 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        586 &   & The response team includes individuals with a wide range of backgrounds and expertise, from many different areas within the institution (e.g., management, legal, public relations, as well as information technology). &   & Y & False & False & False & True & False & False & 10624 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        587 &   & A formal backup and recovery plan exists for all critical business lines. &   & Y & False & False & False & True & False & False & 10625 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        588 &   & The institution plans to use business continuity, disaster recovery, and data backup programs to recover operations following an incident. &   & Y & False & False & False & True & False & False & 10626 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        589 &   & The remediation plan and process outlines the mitigating actions, resources, and time parameters. &   & N & False & False & False & True & False & False & 10627 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        590 &   & The corporate disaster recovery, business continuity, and crisis management plans have integrated consideration of cyber incidents. &   & Y & False & False & False & True & False & False & 10628 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        591 &   & Alternative processes have been established to continue critical activity within a reasonable time period. &   & NA & False & False & False & True & False & False & 10629 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        592 &   & Business impact analyses have been updated to include cybersecurity. &   & NA & False & False & False & True & False & False & 10630 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        593 &   & Due diligence has been performed on technical sources, consultants, or forensic service firms that could be called to assist the institution during or following an incident. &   & Y & False & False & False & True & False & False & 10631 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        594 &   & A strategy is in place to coordinate and communicate with internal and external stakeholders during or following a cyber-attack. &   & Y & False & False & False & True & False & False & 10632 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        595 &   & Plans are in place to re-route or substitute critical functions and/or services that may be affected by a successful attack on Internet-facing systems. &   & Y & False & False & False & True & False & False & 10633 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        596 &   & A direct cooperative or contractual agreement(s) is in place with an incident response organization(s) or provider(s) to assist rapidly with mitigation efforts. &   & Y & False & False & False & True & False & False & 10634 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        597 &   & Lessons learned from real-life cyber incidents and attacks on the institution and other organizations are used to improve the institution񳠲isk mitigation capabilities and response plan. &   & N & False & False & False & True & False & False & 10635 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        598 &   & Methods for responding to and recovering from cyber incidents are tightly woven throughout the business units񠤩saster recovery, business continuity, and crisis management plans. &   & Y & False & False & False & True & False & False & 10636 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        599 &   & Multiple systems, programs, or processes are implemented into a comprehensive cyber resilience program to sustain, minimize, and recover operations from an array of potentially disruptive and destructive cyber incidents. &   & N & False & False & False & True & False & False & 10637 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        600 &   & A process is in place to continuously improve the resilience plan. &   & N & False & False & False & True & False & False & 10638 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        601 &   & The incident response plan is designed to ensure recovery from disruption of services, assurance of data integrity, and recovery of lost or corrupted data following a cybersecurity incident. &   & NA & False & False & False & True & False & False & 10639 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        602 &   & The incident response process includes detailed actions and rule- based triggers for automated response. &   & NA & False & False & False & True & False & False & 10640 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        603 &   & Scenarios are used to improve incident detection and response. &   & Y & False & False & False & True & False & False & 10641 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        604 &   & Business continuity testing involves collaboration with critical third parties. &   & Y & False & False & False & True & False & False & 10642 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        605 &   & Systems, applications, and data recovery is tested at least annually. &   & Y & False & False & False & True & False & False & 10643 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        606 &   & Recovery scenarios include plans to recover from data destruction and impacts to data integrity, data loss, and system and data availability. &   & Y & False & False & False & True & False & False & 10644 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        607 &   & Widely reported events are used to evaluate and improve the institution's response. &   & N & False & False & False & True & False & False & 10645 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        608 &   & Information backups are tested periodically to verify they are accessible and readable. &   & N & False & False & False & True & False & False & 10646 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        609 &   & Cyber-attack scenarios are analyzed to determine potential impact to critical business processes. &   & Y & False & False & False & True & False & False & 10647 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        610 &   & The institution participates in sector-specific cyber exercises or scenarios (e.g., FS-ISAC Cyber Attack (against) Payment Processors (CAPP)). &   & N & False & False & False & True & False & False & 10648 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        611 &   & Resilience testing is based on analysis and identification of realistic and highly likely threats as well as new and emerging threats facing the institution. &   & Y & False & False & False & True & False & False & 10649 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        612 &   & The critical online systems and processes are tested to withstand stresses for extended periods (e.g., DDoS). &   & N & False & False & False & True & False & False & 10650 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        613 &   & The results of cyber event exercises are used to improve the incident response plan and automated triggers. &   & Y & False & False & False & True & False & False & 10651 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        614 &   & Resilience testing is comprehensive and coordinated across all critical business functions. &   & NA & False & False & False & True & False & False & 10652 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        615 &   & The institution validates that it is able to recover from cyber events similar to by known sophisticated attacks at other organizations. &   & NA & False & False & False & True & False & False & 10653 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        616 &   & Incident response testing evaluates the institution from an attacker's perspective to determine how the institution or its assets at critical third parties may be targeted. &   & NA & False & False & False & True & False & False & 10654 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        617 &   & The institution corrects root causes for problems discovered during cybersecurity resilience testing. &   & NA & False & False & False & True & False & False & 10655 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        618 &   & Cybersecurity incident scenarios involving significant financial loss are used to stress test the institution's risk management. &   & NA & False & False & False & True & False & False & 10656 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        619 &   & The institution tests the ability to shift business processes or functions between different processing centers or technology systems for cyber incidents without interruption to business or loss of productivity or data. &   & N & False & False & False & True & False & False & 10657 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        620 &   & The institution has validated that it is able to remediate systems damaged by zero-day attacks to maintain current recovery time objectives. &   & N & False & False & False & True & False & False & 10658 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        621 &   & The institution is leading the development of more realistic test environments. &   & NA & False & False & False & True & False & False & 10659 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        622 &   & Cyber incident scenarios are used to stress test potential financial losses across the sector. &   & Y & False & False & False & True & False & False & 10660 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        623 &   & Alert parameters are set for detecting information security incidents that prompt mitigating actions. &   & Y & False & False & False & True & False & False & 10661 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        624 &   & System performance reports contain information that can be used as a risk indicator to detect information security incidents. &   & Y & False & False & False & True & False & False & 10662 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        625 &   & Tools and processes are in place to detect, alert, and trigger the incident response program. &   & N & False & False & False & True & False & False & 10663 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        626 &   & The institution has processes to detect and alert the incident response team when potential insider activity manifests that could lead to data theft or destruction. &   & N & False & False & False & True & False & False & 10664 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        627 &   & The incident response program is triggered when anomalous behaviors and attack patterns or signatures are detected. &   & Y & False & False & False & True & False & False & 10665 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        628 &   & The institution has the ability to discover infiltration, before the attacker traverses across systems, establishes a foothold, steals information, or causes damage to data and systems. &   & Y & False & False & False & True & False & False & 10666 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        629 &   & Incidents are detected in real time through automated processes that include instant alerts to appropriate personnel who can respond. &   & N & False & False & False & True & False & False & 10667 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        630 &   & Network and system alerts are correlated across business units to better detect and prevent multifaceted attacks (e.g., simultaneous DDoS attack and account takeover). &   & Y & False & False & False & True & False & False & 10668 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        631 &   & Incident detection processes are capable of correlating events across the enterprise. &   & Y & False & False & False & True & False & False & 10669 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        632 &   & Sophisticated and adaptive technologies are deployed that can detect and alert the incident response team of specific tasks when threat indicators across the enterprise indicate potential external and internal threats. &   & NA & False & False & False & True & False & False & 10670 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        633 &   & Automated tools are implemented to provide specialized security monitoring based on the risk of the assets to detect and alert incident response teams in real time. &   & NA & False & False & False & True & False & False & 10671 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        634 &   & The institution is able to detect and block zero-day attempts and inform management and the incident response team in real time. &   & Y & False & False & False & True & False & False & 10672 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        635 &   & Appropriate steps are taken to contain and control an incident to prevent further unauthorized access to or use of customer information. &   & N & False & False & False & True & False & False & 10673 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        636 &   & The incident response plan is designed to prioritize incidents, enabling a rapid response for significant cybersecurity incidents or vulnerabilities. &   & Y & False & False & False & True & False & False & 10674 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        637 &   & A process is in place to help contain incidents and restore operations with minimal service disruption. &   & N & False & False & False & True & False & False & 10675 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        638 &   & Containment and mitigation strategies are developed for multiple incident types (e.g., DDoS, malware). &   & Y & False & False & False & True & False & False & 10676 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        639 &   & Procedures include containment strategies and notifying potentially impacted third parties. &   & Y & False & False & False & True & False & False & 10677 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        640 &   & Processes are in place to trigger the incident response program when an incident occurs at a third party. &   & N & False & False & False & True & False & False & 10678 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        641 &   & Records are generated to support incident investigation and mitigation. &   & Y & False & False & False & True & False & False & 10679 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        642 &   & The institution calls upon third parties, as needed, to provide mitigation services &   & N & False & False & False & True & False & False & 10680 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        643 &   & Analysis of events is used to improve the institution's security measures and policies. &   & N & False & False & False & True & False & False & 10681 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        644 &   & Analysis of security incidents is performed in the early stages of an intrusion to minimize the impact of the incident. &   & N & False & False & False & True & False & False & 10682 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        645 &   & Any changes to systems/applications or to access entitlements necessary for incident management are reviewed by management for formal approval before implementation. &   & Y & False & False & False & True & False & False & 10683 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        646 &   & Processes are in place to ensure assets affected by a security incident that cannot be returned to operational status are quarantined, removed, disposed of, and/or replaced. &   & Y & False & False & False & True & False & False & 10684 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        647 &   & Processes are in place to ensure that restored assets are appropriately reconfigured and thoroughly tested before being placed back into operation. &   & NA & False & False & False & True & False & False & 10685 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        648 &   & The incident management function collaborates effectively with the cyber threat intelligence function during an incident. &   & N & False & False & False & True & False & False & 10686 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        649 &   & Links between threat intelligence, network operations, and incident response allow for proactive response to potential incidents. &   & Y & False & False & False & True & False & False & 10687 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        650 &   & Technical measures apply defense-in-depth techniques such as deep- packet inspection and black holing for detection and timely response to network-based attacks associated with anomalous ingress or egress traffic patterns and/or DDoS attacks. &   & N & False & False & False & True & False & False & 10688 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        651 &   & The institution񳠲isk management of significant cyber incidents results in limited to no disruptions to critical services. &   & N & False & False & False & True & False & False & 10689 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        652 &   & The technology infrastructure has been engineered to limit the effects of a cyber-attack on the production environment from migrating to the backup environment (e.g., air-gapped environment and processes). &   & N & False & False & False & True & False & False & 10690 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        653 &   & A process exists to contact personnel who are responsible for analyzing and responding to an incident. &   & Y & False & False & False & True & False & False & 10691 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        654 &   & Procedures exist to notify customers, regulators, and law enforcement as required or necessary when the institution becomes aware of an incident involving the unauthorized access to or use of sensitive customer information. &   & Y & False & False & False & True & False & False & 10692 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        655 &   & The institution prepares an annual report of security incidents or violations for the board or an appropriate board committee. &   & Y & False & False & False & True & False & False & 10693 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        656 &   & Incidents are classified, logged, and tracked. &   & Y & False & False & False & True & False & False & 10694 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        657 &   & Criteria have been established for escalating cyber incidents or vulnerabilities to the board and senior management based on the potential impact and criticality of the risk. &   & Y & False & False & False & True & False & False & 10695 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        658 &   & Regulators, law enforcement, and service providers, as appropriate, are notified when the institution is aware of any unauthorized access to systems or a cyber incident occurs that could result in degradation of services. &   & Y & False & False & False & True & False & False & 10696 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        659 &   & Tracked cyber incidents are correlated for trend analysis and reporting. &   & Y & False & False & False & True & False & False & 10697 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        660 &   & Employees that are essential to mitigate the risk (e.g., fraud, business resilience) know their role in incident escalation. &   & Y & False & False & False & True & False & False & 10698 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        661 &   & A communication plan is used to notify other organizations, including third parties, of incidents that may affect them or their customers. &   & Y & False & False & False & True & False & False & 10699 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        662 &   & An external communication plan is used for notifying media regarding incidents when applicable. &   & Y & False & False & False & True & False & False & 10700 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        663 &   & The institution has established quantitative and qualitative metrics for the cybersecurity incident response process. &   & Y & False & False & False & True & False & False & 10701 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        664 &   & Detailed metrics, dashboards, and/or scorecards outlining cyber incidents and events are provided to management and are part of the board meeting package. &   & Y & False & False & False & True & False & False & 10702 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
        665 &   & A mechanism is in place to provide instantaneous notification of incidents to management and essential employees through multiple communication channels with tracking and verification of receipt. &   & Y & False & False & False & True & False & False & 10703 &   &   & 00000000-0000-0000-0000-000000000000 
 \hline
    tabular
table

## CSET+Export+-+ACET+00000+033125.tex

color_29791rgb0,0,0
tikzpicture[overlay]\path(0pt,0pt);tikzpicture
picture(-5,0)(2.5,0)
\put(39.822,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Question\_I
\put(88.011,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Question\_
\put(136.2,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Simple\_Que
\put(184.389,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Requiremen
\put(232.578,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Answer\_Te
\put(280.767,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Mark\_For\_
\put(328.956,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Is\_Questio
\put(377.145,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Is\_Require
\put(425.334,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Is\_Maturity
\put(473.523,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Is\_Compon
\put(69.302,-82.42798)10.0061T1cmrmn\selectfontcolor_29791172
\put(136.2,-82.42798)10.0061T1cmrmn\selectfontcolor_29791Designated members of
\put(232.578,-82.42798)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-82.42798)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-95.21198)10.0061T1cmrmn\selectfontcolor_29791173
\put(136.2,-95.21198)10.0061T1cmrmn\selectfontcolor_29791Information security r
\put(232.578,-95.21198)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-95.21198)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-107.996)10.0061T1cmrmn\selectfontcolor_29791174
\put(136.2,-107.996)10.0061T1cmrmn\selectfontcolor_29791Management provides a 
\put(232.578,-107.996)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-107.996)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-120.78)10.0061T1cmrmn\selectfontcolor_29791175
\put(136.2,-120.78)10.0061T1cmrmn\selectfontcolor_29791The budgeting process
\put(232.578,-120.78)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-120.78)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-133.565)10.0061T1cmrmn\selectfontcolor_29791176
\put(136.2,-133.565)10.0061T1cmrmn\selectfontcolor_29791Management considers t
\put(232.578,-133.565)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-133.565)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-146.349)10.0061T1cmrmn\selectfontcolor_29791177
\put(136.2,-146.349)10.0061T1cmrmn\selectfontcolor_29791At least annually, the
\put(232.578,-146.349)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-146.349)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-159.133)10.0061T1cmrmn\selectfontcolor_29791178
\put(136.2,-159.133)10.0061T1cmrmn\selectfontcolor_29791Management is respons
\put(232.578,-159.133)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-159.133)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-171.917)10.0061T1cmrmn\selectfontcolor_29791179
\put(136.2,-171.917)10.0061T1cmrmn\selectfontcolor_29791Cybersecurity tools an
\put(232.578,-171.917)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-171.917)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-184.702)10.0061T1cmrmn\selectfontcolor_29791180
\put(136.2,-184.702)10.0061T1cmrmn\selectfontcolor_29791There is a process to 
\put(232.578,-184.702)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-184.702)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-197.486)10.0061T1cmrmn\selectfontcolor_29791181
\put(136.2,-197.486)10.0061T1cmrmn\selectfontcolor_29791The board or an approp
\put(232.578,-197.486)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-197.486)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-210.27)10.0061T1cmrmn\selectfontcolor_29791182
\put(136.2,-210.27)10.0061T1cmrmn\selectfontcolor_29791The standard board mee
\put(232.578,-210.27)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-210.27)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-223.054)10.0061T1cmrmn\selectfontcolor_29791183
\put(136.2,-223.054)10.0061T1cmrmn\selectfontcolor_29791The institution has a 
\put(232.578,-223.054)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-223.054)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-235.839)10.0061T1cmrmn\selectfontcolor_29791184
\put(136.2,-235.839)10.0061T1cmrmn\selectfontcolor_29791Cyber risks that exce
\put(232.578,-235.839)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-235.839)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-248.623)10.0061T1cmrmn\selectfontcolor_29791185
\put(136.2,-248.623)10.0061T1cmrmn\selectfontcolor_29791The board or an appro
\put(232.578,-248.623)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-248.623)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-261.407)10.0061T1cmrmn\selectfontcolor_29791186
\put(136.2,-261.407)10.0061T1cmrmn\selectfontcolor_29791The board or an appro
\put(232.578,-261.407)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-261.407)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-274.191)10.0061T1cmrmn\selectfontcolor_29791187
\put(136.2,-274.191)10.0061T1cmrmn\selectfontcolor_29791The board or an appro
\put(232.578,-274.191)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-274.191)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-286.976)10.0061T1cmrmn\selectfontcolor_29791188
\put(136.2,-286.976)10.0061T1cmrmn\selectfontcolor_29791The budget process for
\put(232.578,-286.976)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-286.976)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-299.76)10.0061T1cmrmn\selectfontcolor_29791189
\put(136.2,-299.76)10.0061T1cmrmn\selectfontcolor_29791The board or board com
\put(232.578,-299.76)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-299.76)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-312.544)10.0061T1cmrmn\selectfontcolor_29791190
\put(136.2,-312.544)10.0061T1cmrmn\selectfontcolor_29791Management has a form
\put(232.578,-312.544)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-312.544)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-325.328)10.0061T1cmrmn\selectfontcolor_29791191
\put(136.2,-325.328)10.0061T1cmrmn\selectfontcolor_29791The budget process for
\put(232.578,-325.328)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-325.328)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-338.113)10.0061T1cmrmn\selectfontcolor_29791192
\put(136.2,-338.113)10.0061T1cmrmn\selectfontcolor_29791Management and the boa
\put(232.578,-338.113)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-338.113)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-350.897)10.0061T1cmrmn\selectfontcolor_29791193
\put(136.2,-350.897)10.0061T1cmrmn\selectfontcolor_29791Management identifies 
\put(232.578,-350.897)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-350.897)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-363.681)10.0061T1cmrmn\selectfontcolor_29791194
\put(136.2,-363.681)10.0061T1cmrmn\selectfontcolor_29791The board or an approp
\put(232.578,-363.681)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-363.681)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-376.465)10.0061T1cmrmn\selectfontcolor_29791195
\put(136.2,-376.465)10.0061T1cmrmn\selectfontcolor_29791The board or an appro
\put(232.578,-376.465)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-376.465)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-389.25)10.0061T1cmrmn\selectfontcolor_29791196
\put(136.2,-389.25)10.0061T1cmrmn\selectfontcolor_29791The board or an approp
\put(232.578,-389.25)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-389.25)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-402.034)10.0061T1cmrmn\selectfontcolor_29791197
\put(136.2,-402.034)10.0061T1cmrmn\selectfontcolor_29791The institution has an 
\put(232.578,-402.034)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-402.034)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-414.818)10.0061T1cmrmn\selectfontcolor_29791198
\put(136.2,-414.818)10.0061T1cmrmn\selectfontcolor_29791The institution has po
\put(232.578,-414.818)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-414.818)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-427.602)10.0061T1cmrmn\selectfontcolor_29791199
\put(136.2,-427.602)10.0061T1cmrmn\selectfontcolor_29791The institution has po
\put(232.578,-427.602)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-427.602)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-440.387)10.0061T1cmrmn\selectfontcolor_29791200
\put(136.2,-440.387)10.0061T1cmrmn\selectfontcolor_29791The institution has bo
\put(232.578,-440.387)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-440.387)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-453.171)10.0061T1cmrmn\selectfontcolor_29791201
\put(136.2,-453.171)10.0061T1cmrmn\selectfontcolor_29791The institution has po
\put(232.578,-453.171)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-453.171)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-465.955)10.0061T1cmrmn\selectfontcolor_29791202
\put(136.2,-465.955)10.0061T1cmrmn\selectfontcolor_29791The institution has po
\put(232.578,-465.955)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-465.955)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-478.739)10.0061T1cmrmn\selectfontcolor_29791203
\put(136.2,-478.739)10.0061T1cmrmn\selectfontcolor_29791All elements of the in
\put(232.578,-478.739)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-478.739)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-491.524)10.0061T1cmrmn\selectfontcolor_29791204
\put(136.2,-491.524)10.0061T1cmrmn\selectfontcolor_29791The institution augmen
\put(232.578,-491.524)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-491.524)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-504.308)10.0061T1cmrmn\selectfontcolor_29791205
\put(136.2,-504.308)10.0061T1cmrmn\selectfontcolor_29791The institution has a 
\put(232.578,-504.308)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-504.308)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-517.092)10.0061T1cmrmn\selectfontcolor_29791206
\put(136.2,-517.092)10.0061T1cmrmn\selectfontcolor_29791A formal process is in 
\put(232.578,-517.092)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-517.092)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-529.876)10.0061T1cmrmn\selectfontcolor_29791207
\put(136.2,-529.876)10.0061T1cmrmn\selectfontcolor_29791The institution has a 
\put(232.578,-529.876)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-529.876)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-542.661)10.0061T1cmrmn\selectfontcolor_29791208
\put(136.2,-542.661)10.0061T1cmrmn\selectfontcolor_29791Management periodicall
\put(232.578,-542.661)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-542.661)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-555.445)10.0061T1cmrmn\selectfontcolor_29791209
\put(136.2,-555.445)10.0061T1cmrmn\selectfontcolor_29791The cybersecurity strat
\put(232.578,-555.445)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-555.445)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-568.229)10.0061T1cmrmn\selectfontcolor_29791210
\put(136.2,-568.229)10.0061T1cmrmn\selectfontcolor_29791Management links strat
\put(232.578,-568.229)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-568.229)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-581.013)10.0061T1cmrmn\selectfontcolor_29791211
\put(136.2,-581.013)10.0061T1cmrmn\selectfontcolor_29791A formal process is in
\put(232.578,-581.013)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-581.013)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-593.798)10.0061T1cmrmn\selectfontcolor_29791212
\put(136.2,-593.798)10.0061T1cmrmn\selectfontcolor_29791The cybersecurity strat
\put(232.578,-593.798)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-593.798)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-606.582)10.0061T1cmrmn\selectfontcolor_29791213
\put(136.2,-606.582)10.0061T1cmrmn\selectfontcolor_29791Industry-recognized c
\put(232.578,-606.582)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-606.582)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-619.366)10.0061T1cmrmn\selectfontcolor_29791214
\put(136.2,-619.366)10.0061T1cmrmn\selectfontcolor_29791The cybersecurity strat
\put(232.578,-619.366)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-619.366)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-632.15)10.0061T1cmrmn\selectfontcolor_29791215
\put(136.2,-632.15)10.0061T1cmrmn\selectfontcolor_29791The risk appetite is inf
\put(232.578,-632.15)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-632.15)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-644.935)10.0061T1cmrmn\selectfontcolor_29791216
\put(136.2,-644.935)10.0061T1cmrmn\selectfontcolor_29791Management is continu
\put(232.578,-644.935)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-644.935)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-657.719)10.0061T1cmrmn\selectfontcolor_29791217
\put(136.2,-657.719)10.0061T1cmrmn\selectfontcolor_29791The cybersecurity strat
\put(232.578,-657.719)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-657.719)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-670.503)10.0061T1cmrmn\selectfontcolor_29791218
\put(136.2,-670.503)10.0061T1cmrmn\selectfontcolor_29791An inventory of organi
\put(232.578,-670.503)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-670.503)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-683.287)10.0061T1cmrmn\selectfontcolor_29791219
\put(136.2,-683.287)10.0061T1cmrmn\selectfontcolor_29791Organizational assets 
\put(232.578,-683.287)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-683.287)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-696.072)10.0061T1cmrmn\selectfontcolor_29791220
\put(136.2,-696.072)10.0061T1cmrmn\selectfontcolor_29791Management assigns acc
\put(232.578,-696.072)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-696.072)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-708.856)10.0061T1cmrmn\selectfontcolor_29791221
\put(136.2,-708.856)10.0061T1cmrmn\selectfontcolor_29791A change management p
\put(232.578,-708.856)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-708.856)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-721.64)10.0061T1cmrmn\selectfontcolor_29791222
\put(136.2,-721.64)10.0061T1cmrmn\selectfontcolor_29791The asset inventory, i
\put(232.578,-721.64)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-721.64)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-734.424)10.0061T1cmrmn\selectfontcolor_29791223
\put(136.2,-734.424)10.0061T1cmrmn\selectfontcolor_29791The institution has a 
\put(232.578,-734.424)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-734.424)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-747.209)10.0061T1cmrmn\selectfontcolor_29791224
\put(136.2,-747.209)10.0061T1cmrmn\selectfontcolor_29791The institution proact
\put(232.578,-747.209)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-747.209)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
picture

tikzpicture[overlay]\path(0pt,0pt);tikzpicture
picture(-5,0)(2.5,0)
\put(69.302,-69.64301)10.0061T1cmrmn\selectfontcolor_29791225
\put(136.2,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Changes are formally a
\put(232.578,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-69.64301)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-82.42798)10.0061T1cmrmn\selectfontcolor_29791226
\put(136.2,-82.42798)10.0061T1cmrmn\selectfontcolor_29791Baseline configuratio
\put(232.578,-82.42798)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-82.42798)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-95.21198)10.0061T1cmrmn\selectfontcolor_29791227
\put(136.2,-95.21198)10.0061T1cmrmn\selectfontcolor_29791A formal IT change man
\put(232.578,-95.21198)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-95.21198)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-107.996)10.0061T1cmrmn\selectfontcolor_29791228
\put(136.2,-107.996)10.0061T1cmrmn\selectfontcolor_29791Supply chain risk is r
\put(232.578,-107.996)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-107.996)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-120.78)10.0061T1cmrmn\selectfontcolor_29791229
\put(136.2,-120.78)10.0061T1cmrmn\selectfontcolor_29791Automated tools enable
\put(232.578,-120.78)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-120.78)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-133.565)10.0061T1cmrmn\selectfontcolor_29791230
\put(136.2,-133.565)10.0061T1cmrmn\selectfontcolor_29791Automated processes a
\put(232.578,-133.565)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-133.565)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-146.349)10.0061T1cmrmn\selectfontcolor_29791231
\put(136.2,-146.349)10.0061T1cmrmn\selectfontcolor_29791The change management
\put(232.578,-146.349)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-146.349)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-159.133)10.0061T1cmrmn\selectfontcolor_29791232
\put(136.2,-159.133)10.0061T1cmrmn\selectfontcolor_29791A formal change manag
\put(232.578,-159.133)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-159.133)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-171.917)10.0061T1cmrmn\selectfontcolor_29791233
\put(136.2,-171.917)10.0061T1cmrmn\selectfontcolor_29791Comprehensive automat
\put(232.578,-171.917)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-171.917)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-184.702)10.0061T1cmrmn\selectfontcolor_29791234
\put(136.2,-184.702)10.0061T1cmrmn\selectfontcolor_29791An information securit
\put(232.578,-184.702)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-184.702)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-197.486)10.0061T1cmrmn\selectfontcolor_29791235
\put(136.2,-197.486)10.0061T1cmrmn\selectfontcolor_29791The risk management pr
\put(232.578,-197.486)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-197.486)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-210.27)10.0061T1cmrmn\selectfontcolor_29791236
\put(136.2,-210.27)10.0061T1cmrmn\selectfontcolor_29791Management reviews and
\put(232.578,-210.27)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-210.27)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-223.054)10.0061T1cmrmn\selectfontcolor_29791237
\put(136.2,-223.054)10.0061T1cmrmn\selectfontcolor_29791Management monitors m
\put(232.578,-223.054)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-223.054)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-235.839)10.0061T1cmrmn\selectfontcolor_29791238
\put(136.2,-235.839)10.0061T1cmrmn\selectfontcolor_29791The cybersecurity funct
\put(232.578,-235.839)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-235.839)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-248.623)10.0061T1cmrmn\selectfontcolor_29791239
\put(136.2,-248.623)10.0061T1cmrmn\selectfontcolor_29791The risk management pr
\put(232.578,-248.623)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-248.623)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-261.407)10.0061T1cmrmn\selectfontcolor_29791240
\put(136.2,-261.407)10.0061T1cmrmn\selectfontcolor_29791Benchmarks or target 
\put(232.578,-261.407)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-261.407)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-274.191)10.0061T1cmrmn\selectfontcolor_29791241
\put(136.2,-274.191)10.0061T1cmrmn\selectfontcolor_29791Management uses the r
\put(232.578,-274.191)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-274.191)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-286.976)10.0061T1cmrmn\selectfontcolor_29791242
\put(136.2,-286.976)10.0061T1cmrmn\selectfontcolor_29791There is a process to 
\put(232.578,-286.976)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-286.976)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-299.76)10.0061T1cmrmn\selectfontcolor_29791243
\put(136.2,-299.76)10.0061T1cmrmn\selectfontcolor_29791Cybersecurity metrics 
\put(232.578,-299.76)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-299.76)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-312.544)10.0061T1cmrmn\selectfontcolor_29791244
\put(136.2,-312.544)10.0061T1cmrmn\selectfontcolor_29791Independent risk manag
\put(232.578,-312.544)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-312.544)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-325.328)10.0061T1cmrmn\selectfontcolor_29791245
\put(136.2,-325.328)10.0061T1cmrmn\selectfontcolor_29791Independent risk mana
\put(232.578,-325.328)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-325.328)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-338.113)10.0061T1cmrmn\selectfontcolor_29791246
\put(136.2,-338.113)10.0061T1cmrmn\selectfontcolor_29791A process is in place t
\put(232.578,-338.113)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-338.113)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-350.897)10.0061T1cmrmn\selectfontcolor_29791247
\put(136.2,-350.897)10.0061T1cmrmn\selectfontcolor_29791The cyber risk data agg
\put(232.578,-350.897)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-350.897)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-363.681)10.0061T1cmrmn\selectfontcolor_29791248
\put(136.2,-363.681)10.0061T1cmrmn\selectfontcolor_29791The risk management fu
\put(232.578,-363.681)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-363.681)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-376.465)10.0061T1cmrmn\selectfontcolor_29791249
\put(136.2,-376.465)10.0061T1cmrmn\selectfontcolor_29791A process is in place t
\put(232.578,-376.465)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-376.465)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-389.25)10.0061T1cmrmn\selectfontcolor_29791250
\put(136.2,-389.25)10.0061T1cmrmn\selectfontcolor_29791A risk assessment focu
\put(232.578,-389.25)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-389.25)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-402.034)10.0061T1cmrmn\selectfontcolor_29791251
\put(136.2,-402.034)10.0061T1cmrmn\selectfontcolor_29791The risk assessment id
\put(232.578,-402.034)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-402.034)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-414.818)10.0061T1cmrmn\selectfontcolor_29791252
\put(136.2,-414.818)10.0061T1cmrmn\selectfontcolor_29791The risk assessment i
\put(232.578,-414.818)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-414.818)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-427.602)10.0061T1cmrmn\selectfontcolor_29791253
\put(136.2,-427.602)10.0061T1cmrmn\selectfontcolor_29791Risk assessments are u
\put(232.578,-427.602)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-427.602)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-440.387)10.0061T1cmrmn\selectfontcolor_29791254
\put(136.2,-440.387)10.0061T1cmrmn\selectfontcolor_29791The focus of the risk
\put(232.578,-440.387)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-440.387)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-453.171)10.0061T1cmrmn\selectfontcolor_29791255
\put(136.2,-453.171)10.0061T1cmrmn\selectfontcolor_29791The risk assessment c
\put(232.578,-453.171)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-453.171)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-465.955)10.0061T1cmrmn\selectfontcolor_29791256
\put(136.2,-465.955)10.0061T1cmrmn\selectfontcolor_29791The risk assessment i
\put(232.578,-465.955)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-465.955)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-478.739)10.0061T1cmrmn\selectfontcolor_29791257
\put(136.2,-478.739)10.0061T1cmrmn\selectfontcolor_29791An enterprise-wide ris
\put(232.578,-478.739)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-478.739)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-491.524)10.0061T1cmrmn\selectfontcolor_29791258
\put(136.2,-491.524)10.0061T1cmrmn\selectfontcolor_29791The risk assessment is
\put(232.578,-491.524)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-491.524)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-504.308)10.0061T1cmrmn\selectfontcolor_29791259
\put(136.2,-504.308)10.0061T1cmrmn\selectfontcolor_29791The institution uses i
\put(232.578,-504.308)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-504.308)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-517.092)10.0061T1cmrmn\selectfontcolor_29791260
\put(136.2,-517.092)10.0061T1cmrmn\selectfontcolor_29791Advanced or automated 
\put(232.578,-517.092)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-517.092)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-529.876)10.0061T1cmrmn\selectfontcolor_29791261
\put(136.2,-529.876)10.0061T1cmrmn\selectfontcolor_29791Independent audit or r
\put(232.578,-529.876)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-529.876)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-542.661)10.0061T1cmrmn\selectfontcolor_29791262
\put(136.2,-542.661)10.0061T1cmrmn\selectfontcolor_29791The independent audit 
\put(232.578,-542.661)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-542.661)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-555.445)10.0061T1cmrmn\selectfontcolor_29791263
\put(136.2,-555.445)10.0061T1cmrmn\selectfontcolor_29791Logging practices are
\put(232.578,-555.445)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-555.445)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-568.229)10.0061T1cmrmn\selectfontcolor_29791264
\put(136.2,-568.229)10.0061T1cmrmn\selectfontcolor_29791Issues and corrective 
\put(232.578,-568.229)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-568.229)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-581.013)10.0061T1cmrmn\selectfontcolor_29791265
\put(136.2,-581.013)10.0061T1cmrmn\selectfontcolor_29791The independent audit 
\put(232.578,-581.013)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-581.013)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-593.798)10.0061T1cmrmn\selectfontcolor_29791266
\put(136.2,-593.798)10.0061T1cmrmn\selectfontcolor_29791The independent audit f
\put(232.578,-593.798)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-593.798)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-606.582)10.0061T1cmrmn\selectfontcolor_29791267
\put(136.2,-606.582)10.0061T1cmrmn\selectfontcolor_29791The independent audit f
\put(232.578,-606.582)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-606.582)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-619.366)10.0061T1cmrmn\selectfontcolor_29791268
\put(136.2,-619.366)10.0061T1cmrmn\selectfontcolor_29791The independent audit 
\put(232.578,-619.366)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-619.366)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-632.15)10.0061T1cmrmn\selectfontcolor_29791269
\put(136.2,-632.15)10.0061T1cmrmn\selectfontcolor_29791The independent audit 
\put(232.578,-632.15)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-632.15)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-644.935)10.0061T1cmrmn\selectfontcolor_29791270
\put(136.2,-644.935)10.0061T1cmrmn\selectfontcolor_29791A formal process is in 
\put(232.578,-644.935)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-644.935)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-657.719)10.0061T1cmrmn\selectfontcolor_29791271
\put(136.2,-657.719)10.0061T1cmrmn\selectfontcolor_29791The independent audit f
\put(232.578,-657.719)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-657.719)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-670.503)10.0061T1cmrmn\selectfontcolor_29791272
\put(136.2,-670.503)10.0061T1cmrmn\selectfontcolor_29791The independent audit
\put(232.578,-670.503)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-670.503)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-683.287)10.0061T1cmrmn\selectfontcolor_29791273
\put(136.2,-683.287)10.0061T1cmrmn\selectfontcolor_29791Independent audits or 
\put(232.578,-683.287)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-683.287)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-696.072)10.0061T1cmrmn\selectfontcolor_29791274
\put(136.2,-696.072)10.0061T1cmrmn\selectfontcolor_29791A formal process is in
\put(232.578,-696.072)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-696.072)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-708.856)10.0061T1cmrmn\selectfontcolor_29791275
\put(136.2,-708.856)10.0061T1cmrmn\selectfontcolor_29791The independent audit 
\put(232.578,-708.856)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-708.856)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-721.64)10.0061T1cmrmn\selectfontcolor_29791276
\put(136.2,-721.64)10.0061T1cmrmn\selectfontcolor_29791Independent audits or 
\put(232.578,-721.64)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-721.64)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-734.424)10.0061T1cmrmn\selectfontcolor_29791277
\put(136.2,-734.424)10.0061T1cmrmn\selectfontcolor_29791A formal process is in
\put(232.578,-734.424)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-734.424)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-747.209)10.0061T1cmrmn\selectfontcolor_29791278
\put(136.2,-747.209)10.0061T1cmrmn\selectfontcolor_29791The independent audit 
\put(232.578,-747.209)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-747.209)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
picture

tikzpicture[overlay]\path(0pt,0pt);tikzpicture
picture(-5,0)(2.5,0)
\put(69.302,-69.64301)10.0061T1cmrmn\selectfontcolor_29791279
\put(136.2,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Information security ro
\put(232.578,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-69.64301)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-82.42798)10.0061T1cmrmn\selectfontcolor_29791280
\put(136.2,-82.42798)10.0061T1cmrmn\selectfontcolor_29791Processes are in place
\put(232.578,-82.42798)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-82.42798)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-95.21198)10.0061T1cmrmn\selectfontcolor_29791281
\put(136.2,-95.21198)10.0061T1cmrmn\selectfontcolor_29791A formal process is us
\put(232.578,-95.21198)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-95.21198)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-107.996)10.0061T1cmrmn\selectfontcolor_29791282
\put(136.2,-107.996)10.0061T1cmrmn\selectfontcolor_29791Management with approp
\put(232.578,-107.996)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-107.996)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-120.78)10.0061T1cmrmn\selectfontcolor_29791283
\put(136.2,-120.78)10.0061T1cmrmn\selectfontcolor_29791Staff with cybersecurit
\put(232.578,-120.78)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-120.78)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-133.565)10.0061T1cmrmn\selectfontcolor_29791284
\put(136.2,-133.565)10.0061T1cmrmn\selectfontcolor_29791Employment candidates,
\put(232.578,-133.565)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-133.565)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-146.349)10.0061T1cmrmn\selectfontcolor_29791285
\put(136.2,-146.349)10.0061T1cmrmn\selectfontcolor_29791The institution has a p
\put(232.578,-146.349)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-146.349)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-159.133)10.0061T1cmrmn\selectfontcolor_29791286
\put(136.2,-159.133)10.0061T1cmrmn\selectfontcolor_29791The institution benchm
\put(232.578,-159.133)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-159.133)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-171.917)10.0061T1cmrmn\selectfontcolor_29791287
\put(136.2,-171.917)10.0061T1cmrmn\selectfontcolor_29791Dedicated cybersecurit
\put(232.578,-171.917)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-171.917)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-184.702)10.0061T1cmrmn\selectfontcolor_29791288
\put(136.2,-184.702)10.0061T1cmrmn\selectfontcolor_29791The institution active
\put(232.578,-184.702)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-184.702)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-197.486)10.0061T1cmrmn\selectfontcolor_29791289
\put(136.2,-197.486)10.0061T1cmrmn\selectfontcolor_29791Annual information secu
\put(232.578,-197.486)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-197.486)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-210.27)10.0061T1cmrmn\selectfontcolor_29791290
\put(136.2,-210.27)10.0061T1cmrmn\selectfontcolor_29791Annual information sec
\put(232.578,-210.27)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-210.27)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-223.054)10.0061T1cmrmn\selectfontcolor_29791291
\put(136.2,-223.054)10.0061T1cmrmn\selectfontcolor_29791Situational awareness 
\put(232.578,-223.054)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-223.054)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-235.839)10.0061T1cmrmn\selectfontcolor_29791292
\put(136.2,-235.839)10.0061T1cmrmn\selectfontcolor_29791Customer awareness ma
\put(232.578,-235.839)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-235.839)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-248.623)10.0061T1cmrmn\selectfontcolor_29791293
\put(136.2,-248.623)10.0061T1cmrmn\selectfontcolor_29791The institution has a 
\put(232.578,-248.623)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-248.623)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-261.407)10.0061T1cmrmn\selectfontcolor_29791294
\put(136.2,-261.407)10.0061T1cmrmn\selectfontcolor_29791Management is provided
\put(232.578,-261.407)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-261.407)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-274.191)10.0061T1cmrmn\selectfontcolor_29791295
\put(136.2,-274.191)10.0061T1cmrmn\selectfontcolor_29791Employees with privile
\put(232.578,-274.191)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-274.191)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-286.976)10.0061T1cmrmn\selectfontcolor_29791296
\put(136.2,-286.976)10.0061T1cmrmn\selectfontcolor_29791Business units are prov
\put(232.578,-286.976)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-286.976)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-299.76)10.0061T1cmrmn\selectfontcolor_29791297
\put(136.2,-299.76)10.0061T1cmrmn\selectfontcolor_29791The institution validat
\put(232.578,-299.76)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-299.76)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-312.544)10.0061T1cmrmn\selectfontcolor_29791298
\put(136.2,-312.544)10.0061T1cmrmn\selectfontcolor_29791Management incorporat
\put(232.578,-312.544)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-312.544)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-325.328)10.0061T1cmrmn\selectfontcolor_29791299
\put(136.2,-325.328)10.0061T1cmrmn\selectfontcolor_29791Cybersecurity awarenes
\put(232.578,-325.328)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-325.328)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-338.113)10.0061T1cmrmn\selectfontcolor_29791300
\put(136.2,-338.113)10.0061T1cmrmn\selectfontcolor_29791Business units are prov
\put(232.578,-338.113)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-338.113)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-350.897)10.0061T1cmrmn\selectfontcolor_29791301
\put(136.2,-350.897)10.0061T1cmrmn\selectfontcolor_29791The institution routine
\put(232.578,-350.897)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-350.897)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-363.681)10.0061T1cmrmn\selectfontcolor_29791302
\put(136.2,-363.681)10.0061T1cmrmn\selectfontcolor_29791Independent directors 
\put(232.578,-363.681)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-363.681)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-376.465)10.0061T1cmrmn\selectfontcolor_29791303
\put(136.2,-376.465)10.0061T1cmrmn\selectfontcolor_29791Key performance indic
\put(232.578,-376.465)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-376.465)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-389.25)10.0061T1cmrmn\selectfontcolor_29791304
\put(136.2,-389.25)10.0061T1cmrmn\selectfontcolor_29791Management holds empl
\put(232.578,-389.25)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-389.25)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-402.034)10.0061T1cmrmn\selectfontcolor_29791305
\put(136.2,-402.034)10.0061T1cmrmn\selectfontcolor_29791The institution has fo
\put(232.578,-402.034)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-402.034)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-414.818)10.0061T1cmrmn\selectfontcolor_29791306
\put(136.2,-414.818)10.0061T1cmrmn\selectfontcolor_29791Cyber risks are active
\put(232.578,-414.818)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-414.818)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-427.602)10.0061T1cmrmn\selectfontcolor_29791307
\put(136.2,-427.602)10.0061T1cmrmn\selectfontcolor_29791Employees have a clear
\put(232.578,-427.602)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-427.602)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-440.387)10.0061T1cmrmn\selectfontcolor_29791308
\put(136.2,-440.387)10.0061T1cmrmn\selectfontcolor_29791Management ensures pe
\put(232.578,-440.387)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-440.387)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-453.171)10.0061T1cmrmn\selectfontcolor_29791309
\put(136.2,-453.171)10.0061T1cmrmn\selectfontcolor_29791The risk culture requir
\put(232.578,-453.171)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-453.171)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-465.955)10.0061T1cmrmn\selectfontcolor_29791310
\put(136.2,-465.955)10.0061T1cmrmn\selectfontcolor_29791Cyber risk reporting 
\put(232.578,-465.955)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-465.955)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-478.739)10.0061T1cmrmn\selectfontcolor_29791311
\put(136.2,-478.739)10.0061T1cmrmn\selectfontcolor_29791Management ensures c
\put(232.578,-478.739)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-478.739)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-491.524)10.0061T1cmrmn\selectfontcolor_29791312
\put(136.2,-491.524)10.0061T1cmrmn\selectfontcolor_29791The institution leads 
\put(232.578,-491.524)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-491.524)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-504.308)10.0061T1cmrmn\selectfontcolor_29791313
\put(136.2,-504.308)10.0061T1cmrmn\selectfontcolor_29791The institution belon
\put(232.578,-504.308)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-504.308)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-517.092)10.0061T1cmrmn\selectfontcolor_29791314
\put(136.2,-517.092)10.0061T1cmrmn\selectfontcolor_29791Threat information is u
\put(232.578,-517.092)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-517.092)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-529.876)10.0061T1cmrmn\selectfontcolor_29791315
\put(136.2,-529.876)10.0061T1cmrmn\selectfontcolor_29791Threat information is
\put(232.578,-529.876)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-529.876)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-542.661)10.0061T1cmrmn\selectfontcolor_29791316
\put(136.2,-542.661)10.0061T1cmrmn\selectfontcolor_29791Threat information rec
\put(232.578,-542.661)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-542.661)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-555.445)10.0061T1cmrmn\selectfontcolor_29791317
\put(136.2,-555.445)10.0061T1cmrmn\selectfontcolor_29791A formal threat intell
\put(232.578,-555.445)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-555.445)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-568.229)10.0061T1cmrmn\selectfontcolor_29791318
\put(136.2,-568.229)10.0061T1cmrmn\selectfontcolor_29791Protocols are impleme
\put(232.578,-568.229)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-568.229)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-581.013)10.0061T1cmrmn\selectfontcolor_29791319
\put(136.2,-581.013)10.0061T1cmrmn\selectfontcolor_29791A read-only, central re
\put(232.578,-581.013)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-581.013)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-593.798)10.0061T1cmrmn\selectfontcolor_29791320
\put(136.2,-593.798)10.0061T1cmrmn\selectfontcolor_29791A cyber intelligence m
\put(232.578,-593.798)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-593.798)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-606.582)10.0061T1cmrmn\selectfontcolor_29791321
\put(136.2,-606.582)10.0061T1cmrmn\selectfontcolor_29791Threat intelligence is 
\put(232.578,-606.582)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-606.582)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-619.366)10.0061T1cmrmn\selectfontcolor_29791322
\put(136.2,-619.366)10.0061T1cmrmn\selectfontcolor_29791The institution’s threa
\put(232.578,-619.366)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-619.366)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-632.15)10.0061T1cmrmn\selectfontcolor_29791323
\put(136.2,-632.15)10.0061T1cmrmn\selectfontcolor_29791A threat analysis syst
\put(232.578,-632.15)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-632.15)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-644.935)10.0061T1cmrmn\selectfontcolor_29791324
\put(136.2,-644.935)10.0061T1cmrmn\selectfontcolor_29791The institution is inv
\put(232.578,-644.935)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-644.935)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-657.719)10.0061T1cmrmn\selectfontcolor_29791325
\put(136.2,-657.719)10.0061T1cmrmn\selectfontcolor_29791Audit log records and 
\put(232.578,-657.719)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-657.719)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-670.503)10.0061T1cmrmn\selectfontcolor_29791326
\put(136.2,-670.503)10.0061T1cmrmn\selectfontcolor_29791Computer event logs a
\put(232.578,-670.503)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-670.503)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-683.287)10.0061T1cmrmn\selectfontcolor_29791327
\put(136.2,-683.287)10.0061T1cmrmn\selectfontcolor_29791A process is implement
\put(232.578,-683.287)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-683.287)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-696.072)10.0061T1cmrmn\selectfontcolor_29791328
\put(136.2,-696.072)10.0061T1cmrmn\selectfontcolor_29791The threat information
\put(232.578,-696.072)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-696.072)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-708.856)10.0061T1cmrmn\selectfontcolor_29791329
\put(136.2,-708.856)10.0061T1cmrmn\selectfontcolor_29791Security processes an
\put(232.578,-708.856)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-708.856)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-721.64)10.0061T1cmrmn\selectfontcolor_29791330
\put(136.2,-721.64)10.0061T1cmrmn\selectfontcolor_29791Monitoring systems ope
\put(232.578,-721.64)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-721.64)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-734.424)10.0061T1cmrmn\selectfontcolor_29791331
\put(136.2,-734.424)10.0061T1cmrmn\selectfontcolor_29791A threat intelligence t
\put(232.578,-734.424)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-734.424)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-747.209)10.0061T1cmrmn\selectfontcolor_29791332
\put(136.2,-747.209)10.0061T1cmrmn\selectfontcolor_29791A profile is created for
\put(232.578,-747.209)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-747.209)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
picture

tikzpicture[overlay]\path(0pt,0pt);tikzpicture
picture(-5,0)(2.5,0)
\put(69.302,-69.64301)10.0061T1cmrmn\selectfontcolor_29791333
\put(136.2,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Threat information sou
\put(232.578,-69.64301)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-69.64301)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-82.42798)10.0061T1cmrmn\selectfontcolor_29791334
\put(136.2,-82.42798)10.0061T1cmrmn\selectfontcolor_29791Threat intelligence is 
\put(232.578,-82.42798)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-82.42798)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-95.21198)10.0061T1cmrmn\selectfontcolor_29791335
\put(136.2,-95.21198)10.0061T1cmrmn\selectfontcolor_29791A dedicated cyber thre
\put(232.578,-95.21198)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-95.21198)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-107.996)10.0061T1cmrmn\selectfontcolor_29791336
\put(136.2,-107.996)10.0061T1cmrmn\selectfontcolor_29791Formal processes have 
\put(232.578,-107.996)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-107.996)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-120.78)10.0061T1cmrmn\selectfontcolor_29791337
\put(136.2,-120.78)10.0061T1cmrmn\selectfontcolor_29791Emerging internal and 
\put(232.578,-120.78)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-120.78)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-133.565)10.0061T1cmrmn\selectfontcolor_29791338
\put(136.2,-133.565)10.0061T1cmrmn\selectfontcolor_29791Threat intelligence is v
\put(232.578,-133.565)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-133.565)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-146.349)10.0061T1cmrmn\selectfontcolor_29791339
\put(136.2,-146.349)10.0061T1cmrmn\selectfontcolor_29791Threat intelligence is
\put(232.578,-146.349)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-146.349)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-159.133)10.0061T1cmrmn\selectfontcolor_29791340
\put(136.2,-159.133)10.0061T1cmrmn\selectfontcolor_29791The institution uses mu
\put(232.578,-159.133)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-159.133)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-171.917)10.0061T1cmrmn\selectfontcolor_29791341
\put(136.2,-171.917)10.0061T1cmrmn\selectfontcolor_29791Highest risk scenarios
\put(232.578,-171.917)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-171.917)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-184.702)10.0061T1cmrmn\selectfontcolor_29791342
\put(136.2,-184.702)10.0061T1cmrmn\selectfontcolor_29791IT systems automatical
\put(232.578,-184.702)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-184.702)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-197.486)10.0061T1cmrmn\selectfontcolor_29791343
\put(136.2,-197.486)10.0061T1cmrmn\selectfontcolor_29791Information security t
\put(232.578,-197.486)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-197.486)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-210.27)10.0061T1cmrmn\selectfontcolor_29791344
\put(136.2,-210.27)10.0061T1cmrmn\selectfontcolor_29791Contact information fo
\put(232.578,-210.27)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-210.27)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-223.054)10.0061T1cmrmn\selectfontcolor_29791345
\put(136.2,-223.054)10.0061T1cmrmn\selectfontcolor_29791Information about thr
\put(232.578,-223.054)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-223.054)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-235.839)10.0061T1cmrmn\selectfontcolor_29791346
\put(136.2,-235.839)10.0061T1cmrmn\selectfontcolor_29791A formal and secure pro
\put(232.578,-235.839)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-235.839)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-248.623)10.0061T1cmrmn\selectfontcolor_29791347
\put(136.2,-248.623)10.0061T1cmrmn\selectfontcolor_29791A representative from 
\put(232.578,-248.623)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-248.623)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-261.407)10.0061T1cmrmn\selectfontcolor_29791348
\put(136.2,-261.407)10.0061T1cmrmn\selectfontcolor_29791A formal protocol is in
\put(232.578,-261.407)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-261.407)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-274.191)10.0061T1cmrmn\selectfontcolor_29791349
\put(136.2,-274.191)10.0061T1cmrmn\selectfontcolor_29791Information-sharing ag
\put(232.578,-274.191)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-274.191)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-286.976)10.0061T1cmrmn\selectfontcolor_29791350
\put(136.2,-286.976)10.0061T1cmrmn\selectfontcolor_29791Information is shared 
\put(232.578,-286.976)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-286.976)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-299.76)10.0061T1cmrmn\selectfontcolor_29791351
\put(136.2,-299.76)10.0061T1cmrmn\selectfontcolor_29791A process is in place 
\put(232.578,-299.76)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-299.76)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-312.544)10.0061T1cmrmn\selectfontcolor_29791352
\put(136.2,-312.544)10.0061T1cmrmn\selectfontcolor_29791Management communicat
\put(232.578,-312.544)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-312.544)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-325.328)10.0061T1cmrmn\selectfontcolor_29791353
\put(136.2,-325.328)10.0061T1cmrmn\selectfontcolor_29791Relationships exist wit
\put(232.578,-325.328)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-325.328)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-338.113)10.0061T1cmrmn\selectfontcolor_29791354
\put(136.2,-338.113)10.0061T1cmrmn\selectfontcolor_29791A network of trust rel
\put(232.578,-338.113)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-338.113)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-350.897)10.0061T1cmrmn\selectfontcolor_29791355
\put(136.2,-350.897)10.0061T1cmrmn\selectfontcolor_29791A mechanism is in place
\put(232.578,-350.897)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-350.897)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-363.681)10.0061T1cmrmn\selectfontcolor_29791356
\put(136.2,-363.681)10.0061T1cmrmn\selectfontcolor_29791A system automatically
\put(232.578,-363.681)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-363.681)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-376.465)10.0061T1cmrmn\selectfontcolor_29791357
\put(136.2,-376.465)10.0061T1cmrmn\selectfontcolor_29791The institution is lea
\put(232.578,-376.465)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-376.465)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-389.25)10.0061T1cmrmn\selectfontcolor_29791358
\put(136.2,-389.25)10.0061T1cmrmn\selectfontcolor_29791Network perimeter defe
\put(232.578,-389.25)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-389.25)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-402.034)10.0061T1cmrmn\selectfontcolor_29791359
\put(136.2,-402.034)10.0061T1cmrmn\selectfontcolor_29791Systems that are acces
\put(232.578,-402.034)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-402.034)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-414.818)10.0061T1cmrmn\selectfontcolor_29791360
\put(136.2,-414.818)10.0061T1cmrmn\selectfontcolor_29791All ports are monitore
\put(232.578,-414.818)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-414.818)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-427.602)10.0061T1cmrmn\selectfontcolor_29791361
\put(136.2,-427.602)10.0061T1cmrmn\selectfontcolor_29791Up to date antivirus a
\put(232.578,-427.602)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-427.602)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-440.387)10.0061T1cmrmn\selectfontcolor_29791362
\put(136.2,-440.387)10.0061T1cmrmn\selectfontcolor_29791Systems configurations
\put(232.578,-440.387)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-440.387)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-453.171)10.0061T1cmrmn\selectfontcolor_29791363
\put(136.2,-453.171)10.0061T1cmrmn\selectfontcolor_29791Ports, functions, prot
\put(232.578,-453.171)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-453.171)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-465.955)10.0061T1cmrmn\selectfontcolor_29791364
\put(136.2,-465.955)10.0061T1cmrmn\selectfontcolor_29791Access to make change
\put(232.578,-465.955)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-465.955)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-478.739)10.0061T1cmrmn\selectfontcolor_29791365
\put(136.2,-478.739)10.0061T1cmrmn\selectfontcolor_29791Programs that can over
\put(232.578,-478.739)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-478.739)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-491.524)10.0061T1cmrmn\selectfontcolor_29791366
\put(136.2,-491.524)10.0061T1cmrmn\selectfontcolor_29791System sessions are lo
\put(232.578,-491.524)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-491.524)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-504.308)10.0061T1cmrmn\selectfontcolor_29791367
\put(136.2,-504.308)10.0061T1cmrmn\selectfontcolor_29791Wireless network envir
\put(232.578,-504.308)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-504.308)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-517.092)10.0061T1cmrmn\selectfontcolor_29791368
\put(136.2,-517.092)10.0061T1cmrmn\selectfontcolor_29791There is a firewall at
\put(232.578,-517.092)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-517.092)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-529.876)10.0061T1cmrmn\selectfontcolor_29791369
\put(136.2,-529.876)10.0061T1cmrmn\selectfontcolor_29791Antivirus and intrusio
\put(232.578,-529.876)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-529.876)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-542.661)10.0061T1cmrmn\selectfontcolor_29791370
\put(136.2,-542.661)10.0061T1cmrmn\selectfontcolor_29791Technical controls pr
\put(232.578,-542.661)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-542.661)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-555.445)10.0061T1cmrmn\selectfontcolor_29791371
\put(136.2,-555.445)10.0061T1cmrmn\selectfontcolor_29791A risk-based solution i
\put(232.578,-555.445)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-555.445)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-568.229)10.0061T1cmrmn\selectfontcolor_29791372
\put(136.2,-568.229)10.0061T1cmrmn\selectfontcolor_29791Guest wireless network
\put(232.578,-568.229)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-568.229)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-581.013)10.0061T1cmrmn\selectfontcolor_29791373
\put(136.2,-581.013)10.0061T1cmrmn\selectfontcolor_29791Domain Name System S
\put(232.578,-581.013)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-581.013)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-593.798)10.0061T1cmrmn\selectfontcolor_29791374
\put(136.2,-593.798)10.0061T1cmrmn\selectfontcolor_29791Critical systems suppo
\put(232.578,-593.798)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-593.798)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-606.582)10.0061T1cmrmn\selectfontcolor_29791375
\put(136.2,-606.582)10.0061T1cmrmn\selectfontcolor_29791Controls for unsuppor
\put(232.578,-606.582)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-606.582)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-619.366)10.0061T1cmrmn\selectfontcolor_29791376
\put(136.2,-619.366)10.0061T1cmrmn\selectfontcolor_29791The enterprise network
\put(232.578,-619.366)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-619.366)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-632.15)10.0061T1cmrmn\selectfontcolor_29791377
\put(136.2,-632.15)10.0061T1cmrmn\selectfontcolor_29791Security controls are 
\put(232.578,-632.15)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-632.15)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-644.935)10.0061T1cmrmn\selectfontcolor_29791378
\put(136.2,-644.935)10.0061T1cmrmn\selectfontcolor_29791Wireless network envir
\put(232.578,-644.935)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-644.935)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-657.719)10.0061T1cmrmn\selectfontcolor_29791379
\put(136.2,-657.719)10.0061T1cmrmn\selectfontcolor_29791Wireless networks use 
\put(232.578,-657.719)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-657.719)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-670.503)10.0061T1cmrmn\selectfontcolor_29791380
\put(136.2,-670.503)10.0061T1cmrmn\selectfontcolor_29791The broadcast range of
\put(232.578,-670.503)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-670.503)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-683.287)10.0061T1cmrmn\selectfontcolor_29791381
\put(136.2,-683.287)10.0061T1cmrmn\selectfontcolor_29791Technical measures ar
\put(232.578,-683.287)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-683.287)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-696.072)10.0061T1cmrmn\selectfontcolor_29791382
\put(136.2,-696.072)10.0061T1cmrmn\selectfontcolor_29791Network environments a
\put(232.578,-696.072)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-696.072)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-708.856)10.0061T1cmrmn\selectfontcolor_29791383
\put(136.2,-708.856)10.0061T1cmrmn\selectfontcolor_29791Only one primary funct
\put(232.578,-708.856)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-708.856)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-721.64)10.0061T1cmrmn\selectfontcolor_29791384
\put(136.2,-721.64)10.0061T1cmrmn\selectfontcolor_29791Anti-spoofing measure
\put(232.578,-721.64)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-721.64)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-734.424)10.0061T1cmrmn\selectfontcolor_29791385
\put(136.2,-734.424)10.0061T1cmrmn\selectfontcolor_29791The institution risk sc
\put(232.578,-734.424)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-734.424)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-747.209)10.0061T1cmrmn\selectfontcolor_29791386
\put(136.2,-747.209)10.0061T1cmrmn\selectfontcolor_29791Automated controls are
\put(232.578,-747.209)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-747.209)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
picture

tikzpicture[overlay]\path(0pt,0pt);tikzpicture
picture(-5,0)(2.5,0)
\put(69.302,-69.64301)10.0061T1cmrmn\selectfontcolor_29791387
\put(136.2,-69.64301)10.0061T1cmrmn\selectfontcolor_29791The institution proact
\put(232.578,-69.64301)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-69.64301)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-82.42798)10.0061T1cmrmn\selectfontcolor_29791388
\put(136.2,-82.42798)10.0061T1cmrmn\selectfontcolor_29791Public-facing servers 
\put(232.578,-82.42798)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-82.42798)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-95.21198)10.0061T1cmrmn\selectfontcolor_29791389
\put(136.2,-95.21198)10.0061T1cmrmn\selectfontcolor_29791Employee access is gra
\put(232.578,-95.21198)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-95.21198)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-107.996)10.0061T1cmrmn\selectfontcolor_29791390
\put(136.2,-107.996)10.0061T1cmrmn\selectfontcolor_29791Employee access to sys
\put(232.578,-107.996)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-107.996)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-120.78)10.0061T1cmrmn\selectfontcolor_29791391
\put(136.2,-120.78)10.0061T1cmrmn\selectfontcolor_29791Elevated privileges (e.
\put(232.578,-120.78)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-120.78)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-133.565)10.0061T1cmrmn\selectfontcolor_29791392
\put(136.2,-133.565)10.0061T1cmrmn\selectfontcolor_29791User access reviews ar
\put(232.578,-133.565)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-133.565)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-146.349)10.0061T1cmrmn\selectfontcolor_29791393
\put(136.2,-146.349)10.0061T1cmrmn\selectfontcolor_29791Changes to physical an
\put(232.578,-146.349)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-146.349)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-159.133)10.0061T1cmrmn\selectfontcolor_29791394
\put(136.2,-159.133)10.0061T1cmrmn\selectfontcolor_29791Identification and aut
\put(232.578,-159.133)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-159.133)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-171.917)10.0061T1cmrmn\selectfontcolor_29791395
\put(136.2,-171.917)10.0061T1cmrmn\selectfontcolor_29791Access controls inclu
\put(232.578,-171.917)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-171.917)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-184.702)10.0061T1cmrmn\selectfontcolor_29791396
\put(136.2,-184.702)10.0061T1cmrmn\selectfontcolor_29791All default passwords
\put(232.578,-184.702)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-184.702)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-197.486)10.0061T1cmrmn\selectfontcolor_29791397
\put(136.2,-197.486)10.0061T1cmrmn\selectfontcolor_29791Customer access to Int
\put(232.578,-197.486)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-197.486)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-210.27)10.0061T1cmrmn\selectfontcolor_29791398
\put(136.2,-210.27)10.0061T1cmrmn\selectfontcolor_29791Production and non-pro
\put(232.578,-210.27)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-210.27)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-223.054)10.0061T1cmrmn\selectfontcolor_29791399
\put(136.2,-223.054)10.0061T1cmrmn\selectfontcolor_29791Physical security con
\put(232.578,-223.054)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-223.054)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-235.839)10.0061T1cmrmn\selectfontcolor_29791400
\put(136.2,-235.839)10.0061T1cmrmn\selectfontcolor_29791All passwords are encr
\put(232.578,-235.839)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-235.839)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-248.623)10.0061T1cmrmn\selectfontcolor_29791401
\put(136.2,-248.623)10.0061T1cmrmn\selectfontcolor_29791Confidential data are 
\put(232.578,-248.623)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-248.623)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-261.407)10.0061T1cmrmn\selectfontcolor_29791402
\put(136.2,-261.407)10.0061T1cmrmn\selectfontcolor_29791Mobile devices (e.g., 
\put(232.578,-261.407)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-261.407)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-274.191)10.0061T1cmrmn\selectfontcolor_29791403
\put(136.2,-274.191)10.0061T1cmrmn\selectfontcolor_29791Remote access to criti
\put(232.578,-274.191)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-274.191)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-286.976)10.0061T1cmrmn\selectfontcolor_29791404
\put(136.2,-286.976)10.0061T1cmrmn\selectfontcolor_29791Administrative, physica
\put(232.578,-286.976)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-286.976)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-299.76)10.0061T1cmrmn\selectfontcolor_29791405
\put(136.2,-299.76)10.0061T1cmrmn\selectfontcolor_29791Customer service (e.g.
\put(232.578,-299.76)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-299.76)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-312.544)10.0061T1cmrmn\selectfontcolor_29791406
\put(136.2,-312.544)10.0061T1cmrmn\selectfontcolor_29791Data is disposed of o
\put(232.578,-312.544)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-312.544)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-325.328)10.0061T1cmrmn\selectfontcolor_29791407
\put(136.2,-325.328)10.0061T1cmrmn\selectfontcolor_29791Changes to user acces
\put(232.578,-325.328)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-325.328)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-338.113)10.0061T1cmrmn\selectfontcolor_29791408
\put(136.2,-338.113)10.0061T1cmrmn\selectfontcolor_29791Administrators have tw
\put(232.578,-338.113)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-338.113)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-350.897)10.0061T1cmrmn\selectfontcolor_29791409
\put(136.2,-350.897)10.0061T1cmrmn\selectfontcolor_29791Use of customer data i
\put(232.578,-350.897)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-350.897)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-363.681)10.0061T1cmrmn\selectfontcolor_29791410
\put(136.2,-363.681)10.0061T1cmrmn\selectfontcolor_29791Physical access to hig
\put(232.578,-363.681)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-363.681)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-376.465)10.0061T1cmrmn\selectfontcolor_29791411
\put(136.2,-376.465)10.0061T1cmrmn\selectfontcolor_29791Controls are in place 
\put(232.578,-376.465)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-376.465)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-389.25)10.0061T1cmrmn\selectfontcolor_29791412
\put(136.2,-389.25)10.0061T1cmrmn\selectfontcolor_29791The institution has imp
\put(232.578,-389.25)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-389.25)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-402.034)10.0061T1cmrmn\selectfontcolor_29791413
\put(136.2,-402.034)10.0061T1cmrmn\selectfontcolor_29791Controls are in place 
\put(232.578,-402.034)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-402.034)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-414.818)10.0061T1cmrmn\selectfontcolor_29791414
\put(136.2,-414.818)10.0061T1cmrmn\selectfontcolor_29791Access controls are in
\put(232.578,-414.818)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-414.818)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-427.602)10.0061T1cmrmn\selectfontcolor_29791415
\put(136.2,-427.602)10.0061T1cmrmn\selectfontcolor_29791All physical and logic
\put(232.578,-427.602)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-427.602)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-440.387)10.0061T1cmrmn\selectfontcolor_29791416
\put(136.2,-440.387)10.0061T1cmrmn\selectfontcolor_29791Multifactor authentica
\put(232.578,-440.387)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-440.387)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-453.171)10.0061T1cmrmn\selectfontcolor_29791417
\put(136.2,-453.171)10.0061T1cmrmn\selectfontcolor_29791Multifactor authenticat
\put(232.578,-453.171)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-453.171)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-465.955)10.0061T1cmrmn\selectfontcolor_29791418
\put(136.2,-465.955)10.0061T1cmrmn\selectfontcolor_29791Confidential data are e
\put(232.578,-465.955)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-465.955)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-478.739)10.0061T1cmrmn\selectfontcolor_29791419
\put(136.2,-478.739)10.0061T1cmrmn\selectfontcolor_29791Controls are in place 
\put(232.578,-478.739)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-478.739)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-491.524)10.0061T1cmrmn\selectfontcolor_29791420
\put(136.2,-491.524)10.0061T1cmrmn\selectfontcolor_29791Encryption of select da
\put(232.578,-491.524)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-491.524)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-504.308)10.0061T1cmrmn\selectfontcolor_29791421
\put(136.2,-504.308)10.0061T1cmrmn\selectfontcolor_29791Customer authenticatio
\put(232.578,-504.308)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-504.308)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-517.092)10.0061T1cmrmn\selectfontcolor_29791422
\put(136.2,-517.092)10.0061T1cmrmn\selectfontcolor_29791Adaptive access contro
\put(232.578,-517.092)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-517.092)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-529.876)10.0061T1cmrmn\selectfontcolor_29791423
\put(136.2,-529.876)10.0061T1cmrmn\selectfontcolor_29791Unstructured confident
\put(232.578,-529.876)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-529.876)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-542.661)10.0061T1cmrmn\selectfontcolor_29791424
\put(136.2,-542.661)10.0061T1cmrmn\selectfontcolor_29791Tokenization is used to
\put(232.578,-542.661)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-542.661)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-555.445)10.0061T1cmrmn\selectfontcolor_29791425
\put(136.2,-555.445)10.0061T1cmrmn\selectfontcolor_29791The institution is lea
\put(232.578,-555.445)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-555.445)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-568.229)10.0061T1cmrmn\selectfontcolor_29791426
\put(136.2,-568.229)10.0061T1cmrmn\selectfontcolor_29791Real-time risk mitigat
\put(232.578,-568.229)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-568.229)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-581.013)10.0061T1cmrmn\selectfontcolor_29791427
\put(136.2,-581.013)10.0061T1cmrmn\selectfontcolor_29791Controls are in place 
\put(232.578,-581.013)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-581.013)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-593.798)10.0061T1cmrmn\selectfontcolor_29791428
\put(136.2,-593.798)10.0061T1cmrmn\selectfontcolor_29791Tools automatically b
\put(232.578,-593.798)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-593.798)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-606.582)10.0061T1cmrmn\selectfontcolor_29791429
\put(136.2,-606.582)10.0061T1cmrmn\selectfontcolor_29791Tools automatically bl
\put(232.578,-606.582)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-606.582)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-619.366)10.0061T1cmrmn\selectfontcolor_29791430
\put(136.2,-619.366)10.0061T1cmrmn\selectfontcolor_29791The institution has co
\put(232.578,-619.366)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-619.366)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-632.15)10.0061T1cmrmn\selectfontcolor_29791431
\put(136.2,-632.15)10.0061T1cmrmn\selectfontcolor_29791Controls are in place 
\put(232.578,-632.15)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-632.15)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-644.935)10.0061T1cmrmn\selectfontcolor_29791432
\put(136.2,-644.935)10.0061T1cmrmn\selectfontcolor_29791Antivirus and anti-mal
\put(232.578,-644.935)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-644.935)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-657.719)10.0061T1cmrmn\selectfontcolor_29791433
\put(136.2,-657.719)10.0061T1cmrmn\selectfontcolor_29791Mobile devices with ac
\put(232.578,-657.719)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-657.719)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-670.503)10.0061T1cmrmn\selectfontcolor_29791434
\put(136.2,-670.503)10.0061T1cmrmn\selectfontcolor_29791The institution wipes 
\put(232.578,-670.503)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-670.503)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-683.287)10.0061T1cmrmn\selectfontcolor_29791435
\put(136.2,-683.287)10.0061T1cmrmn\selectfontcolor_29791Data loss prevention c
\put(232.578,-683.287)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-683.287)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-696.072)10.0061T1cmrmn\selectfontcolor_29791436
\put(136.2,-696.072)10.0061T1cmrmn\selectfontcolor_29791Mobile device manageme
\put(232.578,-696.072)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-696.072)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-708.856)10.0061T1cmrmn\selectfontcolor_29791437
\put(136.2,-708.856)10.0061T1cmrmn\selectfontcolor_29791Mobile devices connect
\put(232.578,-708.856)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-708.856)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-721.64)10.0061T1cmrmn\selectfontcolor_29791438
\put(136.2,-721.64)10.0061T1cmrmn\selectfontcolor_29791Employees’ and third p
\put(232.578,-721.64)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-721.64)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-734.424)10.0061T1cmrmn\selectfontcolor_29791439
\put(136.2,-734.424)10.0061T1cmrmn\selectfontcolor_29791Confidential data and 
\put(232.578,-734.424)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-734.424)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-747.209)10.0061T1cmrmn\selectfontcolor_29791440
\put(136.2,-747.209)10.0061T1cmrmn\selectfontcolor_29791A centralized end-poin
\put(232.578,-747.209)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-747.209)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
picture

tikzpicture[overlay]\path(0pt,0pt);tikzpicture
picture(-5,0)(2.5,0)
\put(69.302,-69.64301)10.0061T1cmrmn\selectfontcolor_29791441
\put(136.2,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Developers working for
\put(232.578,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-69.64301)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-82.42798)10.0061T1cmrmn\selectfontcolor_29791442
\put(136.2,-82.42798)10.0061T1cmrmn\selectfontcolor_29791The security controls 
\put(232.578,-82.42798)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-82.42798)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-95.21198)10.0061T1cmrmn\selectfontcolor_29791443
\put(136.2,-95.21198)10.0061T1cmrmn\selectfontcolor_29791The security controls 
\put(232.578,-95.21198)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-95.21198)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-107.996)10.0061T1cmrmn\selectfontcolor_29791444
\put(136.2,-107.996)10.0061T1cmrmn\selectfontcolor_29791Intellectual property 
\put(232.578,-107.996)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-107.996)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-120.78)10.0061T1cmrmn\selectfontcolor_29791445
\put(136.2,-120.78)10.0061T1cmrmn\selectfontcolor_29791Security testing occur
\put(232.578,-120.78)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-120.78)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-133.565)10.0061T1cmrmn\selectfontcolor_29791446
\put(136.2,-133.565)10.0061T1cmrmn\selectfontcolor_29791Processes are in place
\put(232.578,-133.565)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-133.565)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-146.349)10.0061T1cmrmn\selectfontcolor_29791447
\put(136.2,-146.349)10.0061T1cmrmn\selectfontcolor_29791The security of applic
\put(232.578,-146.349)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-146.349)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-159.133)10.0061T1cmrmn\selectfontcolor_29791448
\put(136.2,-159.133)10.0061T1cmrmn\selectfontcolor_29791Software code executab
\put(232.578,-159.133)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-159.133)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-171.917)10.0061T1cmrmn\selectfontcolor_29791449
\put(136.2,-171.917)10.0061T1cmrmn\selectfontcolor_29791A risk-based, independ
\put(232.578,-171.917)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-171.917)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-184.702)10.0061T1cmrmn\selectfontcolor_29791450
\put(136.2,-184.702)10.0061T1cmrmn\selectfontcolor_29791Vulnerabilities identi
\put(232.578,-184.702)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-184.702)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-197.486)10.0061T1cmrmn\selectfontcolor_29791451
\put(136.2,-197.486)10.0061T1cmrmn\selectfontcolor_29791All interdependencies 
\put(232.578,-197.486)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-197.486)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-210.27)10.0061T1cmrmn\selectfontcolor_29791452
\put(136.2,-210.27)10.0061T1cmrmn\selectfontcolor_29791The security controls 
\put(232.578,-210.27)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-210.27)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-223.054)10.0061T1cmrmn\selectfontcolor_29791453
\put(136.2,-223.054)10.0061T1cmrmn\selectfontcolor_29791Software code is acti
\put(232.578,-223.054)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-223.054)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-235.839)10.0061T1cmrmn\selectfontcolor_29791454
\put(136.2,-235.839)10.0061T1cmrmn\selectfontcolor_29791Independent testing (i
\put(232.578,-235.839)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-235.839)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-248.623)10.0061T1cmrmn\selectfontcolor_29791455
\put(136.2,-248.623)10.0061T1cmrmn\selectfontcolor_29791Antivirus and anti-mal
\put(232.578,-248.623)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-248.623)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-261.407)10.0061T1cmrmn\selectfontcolor_29791456
\put(136.2,-261.407)10.0061T1cmrmn\selectfontcolor_29791Firewall rules are audit
\put(232.578,-261.407)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-261.407)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-274.191)10.0061T1cmrmn\selectfontcolor_29791457
\put(136.2,-274.191)10.0061T1cmrmn\selectfontcolor_29791E-mail protection mech
\put(232.578,-274.191)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-274.191)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-286.976)10.0061T1cmrmn\selectfontcolor_29791458
\put(136.2,-286.976)10.0061T1cmrmn\selectfontcolor_29791Independent penetratio
\put(232.578,-286.976)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-286.976)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-299.76)10.0061T1cmrmn\selectfontcolor_29791459
\put(136.2,-299.76)10.0061T1cmrmn\selectfontcolor_29791Independent penetratio
\put(232.578,-299.76)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-299.76)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-312.544)10.0061T1cmrmn\selectfontcolor_29791460
\put(136.2,-312.544)10.0061T1cmrmn\selectfontcolor_29791Antivirus and anti-mal
\put(232.578,-312.544)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-312.544)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-325.328)10.0061T1cmrmn\selectfontcolor_29791461
\put(136.2,-325.328)10.0061T1cmrmn\selectfontcolor_29791Firewall rules are upda
\put(232.578,-325.328)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-325.328)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-338.113)10.0061T1cmrmn\selectfontcolor_29791462
\put(136.2,-338.113)10.0061T1cmrmn\selectfontcolor_29791Vulnerability scannin
\put(232.578,-338.113)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-338.113)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-350.897)10.0061T1cmrmn\selectfontcolor_29791463
\put(136.2,-350.897)10.0061T1cmrmn\selectfontcolor_29791Processes are in place 
\put(232.578,-350.897)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-350.897)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-363.681)10.0061T1cmrmn\selectfontcolor_29791464
\put(136.2,-363.681)10.0061T1cmrmn\selectfontcolor_29791Audit or risk manageme
\put(232.578,-363.681)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-363.681)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-376.465)10.0061T1cmrmn\selectfontcolor_29791465
\put(136.2,-376.465)10.0061T1cmrmn\selectfontcolor_29791E-mails and attachmen
\put(232.578,-376.465)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-376.465)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-389.25)10.0061T1cmrmn\selectfontcolor_29791466
\put(136.2,-389.25)10.0061T1cmrmn\selectfontcolor_29791Weekly vulnerability 
\put(232.578,-389.25)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-389.25)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-402.034)10.0061T1cmrmn\selectfontcolor_29791467
\put(136.2,-402.034)10.0061T1cmrmn\selectfontcolor_29791Penetration tests incl
\put(232.578,-402.034)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-402.034)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-414.818)10.0061T1cmrmn\selectfontcolor_29791468
\put(136.2,-414.818)10.0061T1cmrmn\selectfontcolor_29791Automated tool(s) proa
\put(232.578,-414.818)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-414.818)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-427.602)10.0061T1cmrmn\selectfontcolor_29791469
\put(136.2,-427.602)10.0061T1cmrmn\selectfontcolor_29791User tasks and content
\put(232.578,-427.602)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-427.602)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-440.387)10.0061T1cmrmn\selectfontcolor_29791470
\put(136.2,-440.387)10.0061T1cmrmn\selectfontcolor_29791Vulnerability scanning
\put(232.578,-440.387)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-440.387)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-453.171)10.0061T1cmrmn\selectfontcolor_29791471
\put(136.2,-453.171)10.0061T1cmrmn\selectfontcolor_29791The institution is abl
\put(232.578,-453.171)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-453.171)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-465.955)10.0061T1cmrmn\selectfontcolor_29791472
\put(136.2,-465.955)10.0061T1cmrmn\selectfontcolor_29791Customer transactions
\put(232.578,-465.955)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-465.955)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-478.739)10.0061T1cmrmn\selectfontcolor_29791473
\put(136.2,-478.739)10.0061T1cmrmn\selectfontcolor_29791Logs of physical and/o
\put(232.578,-478.739)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-478.739)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-491.524)10.0061T1cmrmn\selectfontcolor_29791474
\put(136.2,-491.524)10.0061T1cmrmn\selectfontcolor_29791Access to critical syst
\put(232.578,-491.524)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-491.524)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-504.308)10.0061T1cmrmn\selectfontcolor_29791475
\put(136.2,-504.308)10.0061T1cmrmn\selectfontcolor_29791Elevated privileges ar
\put(232.578,-504.308)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-504.308)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-517.092)10.0061T1cmrmn\selectfontcolor_29791476
\put(136.2,-517.092)10.0061T1cmrmn\selectfontcolor_29791Systems are in place 
\put(232.578,-517.092)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-517.092)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-529.876)10.0061T1cmrmn\selectfontcolor_29791477
\put(136.2,-529.876)10.0061T1cmrmn\selectfontcolor_29791Security logs are revi
\put(232.578,-529.876)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-529.876)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-542.661)10.0061T1cmrmn\selectfontcolor_29791478
\put(136.2,-542.661)10.0061T1cmrmn\selectfontcolor_29791Logs provide traceabili
\put(232.578,-542.661)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-542.661)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-555.445)10.0061T1cmrmn\selectfontcolor_29791479
\put(136.2,-555.445)10.0061T1cmrmn\selectfontcolor_29791Thresholds have been 
\put(232.578,-555.445)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-555.445)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-568.229)10.0061T1cmrmn\selectfontcolor_29791480
\put(136.2,-568.229)10.0061T1cmrmn\selectfontcolor_29791Online customer trans
\put(232.578,-568.229)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-568.229)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-581.013)10.0061T1cmrmn\selectfontcolor_29791481
\put(136.2,-581.013)10.0061T1cmrmn\selectfontcolor_29791Tools to detect unaut
\put(232.578,-581.013)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-581.013)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-593.798)10.0061T1cmrmn\selectfontcolor_29791482
\put(136.2,-593.798)10.0061T1cmrmn\selectfontcolor_29791Tools actively monitor
\put(232.578,-593.798)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-593.798)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-606.582)10.0061T1cmrmn\selectfontcolor_29791483
\put(136.2,-606.582)10.0061T1cmrmn\selectfontcolor_29791Audit logs are backed u
\put(232.578,-606.582)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-606.582)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-619.366)10.0061T1cmrmn\selectfontcolor_29791484
\put(136.2,-619.366)10.0061T1cmrmn\selectfontcolor_29791Thresholds for securit
\put(232.578,-619.366)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-619.366)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-632.15)10.0061T1cmrmn\selectfontcolor_29791485
\put(136.2,-632.15)10.0061T1cmrmn\selectfontcolor_29791Anomalous activity and
\put(232.578,-632.15)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-632.15)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-644.935)10.0061T1cmrmn\selectfontcolor_29791486
\put(136.2,-644.935)10.0061T1cmrmn\selectfontcolor_29791An automated tool trig
\put(232.578,-644.935)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-644.935)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-657.719)10.0061T1cmrmn\selectfontcolor_29791487
\put(136.2,-657.719)10.0061T1cmrmn\selectfontcolor_29791External transfers fro
\put(232.578,-657.719)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-657.719)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-670.503)10.0061T1cmrmn\selectfontcolor_29791488
\put(136.2,-670.503)10.0061T1cmrmn\selectfontcolor_29791A system is in place 
\put(232.578,-670.503)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-670.503)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-683.287)10.0061T1cmrmn\selectfontcolor_29791489
\put(136.2,-683.287)10.0061T1cmrmn\selectfontcolor_29791An automated tool(s) i
\put(232.578,-683.287)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-683.287)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-696.072)10.0061T1cmrmn\selectfontcolor_29791490
\put(136.2,-696.072)10.0061T1cmrmn\selectfontcolor_29791Tags on fictitious conf
\put(232.578,-696.072)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-696.072)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-708.856)10.0061T1cmrmn\selectfontcolor_29791491
\put(136.2,-708.856)10.0061T1cmrmn\selectfontcolor_29791The institution has a 
\put(232.578,-708.856)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-708.856)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-721.64)10.0061T1cmrmn\selectfontcolor_29791492
\put(136.2,-721.64)10.0061T1cmrmn\selectfontcolor_29791The institution is deve
\put(232.578,-721.64)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-721.64)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-734.424)10.0061T1cmrmn\selectfontcolor_29791493
\put(136.2,-734.424)10.0061T1cmrmn\selectfontcolor_29791A normal network activ
\put(232.578,-734.424)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-734.424)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-747.209)10.0061T1cmrmn\selectfontcolor_29791494
\put(136.2,-747.209)10.0061T1cmrmn\selectfontcolor_29791Mechanisms (e.g., anti
\put(232.578,-747.209)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-747.209)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
picture

tikzpicture[overlay]\path(0pt,0pt);tikzpicture
picture(-5,0)(2.5,0)
\put(69.302,-69.64301)10.0061T1cmrmn\selectfontcolor_29791495
\put(136.2,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Processes are in place
\put(232.578,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-69.64301)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-82.42798)10.0061T1cmrmn\selectfontcolor_29791496
\put(136.2,-82.42798)10.0061T1cmrmn\selectfontcolor_29791Responsibilities for m
\put(232.578,-82.42798)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-82.42798)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-95.21198)10.0061T1cmrmn\selectfontcolor_29791497
\put(136.2,-95.21198)10.0061T1cmrmn\selectfontcolor_29791The physical environme
\put(232.578,-95.21198)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-95.21198)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-107.996)10.0061T1cmrmn\selectfontcolor_29791498
\put(136.2,-107.996)10.0061T1cmrmn\selectfontcolor_29791A process is in place t
\put(232.578,-107.996)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-107.996)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-120.78)10.0061T1cmrmn\selectfontcolor_29791499
\put(136.2,-120.78)10.0061T1cmrmn\selectfontcolor_29791Controls or tools (e.g.
\put(232.578,-120.78)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-120.78)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-133.565)10.0061T1cmrmn\selectfontcolor_29791500
\put(136.2,-133.565)10.0061T1cmrmn\selectfontcolor_29791Event detection proces
\put(232.578,-133.565)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-133.565)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-146.349)10.0061T1cmrmn\selectfontcolor_29791501
\put(136.2,-146.349)10.0061T1cmrmn\selectfontcolor_29791Specialized security mo
\put(232.578,-146.349)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-146.349)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-159.133)10.0061T1cmrmn\selectfontcolor_29791502
\put(136.2,-159.133)10.0061T1cmrmn\selectfontcolor_29791Automated tools detect
\put(232.578,-159.133)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-159.133)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-171.917)10.0061T1cmrmn\selectfontcolor_29791503
\put(136.2,-171.917)10.0061T1cmrmn\selectfontcolor_29791Real-time network mon
\put(232.578,-171.917)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-171.917)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-184.702)10.0061T1cmrmn\selectfontcolor_29791504
\put(136.2,-184.702)10.0061T1cmrmn\selectfontcolor_29791Real-time alerts are 
\put(232.578,-184.702)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-184.702)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-197.486)10.0061T1cmrmn\selectfontcolor_29791505
\put(136.2,-197.486)10.0061T1cmrmn\selectfontcolor_29791Tools are in place to 
\put(232.578,-197.486)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-197.486)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-210.27)10.0061T1cmrmn\selectfontcolor_29791506
\put(136.2,-210.27)10.0061T1cmrmn\selectfontcolor_29791The institution is lead
\put(232.578,-210.27)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-210.27)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-223.054)10.0061T1cmrmn\selectfontcolor_29791507
\put(136.2,-223.054)10.0061T1cmrmn\selectfontcolor_29791The institution is lead
\put(232.578,-223.054)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-223.054)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-235.839)10.0061T1cmrmn\selectfontcolor_29791508
\put(136.2,-235.839)10.0061T1cmrmn\selectfontcolor_29791A patch management pr
\put(232.578,-235.839)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-235.839)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-248.623)10.0061T1cmrmn\selectfontcolor_29791509
\put(136.2,-248.623)10.0061T1cmrmn\selectfontcolor_29791Patches are tested be
\put(232.578,-248.623)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-248.623)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-261.407)10.0061T1cmrmn\selectfontcolor_29791510
\put(136.2,-261.407)10.0061T1cmrmn\selectfontcolor_29791Patch management repo
\put(232.578,-261.407)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-261.407)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-274.191)10.0061T1cmrmn\selectfontcolor_29791511
\put(136.2,-274.191)10.0061T1cmrmn\selectfontcolor_29791A formal process is in 
\put(232.578,-274.191)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-274.191)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-286.976)10.0061T1cmrmn\selectfontcolor_29791512
\put(136.2,-286.976)10.0061T1cmrmn\selectfontcolor_29791Systems are configured
\put(232.578,-286.976)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-286.976)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-299.76)10.0061T1cmrmn\selectfontcolor_29791513
\put(136.2,-299.76)10.0061T1cmrmn\selectfontcolor_29791Operational impact is 
\put(232.578,-299.76)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-299.76)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-312.544)10.0061T1cmrmn\selectfontcolor_29791514
\put(136.2,-312.544)10.0061T1cmrmn\selectfontcolor_29791An automated tool(s) i
\put(232.578,-312.544)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-312.544)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-325.328)10.0061T1cmrmn\selectfontcolor_29791515
\put(136.2,-325.328)10.0061T1cmrmn\selectfontcolor_29791Missing patches across
\put(232.578,-325.328)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-325.328)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-338.113)10.0061T1cmrmn\selectfontcolor_29791516
\put(136.2,-338.113)10.0061T1cmrmn\selectfontcolor_29791Patches for high-risk 
\put(232.578,-338.113)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-338.113)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-350.897)10.0061T1cmrmn\selectfontcolor_29791517
\put(136.2,-350.897)10.0061T1cmrmn\selectfontcolor_29791Patch monitoring softw
\put(232.578,-350.897)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-350.897)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-363.681)10.0061T1cmrmn\selectfontcolor_29791518
\put(136.2,-363.681)10.0061T1cmrmn\selectfontcolor_29791The institution monit
\put(232.578,-363.681)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-363.681)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-376.465)10.0061T1cmrmn\selectfontcolor_29791519
\put(136.2,-376.465)10.0061T1cmrmn\selectfontcolor_29791The institution develo
\put(232.578,-376.465)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-376.465)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-389.25)10.0061T1cmrmn\selectfontcolor_29791520
\put(136.2,-389.25)10.0061T1cmrmn\selectfontcolor_29791Segregated or separate
\put(232.578,-389.25)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-389.25)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-402.034)10.0061T1cmrmn\selectfontcolor_29791521
\put(136.2,-402.034)10.0061T1cmrmn\selectfontcolor_29791Issues identified in a
\put(232.578,-402.034)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-402.034)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-414.818)10.0061T1cmrmn\selectfontcolor_29791522
\put(136.2,-414.818)10.0061T1cmrmn\selectfontcolor_29791Data is destroyed or 
\put(232.578,-414.818)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-414.818)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-427.602)10.0061T1cmrmn\selectfontcolor_29791523
\put(136.2,-427.602)10.0061T1cmrmn\selectfontcolor_29791Formal processes are i
\put(232.578,-427.602)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-427.602)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-440.387)10.0061T1cmrmn\selectfontcolor_29791524
\put(136.2,-440.387)10.0061T1cmrmn\selectfontcolor_29791Remediation efforts ar
\put(232.578,-440.387)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-440.387)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-453.171)10.0061T1cmrmn\selectfontcolor_29791525
\put(136.2,-453.171)10.0061T1cmrmn\selectfontcolor_29791Penetration testing is
\put(232.578,-453.171)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-453.171)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-465.955)10.0061T1cmrmn\selectfontcolor_29791526
\put(136.2,-465.955)10.0061T1cmrmn\selectfontcolor_29791Security investigations
\put(232.578,-465.955)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-465.955)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-478.739)10.0061T1cmrmn\selectfontcolor_29791527
\put(136.2,-478.739)10.0061T1cmrmn\selectfontcolor_29791Generally accepted and
\put(232.578,-478.739)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-478.739)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-491.524)10.0061T1cmrmn\selectfontcolor_29791528
\put(136.2,-491.524)10.0061T1cmrmn\selectfontcolor_29791The maintenance and re
\put(232.578,-491.524)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-491.524)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-504.308)10.0061T1cmrmn\selectfontcolor_29791529
\put(136.2,-504.308)10.0061T1cmrmn\selectfontcolor_29791The maintenance and r
\put(232.578,-504.308)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-504.308)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-517.092)10.0061T1cmrmn\selectfontcolor_29791530
\put(136.2,-517.092)10.0061T1cmrmn\selectfontcolor_29791All medium and high ri
\put(232.578,-517.092)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-517.092)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-529.876)10.0061T1cmrmn\selectfontcolor_29791531
\put(136.2,-529.876)10.0061T1cmrmn\selectfontcolor_29791The institution is dev
\put(232.578,-529.876)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-529.876)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-542.661)10.0061T1cmrmn\selectfontcolor_29791532
\put(136.2,-542.661)10.0061T1cmrmn\selectfontcolor_29791The critical business 
\put(232.578,-542.661)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-542.661)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-555.445)10.0061T1cmrmn\selectfontcolor_29791533
\put(136.2,-555.445)10.0061T1cmrmn\selectfontcolor_29791The institution ensure
\put(232.578,-555.445)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-555.445)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-568.229)10.0061T1cmrmn\selectfontcolor_29791534
\put(136.2,-568.229)10.0061T1cmrmn\selectfontcolor_29791A network diagram is i
\put(232.578,-568.229)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-568.229)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-581.013)10.0061T1cmrmn\selectfontcolor_29791535
\put(136.2,-581.013)10.0061T1cmrmn\selectfontcolor_29791Data flow diagrams are
\put(232.578,-581.013)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-581.013)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-593.798)10.0061T1cmrmn\selectfontcolor_29791536
\put(136.2,-593.798)10.0061T1cmrmn\selectfontcolor_29791Critical business pro
\put(232.578,-593.798)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-593.798)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-606.582)10.0061T1cmrmn\selectfontcolor_29791537
\put(136.2,-606.582)10.0061T1cmrmn\selectfontcolor_29791The network diagram is
\put(232.578,-606.582)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-606.582)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-619.366)10.0061T1cmrmn\selectfontcolor_29791538
\put(136.2,-619.366)10.0061T1cmrmn\selectfontcolor_29791Network and systems d
\put(232.578,-619.366)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-619.366)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-632.15)10.0061T1cmrmn\selectfontcolor_29791539
\put(136.2,-632.15)10.0061T1cmrmn\selectfontcolor_29791Controls for primary a
\put(232.578,-632.15)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-632.15)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-644.935)10.0061T1cmrmn\selectfontcolor_29791540
\put(136.2,-644.935)10.0061T1cmrmn\selectfontcolor_29791A validated asset inve
\put(232.578,-644.935)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-644.935)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-657.719)10.0061T1cmrmn\selectfontcolor_29791541
\put(136.2,-657.719)10.0061T1cmrmn\selectfontcolor_29791Security controls are 
\put(232.578,-657.719)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-657.719)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-670.503)10.0061T1cmrmn\selectfontcolor_29791542
\put(136.2,-670.503)10.0061T1cmrmn\selectfontcolor_29791Monitoring controls co
\put(232.578,-670.503)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-670.503)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-683.287)10.0061T1cmrmn\selectfontcolor_29791543
\put(136.2,-683.287)10.0061T1cmrmn\selectfontcolor_29791Monitoring controls co
\put(232.578,-683.287)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-683.287)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-696.072)10.0061T1cmrmn\selectfontcolor_29791544
\put(136.2,-696.072)10.0061T1cmrmn\selectfontcolor_29791The security architec
\put(232.578,-696.072)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-696.072)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-708.856)10.0061T1cmrmn\selectfontcolor_29791545
\put(136.2,-708.856)10.0061T1cmrmn\selectfontcolor_29791The institution works 
\put(232.578,-708.856)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-708.856)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-721.64)10.0061T1cmrmn\selectfontcolor_29791546
\put(136.2,-721.64)10.0061T1cmrmn\selectfontcolor_29791Diagram(s) of external
\put(232.578,-721.64)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-721.64)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-734.424)10.0061T1cmrmn\selectfontcolor_29791547
\put(136.2,-734.424)10.0061T1cmrmn\selectfontcolor_29791The institution's con
\put(232.578,-734.424)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-734.424)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-747.209)10.0061T1cmrmn\selectfontcolor_29791548
\put(136.2,-747.209)10.0061T1cmrmn\selectfontcolor_29791Risk-based due diligenc
\put(232.578,-747.209)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-747.209)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
picture

tikzpicture[overlay]\path(0pt,0pt);tikzpicture
picture(-5,0)(2.5,0)
\put(69.302,-69.64301)10.0061T1cmrmn\selectfontcolor_29791549
\put(136.2,-69.64301)10.0061T1cmrmn\selectfontcolor_29791A list of third-party s
\put(232.578,-69.64301)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-69.64301)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-82.42798)10.0061T1cmrmn\selectfontcolor_29791550
\put(136.2,-82.42798)10.0061T1cmrmn\selectfontcolor_29791A risk assessment is co
\put(232.578,-82.42798)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-82.42798)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-95.21198)10.0061T1cmrmn\selectfontcolor_29791551
\put(136.2,-95.21198)10.0061T1cmrmn\selectfontcolor_29791A formal process exist
\put(232.578,-95.21198)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-95.21198)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-107.996)10.0061T1cmrmn\selectfontcolor_29791552
\put(136.2,-107.996)10.0061T1cmrmn\selectfontcolor_29791The board or an approp
\put(232.578,-107.996)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-107.996)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-120.78)10.0061T1cmrmn\selectfontcolor_29791553
\put(136.2,-120.78)10.0061T1cmrmn\selectfontcolor_29791A process is in place t
\put(232.578,-120.78)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-120.78)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-133.565)10.0061T1cmrmn\selectfontcolor_29791554
\put(136.2,-133.565)10.0061T1cmrmn\selectfontcolor_29791Pre-contract, physical 
\put(232.578,-133.565)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-133.565)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-146.349)10.0061T1cmrmn\selectfontcolor_29791555
\put(136.2,-146.349)10.0061T1cmrmn\selectfontcolor_29791A continuous process i
\put(232.578,-146.349)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-146.349)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-159.133)10.0061T1cmrmn\selectfontcolor_29791556
\put(136.2,-159.133)10.0061T1cmrmn\selectfontcolor_29791Audits of high-risk ve
\put(232.578,-159.133)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-159.133)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-171.917)10.0061T1cmrmn\selectfontcolor_29791557
\put(136.2,-171.917)10.0061T1cmrmn\selectfontcolor_29791The institution promot
\put(232.578,-171.917)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-171.917)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-184.702)10.0061T1cmrmn\selectfontcolor_29791558
\put(136.2,-184.702)10.0061T1cmrmn\selectfontcolor_29791The institution is lea
\put(232.578,-184.702)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-184.702)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-197.486)10.0061T1cmrmn\selectfontcolor_29791559
\put(136.2,-197.486)10.0061T1cmrmn\selectfontcolor_29791Formal contracts that a
\put(232.578,-197.486)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-197.486)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-210.27)10.0061T1cmrmn\selectfontcolor_29791560
\put(136.2,-210.27)10.0061T1cmrmn\selectfontcolor_29791Contracts acknowledge t
\put(232.578,-210.27)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-210.27)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-223.054)10.0061T1cmrmn\selectfontcolor_29791561
\put(136.2,-223.054)10.0061T1cmrmn\selectfontcolor_29791Contracts stipulate th
\put(232.578,-223.054)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-223.054)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-235.839)10.0061T1cmrmn\selectfontcolor_29791562
\put(136.2,-235.839)10.0061T1cmrmn\selectfontcolor_29791Contracts identify the 
\put(232.578,-235.839)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-235.839)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-248.623)10.0061T1cmrmn\selectfontcolor_29791563
\put(136.2,-248.623)10.0061T1cmrmn\selectfontcolor_29791Contracts establish res
\put(232.578,-248.623)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-248.623)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-261.407)10.0061T1cmrmn\selectfontcolor_29791564
\put(136.2,-261.407)10.0061T1cmrmn\selectfontcolor_29791Contracts specify the 
\put(232.578,-261.407)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-261.407)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-274.191)10.0061T1cmrmn\selectfontcolor_29791565
\put(136.2,-274.191)10.0061T1cmrmn\selectfontcolor_29791Responsibilities for m
\put(232.578,-274.191)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-274.191)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-286.976)10.0061T1cmrmn\selectfontcolor_29791566
\put(136.2,-286.976)10.0061T1cmrmn\selectfontcolor_29791Responsibility for noti
\put(232.578,-286.976)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-286.976)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-299.76)10.0061T1cmrmn\selectfontcolor_29791567
\put(136.2,-299.76)10.0061T1cmrmn\selectfontcolor_29791Contracts stipulate ge
\put(232.578,-299.76)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-299.76)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-312.544)10.0061T1cmrmn\selectfontcolor_29791568
\put(136.2,-312.544)10.0061T1cmrmn\selectfontcolor_29791Third-party SLAs or sim
\put(232.578,-312.544)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-312.544)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-325.328)10.0061T1cmrmn\selectfontcolor_29791569
\put(136.2,-325.328)10.0061T1cmrmn\selectfontcolor_29791Contracts require third
\put(232.578,-325.328)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-325.328)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-338.113)10.0061T1cmrmn\selectfontcolor_29791570
\put(136.2,-338.113)10.0061T1cmrmn\selectfontcolor_29791A third-party terminat
\put(232.578,-338.113)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-338.113)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-350.897)10.0061T1cmrmn\selectfontcolor_29791571
\put(136.2,-350.897)10.0061T1cmrmn\selectfontcolor_29791The institution promote
\put(232.578,-350.897)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-350.897)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-363.681)10.0061T1cmrmn\selectfontcolor_29791572
\put(136.2,-363.681)10.0061T1cmrmn\selectfontcolor_29791The third-party risk a
\put(232.578,-363.681)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-363.681)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-376.465)10.0061T1cmrmn\selectfontcolor_29791573
\put(136.2,-376.465)10.0061T1cmrmn\selectfontcolor_29791Audits, assessments, a
\put(232.578,-376.465)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-376.465)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-389.25)10.0061T1cmrmn\selectfontcolor_29791574
\put(136.2,-389.25)10.0061T1cmrmn\selectfontcolor_29791Ongoing monitoring prac
\put(232.578,-389.25)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-389.25)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-402.034)10.0061T1cmrmn\selectfontcolor_29791575
\put(136.2,-402.034)10.0061T1cmrmn\selectfontcolor_29791A process to identify n
\put(232.578,-402.034)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-402.034)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-414.818)10.0061T1cmrmn\selectfontcolor_29791576
\put(136.2,-414.818)10.0061T1cmrmn\selectfontcolor_29791A formal program assig
\put(232.578,-414.818)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-414.818)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-427.602)10.0061T1cmrmn\selectfontcolor_29791577
\put(136.2,-427.602)10.0061T1cmrmn\selectfontcolor_29791Monitoring of third par
\put(232.578,-427.602)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-427.602)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-440.387)10.0061T1cmrmn\selectfontcolor_29791578
\put(136.2,-440.387)10.0061T1cmrmn\selectfontcolor_29791Automated reminders or
\put(232.578,-440.387)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-440.387)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-453.171)10.0061T1cmrmn\selectfontcolor_29791579
\put(136.2,-453.171)10.0061T1cmrmn\selectfontcolor_29791Third-party employee ac
\put(232.578,-453.171)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-453.171)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-465.955)10.0061T1cmrmn\selectfontcolor_29791580
\put(136.2,-465.955)10.0061T1cmrmn\selectfontcolor_29791Periodic on-site asses
\put(232.578,-465.955)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-465.955)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-478.739)10.0061T1cmrmn\selectfontcolor_29791581
\put(136.2,-478.739)10.0061T1cmrmn\selectfontcolor_29791Third-party employee a
\put(232.578,-478.739)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-478.739)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-491.524)10.0061T1cmrmn\selectfontcolor_29791582
\put(136.2,-491.524)10.0061T1cmrmn\selectfontcolor_29791The institution is lea
\put(232.578,-491.524)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-491.524)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-504.308)10.0061T1cmrmn\selectfontcolor_29791583
\put(136.2,-504.308)10.0061T1cmrmn\selectfontcolor_29791The institution has do
\put(232.578,-504.308)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-504.308)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-517.092)10.0061T1cmrmn\selectfontcolor_29791584
\put(136.2,-517.092)10.0061T1cmrmn\selectfontcolor_29791Communication channel
\put(232.578,-517.092)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-517.092)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-529.876)10.0061T1cmrmn\selectfontcolor_29791585
\put(136.2,-529.876)10.0061T1cmrmn\selectfontcolor_29791Roles and responsibil
\put(232.578,-529.876)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-529.876)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-542.661)10.0061T1cmrmn\selectfontcolor_29791586
\put(136.2,-542.661)10.0061T1cmrmn\selectfontcolor_29791The response team incl
\put(232.578,-542.661)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-542.661)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-555.445)10.0061T1cmrmn\selectfontcolor_29791587
\put(136.2,-555.445)10.0061T1cmrmn\selectfontcolor_29791A formal backup and rec
\put(232.578,-555.445)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-555.445)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-568.229)10.0061T1cmrmn\selectfontcolor_29791588
\put(136.2,-568.229)10.0061T1cmrmn\selectfontcolor_29791The institution plans 
\put(232.578,-568.229)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-568.229)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-581.013)10.0061T1cmrmn\selectfontcolor_29791589
\put(136.2,-581.013)10.0061T1cmrmn\selectfontcolor_29791The remediation plan a
\put(232.578,-581.013)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-581.013)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-593.798)10.0061T1cmrmn\selectfontcolor_29791590
\put(136.2,-593.798)10.0061T1cmrmn\selectfontcolor_29791The corporate disaster
\put(232.578,-593.798)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-593.798)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-606.582)10.0061T1cmrmn\selectfontcolor_29791591
\put(136.2,-606.582)10.0061T1cmrmn\selectfontcolor_29791Alternative processes 
\put(232.578,-606.582)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-606.582)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-619.366)10.0061T1cmrmn\selectfontcolor_29791592
\put(136.2,-619.366)10.0061T1cmrmn\selectfontcolor_29791Business impact analy
\put(232.578,-619.366)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-619.366)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-632.15)10.0061T1cmrmn\selectfontcolor_29791593
\put(136.2,-632.15)10.0061T1cmrmn\selectfontcolor_29791Due diligence has been 
\put(232.578,-632.15)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-632.15)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-644.935)10.0061T1cmrmn\selectfontcolor_29791594
\put(136.2,-644.935)10.0061T1cmrmn\selectfontcolor_29791A strategy is in place
\put(232.578,-644.935)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-644.935)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-657.719)10.0061T1cmrmn\selectfontcolor_29791595
\put(136.2,-657.719)10.0061T1cmrmn\selectfontcolor_29791Plans are in place to r
\put(232.578,-657.719)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-657.719)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-670.503)10.0061T1cmrmn\selectfontcolor_29791596
\put(136.2,-670.503)10.0061T1cmrmn\selectfontcolor_29791A direct cooperative or
\put(232.578,-670.503)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-670.503)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-683.287)10.0061T1cmrmn\selectfontcolor_29791597
\put(136.2,-683.287)10.0061T1cmrmn\selectfontcolor_29791Lessons learned from r
\put(232.578,-683.287)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-683.287)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-696.072)10.0061T1cmrmn\selectfontcolor_29791598
\put(136.2,-696.072)10.0061T1cmrmn\selectfontcolor_29791Methods for responding
\put(232.578,-696.072)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-696.072)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-708.856)10.0061T1cmrmn\selectfontcolor_29791599
\put(136.2,-708.856)10.0061T1cmrmn\selectfontcolor_29791Multiple systems, prog
\put(232.578,-708.856)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-708.856)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-721.64)10.0061T1cmrmn\selectfontcolor_29791600
\put(136.2,-721.64)10.0061T1cmrmn\selectfontcolor_29791A process is in place 
\put(232.578,-721.64)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-721.64)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-734.424)10.0061T1cmrmn\selectfontcolor_29791601
\put(136.2,-734.424)10.0061T1cmrmn\selectfontcolor_29791The incident response 
\put(232.578,-734.424)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-734.424)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-747.209)10.0061T1cmrmn\selectfontcolor_29791602
\put(136.2,-747.209)10.0061T1cmrmn\selectfontcolor_29791The incident response
\put(232.578,-747.209)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-747.209)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
picture

tikzpicture[overlay]\path(0pt,0pt);tikzpicture
picture(-5,0)(2.5,0)
\put(69.302,-69.64301)10.0061T1cmrmn\selectfontcolor_29791603
\put(136.2,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Scenarios are used to
\put(232.578,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-69.64301)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-82.42798)10.0061T1cmrmn\selectfontcolor_29791604
\put(136.2,-82.42798)10.0061T1cmrmn\selectfontcolor_29791Business continuity tes
\put(232.578,-82.42798)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-82.42798)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-95.21198)10.0061T1cmrmn\selectfontcolor_29791605
\put(136.2,-95.21198)10.0061T1cmrmn\selectfontcolor_29791Systems, applications,
\put(232.578,-95.21198)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-95.21198)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-107.996)10.0061T1cmrmn\selectfontcolor_29791606
\put(136.2,-107.996)10.0061T1cmrmn\selectfontcolor_29791Recovery scenarios inc
\put(232.578,-107.996)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-107.996)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-120.78)10.0061T1cmrmn\selectfontcolor_29791607
\put(136.2,-120.78)10.0061T1cmrmn\selectfontcolor_29791Widely reported events
\put(232.578,-120.78)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-120.78)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-133.565)10.0061T1cmrmn\selectfontcolor_29791608
\put(136.2,-133.565)10.0061T1cmrmn\selectfontcolor_29791Information backups ar
\put(232.578,-133.565)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-133.565)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-146.349)10.0061T1cmrmn\selectfontcolor_29791609
\put(136.2,-146.349)10.0061T1cmrmn\selectfontcolor_29791Cyber-attack scenarios
\put(232.578,-146.349)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-146.349)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-159.133)10.0061T1cmrmn\selectfontcolor_29791610
\put(136.2,-159.133)10.0061T1cmrmn\selectfontcolor_29791The institution partic
\put(232.578,-159.133)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-159.133)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-171.917)10.0061T1cmrmn\selectfontcolor_29791611
\put(136.2,-171.917)10.0061T1cmrmn\selectfontcolor_29791Resilience testing is b
\put(232.578,-171.917)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-171.917)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-184.702)10.0061T1cmrmn\selectfontcolor_29791612
\put(136.2,-184.702)10.0061T1cmrmn\selectfontcolor_29791The critical online sy
\put(232.578,-184.702)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-184.702)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-197.486)10.0061T1cmrmn\selectfontcolor_29791613
\put(136.2,-197.486)10.0061T1cmrmn\selectfontcolor_29791The results of cyber e
\put(232.578,-197.486)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-197.486)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-210.27)10.0061T1cmrmn\selectfontcolor_29791614
\put(136.2,-210.27)10.0061T1cmrmn\selectfontcolor_29791Resilience testing is 
\put(232.578,-210.27)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-210.27)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-223.054)10.0061T1cmrmn\selectfontcolor_29791615
\put(136.2,-223.054)10.0061T1cmrmn\selectfontcolor_29791The institution validat
\put(232.578,-223.054)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-223.054)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-235.839)10.0061T1cmrmn\selectfontcolor_29791616
\put(136.2,-235.839)10.0061T1cmrmn\selectfontcolor_29791Incident response testi
\put(232.578,-235.839)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-235.839)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-248.623)10.0061T1cmrmn\selectfontcolor_29791617
\put(136.2,-248.623)10.0061T1cmrmn\selectfontcolor_29791The institution correc
\put(232.578,-248.623)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-248.623)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-261.407)10.0061T1cmrmn\selectfontcolor_29791618
\put(136.2,-261.407)10.0061T1cmrmn\selectfontcolor_29791Cybersecurity incident 
\put(232.578,-261.407)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-261.407)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-274.191)10.0061T1cmrmn\selectfontcolor_29791619
\put(136.2,-274.191)10.0061T1cmrmn\selectfontcolor_29791The institution tests t
\put(232.578,-274.191)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-274.191)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-286.976)10.0061T1cmrmn\selectfontcolor_29791620
\put(136.2,-286.976)10.0061T1cmrmn\selectfontcolor_29791The institution has va
\put(232.578,-286.976)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-286.976)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-299.76)10.0061T1cmrmn\selectfontcolor_29791621
\put(136.2,-299.76)10.0061T1cmrmn\selectfontcolor_29791The institution is lea
\put(232.578,-299.76)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-299.76)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-312.544)10.0061T1cmrmn\selectfontcolor_29791622
\put(136.2,-312.544)10.0061T1cmrmn\selectfontcolor_29791Cyber incident scenari
\put(232.578,-312.544)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-312.544)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-325.328)10.0061T1cmrmn\selectfontcolor_29791623
\put(136.2,-325.328)10.0061T1cmrmn\selectfontcolor_29791Alert parameters are se
\put(232.578,-325.328)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-325.328)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-338.113)10.0061T1cmrmn\selectfontcolor_29791624
\put(136.2,-338.113)10.0061T1cmrmn\selectfontcolor_29791System performance rep
\put(232.578,-338.113)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-338.113)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-350.897)10.0061T1cmrmn\selectfontcolor_29791625
\put(136.2,-350.897)10.0061T1cmrmn\selectfontcolor_29791Tools and processes ar
\put(232.578,-350.897)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-350.897)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-363.681)10.0061T1cmrmn\selectfontcolor_29791626
\put(136.2,-363.681)10.0061T1cmrmn\selectfontcolor_29791The institution has pro
\put(232.578,-363.681)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-363.681)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-376.465)10.0061T1cmrmn\selectfontcolor_29791627
\put(136.2,-376.465)10.0061T1cmrmn\selectfontcolor_29791The incident response
\put(232.578,-376.465)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-376.465)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-389.25)10.0061T1cmrmn\selectfontcolor_29791628
\put(136.2,-389.25)10.0061T1cmrmn\selectfontcolor_29791The institution has th
\put(232.578,-389.25)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-389.25)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-402.034)10.0061T1cmrmn\selectfontcolor_29791629
\put(136.2,-402.034)10.0061T1cmrmn\selectfontcolor_29791Incidents are detected
\put(232.578,-402.034)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-402.034)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-414.818)10.0061T1cmrmn\selectfontcolor_29791630
\put(136.2,-414.818)10.0061T1cmrmn\selectfontcolor_29791Network and system ale
\put(232.578,-414.818)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-414.818)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-427.602)10.0061T1cmrmn\selectfontcolor_29791631
\put(136.2,-427.602)10.0061T1cmrmn\selectfontcolor_29791Incident detection pro
\put(232.578,-427.602)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-427.602)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-440.387)10.0061T1cmrmn\selectfontcolor_29791632
\put(136.2,-440.387)10.0061T1cmrmn\selectfontcolor_29791Sophisticated and adap
\put(232.578,-440.387)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-440.387)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-453.171)10.0061T1cmrmn\selectfontcolor_29791633
\put(136.2,-453.171)10.0061T1cmrmn\selectfontcolor_29791Automated tools are im
\put(232.578,-453.171)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-453.171)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-465.955)10.0061T1cmrmn\selectfontcolor_29791634
\put(136.2,-465.955)10.0061T1cmrmn\selectfontcolor_29791The institution is abl
\put(232.578,-465.955)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-465.955)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-478.739)10.0061T1cmrmn\selectfontcolor_29791635
\put(136.2,-478.739)10.0061T1cmrmn\selectfontcolor_29791Appropriate steps are 
\put(232.578,-478.739)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-478.739)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-491.524)10.0061T1cmrmn\selectfontcolor_29791636
\put(136.2,-491.524)10.0061T1cmrmn\selectfontcolor_29791The incident response p
\put(232.578,-491.524)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-491.524)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-504.308)10.0061T1cmrmn\selectfontcolor_29791637
\put(136.2,-504.308)10.0061T1cmrmn\selectfontcolor_29791A process is in place 
\put(232.578,-504.308)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-504.308)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-517.092)10.0061T1cmrmn\selectfontcolor_29791638
\put(136.2,-517.092)10.0061T1cmrmn\selectfontcolor_29791Containment and mitiga
\put(232.578,-517.092)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-517.092)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-529.876)10.0061T1cmrmn\selectfontcolor_29791639
\put(136.2,-529.876)10.0061T1cmrmn\selectfontcolor_29791Procedures include con
\put(232.578,-529.876)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-529.876)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-542.661)10.0061T1cmrmn\selectfontcolor_29791640
\put(136.2,-542.661)10.0061T1cmrmn\selectfontcolor_29791Processes are in place
\put(232.578,-542.661)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-542.661)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-555.445)10.0061T1cmrmn\selectfontcolor_29791641
\put(136.2,-555.445)10.0061T1cmrmn\selectfontcolor_29791Records are generated 
\put(232.578,-555.445)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-555.445)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-568.229)10.0061T1cmrmn\selectfontcolor_29791642
\put(136.2,-568.229)10.0061T1cmrmn\selectfontcolor_29791The institution calls u
\put(232.578,-568.229)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-568.229)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-581.013)10.0061T1cmrmn\selectfontcolor_29791643
\put(136.2,-581.013)10.0061T1cmrmn\selectfontcolor_29791Analysis of events is 
\put(232.578,-581.013)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-581.013)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-593.798)10.0061T1cmrmn\selectfontcolor_29791644
\put(136.2,-593.798)10.0061T1cmrmn\selectfontcolor_29791Analysis of security in
\put(232.578,-593.798)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-593.798)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-606.582)10.0061T1cmrmn\selectfontcolor_29791645
\put(136.2,-606.582)10.0061T1cmrmn\selectfontcolor_29791Any changes to system
\put(232.578,-606.582)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-606.582)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-619.366)10.0061T1cmrmn\selectfontcolor_29791646
\put(136.2,-619.366)10.0061T1cmrmn\selectfontcolor_29791Processes are in place
\put(232.578,-619.366)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-619.366)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-632.15)10.0061T1cmrmn\selectfontcolor_29791647
\put(136.2,-632.15)10.0061T1cmrmn\selectfontcolor_29791Processes are in place
\put(232.578,-632.15)10.0061T1cmrmn\selectfontcolor_29791NA
\put(280.767,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-632.15)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-644.935)10.0061T1cmrmn\selectfontcolor_29791648
\put(136.2,-644.935)10.0061T1cmrmn\selectfontcolor_29791The incident managemen
\put(232.578,-644.935)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-644.935)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-657.719)10.0061T1cmrmn\selectfontcolor_29791649
\put(136.2,-657.719)10.0061T1cmrmn\selectfontcolor_29791Links between threat i
\put(232.578,-657.719)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-657.719)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-670.503)10.0061T1cmrmn\selectfontcolor_29791650
\put(136.2,-670.503)10.0061T1cmrmn\selectfontcolor_29791Technical measures ap
\put(232.578,-670.503)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-670.503)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-683.287)10.0061T1cmrmn\selectfontcolor_29791651
\put(136.2,-683.287)10.0061T1cmrmn\selectfontcolor_29791The institution’s risk 
\put(232.578,-683.287)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-683.287)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-696.072)10.0061T1cmrmn\selectfontcolor_29791652
\put(136.2,-696.072)10.0061T1cmrmn\selectfontcolor_29791The technology infrast
\put(232.578,-696.072)10.0061T1cmrmn\selectfontcolor_29791N
\put(280.767,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-696.072)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-708.856)10.0061T1cmrmn\selectfontcolor_29791653
\put(136.2,-708.856)10.0061T1cmrmn\selectfontcolor_29791A process exists to co
\put(232.578,-708.856)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-708.856)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-721.64)10.0061T1cmrmn\selectfontcolor_29791654
\put(136.2,-721.64)10.0061T1cmrmn\selectfontcolor_29791Procedures exist to no
\put(232.578,-721.64)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-721.64)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-734.424)10.0061T1cmrmn\selectfontcolor_29791655
\put(136.2,-734.424)10.0061T1cmrmn\selectfontcolor_29791The institution prepar
\put(232.578,-734.424)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-734.424)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-747.209)10.0061T1cmrmn\selectfontcolor_29791656
\put(136.2,-747.209)10.0061T1cmrmn\selectfontcolor_29791Incidents are classifi
\put(232.578,-747.209)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-747.209)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
picture

tikzpicture[overlay]\path(0pt,0pt);tikzpicture
picture(-5,0)(2.5,0)
\put(69.302,-69.64301)10.0061T1cmrmn\selectfontcolor_29791657
\put(136.2,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Criteria have been est
\put(232.578,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-69.64301)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-82.42798)10.0061T1cmrmn\selectfontcolor_29791658
\put(136.2,-82.42798)10.0061T1cmrmn\selectfontcolor_29791Regulators, law enforc
\put(232.578,-82.42798)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-82.42798)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-95.21198)10.0061T1cmrmn\selectfontcolor_29791659
\put(136.2,-95.21198)10.0061T1cmrmn\selectfontcolor_29791Tracked cyber incident
\put(232.578,-95.21198)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-95.21198)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-107.996)10.0061T1cmrmn\selectfontcolor_29791660
\put(136.2,-107.996)10.0061T1cmrmn\selectfontcolor_29791Employees that are esse
\put(232.578,-107.996)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-107.996)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-120.78)10.0061T1cmrmn\selectfontcolor_29791661
\put(136.2,-120.78)10.0061T1cmrmn\selectfontcolor_29791A communication plan i
\put(232.578,-120.78)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-120.78)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-133.565)10.0061T1cmrmn\selectfontcolor_29791662
\put(136.2,-133.565)10.0061T1cmrmn\selectfontcolor_29791An external communicat
\put(232.578,-133.565)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-133.565)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-146.349)10.0061T1cmrmn\selectfontcolor_29791663
\put(136.2,-146.349)10.0061T1cmrmn\selectfontcolor_29791The institution has es
\put(232.578,-146.349)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-146.349)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-159.133)10.0061T1cmrmn\selectfontcolor_29791664
\put(136.2,-159.133)10.0061T1cmrmn\selectfontcolor_29791Detailed metrics, das
\put(232.578,-159.133)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-159.133)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(69.302,-171.917)10.0061T1cmrmn\selectfontcolor_29791665
\put(136.2,-171.917)10.0061T1cmrmn\selectfontcolor_29791A mechanism is in plac
\put(232.578,-171.917)10.0061T1cmrmn\selectfontcolor_29791Y
\put(280.767,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(328.956,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(377.145,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(425.334,-171.917)10.0061T1cmrmn\selectfontcolor_29791True
\put(473.523,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
picture

tikzpicture[overlay]\path(0pt,0pt);tikzpicture
picture(-5,0)(2.5,0)
\put(39.822,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Is\_Framew
\put(88.011,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Answer\_Id
\put(136.2,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Comment
\put(184.389,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Alternate\_J
\put(232.578,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Component\_Guid
\put(39.822,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-82.42798)10.0061T1cmrmn\selectfontcolor_2979110210
\put(232.578,-82.42798)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-95.21198)10.0061T1cmrmn\selectfontcolor_2979110211
\put(232.578,-95.21198)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-107.996)10.0061T1cmrmn\selectfontcolor_2979110212
\put(232.578,-107.996)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-120.78)10.0061T1cmrmn\selectfontcolor_2979110213
\put(232.578,-120.78)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-133.565)10.0061T1cmrmn\selectfontcolor_2979110214
\put(232.578,-133.565)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-146.349)10.0061T1cmrmn\selectfontcolor_2979110215
\put(232.578,-146.349)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-159.133)10.0061T1cmrmn\selectfontcolor_2979110216
\put(232.578,-159.133)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-171.917)10.0061T1cmrmn\selectfontcolor_2979110217
\put(232.578,-171.917)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-184.702)10.0061T1cmrmn\selectfontcolor_2979110218
\put(232.578,-184.702)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-197.486)10.0061T1cmrmn\selectfontcolor_2979110219
\put(232.578,-197.486)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-210.27)10.0061T1cmrmn\selectfontcolor_2979110220
\put(232.578,-210.27)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-223.054)10.0061T1cmrmn\selectfontcolor_2979110221
\put(232.578,-223.054)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-235.839)10.0061T1cmrmn\selectfontcolor_2979110222
\put(232.578,-235.839)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-248.623)10.0061T1cmrmn\selectfontcolor_2979110223
\put(232.578,-248.623)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-261.407)10.0061T1cmrmn\selectfontcolor_2979110224
\put(232.578,-261.407)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-274.191)10.0061T1cmrmn\selectfontcolor_2979110225
\put(232.578,-274.191)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-286.976)10.0061T1cmrmn\selectfontcolor_2979110226
\put(232.578,-286.976)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-299.76)10.0061T1cmrmn\selectfontcolor_2979110227
\put(232.578,-299.76)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-312.544)10.0061T1cmrmn\selectfontcolor_2979110228
\put(232.578,-312.544)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-325.328)10.0061T1cmrmn\selectfontcolor_2979110229
\put(232.578,-325.328)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-338.113)10.0061T1cmrmn\selectfontcolor_2979110230
\put(232.578,-338.113)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-350.897)10.0061T1cmrmn\selectfontcolor_2979110231
\put(232.578,-350.897)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-363.681)10.0061T1cmrmn\selectfontcolor_2979110232
\put(232.578,-363.681)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-376.465)10.0061T1cmrmn\selectfontcolor_2979110233
\put(232.578,-376.465)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-389.25)10.0061T1cmrmn\selectfontcolor_2979110234
\put(232.578,-389.25)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-402.034)10.0061T1cmrmn\selectfontcolor_2979110235
\put(232.578,-402.034)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-414.818)10.0061T1cmrmn\selectfontcolor_2979110236
\put(232.578,-414.818)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-427.602)10.0061T1cmrmn\selectfontcolor_2979110237
\put(232.578,-427.602)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-440.387)10.0061T1cmrmn\selectfontcolor_2979110238
\put(232.578,-440.387)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-453.171)10.0061T1cmrmn\selectfontcolor_2979110239
\put(232.578,-453.171)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-465.955)10.0061T1cmrmn\selectfontcolor_2979110240
\put(232.578,-465.955)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-478.739)10.0061T1cmrmn\selectfontcolor_2979110241
\put(232.578,-478.739)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-491.524)10.0061T1cmrmn\selectfontcolor_2979110242
\put(232.578,-491.524)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-504.308)10.0061T1cmrmn\selectfontcolor_2979110243
\put(232.578,-504.308)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-517.092)10.0061T1cmrmn\selectfontcolor_2979110244
\put(232.578,-517.092)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-529.876)10.0061T1cmrmn\selectfontcolor_2979110245
\put(232.578,-529.876)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-542.661)10.0061T1cmrmn\selectfontcolor_2979110246
\put(232.578,-542.661)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-555.445)10.0061T1cmrmn\selectfontcolor_2979110247
\put(232.578,-555.445)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-568.229)10.0061T1cmrmn\selectfontcolor_2979110248
\put(232.578,-568.229)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-581.013)10.0061T1cmrmn\selectfontcolor_2979110249
\put(232.578,-581.013)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-593.798)10.0061T1cmrmn\selectfontcolor_2979110250
\put(232.578,-593.798)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-606.582)10.0061T1cmrmn\selectfontcolor_2979110251
\put(232.578,-606.582)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-619.366)10.0061T1cmrmn\selectfontcolor_2979110252
\put(232.578,-619.366)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-632.15)10.0061T1cmrmn\selectfontcolor_2979110253
\put(232.578,-632.15)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-644.935)10.0061T1cmrmn\selectfontcolor_2979110254
\put(232.578,-644.935)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-657.719)10.0061T1cmrmn\selectfontcolor_2979110255
\put(232.578,-657.719)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-670.503)10.0061T1cmrmn\selectfontcolor_2979110256
\put(232.578,-670.503)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-683.287)10.0061T1cmrmn\selectfontcolor_2979110257
\put(232.578,-683.287)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-696.072)10.0061T1cmrmn\selectfontcolor_2979110258
\put(232.578,-696.072)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-708.856)10.0061T1cmrmn\selectfontcolor_2979110259
\put(232.578,-708.856)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-721.64)10.0061T1cmrmn\selectfontcolor_2979110260
\put(232.578,-721.64)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-734.424)10.0061T1cmrmn\selectfontcolor_2979110261
\put(232.578,-734.424)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-747.209)10.0061T1cmrmn\selectfontcolor_2979110262
\put(232.578,-747.209)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
picture

tikzpicture[overlay]\path(0pt,0pt);tikzpicture
picture(-5,0)(2.5,0)
\put(39.822,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-69.64301)10.0061T1cmrmn\selectfontcolor_2979110263
\put(232.578,-69.64301)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-82.42798)10.0061T1cmrmn\selectfontcolor_2979110264
\put(232.578,-82.42798)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-95.21198)10.0061T1cmrmn\selectfontcolor_2979110265
\put(232.578,-95.21198)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-107.996)10.0061T1cmrmn\selectfontcolor_2979110266
\put(232.578,-107.996)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-120.78)10.0061T1cmrmn\selectfontcolor_2979110267
\put(232.578,-120.78)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-133.565)10.0061T1cmrmn\selectfontcolor_2979110268
\put(232.578,-133.565)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-146.349)10.0061T1cmrmn\selectfontcolor_2979110269
\put(232.578,-146.349)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-159.133)10.0061T1cmrmn\selectfontcolor_2979110270
\put(232.578,-159.133)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-171.917)10.0061T1cmrmn\selectfontcolor_2979110271
\put(232.578,-171.917)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-184.702)10.0061T1cmrmn\selectfontcolor_2979110272
\put(232.578,-184.702)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-197.486)10.0061T1cmrmn\selectfontcolor_2979110273
\put(232.578,-197.486)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-210.27)10.0061T1cmrmn\selectfontcolor_2979110274
\put(232.578,-210.27)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-223.054)10.0061T1cmrmn\selectfontcolor_2979110275
\put(232.578,-223.054)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-235.839)10.0061T1cmrmn\selectfontcolor_2979110276
\put(232.578,-235.839)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-248.623)10.0061T1cmrmn\selectfontcolor_2979110277
\put(232.578,-248.623)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-261.407)10.0061T1cmrmn\selectfontcolor_2979110278
\put(232.578,-261.407)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-274.191)10.0061T1cmrmn\selectfontcolor_2979110279
\put(232.578,-274.191)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-286.976)10.0061T1cmrmn\selectfontcolor_2979110280
\put(232.578,-286.976)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-299.76)10.0061T1cmrmn\selectfontcolor_2979110281
\put(232.578,-299.76)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-312.544)10.0061T1cmrmn\selectfontcolor_2979110282
\put(232.578,-312.544)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-325.328)10.0061T1cmrmn\selectfontcolor_2979110283
\put(232.578,-325.328)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-338.113)10.0061T1cmrmn\selectfontcolor_2979110284
\put(232.578,-338.113)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-350.897)10.0061T1cmrmn\selectfontcolor_2979110285
\put(232.578,-350.897)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-363.681)10.0061T1cmrmn\selectfontcolor_2979110286
\put(232.578,-363.681)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-376.465)10.0061T1cmrmn\selectfontcolor_2979110287
\put(232.578,-376.465)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-389.25)10.0061T1cmrmn\selectfontcolor_2979110288
\put(232.578,-389.25)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-402.034)10.0061T1cmrmn\selectfontcolor_2979110289
\put(232.578,-402.034)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-414.818)10.0061T1cmrmn\selectfontcolor_2979110290
\put(232.578,-414.818)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-427.602)10.0061T1cmrmn\selectfontcolor_2979110291
\put(232.578,-427.602)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-440.387)10.0061T1cmrmn\selectfontcolor_2979110292
\put(232.578,-440.387)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-453.171)10.0061T1cmrmn\selectfontcolor_2979110293
\put(232.578,-453.171)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-465.955)10.0061T1cmrmn\selectfontcolor_2979110294
\put(232.578,-465.955)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-478.739)10.0061T1cmrmn\selectfontcolor_2979110295
\put(232.578,-478.739)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-491.524)10.0061T1cmrmn\selectfontcolor_2979110296
\put(232.578,-491.524)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-504.308)10.0061T1cmrmn\selectfontcolor_2979110297
\put(232.578,-504.308)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-517.092)10.0061T1cmrmn\selectfontcolor_2979110298
\put(232.578,-517.092)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-529.876)10.0061T1cmrmn\selectfontcolor_2979110299
\put(232.578,-529.876)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-542.661)10.0061T1cmrmn\selectfontcolor_2979110300
\put(232.578,-542.661)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-555.445)10.0061T1cmrmn\selectfontcolor_2979110301
\put(232.578,-555.445)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-568.229)10.0061T1cmrmn\selectfontcolor_2979110302
\put(232.578,-568.229)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-581.013)10.0061T1cmrmn\selectfontcolor_2979110303
\put(232.578,-581.013)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-593.798)10.0061T1cmrmn\selectfontcolor_2979110304
\put(232.578,-593.798)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-606.582)10.0061T1cmrmn\selectfontcolor_2979110305
\put(232.578,-606.582)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-619.366)10.0061T1cmrmn\selectfontcolor_2979110306
\put(232.578,-619.366)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-632.15)10.0061T1cmrmn\selectfontcolor_2979110307
\put(232.578,-632.15)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-644.935)10.0061T1cmrmn\selectfontcolor_2979110308
\put(232.578,-644.935)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-657.719)10.0061T1cmrmn\selectfontcolor_2979110309
\put(232.578,-657.719)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-670.503)10.0061T1cmrmn\selectfontcolor_2979110310
\put(232.578,-670.503)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-683.287)10.0061T1cmrmn\selectfontcolor_2979110311
\put(232.578,-683.287)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-696.072)10.0061T1cmrmn\selectfontcolor_2979110312
\put(232.578,-696.072)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-708.856)10.0061T1cmrmn\selectfontcolor_2979110313
\put(232.578,-708.856)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-721.64)10.0061T1cmrmn\selectfontcolor_2979110314
\put(232.578,-721.64)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-734.424)10.0061T1cmrmn\selectfontcolor_2979110315
\put(232.578,-734.424)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-747.209)10.0061T1cmrmn\selectfontcolor_2979110316
\put(232.578,-747.209)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
picture

tikzpicture[overlay]\path(0pt,0pt);tikzpicture
picture(-5,0)(2.5,0)
\put(39.822,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-69.64301)10.0061T1cmrmn\selectfontcolor_2979110317
\put(232.578,-69.64301)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-82.42798)10.0061T1cmrmn\selectfontcolor_2979110318
\put(232.578,-82.42798)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-95.21198)10.0061T1cmrmn\selectfontcolor_2979110319
\put(232.578,-95.21198)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-107.996)10.0061T1cmrmn\selectfontcolor_2979110320
\put(232.578,-107.996)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-120.78)10.0061T1cmrmn\selectfontcolor_2979110321
\put(232.578,-120.78)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-133.565)10.0061T1cmrmn\selectfontcolor_2979110322
\put(232.578,-133.565)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-146.349)10.0061T1cmrmn\selectfontcolor_2979110323
\put(232.578,-146.349)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-159.133)10.0061T1cmrmn\selectfontcolor_2979110324
\put(232.578,-159.133)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-171.917)10.0061T1cmrmn\selectfontcolor_2979110325
\put(232.578,-171.917)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-184.702)10.0061T1cmrmn\selectfontcolor_2979110326
\put(232.578,-184.702)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-197.486)10.0061T1cmrmn\selectfontcolor_2979110327
\put(232.578,-197.486)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-210.27)10.0061T1cmrmn\selectfontcolor_2979110328
\put(232.578,-210.27)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-223.054)10.0061T1cmrmn\selectfontcolor_2979110329
\put(232.578,-223.054)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-235.839)10.0061T1cmrmn\selectfontcolor_2979110330
\put(232.578,-235.839)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-248.623)10.0061T1cmrmn\selectfontcolor_2979110331
\put(232.578,-248.623)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-261.407)10.0061T1cmrmn\selectfontcolor_2979110332
\put(232.578,-261.407)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-274.191)10.0061T1cmrmn\selectfontcolor_2979110333
\put(232.578,-274.191)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-286.976)10.0061T1cmrmn\selectfontcolor_2979110334
\put(232.578,-286.976)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-299.76)10.0061T1cmrmn\selectfontcolor_2979110335
\put(232.578,-299.76)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-312.544)10.0061T1cmrmn\selectfontcolor_2979110336
\put(232.578,-312.544)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-325.328)10.0061T1cmrmn\selectfontcolor_2979110337
\put(232.578,-325.328)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-338.113)10.0061T1cmrmn\selectfontcolor_2979110338
\put(232.578,-338.113)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-350.897)10.0061T1cmrmn\selectfontcolor_2979110339
\put(232.578,-350.897)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-363.681)10.0061T1cmrmn\selectfontcolor_2979110340
\put(232.578,-363.681)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-376.465)10.0061T1cmrmn\selectfontcolor_2979110341
\put(232.578,-376.465)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-389.25)10.0061T1cmrmn\selectfontcolor_2979110342
\put(232.578,-389.25)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-402.034)10.0061T1cmrmn\selectfontcolor_2979110343
\put(232.578,-402.034)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-414.818)10.0061T1cmrmn\selectfontcolor_2979110344
\put(232.578,-414.818)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-427.602)10.0061T1cmrmn\selectfontcolor_2979110345
\put(232.578,-427.602)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-440.387)10.0061T1cmrmn\selectfontcolor_2979110346
\put(232.578,-440.387)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-453.171)10.0061T1cmrmn\selectfontcolor_2979110347
\put(232.578,-453.171)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-465.955)10.0061T1cmrmn\selectfontcolor_2979110348
\put(232.578,-465.955)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-478.739)10.0061T1cmrmn\selectfontcolor_2979110349
\put(232.578,-478.739)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-491.524)10.0061T1cmrmn\selectfontcolor_2979110350
\put(232.578,-491.524)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-504.308)10.0061T1cmrmn\selectfontcolor_2979110351
\put(232.578,-504.308)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-517.092)10.0061T1cmrmn\selectfontcolor_2979110352
\put(232.578,-517.092)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-529.876)10.0061T1cmrmn\selectfontcolor_2979110353
\put(232.578,-529.876)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-542.661)10.0061T1cmrmn\selectfontcolor_2979110354
\put(232.578,-542.661)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-555.445)10.0061T1cmrmn\selectfontcolor_2979110355
\put(232.578,-555.445)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-568.229)10.0061T1cmrmn\selectfontcolor_2979110356
\put(232.578,-568.229)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-581.013)10.0061T1cmrmn\selectfontcolor_2979110357
\put(232.578,-581.013)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-593.798)10.0061T1cmrmn\selectfontcolor_2979110358
\put(232.578,-593.798)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-606.582)10.0061T1cmrmn\selectfontcolor_2979110359
\put(232.578,-606.582)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-619.366)10.0061T1cmrmn\selectfontcolor_2979110360
\put(232.578,-619.366)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-632.15)10.0061T1cmrmn\selectfontcolor_2979110361
\put(232.578,-632.15)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-644.935)10.0061T1cmrmn\selectfontcolor_2979110362
\put(232.578,-644.935)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-657.719)10.0061T1cmrmn\selectfontcolor_2979110363
\put(232.578,-657.719)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-670.503)10.0061T1cmrmn\selectfontcolor_2979110364
\put(232.578,-670.503)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-683.287)10.0061T1cmrmn\selectfontcolor_2979110365
\put(232.578,-683.287)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-696.072)10.0061T1cmrmn\selectfontcolor_2979110366
\put(232.578,-696.072)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-708.856)10.0061T1cmrmn\selectfontcolor_2979110367
\put(232.578,-708.856)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-721.64)10.0061T1cmrmn\selectfontcolor_2979110368
\put(232.578,-721.64)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-734.424)10.0061T1cmrmn\selectfontcolor_2979110369
\put(232.578,-734.424)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-747.209)10.0061T1cmrmn\selectfontcolor_2979110370
\put(232.578,-747.209)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
picture

tikzpicture[overlay]\path(0pt,0pt);tikzpicture
picture(-5,0)(2.5,0)
\put(39.822,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-69.64301)10.0061T1cmrmn\selectfontcolor_2979110371
\put(232.578,-69.64301)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-82.42798)10.0061T1cmrmn\selectfontcolor_2979110372
\put(232.578,-82.42798)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-95.21198)10.0061T1cmrmn\selectfontcolor_2979110373
\put(232.578,-95.21198)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-107.996)10.0061T1cmrmn\selectfontcolor_2979110374
\put(232.578,-107.996)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-120.78)10.0061T1cmrmn\selectfontcolor_2979110375
\put(232.578,-120.78)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-133.565)10.0061T1cmrmn\selectfontcolor_2979110376
\put(232.578,-133.565)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-146.349)10.0061T1cmrmn\selectfontcolor_2979110377
\put(232.578,-146.349)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-159.133)10.0061T1cmrmn\selectfontcolor_2979110378
\put(232.578,-159.133)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-171.917)10.0061T1cmrmn\selectfontcolor_2979110379
\put(232.578,-171.917)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-184.702)10.0061T1cmrmn\selectfontcolor_2979110380
\put(232.578,-184.702)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-197.486)10.0061T1cmrmn\selectfontcolor_2979110381
\put(232.578,-197.486)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-210.27)10.0061T1cmrmn\selectfontcolor_2979110382
\put(232.578,-210.27)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-223.054)10.0061T1cmrmn\selectfontcolor_2979110383
\put(232.578,-223.054)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-235.839)10.0061T1cmrmn\selectfontcolor_2979110384
\put(232.578,-235.839)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-248.623)10.0061T1cmrmn\selectfontcolor_2979110385
\put(232.578,-248.623)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-261.407)10.0061T1cmrmn\selectfontcolor_2979110386
\put(232.578,-261.407)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-274.191)10.0061T1cmrmn\selectfontcolor_2979110387
\put(232.578,-274.191)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-286.976)10.0061T1cmrmn\selectfontcolor_2979110388
\put(232.578,-286.976)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-299.76)10.0061T1cmrmn\selectfontcolor_2979110389
\put(232.578,-299.76)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-312.544)10.0061T1cmrmn\selectfontcolor_2979110390
\put(232.578,-312.544)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-325.328)10.0061T1cmrmn\selectfontcolor_2979110391
\put(232.578,-325.328)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-338.113)10.0061T1cmrmn\selectfontcolor_2979110392
\put(232.578,-338.113)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-350.897)10.0061T1cmrmn\selectfontcolor_2979110393
\put(232.578,-350.897)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-363.681)10.0061T1cmrmn\selectfontcolor_2979110394
\put(232.578,-363.681)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-376.465)10.0061T1cmrmn\selectfontcolor_2979110395
\put(232.578,-376.465)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-389.25)10.0061T1cmrmn\selectfontcolor_2979110396
\put(232.578,-389.25)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-402.034)10.0061T1cmrmn\selectfontcolor_2979110397
\put(232.578,-402.034)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-414.818)10.0061T1cmrmn\selectfontcolor_2979110398
\put(232.578,-414.818)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-427.602)10.0061T1cmrmn\selectfontcolor_2979110399
\put(232.578,-427.602)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-440.387)10.0061T1cmrmn\selectfontcolor_2979110400
\put(232.578,-440.387)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-453.171)10.0061T1cmrmn\selectfontcolor_2979110401
\put(232.578,-453.171)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-465.955)10.0061T1cmrmn\selectfontcolor_2979110402
\put(232.578,-465.955)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-478.739)10.0061T1cmrmn\selectfontcolor_2979110403
\put(232.578,-478.739)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-491.524)10.0061T1cmrmn\selectfontcolor_2979110404
\put(232.578,-491.524)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-504.308)10.0061T1cmrmn\selectfontcolor_2979110405
\put(232.578,-504.308)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-517.092)10.0061T1cmrmn\selectfontcolor_2979110406
\put(232.578,-517.092)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-529.876)10.0061T1cmrmn\selectfontcolor_2979110407
\put(232.578,-529.876)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-542.661)10.0061T1cmrmn\selectfontcolor_2979110408
\put(232.578,-542.661)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-555.445)10.0061T1cmrmn\selectfontcolor_2979110409
\put(232.578,-555.445)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-568.229)10.0061T1cmrmn\selectfontcolor_2979110410
\put(232.578,-568.229)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-581.013)10.0061T1cmrmn\selectfontcolor_2979110411
\put(232.578,-581.013)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-593.798)10.0061T1cmrmn\selectfontcolor_2979110412
\put(232.578,-593.798)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-606.582)10.0061T1cmrmn\selectfontcolor_2979110413
\put(232.578,-606.582)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-619.366)10.0061T1cmrmn\selectfontcolor_2979110414
\put(232.578,-619.366)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-632.15)10.0061T1cmrmn\selectfontcolor_2979110415
\put(232.578,-632.15)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-644.935)10.0061T1cmrmn\selectfontcolor_2979110416
\put(232.578,-644.935)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-657.719)10.0061T1cmrmn\selectfontcolor_2979110417
\put(232.578,-657.719)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-670.503)10.0061T1cmrmn\selectfontcolor_2979110418
\put(232.578,-670.503)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-683.287)10.0061T1cmrmn\selectfontcolor_2979110419
\put(232.578,-683.287)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-696.072)10.0061T1cmrmn\selectfontcolor_2979110420
\put(232.578,-696.072)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-708.856)10.0061T1cmrmn\selectfontcolor_2979110421
\put(232.578,-708.856)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-721.64)10.0061T1cmrmn\selectfontcolor_2979110422
\put(232.578,-721.64)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-734.424)10.0061T1cmrmn\selectfontcolor_2979110423
\put(232.578,-734.424)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-747.209)10.0061T1cmrmn\selectfontcolor_2979110424
\put(232.578,-747.209)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
picture

tikzpicture[overlay]\path(0pt,0pt);tikzpicture
picture(-5,0)(2.5,0)
\put(39.822,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-69.64301)10.0061T1cmrmn\selectfontcolor_2979110425
\put(232.578,-69.64301)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-82.42798)10.0061T1cmrmn\selectfontcolor_2979110426
\put(232.578,-82.42798)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-95.21198)10.0061T1cmrmn\selectfontcolor_2979110427
\put(232.578,-95.21198)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-107.996)10.0061T1cmrmn\selectfontcolor_2979110428
\put(232.578,-107.996)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-120.78)10.0061T1cmrmn\selectfontcolor_2979110429
\put(232.578,-120.78)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-133.565)10.0061T1cmrmn\selectfontcolor_2979110430
\put(232.578,-133.565)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-146.349)10.0061T1cmrmn\selectfontcolor_2979110431
\put(232.578,-146.349)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-159.133)10.0061T1cmrmn\selectfontcolor_2979110432
\put(232.578,-159.133)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-171.917)10.0061T1cmrmn\selectfontcolor_2979110433
\put(232.578,-171.917)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-184.702)10.0061T1cmrmn\selectfontcolor_2979110434
\put(232.578,-184.702)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-197.486)10.0061T1cmrmn\selectfontcolor_2979110435
\put(232.578,-197.486)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-210.27)10.0061T1cmrmn\selectfontcolor_2979110436
\put(232.578,-210.27)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-223.054)10.0061T1cmrmn\selectfontcolor_2979110437
\put(232.578,-223.054)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-235.839)10.0061T1cmrmn\selectfontcolor_2979110438
\put(232.578,-235.839)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-248.623)10.0061T1cmrmn\selectfontcolor_2979110439
\put(232.578,-248.623)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-261.407)10.0061T1cmrmn\selectfontcolor_2979110440
\put(232.578,-261.407)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-274.191)10.0061T1cmrmn\selectfontcolor_2979110441
\put(232.578,-274.191)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-286.976)10.0061T1cmrmn\selectfontcolor_2979110442
\put(232.578,-286.976)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-299.76)10.0061T1cmrmn\selectfontcolor_2979110443
\put(232.578,-299.76)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-312.544)10.0061T1cmrmn\selectfontcolor_2979110444
\put(232.578,-312.544)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-325.328)10.0061T1cmrmn\selectfontcolor_2979110445
\put(232.578,-325.328)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-338.113)10.0061T1cmrmn\selectfontcolor_2979110446
\put(232.578,-338.113)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-350.897)10.0061T1cmrmn\selectfontcolor_2979110447
\put(232.578,-350.897)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-363.681)10.0061T1cmrmn\selectfontcolor_2979110448
\put(232.578,-363.681)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-376.465)10.0061T1cmrmn\selectfontcolor_2979110449
\put(232.578,-376.465)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-389.25)10.0061T1cmrmn\selectfontcolor_2979110450
\put(232.578,-389.25)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-402.034)10.0061T1cmrmn\selectfontcolor_2979110451
\put(232.578,-402.034)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-414.818)10.0061T1cmrmn\selectfontcolor_2979110452
\put(232.578,-414.818)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-427.602)10.0061T1cmrmn\selectfontcolor_2979110453
\put(232.578,-427.602)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-440.387)10.0061T1cmrmn\selectfontcolor_2979110454
\put(232.578,-440.387)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-453.171)10.0061T1cmrmn\selectfontcolor_2979110455
\put(232.578,-453.171)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-465.955)10.0061T1cmrmn\selectfontcolor_2979110456
\put(232.578,-465.955)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-478.739)10.0061T1cmrmn\selectfontcolor_2979110457
\put(232.578,-478.739)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-491.524)10.0061T1cmrmn\selectfontcolor_2979110458
\put(232.578,-491.524)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-504.308)10.0061T1cmrmn\selectfontcolor_2979110459
\put(232.578,-504.308)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-517.092)10.0061T1cmrmn\selectfontcolor_2979110460
\put(232.578,-517.092)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-529.876)10.0061T1cmrmn\selectfontcolor_2979110461
\put(232.578,-529.876)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-542.661)10.0061T1cmrmn\selectfontcolor_2979110462
\put(232.578,-542.661)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-555.445)10.0061T1cmrmn\selectfontcolor_2979110463
\put(232.578,-555.445)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-568.229)10.0061T1cmrmn\selectfontcolor_2979110464
\put(232.578,-568.229)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-581.013)10.0061T1cmrmn\selectfontcolor_2979110465
\put(232.578,-581.013)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-593.798)10.0061T1cmrmn\selectfontcolor_2979110466
\put(232.578,-593.798)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-606.582)10.0061T1cmrmn\selectfontcolor_2979110467
\put(232.578,-606.582)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-619.366)10.0061T1cmrmn\selectfontcolor_2979110468
\put(232.578,-619.366)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-632.15)10.0061T1cmrmn\selectfontcolor_2979110469
\put(232.578,-632.15)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-644.935)10.0061T1cmrmn\selectfontcolor_2979110470
\put(232.578,-644.935)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-657.719)10.0061T1cmrmn\selectfontcolor_2979110471
\put(232.578,-657.719)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-670.503)10.0061T1cmrmn\selectfontcolor_2979110472
\put(232.578,-670.503)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-683.287)10.0061T1cmrmn\selectfontcolor_2979110473
\put(232.578,-683.287)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-696.072)10.0061T1cmrmn\selectfontcolor_2979110474
\put(232.578,-696.072)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-708.856)10.0061T1cmrmn\selectfontcolor_2979110475
\put(232.578,-708.856)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-721.64)10.0061T1cmrmn\selectfontcolor_2979110476
\put(232.578,-721.64)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-734.424)10.0061T1cmrmn\selectfontcolor_2979110477
\put(232.578,-734.424)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-747.209)10.0061T1cmrmn\selectfontcolor_2979110478
\put(232.578,-747.209)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
picture

tikzpicture[overlay]\path(0pt,0pt);tikzpicture
picture(-5,0)(2.5,0)
\put(39.822,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-69.64301)10.0061T1cmrmn\selectfontcolor_2979110479
\put(232.578,-69.64301)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-82.42798)10.0061T1cmrmn\selectfontcolor_2979110480
\put(232.578,-82.42798)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-95.21198)10.0061T1cmrmn\selectfontcolor_2979110481
\put(232.578,-95.21198)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-107.996)10.0061T1cmrmn\selectfontcolor_2979110482
\put(232.578,-107.996)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-120.78)10.0061T1cmrmn\selectfontcolor_2979110483
\put(232.578,-120.78)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-133.565)10.0061T1cmrmn\selectfontcolor_2979110484
\put(232.578,-133.565)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-146.349)10.0061T1cmrmn\selectfontcolor_2979110485
\put(232.578,-146.349)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-159.133)10.0061T1cmrmn\selectfontcolor_2979110486
\put(232.578,-159.133)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-171.917)10.0061T1cmrmn\selectfontcolor_2979110487
\put(232.578,-171.917)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-184.702)10.0061T1cmrmn\selectfontcolor_2979110488
\put(232.578,-184.702)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-197.486)10.0061T1cmrmn\selectfontcolor_2979110489
\put(232.578,-197.486)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-210.27)10.0061T1cmrmn\selectfontcolor_2979110490
\put(232.578,-210.27)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-223.054)10.0061T1cmrmn\selectfontcolor_2979110491
\put(232.578,-223.054)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-235.839)10.0061T1cmrmn\selectfontcolor_2979110492
\put(232.578,-235.839)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-248.623)10.0061T1cmrmn\selectfontcolor_2979110493
\put(232.578,-248.623)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-261.407)10.0061T1cmrmn\selectfontcolor_2979110494
\put(232.578,-261.407)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-274.191)10.0061T1cmrmn\selectfontcolor_2979110495
\put(232.578,-274.191)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-286.976)10.0061T1cmrmn\selectfontcolor_2979110496
\put(232.578,-286.976)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-299.76)10.0061T1cmrmn\selectfontcolor_2979110497
\put(232.578,-299.76)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-312.544)10.0061T1cmrmn\selectfontcolor_2979110498
\put(232.578,-312.544)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-325.328)10.0061T1cmrmn\selectfontcolor_2979110499
\put(232.578,-325.328)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-338.113)10.0061T1cmrmn\selectfontcolor_2979110500
\put(232.578,-338.113)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-350.897)10.0061T1cmrmn\selectfontcolor_2979110501
\put(232.578,-350.897)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-363.681)10.0061T1cmrmn\selectfontcolor_2979110502
\put(232.578,-363.681)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-376.465)10.0061T1cmrmn\selectfontcolor_2979110503
\put(232.578,-376.465)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-389.25)10.0061T1cmrmn\selectfontcolor_2979110504
\put(232.578,-389.25)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-402.034)10.0061T1cmrmn\selectfontcolor_2979110505
\put(232.578,-402.034)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-414.818)10.0061T1cmrmn\selectfontcolor_2979110506
\put(232.578,-414.818)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-427.602)10.0061T1cmrmn\selectfontcolor_2979110507
\put(232.578,-427.602)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-440.387)10.0061T1cmrmn\selectfontcolor_2979110508
\put(232.578,-440.387)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-453.171)10.0061T1cmrmn\selectfontcolor_2979110509
\put(232.578,-453.171)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-465.955)10.0061T1cmrmn\selectfontcolor_2979110510
\put(232.578,-465.955)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-478.739)10.0061T1cmrmn\selectfontcolor_2979110511
\put(232.578,-478.739)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-491.524)10.0061T1cmrmn\selectfontcolor_2979110512
\put(232.578,-491.524)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-504.308)10.0061T1cmrmn\selectfontcolor_2979110513
\put(232.578,-504.308)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-517.092)10.0061T1cmrmn\selectfontcolor_2979110514
\put(232.578,-517.092)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-529.876)10.0061T1cmrmn\selectfontcolor_2979110515
\put(232.578,-529.876)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-542.661)10.0061T1cmrmn\selectfontcolor_2979110516
\put(232.578,-542.661)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-555.445)10.0061T1cmrmn\selectfontcolor_2979110517
\put(232.578,-555.445)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-568.229)10.0061T1cmrmn\selectfontcolor_2979110518
\put(232.578,-568.229)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-581.013)10.0061T1cmrmn\selectfontcolor_2979110519
\put(232.578,-581.013)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-593.798)10.0061T1cmrmn\selectfontcolor_2979110520
\put(232.578,-593.798)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-606.582)10.0061T1cmrmn\selectfontcolor_2979110521
\put(232.578,-606.582)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-619.366)10.0061T1cmrmn\selectfontcolor_2979110522
\put(232.578,-619.366)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-632.15)10.0061T1cmrmn\selectfontcolor_2979110523
\put(232.578,-632.15)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-644.935)10.0061T1cmrmn\selectfontcolor_2979110524
\put(232.578,-644.935)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-657.719)10.0061T1cmrmn\selectfontcolor_2979110525
\put(232.578,-657.719)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-670.503)10.0061T1cmrmn\selectfontcolor_2979110526
\put(232.578,-670.503)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-683.287)10.0061T1cmrmn\selectfontcolor_2979110527
\put(232.578,-683.287)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-696.072)10.0061T1cmrmn\selectfontcolor_2979110528
\put(232.578,-696.072)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-708.856)10.0061T1cmrmn\selectfontcolor_2979110529
\put(232.578,-708.856)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-721.64)10.0061T1cmrmn\selectfontcolor_2979110530
\put(232.578,-721.64)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-734.424)10.0061T1cmrmn\selectfontcolor_2979110531
\put(232.578,-734.424)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-747.209)10.0061T1cmrmn\selectfontcolor_2979110532
\put(232.578,-747.209)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
picture

tikzpicture[overlay]\path(0pt,0pt);tikzpicture
picture(-5,0)(2.5,0)
\put(39.822,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-69.64301)10.0061T1cmrmn\selectfontcolor_2979110533
\put(232.578,-69.64301)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-82.42798)10.0061T1cmrmn\selectfontcolor_2979110534
\put(232.578,-82.42798)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-95.21198)10.0061T1cmrmn\selectfontcolor_2979110535
\put(232.578,-95.21198)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-107.996)10.0061T1cmrmn\selectfontcolor_2979110536
\put(232.578,-107.996)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-120.78)10.0061T1cmrmn\selectfontcolor_2979110537
\put(232.578,-120.78)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-133.565)10.0061T1cmrmn\selectfontcolor_2979110538
\put(232.578,-133.565)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-146.349)10.0061T1cmrmn\selectfontcolor_2979110539
\put(232.578,-146.349)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-159.133)10.0061T1cmrmn\selectfontcolor_2979110540
\put(232.578,-159.133)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-171.917)10.0061T1cmrmn\selectfontcolor_2979110541
\put(232.578,-171.917)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-184.702)10.0061T1cmrmn\selectfontcolor_2979110542
\put(232.578,-184.702)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-197.486)10.0061T1cmrmn\selectfontcolor_2979110543
\put(232.578,-197.486)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-210.27)10.0061T1cmrmn\selectfontcolor_2979110544
\put(232.578,-210.27)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-223.054)10.0061T1cmrmn\selectfontcolor_2979110545
\put(232.578,-223.054)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-235.839)10.0061T1cmrmn\selectfontcolor_2979110546
\put(232.578,-235.839)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-248.623)10.0061T1cmrmn\selectfontcolor_2979110547
\put(232.578,-248.623)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-261.407)10.0061T1cmrmn\selectfontcolor_2979110548
\put(232.578,-261.407)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-274.191)10.0061T1cmrmn\selectfontcolor_2979110549
\put(232.578,-274.191)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-286.976)10.0061T1cmrmn\selectfontcolor_2979110550
\put(232.578,-286.976)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-299.76)10.0061T1cmrmn\selectfontcolor_2979110551
\put(232.578,-299.76)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-312.544)10.0061T1cmrmn\selectfontcolor_2979110552
\put(232.578,-312.544)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-325.328)10.0061T1cmrmn\selectfontcolor_2979110553
\put(232.578,-325.328)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-338.113)10.0061T1cmrmn\selectfontcolor_2979110554
\put(232.578,-338.113)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-350.897)10.0061T1cmrmn\selectfontcolor_2979110555
\put(232.578,-350.897)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-363.681)10.0061T1cmrmn\selectfontcolor_2979110556
\put(232.578,-363.681)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-376.465)10.0061T1cmrmn\selectfontcolor_2979110557
\put(232.578,-376.465)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-389.25)10.0061T1cmrmn\selectfontcolor_2979110558
\put(232.578,-389.25)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-402.034)10.0061T1cmrmn\selectfontcolor_2979110559
\put(232.578,-402.034)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-414.818)10.0061T1cmrmn\selectfontcolor_2979110560
\put(232.578,-414.818)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-427.602)10.0061T1cmrmn\selectfontcolor_2979110561
\put(232.578,-427.602)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-440.387)10.0061T1cmrmn\selectfontcolor_2979110562
\put(232.578,-440.387)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-453.171)10.0061T1cmrmn\selectfontcolor_2979110563
\put(232.578,-453.171)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-465.955)10.0061T1cmrmn\selectfontcolor_2979110564
\put(232.578,-465.955)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-478.739)10.0061T1cmrmn\selectfontcolor_2979110565
\put(232.578,-478.739)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-491.524)10.0061T1cmrmn\selectfontcolor_2979110566
\put(232.578,-491.524)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-504.308)10.0061T1cmrmn\selectfontcolor_2979110567
\put(232.578,-504.308)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-517.092)10.0061T1cmrmn\selectfontcolor_2979110568
\put(232.578,-517.092)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-529.876)10.0061T1cmrmn\selectfontcolor_2979110569
\put(232.578,-529.876)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-542.661)10.0061T1cmrmn\selectfontcolor_2979110570
\put(232.578,-542.661)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-555.445)10.0061T1cmrmn\selectfontcolor_2979110571
\put(232.578,-555.445)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-568.229)10.0061T1cmrmn\selectfontcolor_2979110572
\put(232.578,-568.229)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-581.013)10.0061T1cmrmn\selectfontcolor_2979110573
\put(232.578,-581.013)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-593.798)10.0061T1cmrmn\selectfontcolor_2979110574
\put(232.578,-593.798)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-606.582)10.0061T1cmrmn\selectfontcolor_2979110575
\put(232.578,-606.582)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-619.366)10.0061T1cmrmn\selectfontcolor_2979110576
\put(232.578,-619.366)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-632.15)10.0061T1cmrmn\selectfontcolor_2979110577
\put(232.578,-632.15)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-644.935)10.0061T1cmrmn\selectfontcolor_2979110578
\put(232.578,-644.935)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-657.719)10.0061T1cmrmn\selectfontcolor_2979110579
\put(232.578,-657.719)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-670.503)10.0061T1cmrmn\selectfontcolor_2979110580
\put(232.578,-670.503)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-683.287)10.0061T1cmrmn\selectfontcolor_2979110581
\put(232.578,-683.287)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-696.072)10.0061T1cmrmn\selectfontcolor_2979110582
\put(232.578,-696.072)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-708.856)10.0061T1cmrmn\selectfontcolor_2979110583
\put(232.578,-708.856)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-721.64)10.0061T1cmrmn\selectfontcolor_2979110584
\put(232.578,-721.64)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-734.424)10.0061T1cmrmn\selectfontcolor_2979110585
\put(232.578,-734.424)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-747.209)10.0061T1cmrmn\selectfontcolor_2979110586
\put(232.578,-747.209)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
picture

tikzpicture[overlay]\path(0pt,0pt);tikzpicture
picture(-5,0)(2.5,0)
\put(39.822,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-69.64301)10.0061T1cmrmn\selectfontcolor_2979110587
\put(232.578,-69.64301)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-82.42798)10.0061T1cmrmn\selectfontcolor_2979110588
\put(232.578,-82.42798)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-95.21198)10.0061T1cmrmn\selectfontcolor_2979110589
\put(232.578,-95.21198)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-107.996)10.0061T1cmrmn\selectfontcolor_2979110590
\put(232.578,-107.996)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-120.78)10.0061T1cmrmn\selectfontcolor_2979110591
\put(232.578,-120.78)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-133.565)10.0061T1cmrmn\selectfontcolor_2979110592
\put(232.578,-133.565)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-146.349)10.0061T1cmrmn\selectfontcolor_2979110593
\put(232.578,-146.349)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-159.133)10.0061T1cmrmn\selectfontcolor_2979110594
\put(232.578,-159.133)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-171.917)10.0061T1cmrmn\selectfontcolor_2979110595
\put(232.578,-171.917)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-184.702)10.0061T1cmrmn\selectfontcolor_2979110596
\put(232.578,-184.702)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-197.486)10.0061T1cmrmn\selectfontcolor_2979110597
\put(232.578,-197.486)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-210.27)10.0061T1cmrmn\selectfontcolor_2979110598
\put(232.578,-210.27)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-223.054)10.0061T1cmrmn\selectfontcolor_2979110599
\put(232.578,-223.054)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-235.839)10.0061T1cmrmn\selectfontcolor_2979110600
\put(232.578,-235.839)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-248.623)10.0061T1cmrmn\selectfontcolor_2979110601
\put(232.578,-248.623)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-261.407)10.0061T1cmrmn\selectfontcolor_2979110602
\put(232.578,-261.407)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-274.191)10.0061T1cmrmn\selectfontcolor_2979110603
\put(232.578,-274.191)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-286.976)10.0061T1cmrmn\selectfontcolor_2979110604
\put(232.578,-286.976)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-299.76)10.0061T1cmrmn\selectfontcolor_2979110605
\put(232.578,-299.76)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-312.544)10.0061T1cmrmn\selectfontcolor_2979110606
\put(232.578,-312.544)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-325.328)10.0061T1cmrmn\selectfontcolor_2979110607
\put(232.578,-325.328)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-338.113)10.0061T1cmrmn\selectfontcolor_2979110608
\put(232.578,-338.113)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-350.897)10.0061T1cmrmn\selectfontcolor_2979110609
\put(232.578,-350.897)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-363.681)10.0061T1cmrmn\selectfontcolor_2979110610
\put(232.578,-363.681)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-376.465)10.0061T1cmrmn\selectfontcolor_2979110611
\put(232.578,-376.465)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-389.25)10.0061T1cmrmn\selectfontcolor_2979110612
\put(232.578,-389.25)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-402.034)10.0061T1cmrmn\selectfontcolor_2979110613
\put(232.578,-402.034)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-414.818)10.0061T1cmrmn\selectfontcolor_2979110614
\put(232.578,-414.818)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-427.602)10.0061T1cmrmn\selectfontcolor_2979110615
\put(232.578,-427.602)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-440.387)10.0061T1cmrmn\selectfontcolor_2979110616
\put(232.578,-440.387)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-453.171)10.0061T1cmrmn\selectfontcolor_2979110617
\put(232.578,-453.171)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-465.955)10.0061T1cmrmn\selectfontcolor_2979110618
\put(232.578,-465.955)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-478.739)10.0061T1cmrmn\selectfontcolor_2979110619
\put(232.578,-478.739)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-491.524)10.0061T1cmrmn\selectfontcolor_2979110620
\put(232.578,-491.524)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-504.308)10.0061T1cmrmn\selectfontcolor_2979110621
\put(232.578,-504.308)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-517.092)10.0061T1cmrmn\selectfontcolor_2979110622
\put(232.578,-517.092)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-529.876)10.0061T1cmrmn\selectfontcolor_2979110623
\put(232.578,-529.876)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-542.661)10.0061T1cmrmn\selectfontcolor_2979110624
\put(232.578,-542.661)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-555.445)10.0061T1cmrmn\selectfontcolor_2979110625
\put(232.578,-555.445)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-568.229)10.0061T1cmrmn\selectfontcolor_2979110626
\put(232.578,-568.229)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-581.013)10.0061T1cmrmn\selectfontcolor_2979110627
\put(232.578,-581.013)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-593.798)10.0061T1cmrmn\selectfontcolor_2979110628
\put(232.578,-593.798)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-606.582)10.0061T1cmrmn\selectfontcolor_2979110629
\put(232.578,-606.582)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-619.366)10.0061T1cmrmn\selectfontcolor_2979110630
\put(232.578,-619.366)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-632.15)10.0061T1cmrmn\selectfontcolor_2979110631
\put(232.578,-632.15)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-644.935)10.0061T1cmrmn\selectfontcolor_2979110632
\put(232.578,-644.935)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-657.719)10.0061T1cmrmn\selectfontcolor_2979110633
\put(232.578,-657.719)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-670.503)10.0061T1cmrmn\selectfontcolor_2979110634
\put(232.578,-670.503)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-683.287)10.0061T1cmrmn\selectfontcolor_2979110635
\put(232.578,-683.287)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-696.072)10.0061T1cmrmn\selectfontcolor_2979110636
\put(232.578,-696.072)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-708.856)10.0061T1cmrmn\selectfontcolor_2979110637
\put(232.578,-708.856)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-721.64)10.0061T1cmrmn\selectfontcolor_2979110638
\put(232.578,-721.64)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-734.424)10.0061T1cmrmn\selectfontcolor_2979110639
\put(232.578,-734.424)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-747.209)10.0061T1cmrmn\selectfontcolor_2979110640
\put(232.578,-747.209)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
picture

tikzpicture[overlay]\path(0pt,0pt);tikzpicture
picture(-5,0)(2.5,0)
\put(39.822,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-69.64301)10.0061T1cmrmn\selectfontcolor_2979110641
\put(232.578,-69.64301)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-82.42798)10.0061T1cmrmn\selectfontcolor_2979110642
\put(232.578,-82.42798)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-95.21198)10.0061T1cmrmn\selectfontcolor_2979110643
\put(232.578,-95.21198)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-107.996)10.0061T1cmrmn\selectfontcolor_2979110644
\put(232.578,-107.996)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-120.78)10.0061T1cmrmn\selectfontcolor_2979110645
\put(232.578,-120.78)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-133.565)10.0061T1cmrmn\selectfontcolor_2979110646
\put(232.578,-133.565)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-146.349)10.0061T1cmrmn\selectfontcolor_2979110647
\put(232.578,-146.349)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-159.133)10.0061T1cmrmn\selectfontcolor_2979110648
\put(232.578,-159.133)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-171.917)10.0061T1cmrmn\selectfontcolor_2979110649
\put(232.578,-171.917)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-184.702)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-184.702)10.0061T1cmrmn\selectfontcolor_2979110650
\put(232.578,-184.702)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-197.486)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-197.486)10.0061T1cmrmn\selectfontcolor_2979110651
\put(232.578,-197.486)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-210.27)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-210.27)10.0061T1cmrmn\selectfontcolor_2979110652
\put(232.578,-210.27)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-223.054)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-223.054)10.0061T1cmrmn\selectfontcolor_2979110653
\put(232.578,-223.054)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-235.839)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-235.839)10.0061T1cmrmn\selectfontcolor_2979110654
\put(232.578,-235.839)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-248.623)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-248.623)10.0061T1cmrmn\selectfontcolor_2979110655
\put(232.578,-248.623)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-261.407)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-261.407)10.0061T1cmrmn\selectfontcolor_2979110656
\put(232.578,-261.407)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-274.191)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-274.191)10.0061T1cmrmn\selectfontcolor_2979110657
\put(232.578,-274.191)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-286.976)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-286.976)10.0061T1cmrmn\selectfontcolor_2979110658
\put(232.578,-286.976)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-299.76)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-299.76)10.0061T1cmrmn\selectfontcolor_2979110659
\put(232.578,-299.76)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-312.544)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-312.544)10.0061T1cmrmn\selectfontcolor_2979110660
\put(232.578,-312.544)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-325.328)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-325.328)10.0061T1cmrmn\selectfontcolor_2979110661
\put(232.578,-325.328)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-338.113)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-338.113)10.0061T1cmrmn\selectfontcolor_2979110662
\put(232.578,-338.113)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-350.897)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-350.897)10.0061T1cmrmn\selectfontcolor_2979110663
\put(232.578,-350.897)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-363.681)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-363.681)10.0061T1cmrmn\selectfontcolor_2979110664
\put(232.578,-363.681)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-376.465)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-376.465)10.0061T1cmrmn\selectfontcolor_2979110665
\put(232.578,-376.465)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-389.25)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-389.25)10.0061T1cmrmn\selectfontcolor_2979110666
\put(232.578,-389.25)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-402.034)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-402.034)10.0061T1cmrmn\selectfontcolor_2979110667
\put(232.578,-402.034)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-414.818)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-414.818)10.0061T1cmrmn\selectfontcolor_2979110668
\put(232.578,-414.818)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-427.602)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-427.602)10.0061T1cmrmn\selectfontcolor_2979110669
\put(232.578,-427.602)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-440.387)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-440.387)10.0061T1cmrmn\selectfontcolor_2979110670
\put(232.578,-440.387)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-453.171)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-453.171)10.0061T1cmrmn\selectfontcolor_2979110671
\put(232.578,-453.171)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-465.955)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-465.955)10.0061T1cmrmn\selectfontcolor_2979110672
\put(232.578,-465.955)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-478.739)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-478.739)10.0061T1cmrmn\selectfontcolor_2979110673
\put(232.578,-478.739)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-491.524)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-491.524)10.0061T1cmrmn\selectfontcolor_2979110674
\put(232.578,-491.524)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-504.308)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-504.308)10.0061T1cmrmn\selectfontcolor_2979110675
\put(232.578,-504.308)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-517.092)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-517.092)10.0061T1cmrmn\selectfontcolor_2979110676
\put(232.578,-517.092)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-529.876)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-529.876)10.0061T1cmrmn\selectfontcolor_2979110677
\put(232.578,-529.876)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-542.661)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-542.661)10.0061T1cmrmn\selectfontcolor_2979110678
\put(232.578,-542.661)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-555.445)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-555.445)10.0061T1cmrmn\selectfontcolor_2979110679
\put(232.578,-555.445)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-568.229)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-568.229)10.0061T1cmrmn\selectfontcolor_2979110680
\put(232.578,-568.229)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-581.013)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-581.013)10.0061T1cmrmn\selectfontcolor_2979110681
\put(232.578,-581.013)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-593.798)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-593.798)10.0061T1cmrmn\selectfontcolor_2979110682
\put(232.578,-593.798)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-606.582)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-606.582)10.0061T1cmrmn\selectfontcolor_2979110683
\put(232.578,-606.582)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-619.366)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-619.366)10.0061T1cmrmn\selectfontcolor_2979110684
\put(232.578,-619.366)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-632.15)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-632.15)10.0061T1cmrmn\selectfontcolor_2979110685
\put(232.578,-632.15)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-644.935)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-644.935)10.0061T1cmrmn\selectfontcolor_2979110686
\put(232.578,-644.935)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-657.719)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-657.719)10.0061T1cmrmn\selectfontcolor_2979110687
\put(232.578,-657.719)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-670.503)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-670.503)10.0061T1cmrmn\selectfontcolor_2979110688
\put(232.578,-670.503)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-683.287)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-683.287)10.0061T1cmrmn\selectfontcolor_2979110689
\put(232.578,-683.287)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-696.072)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-696.072)10.0061T1cmrmn\selectfontcolor_2979110690
\put(232.578,-696.072)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-708.856)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-708.856)10.0061T1cmrmn\selectfontcolor_2979110691
\put(232.578,-708.856)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-721.64)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-721.64)10.0061T1cmrmn\selectfontcolor_2979110692
\put(232.578,-721.64)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-734.424)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-734.424)10.0061T1cmrmn\selectfontcolor_2979110693
\put(232.578,-734.424)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-747.209)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-747.209)10.0061T1cmrmn\selectfontcolor_2979110694
\put(232.578,-747.209)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
picture

tikzpicture[overlay]\path(0pt,0pt);tikzpicture
picture(-5,0)(2.5,0)
\put(39.822,-69.64301)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-69.64301)10.0061T1cmrmn\selectfontcolor_2979110695
\put(232.578,-69.64301)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-82.42798)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-82.42798)10.0061T1cmrmn\selectfontcolor_2979110696
\put(232.578,-82.42798)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-95.21198)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-95.21198)10.0061T1cmrmn\selectfontcolor_2979110697
\put(232.578,-95.21198)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-107.996)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-107.996)10.0061T1cmrmn\selectfontcolor_2979110698
\put(232.578,-107.996)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-120.78)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-120.78)10.0061T1cmrmn\selectfontcolor_2979110699
\put(232.578,-120.78)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-133.565)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-133.565)10.0061T1cmrmn\selectfontcolor_2979110700
\put(232.578,-133.565)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-146.349)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-146.349)10.0061T1cmrmn\selectfontcolor_2979110701
\put(232.578,-146.349)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-159.133)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-159.133)10.0061T1cmrmn\selectfontcolor_2979110702
\put(232.578,-159.133)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
\put(39.822,-171.917)10.0061T1cmrmn\selectfontcolor_29791False
\put(106.38,-171.917)10.0061T1cmrmn\selectfontcolor_2979110703
\put(232.578,-171.917)10.0061T1cmrmn\selectfontcolor_2979100000000-0000-0000-0000-000000000000
picture

tikzpicture[overlay]\path(0pt,0pt);tikzpicture
picture(-5,0)(2.5,0)
\put(39.822,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Question\_I
\put(88.011,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Question\_
\put(136.2,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Simple\_Que
\put(184.389,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Requiremen
\put(232.578,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Answer\_Te
\put(280.767,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Mark\_For\_
\put(328.956,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Is\_Questio
\put(377.145,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Is\_Require
\put(425.334,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Is\_Maturity
\put(473.523,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Is\_Compon
picture

tikzpicture[overlay]\path(0pt,0pt);tikzpicture
picture(-5,0)(2.5,0)
\put(39.822,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Is\_Framew
\put(88.011,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Answer\_Id
\put(136.2,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Comment
\put(184.389,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Alternate\_J
\put(232.578,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Component\_Guid
picture

tikzpicture[overlay]\path(0pt,0pt);tikzpicture
picture(-5,0)(2.5,0)
\put(39.822,-69.64301)10.0061T1cmrmn\selectfontcolor_29791Version
\put(39.822,-82.42798)10.0061T1cmrmn\selectfontcolor_2979112.2.1.0
picture
