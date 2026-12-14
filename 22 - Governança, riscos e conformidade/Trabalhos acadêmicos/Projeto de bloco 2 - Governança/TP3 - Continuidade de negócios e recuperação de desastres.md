---
tipo: trabalho-academico
titulo_original: Projeto de Bloco 2 —  TP3
arquivo_origem: 99 - Anexos/Projeto_de_Bloco_2___TP3.zip
sha256_origem: c13e7675bacce8296c8c584668d859c0c9158966d9e2af44a89e60f0d3933dd3
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
- area/continuidade-e-resiliencia
tags:
- area/governanca-riscos-e-conformidade
- tipo/trabalho-academico
- origem/anexo
- estudo/trabalho
- tema/continuidade
- tema/gestao-de-riscos
classificacao_revisada: true
cobertura_conteudo: completa
responsavel: gds_area_22
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Cotejar a conversão com o ZIP/PDF original e verificar se tabelas, figuras, código e entregáveis foram preservados.
id_pratica: gds-22-720a71c08f
titulo_pratica: Continuidade de negócios e recuperação de desastres
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/governanca-riscos-e-conformidade
- area/seguranca-de-dados-e-privacidade
- area/continuidade-e-resiliencia
- area/inteligencia-de-ameacas-e-osint
- tema/seguranca-web
competencias:
- Avaliar impacto
- Ordenar recuperação
pre_requisitos:
- Dependências de serviço
- Gestão de risco
entrega_esperada: Plano de recuperação de um serviço fictício com metas de tempo e perda tolerável de dados.
criterios_avaliacao:
- Justifica a ordem de restauração a partir das dependências e do impacto.
- Define um teste de retorno e quem autoriza retomar o serviço.
papel_estudo: trabalho
disciplina: Projeto de bloco 2 - Governança
etapa: TP3
temas_anteriores:
- tema/seguranca-web
areas_importadas:
- area/governanca-riscos-e-conformidade
- area/seguranca-de-dados-e-privacidade
- area/continuidade-e-resiliencia
- area/inteligencia-de-ameacas-e-osint
areas_de_origem:
- 23 - Continuidade e resiliência
area_principal: 22 - Governança, riscos e conformidade
ordem_etapa: 30
---
# Projeto de bloco 2 - Governança · TP3 - Continuidade de negócios e recuperação de desastres

[[00 - Início e mapas/Faculdade/Disciplina - Projeto de bloco 2 - Governança|Projeto de bloco 2 - Governança]]  ·  [[22 - Governança, riscos e conformidade/Trabalhos acadêmicos/Projeto de bloco 2 - Governança/Mapas/Mapa mental - TP3 - Continuidade de negócios e recuperação de desastres|Mapa mental]]

Pacote original: [[99 - Anexos/Projeto_de_Bloco_2___TP3.zip]]. Arquivos internos: 1. SHA-256: c13e7675bacce8296c8c584668d859c0c9158966d9e2af44a89e60f0d3933dd3.

## Mapas relacionados

- Área principal · [[22 - Governança, riscos e conformidade/Mapa - Governança, riscos e conformidade|Governança, riscos e conformidade]]
- Conexões · [[23 - Continuidade e resiliência/Mapa - Continuidade e resiliência|Continuidade e resiliência]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Projeto_de_Bloco_2___TP3. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Projeto_de_Bloco_2___TP3/main.tex (24777 bytes, SHA-256 62dec20ee4279d70cd6d27832120b5b305cc40abb7c838fde2c417b13ab10270)

## main.tex

\titleGM % Título gerado pelo comando personalizado
 % Geração automática do índice

## Introdução

No atual cenário global, onde a transformação digital avança a passos largos, o mercado de ativos digitais, em especial o setor de consultoria em criptomoedas, tornou-se um dos mais visados por agentes maliciosos. A descentralização financeira, a irreversibilidade das transações em blockchain e o elevado valor agregado a dados e ativos digitais fazem deste ambiente um alvo privilegiado para crimes cibernéticos. Empresas que operam nesse mercado não apenas lidam com grandes volumes de informações sensíveis, como também carregam a responsabilidade de manter a confiança de seus clientes e parceiros em um ecossistema notoriamente suscetível a riscos.

Nesse contexto, a proteção de dados, a resiliência operacional e a preparação para resposta a incidentes são pilares fundamentais para a sobrevivência e o sucesso contínuo dessas organizações. A crescente sofisticação dos ataques, que combinam vulnerabilidades técnicas e falhas humanas, exige uma abordagem de segurança da informação que vá além de ferramentas tecnológicas: é imprescindível considerar o ser humano como parte integrante e vulnerável do sistema de segurança.

Entre as ameaças mais relevantes, destacam-se os ataques de **engenharia social**. Estes ataques exploram falhas comportamentais e psicológicas dos colaboradores para induzi-los a realizar ações que comprometem a segurança organizacional. Técnicas como *phishing* (envio de e-mails fraudulentos para coleta de credenciais), *pretexting* (criação de cenários falsos para obtenção de informações) e *spear-phishing* (ataques personalizados e direcionados a indivíduos específicos) têm se mostrado extremamente eficazes, mesmo em organizações que implementam políticas rígidas de segurança tecnológica.

A prática de engenharia social não se limita apenas a tentativas eletrônicas; envolve também o contato humano direto, telefonemas, redes sociais e técnicas de *social engineering reconnaissance* para mapear alvos e construir perfis psicológicos detalhados. Estudos mostram que mais de 90\% dos ataques cibernéticos bem-sucedidos têm, em algum grau, a participação de técnicas de engenharia social, muitas vezes como vetor inicial para infecções mais graves, como ransomware, acesso não autorizado ou destruição de dados.

Diante da elevada exposição a riscos e da necessidade de preservação da continuidade dos negócios, este projeto tem como objetivo desenvolver um **plano integrado de proteção e resiliência** para uma empresa fictícia de consultoria de criptomoedas, abordando de maneira estratégica os seguintes pontos:

    
- **Identificação e análise de possíveis cenários de ataques de engenharia social**, incluindo a descrição de táticas psicológicas utilizadas por agentes maliciosos e o impacto potencial dessas ações sobre os ativos e a operação da empresa.
    
    
- **Elaboração de um Plano de Continuidade de Negócios (PCN)**, alinhado às melhores práticas globais (como as diretrizes da ISO 22301 e da NIST SP 800-34), visando garantir a capacidade da empresa de manter suas operações essenciais mesmo em casos de incidentes severos.
    
    
- **Implementação de um sistema robusto de classificação de dados**, baseado em critérios de criticidade e confidencialidade, com o objetivo de assegurar que apenas usuários autorizados tenham acesso às informações sensíveis, minimizando assim os riscos associados ao vazamento ou uso indevido de dados.
    
    
- **Estabelecimento de protocolos de resposta a incidentes**, que incluam fluxos de comunicação, equipes responsáveis (como CIRT – Computer Incident Response Team) e planos de mitigação de danos, com especial atenção para a gestão de crises de reputação e o reporte a autoridades competentes quando necessário.
    
    
- **Promoção de uma cultura organizacional voltada para a segurança da informação**, através da implementação de programas contínuos de capacitação e conscientização, simulados de ataques de phishing, treinamentos em boas práticas de segurança e campanhas de sensibilização.

A estratégia proposta neste projeto enfatiza uma abordagem integrada de segurança, combinando tecnologia, processos e pessoas. O objetivo é elevar a maturidade de segurança da organização, transformando potenciais vulnerabilidades humanas em pontos fortes e garantindo que a empresa possa resistir, responder e se recuperar rapidamente de eventos adversos.

Com isso, a empresa de consultoria de criptomoedas estará não apenas protegendo seus ativos e os de seus clientes, mas também fortalecendo sua posição competitiva em um mercado cada vez mais exigente quanto à segurança e integridade das operações digitais.

## Plano de Continuidade de Negócios e Plano de Recuperação de Desastres

Garantir a resiliência operacional de uma empresa de consultoria de criptomoedas exige a criação de planos sólidos de Continuidade de Negócios (PCN) e de Recuperação de Desastres (PRD). Ambos os planos devem ser orientados não apenas para desastres técnicos ou naturais, mas também para ameaças humanas, como ataques de engenharia social que podem comprometer a integridade dos sistemas e dados.

### Objetivo

Desenvolver e implementar um **Plano de Continuidade de Negócios (PCN)** e um **Plano de Recuperação de Desastres (PRD)** que assegurem:

    
- A preservação das operações críticas da empresa em caso de incidentes originados por ataques de engenharia social;
    
- A recuperação rápida e segura de ativos e informações sensíveis após um ataque;
    
- A mitigação do impacto operacional, financeiro e reputacional causado por eventos adversos;
    
- A proteção contínua das informações confidenciais dos clientes e da própria empresa.

### Plano de Continuidade de Negócios (PCN)

O PCN é estruturado a partir da identificação e priorização dos processos críticos da organização, com definição de estratégias de manutenção das operações em caso de interrupções. No contexto deste projeto, o foco principal é lidar com cenários onde ataques de engenharia social levam a incidentes de segurança cibernética.

#### Análise de Impacto nos Negócios (BIA)

Uma Análise de Impacto nos Negócios (BIA) foi conduzida para determinar:

    
- Processos críticos: gestão de carteiras de criptomoedas, consultoria financeira, suporte ao cliente e operações de compliance.
    
- Dependências tecnológicas: sistemas de armazenamento de chaves privadas, servidores de CRM, servidores de e-mail, e plataformas de videoconferência.
    
- Recursos humanos críticos: consultores financeiros, especialistas em segurança da informação, equipe de suporte técnico.
    
- Impacto de interrupções: perda de confiança do cliente, prejuízo financeiro imediato, penalidades regulatórias e danos irreparáveis à reputação da empresa.

#### Estratégias de Continuidade

As estratégias de continuidade incluem:

    
- **Segmentação de rede**: isolar segmentos de rede que armazenam dados sensíveis, reduzindo o risco de propagação de ataques iniciados por engenharia social.
    
- **Backups criptografados e frequentes**: assegurar a realização de backups de todos os dados críticos com periodicidade diária, armazenados em ambientes segregados e com cópias offline (*air-gapped*).
    
- **Capacitação contínua**: manter um programa de treinamento contínuo contra ameaças de engenharia social, reforçando o reconhecimento de tentativas de phishing, pretexting e spear-phishing.
    
- **Planos de comunicação de crise**: estabelecer protocolos para comunicação interna e externa em situações de incidente, garantindo a transparência e a contenção de danos reputacionais.
    
- **Procedimentos de resposta rápida**: estabelecer runbooks de ações emergenciais, priorizando a contenção do incidente, a proteção dos ativos de informação e a manutenção de serviços essenciais.

#### Testes e Simulações

Para garantir a eficácia do PCN:

    
- Realizar simulações semestrais de ataques de engenharia social e de incidentes cibernéticos críticos;
    
- Avaliar a eficácia dos processos de resposta e identificar melhorias;
    
- Atualizar os planos com base em novas ameaças, vulnerabilidades descobertas e lições aprendidas em testes e incidentes reais.

### Plano de Recuperação de Desastres (PRD)

O PRD detalha os procedimentos técnicos e organizacionais necessários para restaurar os serviços críticos após a ocorrência de um incidente que afete a operação normal da empresa.

#### Objetivos do PRD

    
- Reduzir o tempo de inatividade (*downtime*) dos serviços críticos.
    
- Minimizar a perda de dados sensíveis.
    
- Restabelecer a confiança dos clientes e do mercado.
    
- Garantir conformidade com normas de proteção de dados e continuidade de negócios.

#### Elementos do PRD

    
- **Inventário de ativos**: manter um inventário atualizado de ativos críticos, incluindo sistemas, aplicativos, dados e hardware essenciais.
    
- **Ambiente de recuperação**: manter uma infraestrutura de contingência (*cold site* ou *warm site*) para recuperação dos sistemas em caso de comprometimento da infraestrutura principal.
    
- **Prioridades de restauração**: definir uma ordem de recuperação dos sistemas baseada na criticidade do processo de negócios afetado (por exemplo, restaurar primeiro o sistema de gestão de chaves privadas).
    
- **Procedimentos de recuperação**: estabelecer rotinas detalhadas para restaurar sistemas a partir de backups íntegros e testados regularmente.
    
- **Controle de incidentes de engenharia social**: incluir etapas específicas para investigação de origem do ataque, análise de comprometimento de credenciais e reforço de autenticação multifatorial (MFA) nos acessos administrativos.

#### Treinamento e Atualizações do PRD

    
- Realizar treinamentos periódicos para os responsáveis pela execução dos planos de recuperação.
    
- Revisar e atualizar o PRD anualmente ou após incidentes relevantes, incorporando as melhores práticas emergentes e novas ameaças identificadas.

### Integração entre PCN e PRD

A integração entre o Plano de Continuidade de Negócios e o Plano de Recuperação de Desastres é fundamental para garantir uma resposta coordenada, eficiente e rápida frente a ataques baseados em engenharia social. Ambos os planos devem ser dinâmicos, revisados periodicamente e integrados ao Sistema de Gestão de Segurança da Informação (SGSI) da empresa, alinhados com normas como ISO/IEC 27001, ISO 22301 e NIST SP 800-61.

Esta abordagem integrada assegura que, mesmo diante de ataques sofisticados que explorem o fator humano, a empresa será capaz de manter sua operação crítica, proteger os ativos de informação e preservar sua reputação junto ao mercado e clientes.

## Relatório de Análise de Riscos Cibernéticos

### Objetivo

O objetivo deste relatório é identificar, avaliar e priorizar os principais riscos cibernéticos que possam impactar a continuidade operacional da empresa de consultoria de criptomoedas, com ênfase em ataques de engenharia social e seus desdobramentos. Este relatório fundamentará a tomada de decisão estratégica para mitigação de riscos e fortalecimento da resiliência organizacional.

### Metodologia de Análise de Riscos

A análise de riscos foi conduzida utilizando uma abordagem qualitativa, baseada no modelo ISO/IEC 27005:2018, composta pelas seguintes etapas:

    
- Identificação de ativos críticos.
    
- Identificação de ameaças relevantes.
    
- Identificação de vulnerabilidades exploráveis.
    
- Avaliação de impactos (financeiros, operacionais, reputacionais e regulatórios).
    
- Avaliação da probabilidade de ocorrência.
    
- Classificação dos riscos em matriz de criticidade.

### Identificação de Ativos Críticos

Os principais ativos de informação considerados na análise são:

    
- **Bases de dados de clientes**: informações pessoais, financeiras e de carteiras de criptomoedas.
    
- **Infraestrutura de TI**: servidores de aplicações, servidores de backup, sistemas de gestão de clientes (CRM).
    
- **Chaves privadas de ativos digitais**: essenciais para operações financeiras dos clientes.
    
- **Credenciais de acesso**: usuários administrativos e operacionais.
    
- **Propriedade intelectual**: metodologias de consultoria e algoritmos de análise de mercado.
    
- **Imagem e reputação da empresa**: confiança do mercado e compliance regulatório.

### Principais Ameaças Identificadas

As principais ameaças cibernéticas levantadas foram:

#### Engenharia Social

    
- **Phishing e Spear-phishing**: e-mails direcionados para capturar credenciais de funcionários.
    
- **Pretexting**: criação de cenários falsos para enganar funcionários e obter informações sensíveis.
    
- **Baiting**: indução de funcionários a inserir mídias maliciosas em sistemas corporativos.

#### Malware

    
- **Ransomware**: criptografia de dados sensíveis para extorsão financeira.
    
- **Keyloggers**: captura de credenciais através de softwares maliciosos instalados via phishing.

#### Ataques Internos

    
- **Funcionário mal-intencionado ou negligente**: comprometimento intencional ou acidental de informações críticas.
    
- **Abuso de privilégios**: exploração de acessos elevados para roubo ou vazamento de dados.

#### Comprometimento de Terceiros

    
- **Fornecedores vulneráveis**: terceiros que possuem acesso aos sistemas ou dados da empresa e podem ser alvos fáceis de engenharia social.

### Impactos na Continuidade Operacional

Caso as ameaças se concretizem, os impactos estimados incluem:

    
- **Interrupção de serviços**: paralisação de consultorias e movimentações financeiras em criptomoedas.
    
- **Perda de dados sensíveis**: vazamento de informações de clientes e segredos comerciais.
    
- **Prejuízos financeiros diretos**: pagamentos de resgates (em caso de ransomware), multas por descumprimento de regulamentos de proteção de dados.
    
- **Danos reputacionais**: perda de confiança dos clientes, afetando a base de negócios da empresa.
    
- **Responsabilidade legal**: processos judiciais de clientes afetados e sanções de órgãos reguladores.

### Avaliação de Probabilidade e Impacto

A tabela a seguir apresenta uma classificação qualitativa dos riscos:

center
tabular|c|c|c|c|
\hline
**Ameaça** & **Probabilidade** & **Impacto** & **Classificação do Risco** 

\hline
Phishing/Spear-phishing & Alta & Alto & Crítico 

\hline
Pretexting & Média & Alto & Alto 

\hline
Baiting & Baixa & Médio & Médio 

\hline
Ransomware & Média & Crítico & Crítico 

\hline
Keylogger via phishing & Média & Alto & Alto 

\hline
Ataque interno (negligência) & Alta & Alto & Crítico 

\hline
Comprometimento de fornecedor & Média & Alto & Alto 

\hline
tabular
center

### Recomendações Iniciais de Mitigação

Para reduzir os riscos identificados, recomenda-se:

    
- **Treinamento e conscientização contínuos** focados em identificar tentativas de engenharia social.
    
- **Implementação de autenticação multifator (MFA)** para todos os sistemas críticos.
    
- **Políticas de acesso mínimo necessário (least privilege)**.
    
- **Monitoramento contínuo de eventos de segurança** e análise comportamental.
    
- **Auditoria de fornecedores** para avaliar as práticas de segurança de terceiros.
    
- **Implementação de solução de Endpoint Detection and Response (EDR)** para detecção precoce de malwares.

A adoção dessas medidas, combinada com um processo dinâmico de gestão de riscos, permitirá que a empresa esteja melhor preparada para resistir e se recuperar de incidentes cibernéticos, preservando sua operação, integridade e reputação.

## Plano de Classificação de Dados Sensíveis e Políticas de Governança de Dados

### Objetivo

O objetivo desta seção é estabelecer um plano sistemático para a classificação de dados sensíveis da empresa de consultoria de criptomoedas, além de definir políticas de governança de dados que assegurem a conformidade com regulamentações como GDPR, LGPD e outras normas aplicáveis, garantindo a proteção integral de informações críticas contra vazamentos, acessos não autorizados e violações de integridade.

### Importância da Classificação e Governança de Dados

Em organizações que lidam com ativos digitais e informações financeiras de clientes, a correta classificação dos dados e a implementação de políticas rigorosas de governança são fundamentais para:

    
- Reduzir a superfície de ataque.
    
- Minimizar riscos de violações de dados.
    
- Cumprir requisitos legais e regulatórios.
    
- Manter a confiança de clientes e parceiros de negócios.
    
- Aumentar a eficiência na resposta a incidentes.

### Modelo de Classificação de Dados

Será adotado um modelo de classificação baseado na confidencialidade e no impacto potencial associado à exposição ou alteração dos dados. As categorias propostas são:

    
- **Dados Públicos**: Informações que podem ser divulgadas sem restrições (ex.: marketing institucional).
    
- **Dados Internos**: Informações destinadas ao uso interno da empresa, sem necessidade de divulgação pública (ex.: políticas internas, instruções operacionais).
    
- **Dados Confidenciais**: Informações sensíveis cujo acesso é restrito a determinados grupos (ex.: informações de clientes, planos de negócios, relatórios financeiros internos).
    
- **Dados Críticos ou Restritos**: Dados cuja exposição pode causar danos severos à empresa ou seus clientes (ex.: chaves privadas de carteiras de criptomoedas, credenciais administrativas, dados pessoais sensíveis).

### Critérios de Classificação

Os dados serão classificados com base nos seguintes critérios:

    
- **Valor da Informação**: Impacto financeiro, operacional e reputacional em caso de comprometimento.
    
- **Requisitos Legais e Regulatórios**: Existência de obrigações legais específicas para a proteção da informação.
    
- **Expectativas de Clientes e Parceiros**: Necessidade de proteger informações em função de cláusulas contratuais e expectativas de mercado.

### Políticas de Governança de Dados

Para garantir a adequada proteção e gerenciamento dos dados, serão implementadas as seguintes políticas:

#### Política de Controle de Acesso

    
- **Princípio do Menor Privilégio**: Cada usuário terá acesso apenas ao mínimo necessário para a execução de suas funções.
    
- **Autenticação Forte**: Implementação de múltiplos fatores de autenticação (MFA) para acesso a dados classificados como confidenciais ou críticos.
    
- **Segregação de Funções**: Separação de funções críticas para evitar conflitos de interesse e aumentar a segurança.

#### Política de Ciclo de Vida de Dados

    
- **Criação**: Definição de classificações no momento da geração de novos dados.
    
- **Armazenamento**: Garantia de armazenamento seguro (criptografia em repouso para dados críticos).
    
- **Uso**: Definição de diretrizes claras sobre o acesso e manipulação de dados.
    
- **Compartilhamento**: Implementação de controles sobre a transferência de dados internos e externos.
    
- **Descarte**: Eliminação segura dos dados quando não forem mais necessários, seguindo métodos de destruição certificados.

#### Política de Monitoramento e Auditoria

    
- **Registro de Acessos**: Logs de acesso a dados sensíveis deverão ser coletados, protegidos e monitorados continuamente.
    
- **Auditorias Regulares**: Revisões periódicas para verificar a conformidade com as políticas estabelecidas e identificar possíveis desvios.
    
- **Análise de Incidentes**: Todos os incidentes relacionados a dados sensíveis serão registrados e analisados para prevenção de futuras ocorrências.

#### Política de Conscientização e Treinamento

    
- **Capacitação Contínua**: Programas periódicos de treinamento para todos os funcionários sobre boas práticas de proteção de dados e conformidade.
    
- **Simulações de Engenharia Social**: Realização de testes simulados para avaliar a preparação dos colaboradores frente a tentativas de manipulação.

### Conformidade com Regulamentações

As políticas e práticas propostas visam garantir aderência às principais regulamentações de proteção de dados, incluindo:

    
- **Lei Geral de Proteção de Dados (LGPD) - Brasil**.
    
- **General Data Protection Regulation (GDPR) - União Europeia**.
    
- **Requisitos específicos do mercado financeiro e de criptomoedas**, como orientações do Financial Action Task Force (FATF) e regulações locais sobre ativos virtuais.

### Conclusão

A implementação deste plano de classificação de dados e das políticas de governança propostas proporcionará à empresa uma estrutura robusta para a proteção de suas informações críticas, reduzindo riscos operacionais, melhorando a postura de segurança diante de ameaças cibernéticas e assegurando a conformidade com as regulamentações aplicáveis.
