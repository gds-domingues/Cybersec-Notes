---
tipo: trabalho-academico
titulo_original: Forense Computacional — Disco — Memória e Dispositivos Móveis —  TP1
arquivo_origem: 99 - Anexos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP1.zip
sha256_origem: 16e9b761ea5226dbd61f27103eb06c69e945190824e847f5029475334e22f848
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
- area/sistemas-e-endpoints
tags:
- area/forense-digital
- tipo/trabalho-academico
- origem/anexo
- tecnologia/kali-linux
- estudo/trabalho
- tema/forense
classificacao_revisada: true
cobertura_conteudo: completa
responsavel: gds_area_20
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Cotejar a conversão com o ZIP/PDF original e verificar se tabelas, figuras, código e entregáveis foram preservados.
id_pratica: gds-20-74b0276825
titulo_pratica: Preparação de uma estação forense
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/forense-digital
- area/resposta-a-incidentes
- area/analise-de-malware-e-engenharia-reversa
- area/nuvem-e-plataformas
- tema/dfir
- tema/dispositivos-moveis
competencias:
- Preservar integridade
- Padronizar coleta
pre_requisitos:
- Sistemas operacionais
- Noções de hash
entrega_esperada: Lista de verificação de estação forense com relógio, armazenamento e custódia.
criterios_avaliacao:
- Indica como registrar o fuso e evitar alterações no original.
- Explica o que a comparação de hashes permite verificar.
papel_estudo: trabalho
disciplina: Forense computacional
etapa: TP1
temas_anteriores:
- tema/dfir
- tema/dispositivos-moveis
areas_importadas:
- area/forense-digital
- area/resposta-a-incidentes
- area/analise-de-malware-e-engenharia-reversa
- area/nuvem-e-plataformas
- area/red-team
- area/blue-team
- area/purple-team
areas_de_origem:
- 03 - Sistemas e endpoints
area_principal: 20 - Forense digital
ordem_etapa: 10
---
# Forense computacional · TP1 - Preparação de uma estação forense

[[00 - Início e mapas/Faculdade/Disciplina - Forense computacional|Forense computacional]]  ·  [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/Mapas/Mapa mental - TP1 - Preparação de uma estação forense|Mapa mental]]

Pacote original: [[99 - Anexos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP1.zip]]. Arquivos internos: 1. SHA-256: 16e9b761ea5226dbd61f27103eb06c69e945190824e847f5029475334e22f848.

## Mapas relacionados

- Área principal · [[20 - Forense digital/Mapa - Forense digital|Forense digital]]
- Conexões · [[03 - Sistemas e endpoints/Mapa - Sistemas e endpoints|Sistemas e endpoints]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP1. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Forense_Computacional__Disco__Memória_e_Dispositivos_Móveis___TP1/main.tex (160364 bytes, SHA-256 f2b1306c0c8fd1c7c7e253d456c059a76f6e5eac28766e34b30a12b1fbf568f9)

## main.tex

\titleGM

## Introdução

A crescente dependência de sistemas computacionais,
infraestruturas de rede e serviços digitais tornou
a segurança da informação um componente essencial
para a continuidade operacional das organizações
e para a proteção de seus ativos tecnológicos.

A ampliação da superfície de ataque, a evolução
das técnicas empregadas por agentes maliciosos
e a complexidade dos ambientes computacionais
exigem a adoção de estratégias de segurança
que integrem prevenção, detecção, resposta
a incidentes e investigação digital.

Nesse contexto, as atividades de segurança
ofensiva e defensiva desempenham funções
complementares. Enquanto as equipes de Red Team
avaliam a resistência dos ambientes por meio
da simulação autorizada de ataques, as equipes
de Blue Team concentram seus esforços na
proteção dos ativos, no monitoramento dos
eventos e na identificação de comportamentos
suspeitos.

A abordagem Purple Team promove a integração
entre essas perspectivas, permitindo que
resultados de exercícios ofensivos sejam
utilizados para aperfeiçoar os mecanismos
de defesa, os processos de detecção e
a capacidade de resposta a incidentes.

Paralelamente, a forense computacional
constitui uma disciplina fundamental
para a investigação de ocorrências
envolvendo sistemas e dispositivos digitais.

Sua aplicação envolve a identificação,
preservação, aquisição, análise e
documentação de evidências, com observância
de princípios técnicos que assegurem
a integridade, a autenticidade,
a rastreabilidade e a reprodutibilidade
dos procedimentos realizados.

A preservação da cadeia de custódia
representa um requisito particularmente
relevante, pois permite documentar
a trajetória das evidências desde
sua identificação até sua apresentação,
reduzindo dúvidas sobre alterações,
substituições ou manipulações indevidas.

A confiabilidade das investigações
também depende da utilização de
ambientes computacionais adequadamente
preparados, capazes de executar
ferramentas especializadas sem
comprometer os materiais examinados.

Nesse cenário, o Kali Linux destaca-se
como uma distribuição GNU/Linux
amplamente utilizada em atividades
de segurança da informação,
disponibilizando ferramentas para
análise de sistemas de arquivos,
recuperação de dados, inspeção
de artefatos e investigação de memória.

Entretanto, a disponibilidade
dessas ferramentas não elimina
a necessidade de configurações
específicas relacionadas ao
isolamento do ambiente,
ao controle de acesso,
à prevenção de escrita
e à documentação das operações.

O presente trabalho tem como objetivo
analisar os fundamentos organizacionais
e técnicos da segurança da informação,
com ênfase na atuação das equipes
de segurança, nos princípios
da forense computacional
e na preparação de um ambiente
laboratorial de investigação digital.

Para atingir esse objetivo,
o desenvolvimento foi organizado
em quatro atividades complementares.

A primeira atividade aborda
as atribuições das equipes
Red Team, Blue Team e Purple Team,
estabelecendo suas diferenças,
responsabilidades e possibilidades
de colaboração em cenários
de segurança organizacional.

A segunda atividade examina
os princípios fundamentais
da forense computacional,
suas etapas operacionais,
a importância da cadeia
de custódia e as diferenças
entre investigações corporativas
e procedimentos de natureza judicial.

A terceira atividade apresenta
as modalidades de instalação
do Kali Linux, os requisitos
computacionais e os procedimentos
necessários à preparação inicial
de uma máquina virtual
destinada a atividades forenses.

A quarta atividade contempla
a instalação de ferramentas
especializadas, a configuração
de controles de segurança,
a organização de diretórios
e o desenvolvimento de um
script Bash para padronização
das configurações pós-instalação.

A abordagem metodológica combina
análise conceitual, comparação
técnica, documentação de comandos
e elaboração de procedimentos
reproduzíveis para um ambiente
laboratorial de referência.

Os procedimentos foram estruturados
com base em boas práticas
de segurança da informação,
preservação de evidências digitais
e administração de sistemas Linux.

Dessa forma, o trabalho busca
demonstrar que a investigação
forense digital não depende
exclusivamente da utilização
de ferramentas especializadas,
mas de uma combinação de
conhecimento técnico,
procedimentos documentados,
controles de integridade
e responsabilidade na
manipulação das evidências.

% ============================================================
% ATIVIDADE 1 — RED, BLUE E PURPLE TEAM
% ============================================================

## Red, Blue e Purple Team

% ============================================================
% RED TEAM
% ============================================================

### red\_team.txt

#### Definição e objetivos

O Red Team corresponde à equipe responsável pela execução
de operações ofensivas controladas, desenvolvidas com o
propósito de avaliar a eficácia dos controles de segurança
implementados em uma organização.

Diferentemente de uma avaliação convencional de
vulnerabilidades, uma operação de Red Team procura
reproduzir comportamentos, técnicas e procedimentos
associados a agentes de ameaça reais.

Essas operações são orientadas por objetivos previamente
estabelecidos e executadas dentro de regras de engajamento
formalmente autorizadas.

Entre seus principais objetivos, destacam-se:

    
- Identificar vulnerabilidades técnicas e
    organizacionais passíveis de exploração.

    
- Avaliar a resistência de sistemas, aplicações,
    redes e mecanismos de autenticação.

    
- Simular técnicas utilizadas por adversários
    para comprometer ativos organizacionais.

    
- Verificar a eficácia dos mecanismos de
    detecção e resposta da organização.

    
- Identificar possíveis caminhos de ataque
    que permitam movimentação lateral ou
    escalonamento de privilégios.

    
- Avaliar os impactos potenciais de
    comprometimentos sobre a confidencialidade,
    integridade e disponibilidade das informações.

    
- Produzir recomendações técnicas destinadas
    à redução dos riscos identificados.

#### Responsabilidades operacionais

As atividades de Red Team devem observar critérios
rigorosos de autorização, delimitação de escopo,
controle de impacto e documentação.

O processo operacional pode ser dividido nas
seguintes etapas:

    
- **Planejamento e definição do escopo:**

    Estabelecimento dos objetivos da operação,
    identificação dos ativos autorizados, definição
    das restrições técnicas e formalização das
    regras de engajamento.

    
- **Reconhecimento:**

    Levantamento de informações sobre os ativos,
    serviços, tecnologias e possíveis superfícies
    de ataque existentes no ambiente autorizado.

    
- **Enumeração e identificação
    de vulnerabilidades:**

    Análise dos serviços identificados e
    investigação de configurações inseguras,
    componentes desatualizados e possíveis
    falhas de implementação.

    
- **Validação controlada:**

    Verificação técnica da possibilidade de
    exploração das vulnerabilidades identificadas,
    respeitando os limites previamente autorizados.

    
- **Simulação de ações adversárias:**

    Reprodução de comportamentos associados
    a ameaças reais, incluindo tentativas
    controladas de obtenção de acesso,
    escalonamento de privilégios e movimentação
    lateral, quando expressamente autorizadas.

    
- **Avaliação de impacto:**

    Identificação das consequências potenciais
    decorrentes da exploração das fragilidades,
    evitando alterações desnecessárias nos ativos.

    
- **Documentação e comunicação:**

    Elaboração de relatório contendo metodologia,
    evidências, vulnerabilidades identificadas,
    impactos e recomendações de mitigação.

#### Ferramentas utilizadas

A seleção das ferramentas depende dos objetivos,
das características do ambiente e das restrições
estabelecidas nas regras de engajamento.

table[H]
\centering
\small
Ferramentas utilizadas em operações de Red Team
tab:red_tools
tabularx\textwidth|l|X|
\hline
**Ferramenta** & **Finalidade** 

\hline

Nmap &
Descoberta de hosts, enumeração de portas
e identificação de serviços de rede. 

\hline

Metasploit Framework &
Validação controlada de vulnerabilidades
e simulação de técnicas de exploração. 

\hline

Burp Suite &
Interceptação, inspeção e avaliação
de segurança de aplicações web. 

\hline

Wireshark &
Captura e análise de tráfego de rede
durante avaliações autorizadas. 

\hline

BloodHound &
Análise de relacionamentos de permissões
e possíveis caminhos de ataque em
ambientes Active Directory. 

\hline

MITRE ATT\&CK &
Base de conhecimento utilizada para
classificar técnicas e procedimentos
associados a comportamentos adversários. 

\hline

tabularx
table

#### Entregáveis

Os principais produtos técnicos de uma operação
de Red Team incluem:

    
- Relatório executivo de riscos.
    
- Relatório técnico de vulnerabilidades.
    
- Evidências de exploração controlada.
    
- Descrição dos caminhos de ataque identificados.
    
- Mapeamento das técnicas simuladas.
    
- Recomendações de mitigação.
    
- Registro das limitações e restrições do teste.

#### Indicadores de desempenho

A eficácia de uma operação de Red Team pode ser
avaliada por indicadores como:

    
- Percentual de objetivos autorizados alcançados.
    
- Quantidade de caminhos de ataque validados.
    
- Criticidade dos riscos demonstrados.
    
- Capacidade dos controles defensivos de
    detectar as ações simuladas.
    
- Tempo necessário para atingir os
    objetivos estabelecidos.
    
- Quantidade de recomendações posteriormente
    validadas pela equipe defensiva.

Ressalta-se que a quantidade de vulnerabilidades
exploradas não constitui, isoladamente, uma medida
adequada de sucesso.

A qualidade das evidências, a relevância dos riscos
demonstrados e a contribuição para o fortalecimento
da segurança organizacional representam critérios
mais significativos.

% ============================================================
% BLUE TEAM
% ============================================================

### blue\_team.txt

#### Definição e objetivos

O Blue Team corresponde à equipe responsável pela
proteção dos ativos digitais e pela manutenção
da capacidade defensiva da organização.

Sua atuação compreende atividades preventivas,
detectivas, investigativas, corretivas e de recuperação.

Enquanto o Red Team procura demonstrar como um
ambiente pode ser comprometido, o Blue Team
desenvolve mecanismos para impedir, identificar,
conter e remediar comportamentos maliciosos.

Seus principais objetivos incluem:

    
- Preservar a confidencialidade,
    integridade e disponibilidade das informações.

    
- Monitorar continuamente eventos
    de segurança em sistemas e redes.

    
- Identificar comportamentos suspeitos
    e possíveis indicadores de comprometimento.

    
- Responder a incidentes de forma
    coordenada e documentada.

    
- Reduzir o tempo entre a ocorrência,
    detecção e contenção de ameaças.

    
- Preservar evidências digitais relevantes
    para investigações posteriores.

    
- Implementar controles preventivos
    e medidas de fortalecimento de segurança.

    
- Apoiar a continuidade operacional
    e a recuperação dos serviços afetados.

#### Responsabilidades operacionais

As responsabilidades do Blue Team abrangem
diferentes fases do ciclo de defesa cibernética.

    
- **Prevenção:**

    Implementação de políticas de segurança,
    gerenciamento de atualizações,
    endurecimento de sistemas e aplicação
    do princípio do menor privilégio.

    
- **Monitoramento:**

    Acompanhamento contínuo de eventos
    provenientes de endpoints, servidores,
    dispositivos de rede e aplicações.

    
- **Detecção:**

    Identificação de comportamentos anômalos,
    tentativas de acesso indevido e possíveis
    indicadores de comprometimento.

    
- **Triagem:**

    Classificação e priorização dos alertas,
    considerando criticidade, contexto
    operacional e possíveis impactos.

    
- **Investigação:**

    Correlação de registros, análise
    de artefatos digitais e reconstrução
    cronológica dos eventos associados
    ao incidente.

    
- **Contenção:**

    Aplicação de medidas destinadas a
    limitar a propagação da ameaça,
    preservando evidências sempre que possível.

    
- **Erradicação e recuperação:**

    Eliminação das causas identificadas,
    restauração dos serviços e validação
    das condições de segurança.

    
- **Lições aprendidas:**

    Revisão dos controles existentes
    e implementação de melhorias
    para reduzir a probabilidade
    de recorrência.

#### Ferramentas utilizadas

table[H]
\centering
\small
Ferramentas utilizadas em operações de Blue Team
tab:blue_tools
tabularx\textwidth|l|X|
\hline
**Ferramenta** & **Finalidade** 

\hline

Wazuh &
Monitoramento de endpoints, correlação
de eventos e identificação de ameaças. 

\hline

Splunk &
Centralização, consulta e correlação
de registros de segurança. 

\hline

Suricata &
Detecção e prevenção de intrusões
por meio da inspeção do tráfego. 

\hline

Zeek &
Análise de protocolos e geração
de registros detalhados de rede. 

\hline

Wireshark &
Inspeção de pacotes e investigação
de comportamentos de rede. 

\hline

Velociraptor &
Coleta remota de artefatos e suporte
a investigações forenses em endpoints. 

\hline

Autopsy &
Exame forense de imagens de disco,
arquivos e artefatos digitais. 

\hline

Volatility 3 &
Análise forense de imagens de memória
e identificação de artefatos voláteis. 

\hline

tabularx
table

#### Integração com a forense computacional

A forense computacional constitui uma competência
especialmente relevante para o Blue Team.

Durante uma investigação, a equipe pode necessitar
de informações provenientes de diferentes fontes,
incluindo:

    
- Registros de autenticação.
    
- Logs de sistemas operacionais.
    
- Eventos de soluções EDR.
    
- Capturas de tráfego de rede.
    
- Imagens forenses de armazenamento.
    
- Aquisições de memória RAM.
    
- Artefatos de execução de processos.
    
- Registros de alterações em arquivos.

A coleta desses elementos deve observar procedimentos
que preservem sua integridade, rastreabilidade
e possibilidade de verificação independente.

A equipe deve registrar os procedimentos executados,
as ferramentas utilizadas, os horários relevantes
e os responsáveis pelo tratamento das evidências.

#### Entregáveis

Entre os principais entregáveis do Blue Team,
destacam-se:

    
- Relatórios de incidentes de segurança.
    
- Registros de alertas investigados.
    
- Indicadores de comprometimento identificados.
    
- Linhas do tempo dos incidentes.
    
- Relatórios de análise forense.
    
- Regras de detecção e correlação.
    
- Planos de contenção e recuperação.
    
- Recomendações de melhoria dos controles.

#### Indicadores de desempenho

A eficiência das atividades defensivas pode
ser avaliada por indicadores operacionais.

table[H]
\centering
\small
Indicadores de desempenho do Blue Team
tab:blue_metricas
tabularx\textwidth|l|X|
\hline
**Indicador** & **Descrição** 

\hline

MTTD &
Tempo médio necessário para detectar
um incidente ou comportamento malicioso. 

\hline

MTTR &
Tempo médio de resposta ou recuperação,
conforme a definição adotada pela organização. 

\hline

Taxa de detecção &
Proporção de atividades maliciosas
identificadas entre as atividades
efetivamente avaliadas. 

\hline

Falsos positivos &
Proporção de alertas classificados
incorretamente como ameaças. 

\hline

Cobertura de detecção &
Percentual de técnicas ou cenários
priorizados que possuem mecanismos
de detecção implementados. 

\hline

Tempo de contenção &
Intervalo entre a identificação
do incidente e a aplicação
das medidas de contenção. 

\hline

tabularx
table

A análise conjunta desses indicadores permite
identificar limitações operacionais, ajustar
procedimentos e orientar investimentos
em mecanismos defensivos.

% ============================================================
% PURPLE TEAM
% ============================================================

### purple\_team.txt

#### Definição e modelo colaborativo

O Purple Team representa uma abordagem de colaboração
estruturada entre as capacidades ofensivas e defensivas
de uma organização.

Seu propósito consiste em transformar as informações
obtidas durante simulações de ataques em melhorias
concretas dos mecanismos de prevenção, detecção
e resposta.

O Purple Team não precisa constituir necessariamente
uma terceira equipe organizacional independente.

Sua implementação pode ocorrer por meio de
profissionais dedicados, reuniões técnicas,
exercícios conjuntos ou processos permanentes
de colaboração entre Red Team e Blue Team.

A principal característica dessa abordagem
é a existência de ciclos sistemáticos de
validação, compartilhamento de conhecimento
e aperfeiçoamento dos controles de segurança.

#### Objetivos

Entre os principais objetivos da abordagem
Purple Team, destacam-se:

    
- Integrar as atividades ofensivas
    e defensivas em exercícios coordenados.

    
- Validar a capacidade de detecção
    das técnicas utilizadas pelos adversários.

    
- Identificar lacunas de visibilidade
    e monitoramento.

    
- Aprimorar regras de detecção
    e procedimentos de resposta.

    
- Reduzir o intervalo entre a
    identificação de uma falha e sua correção.

    
- Promover transferência de conhecimento
    entre especialistas ofensivos e defensivos.

    
- Avaliar continuamente a eficácia
    das melhorias implementadas.

#### Modelo operacional

O funcionamento de um exercício Purple Team
pode ser organizado em seis fases.

    
- **Seleção do cenário:**

    Definição de uma ameaça ou técnica
    relevante para o ambiente organizacional.

    
- **Planejamento conjunto:**

    Estabelecimento dos objetivos, ativos,
    fontes de telemetria, critérios de
    sucesso e procedimentos de segurança.

    
- **Execução controlada:**

    Reprodução da técnica selecionada
    pelo Red Team em ambiente autorizado.

    
- **Observação defensiva:**

    Verificação dos registros e alertas
    produzidos pelos mecanismos monitorados
    pelo Blue Team.

    
- **Aprimoramento:**

    Ajuste de regras, fontes de dados,
    configurações e procedimentos
    identificados como insuficientes.

    
- **Reexecução e validação:**

    Repetição do cenário para verificar
    se as melhorias produziram os
    resultados esperados.

#### Ferramentas utilizadas

table[H]
\centering
\small
Ferramentas aplicáveis ao Purple Team
tab:purple_tools
tabularx\textwidth|l|X|
\hline
**Ferramenta** & **Finalidade** 

\hline

MITRE ATT\&CK &
Mapeamento e classificação das técnicas
utilizadas nos exercícios. 

\hline

MITRE Caldera &
Automação e orquestração de exercícios
de emulação de adversários. 

\hline

Atomic Red Team &
Execução de testes controlados
associados a técnicas adversárias. 

\hline

Wazuh &
Monitoramento e validação
dos eventos produzidos pelos testes. 

\hline

Splunk &
Correlação de eventos e validação
das regras de detecção. 

\hline

Sigma &
Definição de regras de detecção
em formato genérico e reutilizável. 

\hline

tabularx
table

#### Exemplo de colaboração

Considera-se um exercício no qual o Red Team
realiza tentativas controladas de autenticação
com credenciais inválidas contra um serviço
de laboratório.

Durante a execução, o Blue Team acompanha
os registros de autenticação e verifica
a existência de alertas correspondentes.

Caso as tentativas sejam registradas,
mas não produzam alertas, identifica-se
uma lacuna na capacidade de detecção.

O Purple Team coordena a análise dos eventos,
auxilia na definição de critérios de correlação
e promove a implementação de uma regra
destinada a identificar o comportamento.

Posteriormente, o Red Team reproduz o cenário
sob as mesmas condições, permitindo verificar
se a nova regra identifica corretamente
a atividade simulada.

Esse procedimento demonstra como uma
fragilidade defensiva pode ser convertida
em uma melhoria verificável.

#### Entregáveis

Os principais entregáveis do Purple Team incluem:

    
- Matriz de cobertura de técnicas adversárias.
    
- Relatórios de exercícios colaborativos.
    
- Registro de lacunas de detecção.
    
- Regras de detecção criadas ou ajustadas.
    
- Evidências dos testes de validação.
    
- Indicadores comparativos antes e depois
    das melhorias.
    
- Plano de aperfeiçoamento contínuo.

#### Métricas de sucesso

A eficácia do Purple Team pode ser mensurada
por meio de:

    
- Percentual de técnicas simuladas
    corretamente detectadas.

    
- Evolução da cobertura de detecção.

    
- Redução do tempo médio de detecção.

    
- Quantidade de lacunas defensivas corrigidas.

    
- Percentual de correções validadas
    por novos exercícios.

    
- Redução de falsos positivos
    sem perda relevante de sensibilidade.

    
- Tempo necessário para implementar
    melhorias identificadas durante os exercícios.

A principal medida de sucesso consiste
na melhoria demonstrável da capacidade
defensiva, e não apenas na quantidade
de exercícios executados.

% ============================================================
% COMPARATIVO ENTRE AS EQUIPES
% ============================================================

### comparativo\_times.md

#### Análise comparativa

As equipes Red Team, Blue Team e Purple Team
apresentam características distintas quanto
à abordagem operacional, às ferramentas
empregadas e aos resultados esperados.

A Tabela tab:comparativo_times
apresenta uma comparação estruturada
entre essas três abordagens.

table[H]
\centering
\scriptsize
Comparativo entre Red Team, Blue Team e Purple Team
tab:comparativo_times

tabularx\textwidth|p2.1cm|X|X|X|
\hline

**Critério** &
**Red Team** &
**Blue Team** &
**Purple Team** 

\hline

Objetivo principal &
Simular ataques e identificar caminhos de comprometimento. &
Prevenir, detectar, investigar e responder a ameaças. &
Integrar testes ofensivos e defesa para aprimorar controles. 

\hline

Abordagem &
Ofensiva e orientada por objetivos. &
Defensiva e orientada por riscos. &
Colaborativa e orientada por melhorias. 

\hline

Ferramentas &
Nmap, Metasploit, Burp Suite e BloodHound. &
Wazuh, Splunk, Suricata, Zeek e Autopsy. &
MITRE Caldera, Atomic Red Team, Sigma e SIEM. 

\hline

Entregáveis &
Relatórios de ataques simulados, evidências e recomendações. &
Relatórios de incidentes, indicadores e regras de detecção. &
Matrizes de cobertura, validações e planos de melhoria. 

\hline

Métricas de sucesso &
Objetivos alcançados, riscos demonstrados e caminhos validados. &
MTTD, MTTR, taxa de detecção e tempo de contenção. &
Cobertura de técnicas, melhorias validadas e redução de lacunas. 

\hline

Atuação típica &
Exercícios ofensivos previamente autorizados. &
Monitoramento e operações contínuas de segurança. &
Exercícios conjuntos e validação contínua dos controles. 

\hline

tabularx
table

#### Diferenças fundamentais

A principal diferença entre as três abordagens
encontra-se na perspectiva adotada durante
a avaliação dos mecanismos de segurança.

O Red Team procura compreender como um adversário
poderia atingir objetivos maliciosos dentro
de um ambiente específico.

O Blue Team concentra seus esforços na
identificação e interrupção dessas ações,
além da preservação dos ativos afetados.

O Purple Team utiliza os resultados de ambas
as perspectivas para aprimorar continuamente
os controles organizacionais.

Dessa forma, as três abordagens não devem
ser compreendidas como estruturas concorrentes,
mas como capacidades complementares.

#### Relação com a forense computacional

A investigação forense apresenta aplicações
em todas as abordagens analisadas.

No Red Team, conhecimentos forenses permitem
compreender quais vestígios digitais podem
ser produzidos durante a execução das
técnicas simuladas.

No Blue Team, a forense computacional
possibilita examinar evidências, reconstruir
eventos e investigar possíveis comprometimentos.

No Purple Team, os artefatos forenses
contribuem para verificar a visibilidade
dos mecanismos defensivos e a qualidade
dos registros disponíveis para investigação.

Consequentemente, a forense computacional
representa uma competência transversal
que contribui para o desenvolvimento
de operações de segurança mais eficazes.

% ============================================================
% SIMULAÇÃO DE INCIDENTE
% ============================================================

### simulacao\_incidente.txt

#### Descrição do cenário

Para demonstrar a atuação coordenada
das três equipes, considera-se uma
simulação hipotética de incidente
em uma rede corporativa de laboratório.

O ambiente contém um servidor Linux
responsável por disponibilizar um serviço
web interno, uma estação de trabalho
utilizada por um usuário comum e
um servidor de monitoramento de segurança.

O objetivo do exercício consiste em
avaliar a capacidade de identificar
tentativas de autenticação indevida
contra o serviço SSH do servidor Linux.

A simulação é planejada para ocorrer
exclusivamente em máquinas autorizadas,
sem conexão com sistemas produtivos.

#### Arquitetura do laboratório

A infraestrutura hipotética é composta
pelos seguintes elementos:

table[H]
\centering
\small
Componentes do ambiente de simulação
tab:lab_simulacao

tabularx\textwidth|l|l|X|
\hline

**Ativo** &
**Endereço IP** &
**Função** 

\hline

Kali Linux &
192.168.56.10 &
Estação de simulação ofensiva. 

\hline

Servidor Linux &
192.168.56.20 &
Servidor de laboratório com SSH habilitado. 

\hline

Servidor Wazuh &
192.168.56.30 &
Centralização de logs e monitoramento. 

\hline

Estação de análise &
192.168.56.40 &
Investigação e validação dos resultados. 

\hline

tabularx
table

Os endereços apresentados são ilustrativos
e pertencem a uma faixa privada de endereçamento.

O exercício pressupõe conectividade restrita
entre as máquinas virtuais e autorização
para a realização dos testes.

#### Fase 1 — Planejamento

Inicialmente, o Purple Team estabelece
os objetivos e critérios de avaliação.

São definidos:

    
- O servidor autorizado para os testes.
    
- A janela de execução do exercício.
    
- A quantidade máxima de tentativas.
    
- As fontes de registros disponíveis.
    
- Os indicadores utilizados na avaliação.
    
- Os procedimentos de interrupção.
    
- As responsabilidades de cada equipe.

O Red Team recebe autorização para realizar
tentativas limitadas de autenticação
utilizando credenciais fictícias.

O Blue Team é responsável por acompanhar
os eventos produzidos no servidor
e verificar sua identificação
pelos mecanismos defensivos.

O Purple Team supervisiona o processo,
documenta os resultados e coordena
as ações de melhoria.

#### Fase 2 — Execução do Red Team

O Red Team inicia o reconhecimento
do servidor autorizado utilizando
a ferramenta Nmap.

O comando empregado no cenário é:

```bash
nmap -sV -p 22 192.168.56.20
```
O parâmetro -sV solicita a
identificação da versão do serviço,
enquanto -p 22 restringe
a verificação à porta TCP 22.

Após a confirmação da disponibilidade
do serviço SSH, são realizadas tentativas
controladas de autenticação com um
usuário fictício.

Um exemplo de comando é:

```bash
ssh usuario_teste@192.168.56.20
```
O exercício prevê a utilização de
uma senha deliberadamente incorreta,
com número limitado de tentativas.

O propósito não consiste em obter
acesso indevido, mas produzir eventos
de autenticação que possam ser
identificados e analisados
pela equipe defensiva.

#### Fase 3 — Monitoramento do Blue Team

Durante a execução do exercício,
o Blue Team acompanha os registros
de autenticação do servidor Linux.

Em sistemas Debian e derivados,
esses registros podem ser encontrados
no arquivo:

```bash
/var/log/auth.log
```
A equipe pode acompanhar os eventos
em tempo real utilizando:

```bash
sudo tail -f /var/log/auth.log
```
Também pode consultar registros
disponibilizados pelo serviço systemd:

```bash
sudo journalctl -u ssh
```
A disponibilidade e o conteúdo
dos registros dependem da distribuição,
da configuração do serviço SSH
e do mecanismo de logging utilizado.

Os eventos de autenticação são
encaminhados ao servidor Wazuh,
quando o agente e as regras
correspondentes estão configurados.

O Blue Team verifica:

    
- Origem das conexões.
    
- Horários das tentativas.
    
- Contas utilizadas.
    
- Resultado das autenticações.
    
- Quantidade de tentativas registradas.
    
- Existência de alertas de segurança.
    
- Correspondência entre logs
    locais e eventos centralizados.

#### Fase 4 — Análise forense

Após a execução das tentativas,
o Blue Team realiza a análise
dos registros produzidos.

A investigação busca estabelecer
uma sequência cronológica dos eventos
e verificar se as informações disponíveis
permitem reconstruir o comportamento
observado.

A análise considera os seguintes elementos:

    
- Identificação do endereço IP
    associado às tentativas.

    
- Verificação dos horários
    registrados pelo sistema.

    
- Identificação da conta utilizada.

    
- Confirmação do resultado
    das autenticações.

    
- Correlação entre eventos
    locais e registros do SIEM.

    
- Verificação da integridade
    das evidências coletadas.

Quando houver exportação de arquivos
de evidência, a equipe deverá calcular
seus respectivos hashes criptográficos.

Um exemplo de procedimento consiste em:

```bash
sha256sum evidencia_auth.log
```
O resultado obtido deverá ser registrado
juntamente com a identificação do arquivo,
o horário da coleta, a ferramenta utilizada
e o responsável pelo procedimento.

O cálculo do hash permite verificar
posteriormente se o conteúdo do arquivo
permaneceu inalterado.

Entretanto, o hash isoladamente não
comprova a origem, a autenticidade
ou a cadeia de custódia da evidência.

#### Fase 5 — Atuação do Purple Team

Após a conclusão da simulação,
o Purple Team reúne as informações
produzidas pelas equipes ofensiva
e defensiva.

A análise conjunta busca responder:

    
- As tentativas foram registradas
    corretamente pelo servidor?

    
- Os eventos foram encaminhados
    ao sistema de monitoramento?

    
- Os mecanismos defensivos
    produziram alertas adequados?

    
- Os alertas apresentaram
    informações suficientes para investigação?

    
- Houve atrasos entre a ocorrência
    e a identificação dos eventos?

    
- Existem oportunidades
    de aprimoramento das regras de detecção?

Caso sejam identificadas lacunas,
o Purple Team coordena ajustes
nas configurações de monitoramento.

Essas melhorias podem incluir:

    
- Revisão das regras de correlação.
    
- Ajuste dos limiares de alerta.
    
- Ampliação da coleta de logs.
    
- Normalização dos horários.
    
- Aprimoramento da classificação
    de eventos.
    
- Revisão dos procedimentos
    de resposta.

Após a implementação das correções,
o cenário deverá ser executado novamente
para verificar a eficácia das alterações.

#### Fase 6 — Avaliação dos resultados

A avaliação final considera
a capacidade de detecção,
a qualidade das evidências
e a eficiência da colaboração.

A Tabela tab:resultados_simulacao
apresenta os critérios propostos.

table[H]
\centering
\small
Critérios de avaliação da simulação
tab:resultados_simulacao

tabularx\textwidth|l|X|l|
\hline

**Critério** &
**Condição de sucesso** &
**Responsável** 

\hline

Execução controlada &
Tentativas realizadas dentro
do escopo autorizado. &
Red Team 

\hline

Registro de eventos &
Tentativas presentes nos
logs do servidor. &
Blue Team 

\hline

Detecção &
Alertas produzidos conforme
os critérios estabelecidos. &
Blue Team 

\hline

Preservação &
Evidências documentadas
e verificáveis. &
Blue Team 

\hline

Correlação &
Eventos relacionados corretamente
entre as diferentes fontes. &
Purple Team 

\hline

Validação &
Melhorias verificadas por
meio de novos testes. &
Purple Team 

\hline

tabularx
table

#### Resultados esperados

Considerando o caráter hipotético
do cenário, não são apresentados
resultados experimentais como
se já tivessem sido obtidos.

Espera-se que a execução controlada
produza registros de autenticação
que permitam ao Blue Team identificar
a origem, o horário e o resultado
das tentativas realizadas.

Também se espera que o Purple Team
consiga verificar a cobertura dos
mecanismos de detecção e identificar
eventuais oportunidades de melhoria.

Os resultados efetivos deverão ser
registrados somente após a realização
do exercício e a validação
das evidências coletadas.

#### Conclusão da simulação

O cenário proposto demonstra
a complementaridade das funções
desempenhadas pelas três equipes.

O Red Team reproduz uma atividade
potencialmente suspeita em condições
controladas e previamente autorizadas.

O Blue Team monitora os eventos,
investiga os registros produzidos
e avalia a capacidade de detecção
do ambiente.

O Purple Team coordena a análise
conjunta dos resultados e promove
a validação das melhorias implementadas.

A integração dessas capacidades
permite transformar exercícios
de segurança em oportunidades
de aperfeiçoamento técnico,
operacional e investigativo.

% ============================================================
% FLAG DA ATIVIDADE 1
% ============================================================

### flag\_atividade1.txt

A atividade estabelece a seguinte frase
como marcador de conclusão:

center

minipage0.85\textwidth
\centering
**Red Blue e Purple Team diferenciados**
minipage

center

% ============================================================
% ATIVIDADE 2 — PRINCÍPIOS DA FORENSE COMPUTACIONAL
% ============================================================

 

## Princípios da Forense Computacional

### Introdução

A forense computacional, também denominada computação
forense ou análise forense digital, constitui uma área
especializada da segurança da informação responsável
pela identificação, preservação, aquisição, exame,
análise e apresentação de evidências digitais
relacionadas a eventos de interesse investigativo.

Seu propósito consiste em reconstruir acontecimentos,
identificar possíveis atividades indevidas, determinar
a extensão de incidentes e produzir resultados
tecnicamente fundamentados que possam subsidiar
decisões administrativas, corporativas ou judiciais.

Diferentemente das atividades convencionais de
monitoramento de segurança, a investigação forense
exige procedimentos rigorosos destinados a assegurar
a integridade, autenticidade, rastreabilidade e
confiabilidade das informações examinadas.

As evidências digitais apresentam características
particulares que tornam sua manipulação especialmente
sensível. Informações armazenadas em dispositivos
eletrônicos podem ser modificadas por operações
aparentemente simples, como inicialização de sistemas,
montagem de sistemas de arquivos, execução de
aplicações ou alterações nos metadados.

Além disso, determinadas informações possuem
natureza volátil, podendo desaparecer quando
um equipamento é desligado ou quando processos
são encerrados.

Nesse contexto, a aplicação de metodologias
forenses adequadas torna-se indispensável
para evitar a contaminação das evidências
e permitir a verificação independente
dos resultados obtidos.

A presente atividade examina os princípios
fundamentais da forense computacional,
as etapas de uma investigação digital,
os procedimentos de manutenção da cadeia
de custódia e as diferenças existentes
entre investigações corporativas e judiciais.

% ============================================================
% PRINCÍPIOS FUNDAMENTAIS
% ============================================================

### principios\_forense.txt

#### Fundamentos da forense computacional

A confiabilidade de uma investigação forense
depende da aplicação de princípios técnicos
e metodológicos capazes de assegurar que
as evidências digitais sejam tratadas
de maneira controlada, documentada
e verificável.

Entre os princípios fundamentais,
destacam-se:

    
- Integridade das evidências.
    
- Cadeia de custódia.
    
- Reprodutibilidade dos procedimentos.
    
- Não repúdio.

Esses princípios apresentam relações
de complementaridade e devem ser
considerados durante todo o ciclo
de vida da investigação.

#### 1. Integridade das evidências

O princípio da integridade estabelece
que o conteúdo de uma evidência digital
deve ser preservado contra alterações
não autorizadas, acidentais ou
intencionais.

Durante uma investigação, qualquer
modificação no conteúdo original
pode comprometer a confiabilidade
das conclusões obtidas.

Por esse motivo, recomenda-se que
as análises sejam realizadas sobre
cópias forenses verificadas,
preservando-se a evidência original
sempre que tecnicamente possível.

Entre os mecanismos utilizados
para proteção da integridade,
destacam-se:

    
- Utilização de bloqueadores
    de escrita (*write blockers*).

    
- Aquisição de imagens forenses
    dos dispositivos de armazenamento.

    
- Cálculo de hashes criptográficos.

    
- Controle de acesso aos
    repositórios de evidências.

    
- Registro de todas as operações
    realizadas sobre os materiais coletados.

    
- Armazenamento seguro dos
    dispositivos e arquivos adquiridos.

#### Verificação por funções hash

Uma função hash criptográfica transforma
uma sequência de dados de tamanho arbitrário
em um resumo de tamanho fixo.

No contexto forense, esse resumo funciona
como um identificador matemático do conteúdo
analisado, permitindo verificar se ocorreram
alterações entre duas medições.

Uma função hash pode ser representada por:

equation
H : \0,1\^* \rightarrow \0,1\^n
equation

Em que:

    
- $H$ representa a função hash.
    
- $\0,1\^*$ representa o conjunto
    de sequências binárias de tamanho arbitrário.
    
- $n$ representa o tamanho do resumo
    criptográfico produzido.

Para a função SHA-256, o valor de $n$
corresponde a 256 bits.

Em uma aquisição forense, a comparação
entre os hashes da origem e da cópia
pode ser representada por:

equation
H(E_origem) =
H(E_copia)
equation

A igualdade entre os valores calculados
fornece forte evidência de que os conteúdos
comparados são idênticos, considerando
as propriedades criptográficas da função.

Entretanto, a correspondência dos hashes
não comprova isoladamente a autenticidade
da origem, a legitimidade da coleta
ou a manutenção da cadeia de custódia.

#### Exemplo de verificação de integridade

Em um ambiente Linux, o utilitário
sha256sum permite calcular
o hash SHA-256 de uma evidência digital.

```bash
sha256sum evidencia.img
```
O resultado pode ser registrado em
um arquivo de verificação:

```bash
sha256sum evidencia.img > evidencia.sha256
```
Posteriormente, a integridade
pode ser verificada utilizando:

```bash
sha256sum -c evidencia.sha256
```
Esse procedimento permite detectar
alterações no conteúdo do arquivo
desde o cálculo do hash registrado.

O arquivo contendo o hash deve ser
preservado de maneira confiável,
pois sua alteração também poderia
comprometer a verificação.

#### 2. Cadeia de custódia

A cadeia de custódia corresponde
ao conjunto de procedimentos
utilizados para documentar
a identificação, coleta,
posse, transferência,
armazenamento, processamento
e destinação das evidências.

Seu objetivo consiste em permitir
a reconstrução do histórico
de tratamento de cada elemento
probatório, identificando
os responsáveis e as condições
de sua manipulação.

Uma cadeia de custódia adequada
deve permitir responder:

    
- Qual evidência foi coletada?
    
- Onde a evidência foi encontrada?
    
- Quando ocorreu a coleta?
    
- Quem realizou o procedimento?
    
- Qual metodologia foi utilizada?
    
- Quem teve acesso à evidência?
    
- Quando ocorreram transferências?
    
- Quais análises foram realizadas?
    
- Onde a evidência foi armazenada?

A documentação dessas informações
contribui para demonstrar
a rastreabilidade dos materiais
e a confiabilidade dos procedimentos.

#### 3. Reprodutibilidade

O princípio da reprodutibilidade
estabelece que os procedimentos
investigativos devem ser
suficientemente documentados
para permitir sua repetição
por outro profissional qualificado.

A reprodução deve utilizar,
sempre que possível, os mesmos
dados de entrada, parâmetros,
versões de ferramentas e
condições relevantes de análise.

A reprodutibilidade não significa
que todas as execuções produzirão
necessariamente resultados idênticos,
especialmente quando existem
dependências temporais ou
componentes não determinísticos.

Entretanto, as conclusões devem
ser sustentadas por procedimentos
transparentes e tecnicamente verificáveis.

Para favorecer a reprodutibilidade,
o perito deve registrar:

    
- Identificação da evidência analisada.
    
- Hash criptográfico da evidência.
    
- Ferramentas utilizadas.
    
- Versões dos programas.
    
- Comandos executados.
    
- Parâmetros empregados.
    
- Data e horário das operações.
    
- Resultados obtidos.
    
- Limitações técnicas identificadas.

#### Exemplo de procedimento reproduzível

Considera-se uma imagem forense
denominada evidencia.img.

O profissional pode registrar
os seguintes comandos:

```bash
sha256sum evidencia.img

file evidencia.img

mmls evidencia.img

fls -r evidencia.img
```
O comando sha256sum
permite verificar a integridade
do arquivo.

O comando file
identifica características
do formato dos dados.

O utilitário mmls,
integrante do Sleuth Kit,
permite examinar a estrutura
de partições de uma imagem.

O comando fls
permite examinar entradas
de arquivos, desde que
a estrutura e o deslocamento
do sistema de arquivos
sejam corretamente considerados.

Em imagens contendo múltiplas
partições, pode ser necessário
informar o deslocamento
apropriado com o parâmetro
-o.

O registro dessas informações
permite que outro analista
reproduza os procedimentos
sobre uma cópia verificada
da mesma evidência.

#### 4. Não repúdio

O princípio do não repúdio
está relacionado à existência
de mecanismos capazes de
fornecer evidências que
dificultem a contestação
fundamentada da autoria
ou da ocorrência de
determinada operação.

Na segurança da informação,
esse princípio pode envolver
assinaturas digitais,
registros de auditoria,
carimbos de tempo confiáveis
e mecanismos de autenticação.

No contexto forense,
o não repúdio deve ser
interpretado com cautela.

A existência de um registro
associado a determinada conta
não comprova automaticamente
que seu titular executou
pessoalmente a operação.

Credenciais comprometidas,
sessões compartilhadas,
falsificação de registros
e outras circunstâncias
podem comprometer
a atribuição de autoria.

Consequentemente, conclusões
sobre responsabilidade devem
considerar a correlação
de múltiplas evidências.

#### Assinaturas digitais

Assinaturas digitais baseadas
em criptografia assimétrica
podem contribuir para
verificar a integridade
e a origem de documentos.

De maneira simplificada,
o processo envolve:

    
- Cálculo de um resumo
    criptográfico do documento.

    
- Produção de uma assinatura
    utilizando a chave privada
    do responsável.

    
- Verificação da assinatura
    utilizando a chave pública
    correspondente.

    
- Validação da confiança
    associada à chave e,
    quando aplicável,
    ao certificado digital.

A validade criptográfica
de uma assinatura não elimina
a necessidade de verificar
a identidade do signatário,
a proteção da chave privada
e o contexto da operação.

#### Comparativo dos princípios

table[H]
\centering
\scriptsize
Princípios fundamentais da forense computacional
tab:principios_forense

tabularx\textwidth|p2.3cm|X|X|
\hline

**Princípio** &
**Finalidade** &
**Mecanismos de aplicação** 

\hline

Integridade &
Verificar a preservação
do conteúdo das evidências. &
Hashes, bloqueadores de escrita,
imagens forenses e controles
de armazenamento. 

\hline

Cadeia de custódia &
Documentar a trajetória
e o tratamento das evidências. &
Formulários, registros de acesso,
identificação e documentação
de transferências. 

\hline

Reprodutibilidade &
Permitir a verificação independente
dos procedimentos e resultados. &
Registro de comandos, parâmetros,
ferramentas, versões e metodologia. 

\hline

Não repúdio &
Fornecer elementos verificáveis
relacionados à autoria ou ocorrência
de operações. &
Assinaturas digitais,
registros de auditoria
e carimbos de tempo confiáveis. 

\hline

tabularx
table

% ============================================================
% ETAPAS DO PROCESSO FORENSE
% ============================================================

### etapas\_forense.txt

#### Visão geral do processo investigativo

Uma investigação forense digital deve
seguir uma metodologia estruturada,
com procedimentos adequados
à natureza das evidências
e aos objetivos estabelecidos.

Para fins desta atividade,
o processo é organizado
em seis etapas:

    
- Identificação.
    
- Preservação.
    
- Coleta.
    
- Análise.
    
- Documentação.
    
- Apresentação.

Embora apresentadas sequencialmente,
essas etapas podem ocorrer
de maneira iterativa.

A documentação e a preservação,
por exemplo, devem acompanhar
todo o processo investigativo.

#### 1. Identificação

A identificação consiste
no reconhecimento dos ativos,
sistemas, dispositivos
e fontes de informação
potencialmente relevantes
para a investigação.

Essa etapa procura estabelecer
quais elementos podem conter
vestígios relacionados
ao evento investigado.

Entre as fontes possíveis,
destacam-se:

    
- Discos rígidos e unidades SSD.
    
- Memória RAM.
    
- Servidores físicos e virtuais.
    
- Dispositivos móveis.
    
- Registros de autenticação.
    
- Logs de aplicações.
    
- Capturas de tráfego.
    
- Dispositivos de armazenamento externo.
    
- Ambientes de computação em nuvem.
    
- Sistemas de correio eletrônico.
    
- Plataformas de monitoramento.

Durante essa fase,
também devem ser identificados
os limites legais e operacionais
da investigação.

A coleta não deve ultrapassar
o escopo autorizado,
especialmente quando houver
dados pessoais ou informações
de terceiros.

#### 2. Preservação

A preservação compreende
as medidas destinadas
a impedir alterações,
perdas ou destruição
das evidências identificadas.

Essa etapa é especialmente
importante devido à volatilidade
de determinadas informações.

Em sistemas computacionais,
dados armazenados em memória
podem desaparecer após
o desligamento do equipamento.

Por outro lado,
a manutenção de um sistema
em funcionamento também pode
provocar alterações contínuas
em seus registros e arquivos.

Consequentemente,
a decisão de desligar,
isolar ou manter um equipamento
ligado deve considerar
os riscos envolvidos
e os objetivos investigativos.

#### Ordem de volatilidade

A ordem de volatilidade
constitui um critério
utilizado para priorizar
a coleta de informações
suscetíveis à perda.

Uma sequência ilustrativa
é apresentada na
Tabela tab:volatilidade.

table[H]
\centering
\small
Exemplo de priorização por volatilidade
tab:volatilidade

tabularx\textwidth|p1.1cm|X|X|
\hline

**Ordem** &
**Fonte** &
**Justificativa** 

\hline

1 &
Registradores, cache e estado
de execução. &
Informações extremamente
voláteis e de difícil aquisição. 

\hline

2 &
Memória RAM e processos ativos. &
Podem desaparecer após
desligamento ou encerramento. 

\hline

3 &
Conexões e estado de rede. &
Podem mudar rapidamente
durante a operação. 

\hline

4 &
Arquivos temporários
e dados de sessão. &
Podem ser removidos
automaticamente. 

\hline

5 &
Armazenamento persistente. &
Tende a permanecer disponível,
embora possa sofrer alterações. 

\hline

6 &
Backups e registros externos. &
Podem oferecer maior persistência,
dependendo da retenção. 

\hline

tabularx
table

Essa ordem não constitui
uma sequência obrigatória
para todos os incidentes.

A priorização efetiva
deve considerar a viabilidade
técnica, o risco de alteração,
a relevância dos dados
e as condições do ambiente.

#### 3. Coleta

A coleta corresponde
à obtenção controlada
das evidências digitais
identificadas durante
as etapas anteriores.

Os procedimentos empregados
devem minimizar alterações
nos materiais originais
e permitir a verificação
da integridade das cópias.

Entre as técnicas utilizadas,
destacam-se:

    
- Aquisição física de dispositivos.
    
- Aquisição lógica de arquivos.
    
- Criação de imagens forenses.
    
- Coleta de memória volátil.
    
- Exportação de registros.
    
- Captura de tráfego de rede.
    
- Aquisição de artefatos de aplicações.

#### Aquisição de imagem forense

Uma imagem forense pode representar
uma cópia dos dados acessíveis
de um dispositivo ou volume,
obtida por metodologia controlada.

A abrangência da aquisição
depende da técnica utilizada
e das características
do dispositivo original.

Em um ambiente Linux,
o utilitário dd
pode ser empregado
para realizar uma cópia
bruta de um dispositivo.

Exemplo ilustrativo:

```bash
sudo dd if=/dev/sdX \
of=/mnt/destino/evidencia.img \
bs=4M status=progress
```
Nesse exemplo:

    
- if identifica
    o dispositivo de origem.

    
- of identifica
    o arquivo de destino.

    
- bs=4M define
    o tamanho dos blocos
    utilizados na transferência.

    
- status=progress
    apresenta informações
    sobre o andamento.

O comando é apresentado
exclusivamente como exemplo
de aquisição em laboratório.

A execução real exige
a identificação inequívoca
do dispositivo de origem,
a validação do destino,
a prevenção de escrita
na evidência e a verificação
da integridade da aquisição.

O dispositivo não deve
estar montado em modo
de escrita durante
o procedimento.

Sempre que possível,
deve ser utilizado
um bloqueador físico
de escrita validado.

#### 4. Análise

A análise corresponde
à interpretação técnica
das evidências coletadas,
com o objetivo de identificar
fatos relevantes
e reconstruir acontecimentos.

Durante essa etapa,
o investigador pode realizar:

    
- Recuperação de arquivos excluídos.
    
- Análise de sistemas de arquivos.
    
- Investigação de metadados.
    
- Reconstrução de linhas do tempo.
    
- Correlação de registros.
    
- Análise de memória RAM.
    
- Investigação de processos.
    
- Identificação de persistência maliciosa.
    
- Exame de conexões de rede.
    
- Análise de artefatos de navegação.

As ferramentas utilizadas
devem ser adequadas
ao tipo de evidência.

table[H]
\centering
\small
Ferramentas aplicáveis à análise forense
tab:ferramentas_analise

tabularx\textwidth|l|X|
\hline

**Ferramenta** &
**Aplicação** 

\hline

Autopsy &
Exame de imagens de disco,
arquivos e artefatos digitais. 

\hline

The Sleuth Kit &
Análise de sistemas de arquivos
e estruturas de armazenamento. 

\hline

Volatility 3 &
Investigação de imagens
de memória RAM. 

\hline

Foremost &
Recuperação de arquivos
por identificação de assinaturas. 

\hline

Wireshark &
Análise de pacotes
e protocolos de rede. 

\hline

Binwalk &
Identificação de estruturas
e conteúdos incorporados
em arquivos binários. 

\hline

tabularx
table

A análise deve distinguir
fatos diretamente observados,
inferências técnicas
e hipóteses investigativas.

Essa separação reduz
o risco de conclusões
indevidamente categóricas.

#### 5. Documentação

A documentação consiste
no registro sistemático
dos procedimentos,
observações e resultados
obtidos durante a investigação.

O relatório técnico
deve permitir compreender
como as evidências
foram adquiridas,
processadas e interpretadas.

Entre os elementos
recomendados, destacam-se:

    
- Identificação do caso.
    
- Objetivo da investigação.
    
- Escopo autorizado.
    
- Descrição das evidências.
    
- Procedimentos de aquisição.
    
- Valores hash registrados.
    
- Ferramentas e versões.
    
- Comandos e parâmetros.
    
- Resultados das análises.
    
- Limitações identificadas.
    
- Conclusões técnicas.
    
- Responsáveis pelos procedimentos.

Sempre que pertinente,
devem ser incluídas
evidências visuais,
capturas de tela,
tabelas e linhas do tempo.

A documentação deve
evitar ambiguidades
e apresentar informações
suficientes para auditoria.

#### 6. Apresentação

A apresentação corresponde
à comunicação formal
dos resultados investigativos.

O formato adotado
depende do destinatário
e da finalidade do trabalho.

Em contexto corporativo,
os resultados podem ser
apresentados à equipe
de resposta a incidentes,
à administração
ou às áreas de governança.

Em contexto judicial,
os resultados podem
integrar um laudo pericial
ou outro documento técnico
submetido à apreciação
da autoridade competente.

A apresentação deve
priorizar clareza,
objetividade e precisão.

As conclusões devem
estar diretamente relacionadas
às evidências examinadas
e às limitações
da metodologia empregada.

#### Resumo das etapas

table[H]
\centering
\scriptsize
Etapas do processo de investigação forense
tab:etapas_forense

tabularx\textwidth|p2cm|X|X|
\hline

**Etapa** &
**Objetivo** &
**Resultado esperado** 

\hline

Identificação &
Localizar fontes relevantes. &
Inventário de evidências potenciais. 

\hline

Preservação &
Evitar perda ou alteração. &
Evidências protegidas. 

\hline

Coleta &
Adquirir dados de forma controlada. &
Cópias verificáveis e registros de aquisição. 

\hline

Análise &
Interpretar os vestígios digitais. &
Achados técnicos fundamentados. 

\hline

Documentação &
Registrar procedimentos e resultados. &
Histórico auditável da investigação. 

\hline

Apresentação &
Comunicar conclusões e limitações. &
Relatório ou laudo técnico. 

\hline

tabularx
table

% ============================================================
% CADEIA DE CUSTÓDIA
% ============================================================

### cadeia\_custodia.txt

#### Conceito

A cadeia de custódia representa
o conjunto de procedimentos
destinados a documentar
e preservar a rastreabilidade
de uma evidência
desde seu reconhecimento
até sua destinação final.

No contexto brasileiro,
o Código de Processo Penal,
em seu artigo 158-A,
define a cadeia de custódia
como o conjunto de procedimentos
utilizados para manter
e documentar a história
cronológica do vestígio.

Essa definição está associada
à necessidade de registrar
a posse e o manuseio
dos elementos reconhecidos
como potencialmente relevantes
para uma investigação.

Na forense digital,
a cadeia de custódia
deve considerar tanto
os dispositivos físicos
quanto os arquivos
e imagens digitais
produzidos durante
a aquisição e análise.

#### Objetivos da cadeia de custódia

A manutenção adequada
da cadeia de custódia
possui os seguintes objetivos:

    
- Garantir a rastreabilidade
    das evidências.

    
- Documentar a responsabilidade
    por sua guarda.

    
- Registrar transferências
    e procedimentos realizados.

    
- Reduzir riscos de substituição,
    contaminação ou alteração.

    
- Permitir a verificação
    dos procedimentos de coleta.

    
- Sustentar a confiabilidade
    dos resultados apresentados.

    
- Identificar eventuais
    falhas no tratamento
    dos materiais.

#### Etapas da cadeia de custódia

O artigo 158-B do Código
de Processo Penal brasileiro
descreve dez etapas
relacionadas à cadeia
de custódia dos vestígios.

Essas etapas são:

    
- Reconhecimento.
    
- Isolamento.
    
- Fixação.
    
- Coleta.
    
- Acondicionamento.
    
- Transporte.
    
- Recebimento.
    
- Processamento.
    
- Armazenamento.
    
- Descarte.

A aplicação dessas etapas
a evidências digitais
deve considerar as
particularidades técnicas
dos dispositivos e dados.

#### Reconhecimento e isolamento

O reconhecimento consiste
na identificação de um
elemento potencialmente
relevante para a investigação.

O isolamento envolve
a adoção de medidas
destinadas a evitar
interferências indevidas
sobre esse elemento.

Em uma investigação digital,
o isolamento pode incluir:

    
- Restrição de acesso físico.
    
- Controle de acesso lógico.
    
- Documentação do estado do equipamento.
    
- Avaliação de conexões de rede.
    
- Proteção contra manipulações externas.

A desconexão de um equipamento
da rede deve ser avaliada
conforme os riscos existentes,
pois pode interromper sessões,
alterar o estado operacional
ou comprometer informações voláteis.

#### Fixação e coleta

A fixação corresponde
à documentação detalhada
das características
e condições em que
a evidência foi encontrada.

Podem ser registrados:

    
- Fotografias do equipamento.
    
- Número de série.
    
- Identificação patrimonial.
    
- Estado de funcionamento.
    
- Dispositivos conectados.
    
- Horário da identificação.
    
- Usuário ou responsável pelo ativo.

Posteriormente,
a coleta deve seguir
procedimentos técnicos
compatíveis com a natureza
da evidência.

Quando houver aquisição
de armazenamento digital,
deve-se priorizar
a preservação da origem
e a criação de cópias
verificáveis.

#### Acondicionamento e transporte

Dispositivos físicos
devem ser acondicionados
em embalagens adequadas
às suas características.

O procedimento deve
considerar riscos de:

    
- Danos mecânicos.
    
- Descargas eletrostáticas.
    
- Umidade.
    
- Temperaturas inadequadas.
    
- Manipulação não autorizada.
    
- Perda de identificação.

Cada item deve possuir
identificação individual
e registro de lacração,
quando aplicável.

O transporte deve
ser documentado,
incluindo origem,
destino, responsáveis
e horários.

#### Recebimento e processamento

No recebimento,
o responsável deve
verificar as condições
do material,
sua identificação
e a documentação
de transferência.

O processamento envolve
a aplicação de técnicas
necessárias ao exame
das evidências.

Durante essa etapa,
devem ser registrados:

    
- Identificação do analista.
    
- Data e horário.
    
- Ferramentas utilizadas.
    
- Procedimentos executados.
    
- Hashes calculados.
    
- Resultados obtidos.
    
- Alterações inevitáveis
    ou limitações identificadas.

#### Armazenamento e destinação

As evidências devem
ser armazenadas
em ambiente controlado,
com mecanismos de proteção
contra acesso indevido,
alteração e perda.

No caso de evidências digitais,
podem ser utilizados:

    
- Repositórios com controle de acesso.
    
- Criptografia de armazenamento.
    
- Registros de auditoria.
    
- Cópias de segurança verificadas.
    
- Controle de versões.
    
- Políticas de retenção.

A destinação final
deve observar as normas
legais e administrativas
aplicáveis ao caso.

O descarte não deve
ocorrer exclusivamente
por conveniência operacional
quando houver obrigação
de preservação.

#### Exemplo de registro de custódia

A Tabela tab:cadeia_exemplo
apresenta um exemplo
fictício de documentação.

table[H]
\centering
\scriptsize
Exemplo ilustrativo de registro de cadeia de custódia
tab:cadeia_exemplo

tabularx\textwidth|p1.6cm|p2cm|X|p2.1cm|
\hline

**Data** &
**Responsável** &
**Procedimento** &
**Identificação** 

\hline

10/10/2026 &
Analista A &
Identificação e documentação
do dispositivo. &
EVD-001 

\hline

10/10/2026 &
Analista A &
Aquisição de imagem forense
e cálculo de hash. &
IMG-001 

\hline

11/10/2026 &
Analista B &
Recebimento e verificação
de integridade da cópia. &
IMG-001 

\hline

11/10/2026 &
Analista B &
Análise de sistema de arquivos
sobre cópia de trabalho. &
IMG-001 

\hline

12/10/2026 &
Responsável C &
Armazenamento controlado
da evidência. &
EVD-001 

\hline

tabularx
table

Os registros apresentados
são exclusivamente ilustrativos
e não correspondem
a uma investigação real.

Em uma situação efetiva,
a documentação deverá
conter informações adicionais,
incluindo horários completos,
localizações, identificadores
de lacres, hashes e assinaturas
ou confirmações dos responsáveis.

#### Modelo de identificação de evidência

Um registro de identificação
pode adotar a seguinte estrutura:

```bash
ID da evidencia: EVD-001
Tipo: Unidade de armazenamento
Origem: Estacao de laboratorio
Responsavel pela coleta: Analista A
Data da coleta: 10/10/2026
Horario: 14:30
Metodo: Aquisicao forense
Formato: RAW
Hash: SHA-256
Local de armazenamento: Cofre digital
Estado: Preservado
```
Os campos devem ser
preenchidos com informações
efetivamente verificadas
durante a investigação.

#### Riscos associados à quebra de custódia

Falhas na cadeia de custódia
podem comprometer a confiabilidade
da evidência e dificultar
a avaliação de sua autenticidade.

Entre as situações
potencialmente problemáticas,
destacam-se:

    
- Ausência de identificação individual.
    
- Transferências não documentadas.
    
- Acesso por pessoas não autorizadas.
    
- Falta de registro dos procedimentos.
    
- Armazenamento sem proteção adequada.
    
- Alterações não justificadas.
    
- Ausência de mecanismos de verificação.

A identificação de uma
irregularidade não implica
automaticamente a inutilização
de toda evidência.

As consequências devem
ser avaliadas conforme
a natureza da falha,
a possibilidade de verificação
da autenticidade e
as regras jurídicas aplicáveis.

#### Boas práticas

Para fortalecer a cadeia
de custódia, recomenda-se:

    
- Atribuir identificador
    único a cada evidência.

    
- Documentar o estado
    inicial do material.

    
- Registrar todas
    as transferências.

    
- Restringir o acesso
    a profissionais autorizados.

    
- Preservar originais
    sempre que possível.

    
- Realizar análises
    sobre cópias verificadas.

    
- Calcular e registrar
    hashes criptográficos.

    
- Manter registros
    de auditoria.

    
- Utilizar armazenamento
    seguro e controlado.

    
- Documentar exceções
    e limitações técnicas.

% ============================================================
% FORENSE CORPORATIVA E JUDICIAL
% ============================================================

### forense\_corporativo\_judicial.txt

#### Contextualização

A forense computacional
pode ser aplicada em
diferentes contextos
investigativos.

Entre os principais,
destacam-se as investigações
corporativas e judiciais.

Embora compartilhem
princípios técnicos,
essas modalidades
apresentam diferenças
quanto à finalidade,
à autoridade responsável,
ao escopo e à utilização
dos resultados.

#### Forense corporativa

A forense corporativa
corresponde à aplicação
de técnicas investigativas
em ambientes organizacionais.

Seu objetivo consiste
em esclarecer incidentes,
identificar causas,
avaliar impactos
e subsidiar medidas
administrativas ou técnicas.

Entre as situações
que podem motivar
uma investigação corporativa,
destacam-se:

    
- Incidentes envolvendo malware.
    
- Suspeitas de vazamento de dados.
    
- Acessos não autorizados.
    
- Violações de políticas internas.
    
- Comprometimento de credenciais.
    
- Fraudes envolvendo sistemas.
    
- Uso indevido de recursos tecnológicos.
    
- Investigações internas de conformidade.

#### Objetivos corporativos

Uma investigação corporativa
pode buscar:

    
- Identificar a origem
    de um incidente.

    
- Determinar os ativos afetados.

    
- Reconstruir a sequência
    dos acontecimentos.

    
- Avaliar o comprometimento
    de informações.

    
- Identificar possíveis
    falhas de controle.

    
- Subsidiar decisões
    administrativas.

    
- Apoiar a recuperação
    dos serviços.

    
- Prevenir a recorrência
    do incidente.

A investigação deve
observar a legislação
aplicável, os direitos
dos envolvidos e
as políticas institucionais.

A titularidade corporativa
de um equipamento
não autoriza automaticamente
qualquer forma de acesso
a informações pessoais.

#### Forense judicial

A forense judicial
corresponde à utilização
de métodos técnico-científicos
para examinar evidências
digitais relacionadas
a procedimentos judiciais
ou investigações formalmente
conduzidas por autoridades
competentes.

Nesse contexto,
a atividade pericial
deve observar os requisitos
processuais e as normas
aplicáveis à obtenção,
preservação, análise
e apresentação das provas.

O trabalho pode envolver:

    
- Exame de dispositivos apreendidos.
    
- Recuperação de informações digitais.
    
- Análise de registros eletrônicos.
    
- Investigação de documentos digitais.
    
- Reconstrução de eventos.
    
- Verificação de integridade.
    
- Avaliação de autenticidade.
    
- Produção de laudos periciais.

#### Responsabilidade e imparcialidade

A atuação pericial judicial
exige fundamentação técnica,
objetividade e observância
das normas processuais.

O profissional responsável
não deve adaptar suas conclusões
para favorecer determinada
hipótese ou parte interessada.

As conclusões devem decorrer
dos elementos efetivamente
examinados e dos métodos
empregados.

Quando não houver
evidências suficientes
para sustentar determinada
afirmação, essa limitação
deve ser explicitamente
registrada.

#### Comparativo entre os contextos

table[H]
\centering
\scriptsize
Comparativo entre forense corporativa e judicial
tab:forense_comparativo

tabularx\textwidth|p2.2cm|X|X|
\hline

**Critério** &
**Forense corporativa** &
**Forense judicial** 

\hline

Finalidade &
Investigar incidentes,
reduzir riscos e
subsidiar decisões internas. &
Produzir esclarecimentos
técnicos para procedimentos
investigativos ou judiciais. 

\hline

Autoridade &
Organização ou responsável
formalmente autorizado. &
Autoridade competente
e profissionais designados
conforme o procedimento. 

\hline

Escopo &
Definido pela autorização,
políticas e legislação aplicável. &
Definido pelos limites legais,
processuais e investigativos. 

\hline

Entregável &
Relatório técnico ou
relatório de incidente. &
Laudo pericial ou
documento técnico pertinente. 

\hline

Público &
Gestores, equipes de segurança,
jurídico e auditoria. &
Autoridades, magistrados,
partes e demais interessados
legitimados. 

\hline

Cadeia de custódia &
Necessária para assegurar
rastreabilidade e confiabilidade. &
Sujeita às exigências
legais e processuais aplicáveis. 

\hline

Prioridade &
Resposta, continuidade
e mitigação de riscos. &
Esclarecimento técnico
e confiabilidade probatória. 

\hline

tabularx
table

#### Diferenças na preservação de evidências

Em investigações corporativas,
pode existir necessidade
de equilibrar a preservação
de evidências com a continuidade
dos serviços organizacionais.

Por exemplo, durante
um incidente de ransomware,
a organização pode precisar
isolar sistemas afetados
para impedir a propagação
da ameaça.

Entretanto, determinadas
ações de contenção
podem alterar informações
relevantes para a investigação.

Consequentemente,
a equipe deve documentar
as decisões tomadas
e justificar eventuais
impactos sobre as evidências.

No contexto judicial,
a obtenção e o tratamento
dos vestígios devem
observar rigorosamente
as exigências legais
e processuais aplicáveis.

A documentação da cadeia
de custódia assume
especial relevância
para permitir a avaliação
da confiabilidade
do material apresentado.

#### Exemplo de investigação corporativa

Considera-se uma organização
que identifica conexões
suspeitas originadas
de uma estação de trabalho.

A equipe de segurança
inicia a investigação
com os seguintes objetivos:

    
- Identificar a estação afetada.
    
- Preservar registros relevantes.
    
- Verificar processos executados.
    
- Examinar conexões de rede.
    
- Investigar possíveis mecanismos
    de persistência.
    
- Determinar a extensão
    do comprometimento.
    
- Recomendar medidas
    de contenção e recuperação.

Os resultados são
documentados em relatório
técnico destinado
a subsidiar as decisões
da organização.

Caso sejam identificados
indícios de ilícitos,
a organização poderá
avaliar, com sua assessoria
jurídica, as providências
legais cabíveis.

#### Exemplo de investigação judicial

Considera-se uma investigação
formal envolvendo um dispositivo
de armazenamento digital
apreendido por autoridade competente.

O exame poderá envolver:

    
- Verificação da identificação
    e documentação do dispositivo.

    
- Conferência das condições
    de recebimento.

    
- Aquisição forense
    conforme metodologia adequada.

    
- Cálculo de hashes
    para verificação de integridade.

    
- Análise dos artefatos
    relacionados ao objeto da perícia.

    
- Registro dos procedimentos
    e resultados.

    
- Elaboração de laudo
    com conclusões fundamentadas.

O profissional deverá
respeitar os limites
do exame autorizado
e distinguir os fatos
observados das inferências
técnicas produzidas.

#### Aspectos legais e proteção de dados

No Brasil, investigações
digitais podem envolver
diferentes instrumentos
normativos, conforme
a natureza do caso.

Entre os instrumentos
potencialmente relevantes,
destacam-se:

    
- Código de Processo Penal,
    especialmente as disposições
    relacionadas à cadeia
    de custódia.

    
- Lei Geral de Proteção
    de Dados Pessoais
    (Lei nº 13.709/2018),
    quando aplicável
    ao tratamento realizado.

    
- Marco Civil da Internet
    (Lei nº 12.965/2014),
    especialmente em situações
    relacionadas a registros
    e serviços de Internet.

    
- Normas institucionais
    de segurança da informação
    e políticas de retenção.

    
- Regras processuais
    pertinentes à produção
    e utilização de provas.

A aplicabilidade de cada norma
depende das circunstâncias
específicas da investigação.

A existência de uma finalidade
investigativa não dispensa
a análise da legitimidade
da coleta, do acesso
e do tratamento dos dados.

#### Convergência entre os contextos

Apesar das diferenças,
as investigações corporativas
e judiciais compartilham
requisitos fundamentais.

Ambas dependem de:

    
- Procedimentos tecnicamente adequados.
    
- Preservação da integridade.
    
- Documentação das operações.
    
- Rastreabilidade das evidências.
    
- Métodos verificáveis.
    
- Interpretação fundamentada.
    
- Apresentação objetiva dos resultados.

Uma investigação corporativa
bem documentada pode produzir
materiais relevantes para
procedimentos judiciais posteriores.

Entretanto, sua utilização
como prova dependerá
da avaliação dos requisitos
legais, da forma de obtenção
e da confiabilidade
dos procedimentos empregados.

% ============================================================
% FLAG DA ATIVIDADE 2
% ============================================================

### flag\_atividade2.txt

A atividade estabelece
a seguinte frase exata
como marcador de conclusão:

center

minipage0.85\textwidth
\centering
**Princípios da forense computacional compreendidos**
minipage

center

% ============================================================
% ATIVIDADE 3 — INSTALAÇÃO DO KALI LINUX
% ============================================================

 

## Instalação do Kali Linux

### Introdução

O Kali Linux é uma distribuição GNU/Linux baseada no
Debian, desenvolvida e mantida pela Offensive Security,
destinada à execução de atividades especializadas de
segurança da informação, auditoria, testes de intrusão
e investigação forense digital.

A distribuição disponibiliza ferramentas que auxiliam
na aquisição, preservação, recuperação, processamento
e análise de evidências digitais. Entretanto, sua
utilização em investigações exige a adoção de controles
que assegurem a integridade dos dados, a rastreabilidade
dos procedimentos e a reprodutibilidade dos resultados.

Para o desenvolvimento desta atividade, adotou-se como
referência o Kali Linux 2026.3, disponibilizado
oficialmente em 26 de outubro de 2026.

A versão apresenta atualizações de componentes
do sistema, ferramentas de segurança e melhorias
na infraestrutura de distribuição. Entre os
componentes atualizados, destaca-se o kernel
Linux 7.1.5.

O ambiente proposto consiste em uma máquina virtual
executada no Oracle VirtualBox 7.2.22, com recursos
dimensionados para atividades laboratoriais de
forense computacional.

A configuração foi elaborada como uma simulação
técnica reproduzível. Os parâmetros apresentados
não representam resultados de uma instalação
efetivamente executada.

A atividade contempla a comparação entre diferentes
modalidades de instalação, a preparação do ambiente
virtualizado, os requisitos computacionais e os
procedimentos de configuração inicial.

% ============================================================
% ARQUIVO: kali_modalidades.txt
% ============================================================

### kali\_modalidades.txt

#### Modalidades de instalação e execução

O Kali Linux pode ser executado diretamente em
equipamentos físicos, em ambientes virtualizados
ou por meio de mídias externas inicializáveis.

As principais modalidades são:

    
- Instalação Bare Metal.
    
- Instalação em Máquina Virtual.
    
- Inicialização Live Boot.

A seleção da modalidade deve considerar os requisitos
de desempenho, isolamento, acesso ao hardware,
mobilidade e preservação das evidências digitais.

#### 1. Instalação Bare Metal

A instalação Bare Metal consiste na implantação
do sistema operacional diretamente no hardware
físico, sem a utilização de um hipervisor.

Nessa modalidade, o Kali Linux utiliza diretamente
os recursos computacionais disponíveis, incluindo
processador, memória RAM, armazenamento e
interfaces de comunicação.

**Vantagens:**

    
- Acesso direto aos recursos físicos.
    
- Ausência da sobrecarga de virtualização.
    
- Maior flexibilidade no acesso a periféricos.
    
- Compatibilidade com interfaces de aquisição.
    
- Possibilidade de utilização de hardware dedicado.
    
- Adequação a operações de processamento intensivo.

**Desvantagens:**

    
- Maior dependência da configuração física.
    
- Necessidade de manutenção do equipamento.
    
- Recuperação menos flexível do estado operacional.
    
- Riscos associados ao particionamento incorreto.
    
- Maior complexidade para replicar ambientes idênticos.
    
- Possibilidade de alterações em dispositivos conectados.

**Aplicações forenses:**

    
- Estações especializadas de aquisição.
    
- Análise de grandes imagens de armazenamento.
    
- Processamento intensivo de artefatos.
    
- Operações com dispositivos físicos.
    
- Utilização de bloqueadores de escrita.

A instalação diretamente no hardware não garante,
isoladamente, a preservação das evidências.
Os dispositivos examinados devem ser protegidos
contra operações de escrita não autorizadas.

#### 2. Instalação em Máquina Virtual

A virtualização consiste na execução do Kali Linux
como sistema operacional convidado em um hipervisor.

O hipervisor administra os recursos disponibilizados
à máquina virtual, permitindo a configuração de
processadores, memória, armazenamento e interfaces
de rede.

Entre as plataformas compatíveis, destacam-se:

    
- Oracle VirtualBox.
    
- VMware Workstation.
    
- VMware Fusion.
    
- QEMU/KVM.
    
- Microsoft Hyper-V.

**Vantagens:**

    
- Isolamento lógico do ambiente de análise.
    
- Facilidade de criação e restauração de snapshots.
    
- Possibilidade de reprodução das configurações.
    
- Flexibilidade na alocação de recursos.
    
- Portabilidade entre ambientes compatíveis.
    
- Configuração de redes virtuais isoladas.
    
- Adequação a atividades acadêmicas e laboratoriais.

**Desvantagens:**

    
- Dependência dos recursos do equipamento hospedeiro.
    
- Sobrecarga introduzida pela virtualização.
    
- Possíveis limitações no acesso a periféricos.
    
- Necessidade de configurar dispositivos USB.
    
- Riscos associados a pastas compartilhadas.
    
- Dependência da segurança do hipervisor.

**Aplicações forenses:**

    
- Laboratórios de investigação digital.
    
- Análise de imagens de disco.
    
- Exame de artefatos de sistemas operacionais.
    
- Análise de memória RAM.
    
- Recuperação de arquivos.
    
- Testes de ferramentas forenses.
    
- Simulações de incidentes.

A utilização de snapshots permite restaurar estados
do ambiente, mas não substitui a aquisição forense
nem a verificação criptográfica das evidências.

#### 3. Inicialização Live Boot

A modalidade Live Boot permite executar o Kali Linux
diretamente de uma mídia inicializável, como uma
unidade USB, sem exigir instalação permanente
no armazenamento interno do equipamento.

Dependendo da configuração, o sistema pode funcionar
sem persistência ou utilizar uma área específica
para armazenamento de alterações.

**Vantagens:**

    
- Dispensa instalação permanente.
    
- Facilita a utilização em diferentes equipamentos.
    
- Permite operações de campo.
    
- Possibilita acesso a sistemas de arquivos externos.
    
- Pode ser utilizado em atividades de aquisição.

**Desvantagens:**

    
- Dependência da velocidade da mídia.
    
- Possível perda de configurações sem persistência.
    
- Dependência da compatibilidade com o hardware.
    
- Riscos de montagem automática de dispositivos.
    
- Possibilidade de alterações durante a inicialização.
    
- Perda de dados voláteis ao reiniciar o equipamento.

**Aplicações forenses:**

    
- Triagem de equipamentos.
    
- Aquisição de armazenamento.
    
- Recuperação de arquivos.
    
- Diagnóstico de sistemas.
    
- Operações técnicas em campo.

A inicialização por mídia externa deve ser precedida
de avaliação técnica, especialmente quando o equipamento
ainda contém informações voláteis relevantes.

A utilização de Live Boot não garante automaticamente
que os discos internos permanecerão inalterados.

#### Comparativo das modalidades

A Tabela tab:kali_modalidades apresenta
as principais diferenças entre as modalidades.

table[H]
\centering
\scriptsize
Comparativo das modalidades de execução do Kali Linux
tab:kali_modalidades

tabularx\textwidth|p2.1cm|X|X|X|
\hline

**Critério** &
**Bare Metal** &
**Máquina Virtual** &
**Live Boot** 

\hline

Instalação &
Diretamente no hardware. &
Sobre um hipervisor. &
Por mídia inicializável. 

\hline

Desempenho &
Acesso direto aos recursos. &
Dependente do hospedeiro. &
Dependente do hardware e da mídia. 

\hline

Isolamento &
Requer controles específicos. &
Isolamento lógico configurável. &
Dependente da configuração. 

\hline

Portabilidade &
Limitada à instalação física. &
Alta entre plataformas compatíveis. &
Alta por mídia removível. 

\hline

Snapshots &
Não disponíveis como recurso nativo de VM. &
Disponíveis conforme o hipervisor. &
Não disponíveis da mesma forma. 

\hline

Acesso ao hardware &
Direto. &
Mediado pelo hipervisor. &
Direto após inicialização. 

\hline

Uso recomendado &
Estações forenses dedicadas. &
Laboratórios e análises controladas. &
Triagem e operações de campo. 

\hline

tabularx
table

#### Modalidade selecionada

Para a atividade, selecionou-se a modalidade
virtualizada, utilizando o Oracle VirtualBox.

Essa escolha permite a criação de um ambiente
padronizado, com recursos configuráveis,
possibilidade de restauração e redes isoladas.

A configuração adotada na simulação utiliza:

    
- Kali Linux 2026.3.
    
- Oracle VirtualBox 7.2.22.
    
- Arquitetura AMD64.
    
- Quatro processadores virtuais.
    
- 8 GB de memória RAM.
    
- Disco virtual com capacidade de 80 GB.

O ambiente virtualizado será utilizado como
referência para as configurações forenses
apresentadas na atividade seguinte.

% ============================================================
% ARQUIVO: kali_instalacao.txt
% ============================================================

### kali\_instalacao.txt

#### Objetivo da instalação

A instalação do Kali Linux em máquina virtual
tem como finalidade preparar uma estação
laboratorial destinada à análise de evidências
digitais, execução de ferramentas especializadas
e documentação de procedimentos investigativos.

O ambiente deve permitir:

    
- Instalação de ferramentas forenses.
    
- Análise de imagens de armazenamento.
    
- Processamento de arquivos e metadados.
    
- Execução de scripts Bash e Python.
    
- Cálculo de hashes criptográficos.
    
- Produção de relatórios técnicos.
    
- Utilização de redes virtuais isoladas.

#### Versão selecionada

A versão selecionada é o Kali Linux 2026.3,
lançado oficialmente em 26 de outubro de 2026.

A distribuição utiliza o modelo Kali Rolling,
no qual atualizações de pacotes são
disponibilizadas continuamente.

O lançamento 2026.3 inclui o kernel Linux
7.1.5 e atualizações de ferramentas,
componentes gráficos e infraestrutura
de construção das imagens oficiais.

Para a simulação, considera-se uma imagem
AMD64 preparada para o Oracle VirtualBox.

#### Obtenção da imagem oficial

A imagem oficial pode ser obtida em:

center
<https://www.kali.org/get-kali/>
center

O repositório específico do lançamento é:

center
<https://cdimage.kali.org/kali-2026.3/>
center

A imagem selecionada possui o nome:

```bash
kali-linux-2026.3-virtualbox-amd64.7z
```
O arquivo possui aproximadamente 3,6 GiB
em formato compactado.

A utilização de uma imagem oficial preparada
para VirtualBox permite importar um ambiente
previamente configurado, reduzindo a necessidade
de executar manualmente todas as etapas
do instalador tradicional.

Entretanto, a configuração final da máquina
virtual deve ser verificada antes da utilização.

#### Verificação da integridade da imagem

Antes da importação, recomenda-se verificar
a integridade do arquivo obtido.

O projeto disponibiliza arquivos contendo
resumos criptográficos SHA-256.

O arquivo correspondente pode ser consultado em:

center
<https://cdimage.kali.org/kali-2026.3/SHA256SUMS>
center

O cálculo do hash pode ser realizado por:

```bash
sha256sum kali-linux-2026.3-virtualbox-amd64.7z
```
O resultado deve ser comparado com o valor
oficial correspondente à imagem utilizada.

Para realizar a verificação utilizando
o arquivo de hashes:

```bash
sha256sum -c SHA256SUMS \
--ignore-missing
```
A verificação deve ser executada no diretório
contendo a imagem e o arquivo SHA256SUMS.

A correspondência do hash permite detectar
alterações no conteúdo obtido.

A autenticidade do arquivo de hashes deve
ser avaliada por canal confiável, sendo
recomendada a validação de sua assinatura
criptográfica quando disponível.

#### Hipervisor selecionado

Para a simulação, considera-se o Oracle
VirtualBox 7.2.22, disponibilizado em
20 de outubro de 2026.

O VirtualBox permite executar sistemas
operacionais convidados sobre diferentes
plataformas hospedeiras.

A máquina virtual será configurada com
recursos compatíveis com a execução
de ferramentas de análise forense.

#### Configuração da máquina virtual

A Tabela tab:kali_vm_config apresenta
a configuração utilizada na simulação.

table[H]
\centering
\small
Configuração simulada da máquina virtual
tab:kali_vm_config

tabularx\textwidth|p4.2cm|X|
\hline

**Componente** &
**Configuração** 

\hline

Sistema operacional &
Kali Linux 2026.3. 

\hline

Arquitetura &
AMD64 (x86\_64). 

\hline

Hipervisor &
Oracle VirtualBox 7.2.22. 

\hline

Processadores virtuais &
4 vCPUs. 

\hline

Memória RAM &
8192 MB (8 GB). 

\hline

Disco virtual &
80 GB. 

\hline

Formato do disco &
VDI. 

\hline

Controlador de armazenamento &
SATA (AHCI). 

\hline

Sistema de arquivos &
EXT4. 

\hline

Ambiente gráfico &
Xfce. 

\hline

Hostname &
kali-forense. 

\hline

Fuso horário &
America/Sao\_Paulo. 

\hline

Rede &
NAT para atualizações e rede
interna isolada para análise. 

\hline

tabularx
table

A capacidade de 80 GB corresponde
ao dimensionamento adotado na simulação.

Caso a imagem oficial importada apresente
disco virtual com capacidade inferior,
será necessário expandir o disco e,
posteriormente, ajustar a partição
e o sistema de arquivos.

A expansão deve ser realizada somente
após a criação de cópia de segurança
da máquina virtual.

#### Procedimento de instalação virtualizada

A instalação proposta utiliza a imagem
oficial pré-configurada para VirtualBox.

O procedimento é organizado nas
seguintes etapas:

    
- **Obtenção da imagem:**

    O arquivo oficial do Kali Linux 2026.3
    deve ser obtido no repositório
    de imagens da distribuição.

    
- **Verificação de integridade:**

    O hash SHA-256 deve ser calculado
    e comparado com o valor oficial.

    
- **Extração do arquivo:**

    O pacote 7z deve ser extraído
    para um diretório apropriado.

    
- **Importação da máquina:**

    A configuração disponibilizada
    deve ser aberta no Oracle VirtualBox.

    
- **Alocação de processadores:**

    A máquina virtual deve receber
    quatro processadores virtuais.

    
- **Alocação de memória:**

    A memória RAM deve ser ajustada
    para 8192 MB.

    
- **Configuração do disco:**

    Deve ser verificada a capacidade
    do disco virtual, adotando-se
    80 GB como objetivo da simulação.

    
- **Configuração de rede:**

    A conectividade NAT pode ser
    utilizada temporariamente
    para atualizações.

    
- **Inicialização:**

    A máquina virtual deve ser iniciada.

    
- **Autenticação:**

    As credenciais iniciais devem ser
    verificadas conforme a documentação
    da imagem oficial e substituídas
    por credenciais individuais.

    
- **Configuração regional:**

    O idioma, o teclado e o fuso
    horário devem ser ajustados.

    
- **Atualização:**

    O sistema deve ser atualizado
    utilizando os repositórios oficiais.

    
- **Validação:**

    A versão do sistema, os recursos
    computacionais e a conectividade
    devem ser verificados.

A importação de uma imagem pré-configurada
difere de uma instalação realizada por ISO.

Caso seja utilizado o instalador tradicional,
serão necessárias etapas adicionais,
incluindo particionamento, instalação
de pacotes e configuração do bootloader.

#### Identificação da versão instalada

A identificação da distribuição pode
ser realizada utilizando:

```bash
cat /etc/os-release
```
Para consultar especificamente
a versão:

```bash
grep VERSION /etc/os-release
```
A documentação oficial do lançamento
2026.3 apresenta os seguintes valores
de referência:

```bash
VERSION_ID="2026.3"
VERSION="2026.3"
VERSION_CODENAME=kali-rolling
```
A versão do kernel pode ser consultada por:

```bash
uname -r
```
Para a arquitetura AMD64, o lançamento
oficial apresenta o seguinte kernel
como referência:

```bash
7.1.5+kali-amd64
```
O valor pode variar após atualizações
ou em outras arquiteturas.

Os valores apresentados correspondem
às informações publicadas oficialmente,
não a saídas produzidas pela simulação.

#### Identificação dos recursos computacionais

A memória RAM pode ser consultada por:

```bash
free -h
```
As características do processador
podem ser verificadas utilizando:

```bash
lscpu
```
Para consultar os dispositivos
de armazenamento:

```bash
lsblk
```
Para identificar sistemas de arquivos:

```bash
lsblk -f
```
Para verificar o espaço utilizado:

```bash
df -h
```
Esses comandos permitem confirmar
se os recursos atribuídos pelo
hipervisor foram reconhecidos
pelo sistema operacional.

#### Registro da instalação

A Tabela tab:kali_instalacao_registro
apresenta o registro completo do cenário
de instalação simulado.

table[H]
\centering
\small
Registro simulado da instalação do Kali Linux
tab:kali_instalacao_registro

tabularx\textwidth|p4.2cm|X|
\hline

**Campo** &
**Informação** 

\hline

Distribuição &
Kali Linux GNU/Linux. 

\hline

Versão &
Kali Linux 2026.3. 

\hline

Data simulada da instalação &
26/10/2026. 

\hline

Modalidade &
Máquina virtual. 

\hline

Hipervisor &
Oracle VirtualBox. 

\hline

Versão do hipervisor &
7.2.22. 

\hline

Arquitetura &
AMD64 (x86\_64). 

\hline

Kernel Linux &
7.1.5+kali-amd64. 

\hline

Ambiente gráfico &
Xfce. 

\hline

Memória RAM &
8192 MB (8 GB). 

\hline

Processadores virtuais &
4 vCPUs. 

\hline

Armazenamento &
80 GB, disco virtual VDI. 

\hline

Controlador &
SATA (AHCI). 

\hline

Sistema de arquivos &
EXT4. 

\hline

Hostname &
kali-forense. 

\hline

Fuso horário &
America/Sao\_Paulo (UTC-03:00). 

\hline

Repositório &
kali-rolling. 

\hline

Configuração de rede &
NAT temporário e rede interna isolada. 

\hline

Usuário de trabalho &
analista. 

\hline

Estado operacional &
Cenário simulado, sem validação prática. 

\hline

tabularx
table

Os dados referentes à versão do Kali Linux
e ao kernel foram obtidos das informações
oficiais do lançamento 2026.3.

Os demais parâmetros representam
a configuração proposta para
a máquina virtual do laboratório.

#### Registro temporal

O horário do sistema pode ser
consultado por:

```bash
date
```
Para registrar a data e o horário
em formato ISO 8601:

```bash
date --iso-8601=seconds
```
Para obter o horário UTC:

```bash
date -u +"%Y-%m-%dT%H:%M:%SZ"
```
Na simulação, a data de instalação
foi estabelecida em 26/10/2026.

O horário exato não foi atribuído,
pois não houve execução efetiva
do procedimento de instalação.

#### Validação da instalação

A instalação deverá ser validada
mediante a verificação dos seguintes itens:

    
- Inicialização correta da máquina virtual.
    
- Funcionamento da autenticação.
    
- Identificação do Kali Linux 2026.3.
    
- Reconhecimento dos quatro processadores.
    
- Reconhecimento dos 8 GB de memória.
    
- Reconhecimento do armazenamento configurado.
    
- Funcionamento do gerenciador APT.
    
- Configuração correta do hostname.
    
- Configuração correta do fuso horário.
    
- Funcionamento da rede conforme o perfil adotado.

Os resultados reais dessas verificações
deverão ser documentados quando
o ambiente for executado.

#### Snapshot inicial

Após a validação do sistema,
recomenda-se criar um snapshot
identificado como:

```bash
Kali-2026.3-Instalacao-Limpa
```
Esse snapshot permitirá restaurar
o ambiente antes da instalação
de ferramentas forenses adicionais.

O recurso não substitui backups
nem procedimentos de preservação
de evidências digitais.

% ============================================================
% ARQUIVO: kali_requisitos.txt
% ============================================================

### kali\_requisitos.txt

#### Requisitos de hardware

Os recursos computacionais necessários
à execução do Kali Linux dependem
da finalidade de utilização.

Uma instalação destinada à execução
de comandos em terminal pode apresentar
consumo reduzido de recursos.

Entretanto, investigações forenses
que envolvem indexação de arquivos,
recuperação de dados e análise de
memória podem exigir maior capacidade
de processamento e armazenamento.

Por esse motivo, os requisitos
devem ser dimensionados de acordo
com a complexidade das atividades.

#### Processador

O processador é responsável
pela execução das operações
realizadas pelas ferramentas
forenses.

Entre as atividades que podem
apresentar consumo elevado
de CPU, destacam-se:

    
- Cálculo de hashes criptográficos.
    
- Indexação de grandes volumes de arquivos.
    
- Análise de imagens de memória.
    
- Processamento de artefatos.
    
- Recuperação e classificação de arquivos.
    
- Execução simultânea de ferramentas.

Para o laboratório simulado,
foram selecionados quatro
processadores virtuais.

Essa configuração oferece
recursos adequados para
atividades acadêmicas
de complexidade moderada.

#### Memória RAM

A memória RAM influencia
a capacidade de processamento
e a execução simultânea
de ferramentas.

Aplicações gráficas,
indexadores e mecanismos
de análise de memória
podem apresentar consumo
significativo de RAM.

Para a simulação,
foram alocados 8 GB.

Em atividades mais complexas,
configurações com 16 GB
ou 32 GB podem oferecer
melhor desempenho.

#### Armazenamento

O armazenamento constitui
um dos componentes mais
importantes em uma estação
de investigação forense.

Uma investigação pode envolver:

    
- Evidências originais.
    
- Imagens forenses.
    
- Cópias de trabalho.
    
- Arquivos recuperados.
    
- Índices de pesquisa.
    
- Arquivos temporários.
    
- Relatórios técnicos.
    
- Logs de execução.

A capacidade necessária
pode superar significativamente
o tamanho da evidência original.

Por exemplo, uma imagem
de armazenamento de 100 GB
pode exigir espaço adicional
para extração, indexação
e produção de resultados.

Para estimar a capacidade
necessária, considera-se:

equation
S_total =
S_sistema +
S_evidencias +
S_trabalho +
S_resultados +
S_reserva
equation

Em que:

    
- $S_sistema$ representa
    o armazenamento do sistema operacional.

    
- $S_evidencias$ representa
    o espaço destinado às evidências.

    
- $S_trabalho$ representa
    o espaço utilizado pelas cópias de análise.

    
- $S_resultados$ representa
    o armazenamento dos arquivos produzidos.

    
- $S_reserva$ representa
    a capacidade adicional disponível.

A capacidade de 80 GB adotada
na máquina virtual é destinada
ao sistema operacional,
às ferramentas e a pequenas
atividades laboratoriais.

Evidências de maior volume
deverão utilizar armazenamento
adicional dimensionado
conforme a investigação.

#### Comparativo dos requisitos

A Tabela tab:kali_requisitos
apresenta recomendações de planejamento
para diferentes níveis de utilização.

table[H]
\centering
\scriptsize
Configurações de referência para ambientes forenses
tab:kali_requisitos

tabularx\textwidth|p2.2cm|X|X|X|
\hline

**Recurso** &
**Laboratório básico** &
**Laboratório intermediário** &
**Análise intensiva** 

\hline

CPU &
2 vCPUs. &
4 vCPUs. &
8 ou mais núcleos/vCPUs. 

\hline

Memória RAM &
4 GB. &
8 GB. &
16 a 32 GB ou mais. 

\hline

Disco do sistema &
40 GB. &
80 GB. &
100 GB ou mais. 

\hline

Armazenamento de evidências &
Conforme o caso. &
Volume separado. &
Volumes dedicados de alta capacidade. 

\hline

Tecnologia de armazenamento &
SSD recomendado. &
SSD recomendado. &
SSD NVMe quando disponível. 

\hline

Aplicação &
Comandos e análises simples. &
Ferramentas gráficas e análises moderadas. &
Grandes imagens e processamento intensivo. 

\hline

tabularx
table

Os valores apresentados são recomendações
para planejamento de laboratórios forenses
e não requisitos mínimos oficiais
universais do Kali Linux.

#### Virtualização por hardware

O desempenho do ambiente virtualizado
pode ser favorecido pela utilização
de extensões de virtualização
disponibilizadas pelo processador.

Entre essas tecnologias,
destacam-se:

    
- Intel VT-x.
    
- AMD-V.

Em um hospedeiro Linux,
a disponibilidade pode
ser examinada utilizando:

```bash
lscpu | grep -i virtualization
```
A configuração efetiva
depende do processador,
do firmware e do hipervisor.

#### Recursos adicionais

Para atividades forenses,
recomenda-se considerar:

    
- Armazenamento dedicado para evidências.
    
- Bloqueadores físicos de escrita.
    
- Sistemas de backup.
    
- Criptografia de armazenamento.
    
- Controle de acesso aos arquivos.
    
- Sincronização confiável de horário.
    
- Rede laboratorial isolada.
    
- Monitoramento da integridade dos dados.

Esses recursos contribuem
para a proteção das evidências
e para a continuidade
das atividades investigativas.

% ============================================================
% ARQUIVO: kali_config_inicial.txt
% ============================================================

### kali\_config\_inicial.txt

#### Objetivo das configurações iniciais

Após a importação da máquina virtual,
devem ser realizadas configurações
destinadas à identificação,
atualização e preparação
do ambiente operacional.

Os procedimentos incluem:

    
- Verificação dos repositórios.
    
- Atualização dos índices de pacotes.
    
- Atualização do sistema operacional.
    
- Definição do hostname.
    
- Configuração do fuso horário.
    
- Verificação da sincronização temporal.
    
- Configuração de rede.
    
- Validação dos recursos.

#### 1. Configuração dos repositórios

O Kali Linux utiliza o gerenciador
de pacotes APT para instalação
e atualização de programas.

Nas versões recentes,
o projeto utiliza arquivos
de configuração no formato
Deb822.

Para o Kali Linux 2026.3,
a configuração oficial
do repositório principal
pode ser representada por:

```bash
Types: deb
URIs: http://http.kali.org/kali/
Suites: kali-rolling
Components: main contrib non-free non-free-firmware
Signed-By: /usr/share/keyrings/kali-archive-keyring.gpg
```
A configuração pode ser
armazenada no arquivo:

```bash
/etc/apt/sources.list.d/kali.sources
```
O conteúdo deve ser verificado por:

```bash
cat /etc/apt/sources.list.d/kali.sources
```
Caso seja necessária a configuração
do repositório oficial, o arquivo
pode ser criado utilizando:

```bash
sudo tee /etc/apt/sources.list.d/kali.sources \
> /dev/null <<'EOF'
Types: deb
URIs: http://http.kali.org/kali/
Suites: kali-rolling
Components: main contrib non-free non-free-firmware
Signed-By: /usr/share/keyrings/kali-archive-keyring.gpg
EOF
```
Antes de alterar a configuração,
deve-se verificar a existência
de entradas duplicadas
em outros arquivos APT.

A mistura de repositórios
incompatíveis pode provocar
conflitos de dependências.

#### 2. Atualização dos índices de pacotes

Após a verificação
dos repositórios,
deve ser executado:

```bash
sudo apt update
```
O comando atualiza
os índices de pacotes
disponíveis nos repositórios.

Essa operação não instala
automaticamente novas versões
dos programas.

#### 3. Atualização do sistema

A atualização completa
pode ser realizada por:

```bash
sudo apt full-upgrade
```
O comando permite
ao gerenciador APT
resolver alterações
de dependências.

As operações propostas
devem ser revisadas
antes da confirmação.

Em ambientes forenses,
as atualizações devem
ser realizadas de forma
controlada e documentada,
evitando alterações
de ferramentas durante
uma investigação em andamento.

#### 4. Reinicialização

Após atualizações
de componentes essenciais,
pode ser necessária
a reinicialização do sistema.

O procedimento pode
ser realizado utilizando:

```bash
sudo reboot
```
A reinicialização
deve ocorrer somente
após a conclusão
das operações em andamento.

#### 5. Definição do hostname

O hostname identifica
o equipamento nos registros
administrativos e na rede.

Para o laboratório,
foi selecionado:

```bash
kali-forense
```
A configuração pode
ser aplicada por:

```bash
sudo hostnamectl set-hostname kali-forense
```
A verificação pode
ser realizada utilizando:

```bash
hostnamectl
```
Também pode ser utilizado:

```bash
hostname
```
O arquivo de resolução
local de nomes deve
ser examinado por:

```bash
cat /etc/hosts
```
Uma configuração ilustrativa
pode apresentar:

```bash
127.0.0.1 localhost
127.0.1.1 kali-forense
```
As demais entradas
existentes no arquivo
devem ser preservadas
conforme a configuração
do ambiente.

#### 6. Configuração do fuso horário

A configuração temporal
é especialmente relevante
para a investigação digital,
pois permite correlacionar
eventos registrados
por diferentes sistemas.

Para o laboratório,
foi selecionado o fuso:

```bash
America/Sao_Paulo
```
A configuração pode
ser realizada utilizando:

```bash
sudo timedatectl set-timezone America/Sao_Paulo
```
Para verificar:

```bash
timedatectl
```
Na data considerada
pela simulação,
o fuso de São Paulo
corresponde ao deslocamento
UTC-03:00.

#### 7. Verificação do horário UTC

A utilização de horários
padronizados facilita
a reconstrução cronológica
de eventos.

O horário UTC pode
ser consultado por:

```bash
date -u
```
Para gerar uma representação
ISO 8601:

```bash
date -u +"%Y-%m-%dT%H:%M:%SZ"
```
A interpretação dos horários
deve considerar o fuso
utilizado na origem
dos registros analisados.

#### 8. Sincronização temporal

A sincronização do relógio
pode utilizar serviços
baseados no protocolo NTP.

Para verificar o estado
da sincronização:

```bash
timedatectl status
```
Quando houver um serviço
compatível instalado,
a sincronização pode
ser habilitada por:

```bash
sudo timedatectl set-ntp true
```
A disponibilidade
do recurso depende
da configuração
do sistema operacional.

Em redes isoladas,
pode ser necessária
uma fonte interna
de sincronização.

#### 9. Configuração de rede

Para atualização do sistema,
a máquina virtual pode
utilizar temporariamente
uma interface NAT.

Após a instalação
dos componentes necessários,
recomenda-se utilizar
uma rede interna isolada
para atividades de análise.

As interfaces podem
ser examinadas por:

```bash
ip addr show
```
As rotas podem
ser consultadas por:

```bash
ip route show
```
O isolamento deve
ser configurado
no hipervisor e
verificado no sistema
operacional convidado.

A existência de uma
interface NAT não implica
isolamento completo
do ambiente.

#### 10. Verificação das configurações

Os principais parâmetros
do sistema podem
ser consultados por:

```bash
cat /etc/os-release

uname -r

hostnamectl

timedatectl

free -h

lscpu

lsblk -f

df -h

ip addr show
```
Os resultados devem
ser registrados
na documentação técnica
do laboratório.

#### Registro das configurações iniciais

A Tabela tab:kali_config_registro
apresenta os parâmetros definidos
para o cenário simulado.

table[H]
\centering
\scriptsize
Configurações iniciais simuladas do Kali Linux
tab:kali_config_registro

tabularx\textwidth|p2.8cm|X|p3.1cm|
\hline

**Parâmetro** &
**Configuração simulada** &
**Verificação** 

\hline

Distribuição &
Kali Linux 2026.3. &
cat /etc/os-release 

\hline

Kernel &
Linux 7.1.5+kali-amd64. &
uname -r 

\hline

Repositório &
kali-rolling oficial. &
apt update 

\hline

Atualização &
Atualização completa planejada. &
apt full-upgrade 

\hline

Hostname &
kali-forense. &
hostnamectl 

\hline

Timezone &
America/Sao\_Paulo. &
timedatectl 

\hline

Horário local &
UTC-03:00. &
date 

\hline

Sincronização &
NTP quando disponível. &
timedatectl status 

\hline

Memória RAM &
8 GB alocados. &
free -h 

\hline

CPU &
4 processadores virtuais. &
lscpu 

\hline

Armazenamento &
80 GB, sistema EXT4. &
lsblk -f 

\hline

Rede &
NAT temporário e isolamento
durante a análise. &
ip addr show 

\hline

Usuário de trabalho &
analista. &
whoami 

\hline

Estado operacional &
Configuração simulada,
sem execução confirmada. &
Validação prática 

\hline

tabularx
table

#### 11. Recomendações de segurança

Após a configuração inicial,
recomenda-se adotar medidas
de proteção do ambiente.

Entre elas:

    
- Evitar a utilização
    desnecessária de privilégios
    administrativos.

    
- Utilizar contas
    individuais de análise.

    
- Manter os pacotes
    atualizados de forma controlada.

    
- Restringir a conectividade
    durante investigações.

    
- Desabilitar compartilhamentos
    não necessários com o hospedeiro.

    
- Preservar evidências
    em armazenamento separado.

    
- Registrar alterações
    na configuração do sistema.

    
- Documentar versões
    das ferramentas utilizadas.

    
- Utilizar snapshots
    para restaurar estados
    do ambiente de laboratório.

Essas medidas contribuem
para reduzir riscos
de contaminação
e alterações indevidas
nas evidências digitais.

% ============================================================
% ARQUIVO: flag_atividade3.txt
% ============================================================

### flag\_atividade3.txt

A atividade estabelece
a seguinte frase exata
como marcador de conclusão:

center

minipage0.85\textwidth
\centering
**Kali Linux instalado e configurado**
minipage

center

% ============================================================
% ATIVIDADE 4 — CONFIGURAÇÕES PÓS-INSTALAÇÃO DO KALI LINUX
% ============================================================

 

## Configurações Pós-Instalação do Kali Linux

### Introdução

A preparação de um ambiente computacional destinado
à investigação forense digital exige procedimentos
adicionais à instalação convencional do sistema
operacional.

Embora o Kali Linux disponibilize ferramentas
especializadas de segurança da informação, a
utilização adequada dessas ferramentas depende
de configurações que assegurem a organização,
a integridade, a rastreabilidade e a segurança
das evidências digitais.

A configuração pós-instalação contempla a
instalação de ferramentas forenses, a definição
de controles de acesso, a desativação de
funcionalidades que possam interferir no
tratamento das evidências e a criação de uma
estrutura padronizada de diretórios.

Para esta atividade, considera-se o ambiente
Kali Linux 2026.3, executado no Oracle
VirtualBox 7.2.22, com quatro processadores
virtuais, 8 GB de memória RAM e armazenamento
virtual de 80 GB.

O sistema utiliza o hostname
kali-forense e a conta de trabalho
analista, conforme a configuração
estabelecida na atividade anterior.

A preparação do ambiente envolve cinco
componentes fundamentais:

    
- Instalação de ferramentas forenses.
    
- Configuração de controles de segurança.
    
- Organização dos diretórios de trabalho.
    
- Automação por script Bash.
    
- Validação das configurações aplicadas.

O objetivo consiste em estabelecer um ambiente
adequado à análise de imagens forenses, à
recuperação de arquivos, ao exame de memória
e à documentação de procedimentos investigativos.

% ============================================================
% ARQUIVO: ferramentas_forenses.txt
% ============================================================

### ferramentas\_forenses.txt

#### Ferramentas de investigação digital

A investigação forense digital utiliza ferramentas
especializadas para aquisição, processamento,
recuperação e interpretação de evidências.

A seleção das ferramentas deve considerar
o tipo de evidência, o sistema de arquivos,
a arquitetura do sistema examinado e os
objetivos definidos para a investigação.

Para o ambiente Kali Linux, foram selecionadas
as seguintes ferramentas:

    
- Autopsy.
    
- The Sleuth Kit.
    
- Foremost.
    
- Binwalk.
    
- Volatility 3.

Essas ferramentas possuem funcionalidades
complementares, permitindo a análise de
diferentes tipos de artefatos digitais.

#### 1. Autopsy

O Autopsy é uma plataforma de análise forense
digital que disponibiliza recursos para
investigação de dispositivos de armazenamento,
sistemas de arquivos e artefatos digitais.

Entre suas funcionalidades, destacam-se:

    
- Análise de imagens de disco.
    
- Navegação por sistemas de arquivos.
    
- Identificação de arquivos excluídos.
    
- Recuperação de artefatos.
    
- Pesquisa de arquivos e metadados.
    
- Organização de evidências.
    
- Produção de resultados investigativos.

A disponibilidade e os recursos do Autopsy
dependem da versão e do pacote utilizado.
O pacote tradicional disponibilizado em
distribuições Linux não deve ser confundido
automaticamente com as versões modernas
da interface Autopsy distribuídas para
outras plataformas.

**Instalação:**

```bash
sudo apt update
sudo apt install -y autopsy
```
**Verificação:**

```bash
dpkg-query -W autopsy
```
**Inicialização:**

```bash
autopsy
```
A interface disponibilizada depende
da implementação instalada.

A execução deve ocorrer em ambiente
controlado, utilizando cópias verificadas
das evidências.

#### 2. The Sleuth Kit

O The Sleuth Kit constitui um conjunto
de ferramentas de linha de comando
destinado à análise de sistemas de arquivos
e estruturas de armazenamento.

Suas funcionalidades incluem:

    
- Identificação de partições.
    
- Análise de sistemas de arquivos.
    
- Investigação de metadados.
    
- Recuperação de arquivos.
    
- Exame de estruturas internas.
    
- Identificação de entradas excluídas.

**Instalação:**

```bash
sudo apt install -y sleuthkit
```
**Verificação:**

```bash
dpkg-query -W sleuthkit
```
Entre os utilitários disponibilizados,
destacam-se:

table[H]
\centering
\small
Utilitários do The Sleuth Kit
tab:tsk_utilitarios

tabularx\textwidth|p2.5cm|X|
\hline

**Utilitário** &
**Finalidade** 

\hline

mmls &
Examina estruturas de partições
e volumes. 

\hline

fsstat &
Apresenta informações sobre
um sistema de arquivos. 

\hline

fls &
Lista arquivos e diretórios,
incluindo entradas excluídas
quando disponíveis. 

\hline

icat &
Extrai conteúdo associado
a identificadores de arquivos. 

\hline

istat &
Apresenta informações
de metadados de arquivos. 

\hline

blkls &
Extrai dados de blocos
conforme os parâmetros utilizados. 

\hline

tabularx
table

**Exemplo de análise:**

```bash
mmls evidencia.img
```
O comando permite examinar a estrutura
de partições de uma imagem forense.

Para analisar informações de um sistema
de arquivos, pode ser utilizado:

```bash
fsstat -o 2048 evidencia.img
```
O deslocamento de 2048 setores é apenas
um exemplo de parâmetro e deve ser
substituído pelo valor identificado
na estrutura real da imagem.

A utilização de deslocamentos incorretos
pode produzir erros de interpretação.

#### 3. Foremost

O Foremost é uma ferramenta utilizada
para recuperação de arquivos por meio
da identificação de assinaturas
e estruturas de dados.

Essa técnica é conhecida como
*file carving*.

O procedimento pode permitir a recuperação
de conteúdos mesmo quando determinadas
informações do sistema de arquivos
não estão disponíveis.

Entretanto, a recuperação depende
das características dos arquivos,
da fragmentação e do estado
dos dados examinados.

**Instalação:**

```bash
sudo apt install -y foremost
```
**Verificação:**

```bash
dpkg-query -W foremost
```
**Exemplo de utilização:**

```bash
foremost -i evidencia.img \
-o recuperados
```
Nesse exemplo:

    
- -i identifica
    o arquivo de entrada.

    
- -o define
    o diretório de saída.

Os arquivos recuperados devem ser
armazenados em diretório separado
da evidência original.

A recuperação de um arquivo não
comprova isoladamente sua autoria,
data de criação ou utilização.

#### 4. Binwalk

O Binwalk é uma ferramenta utilizada
para identificação e análise de
estruturas incorporadas em
arquivos binários.

Sua utilização é frequente
em investigações envolvendo:

    
- Imagens de firmware.
    
- Arquivos binários complexos.
    
- Sistemas embarcados.
    
- Estruturas compactadas.
    
- Conteúdos incorporados.

**Instalação:**

```bash
sudo apt install -y binwalk
```
**Verificação do pacote:**

```bash
dpkg-query -W binwalk
```
**Exemplo de utilização:**

```bash
binwalk firmware.bin
```
O comando examina o arquivo e procura
estruturas reconhecidas pela ferramenta.

A extração de conteúdos deve ser
realizada em ambiente controlado,
pois arquivos de origem desconhecida
podem conter dados maliciosos
ou estruturas especialmente preparadas
para explorar vulnerabilidades.

#### 5. Volatility 3

O Volatility 3 é um framework
de análise forense de memória,
desenvolvido em Python.

A ferramenta permite examinar
imagens de memória de diferentes
sistemas operacionais,
dependendo dos plugins
e símbolos disponíveis.

Entre suas aplicações, destacam-se:

    
- Identificação de processos.
    
- Investigação de módulos carregados.
    
- Exame de estruturas de memória.
    
- Análise de conexões e artefatos.
    
- Identificação de indicadores de comprometimento.
    
- Reconstrução de informações voláteis.

Para o ambiente proposto,
adota-se a instalação a partir
do repositório oficial do projeto.

**Dependências:**

```bash
sudo apt install -y \
git python3 python3-venv python3-pip
```
**Obtenção do código-fonte:**

```bash
sudo git clone \
https://github.com/volatilityfoundation/volatility3.git \
/opt/volatility3
```
**Criação do ambiente virtual:**

```bash
sudo python3 -m venv \
/opt/volatility3/.venv
```
**Instalação do framework:**

```bash
sudo /opt/volatility3/.venv/bin/python \
-m pip install /opt/volatility3
```
**Verificação:**

```bash
/opt/volatility3/.venv/bin/python \
/opt/volatility3/vol.py --help
```
**Exemplo de análise:**

```bash
/opt/volatility3/.venv/bin/python \
/opt/volatility3/vol.py \
-f memoria.raw windows.info
```
O comando utiliza o plugin
windows.info para obter
informações de uma imagem de
memória Windows compatível.

A execução depende da disponibilidade
dos símbolos necessários e da
compatibilidade do arquivo analisado.

#### Comparativo das ferramentas

table[H]
\centering
\scriptsize
Ferramentas selecionadas para o ambiente forense
tab:ferramentas_forenses

tabularx\textwidth|p2.1cm|X|X|
\hline

**Ferramenta** &
**Aplicação principal** &
**Tipo de evidência** 

\hline

Autopsy &
Investigação de sistemas
de arquivos e artefatos. &
Imagens de armazenamento. 

\hline

The Sleuth Kit &
Exame de partições,
arquivos e metadados. &
Discos e sistemas de arquivos. 

\hline

Foremost &
Recuperação de arquivos
por assinaturas. &
Imagens e arquivos binários. 

\hline

Binwalk &
Identificação de estruturas
incorporadas. &
Firmware e arquivos binários. 

\hline

Volatility 3 &
Análise de memória volátil. &
Imagens de memória RAM. 

\hline

tabularx
table

#### Verificação das versões instaladas

A identificação das versões
dos pacotes instalados
pode ser realizada por:

```bash
dpkg-query -W \
autopsy sleuthkit foremost binwalk
```
Para consultar a versão
do Volatility 3:

```bash
/opt/volatility3/.venv/bin/python \
-m pip show volatility3
```
A Tabela tab:versoes_forenses
apresenta o procedimento de
identificação das versões.

table[H]
\centering
\small
Registro de versões das ferramentas forenses
tab:versoes_forenses

tabularx\textwidth|p3cm|X|
\hline

**Ferramenta** &
**Método de identificação** 

\hline

Autopsy &
dpkg-query -W autopsy 

\hline

The Sleuth Kit &
dpkg-query -W sleuthkit 

\hline

Foremost &
dpkg-query -W foremost 

\hline

Binwalk &
dpkg-query -W binwalk 

\hline

Volatility 3 &
python -m pip show volatility3 

\hline

tabularx
table

As versões efetivas devem ser
registradas juntamente com os
resultados de análise, pois
alterações de software podem
influenciar a reprodutibilidade.

% ============================================================
% ARQUIVO: kali_config_forense.txt
% ============================================================

### kali\_config\_forense.txt

#### Objetivo da configuração forense

A configuração de um sistema operacional
para atividades forenses deve reduzir
a possibilidade de alterações
acidentais nas evidências digitais.

As principais medidas incluem:

    
- Desativação do swap.
    
- Prevenção de montagem automática.
    
- Montagem somente leitura.
    
- Criação de usuário específico.
    
- Restrição de permissões.
    
- Separação entre evidências
    e arquivos de trabalho.

#### 1. Desativação do swap

O swap é um mecanismo utilizado
pelo sistema operacional
para transferir páginas de memória
para uma área de armazenamento.

Embora esse recurso possa
contribuir para a administração
da memória, sua utilização
pode produzir registros
de informações processadas
em dispositivos persistentes.

Em ambientes de análise forense,
a desativação do swap pode
ser adotada para reduzir
a persistência involuntária
de informações sensíveis.

**Verificação:**

```bash
swapon --show
```
**Desativação:**

```bash
sudo swapoff -a
```
O comando desativa
as áreas de swap ativas.

Para verificar:

```bash
free -h
```
A desativação imediata
não impede que o swap
seja reativado
na próxima inicialização.

Por esse motivo,
também deve ser verificada
a configuração persistente
do sistema.

#### Desativação persistente

As entradas de swap
configuradas no arquivo
/etc/fstab
podem ser identificadas por:

```bash
grep -v '^[[:space:]]*#' \
/etc/fstab
```
Antes de qualquer alteração,
deve ser criada uma cópia
de segurança:

```bash
sudo cp -a /etc/fstab \
/etc/fstab.backup-forense
```
As entradas correspondentes
ao tipo swap
podem ser comentadas,
preservando-se as demais
configurações do arquivo.

Também devem ser verificados
mecanismos adicionais
de ativação de swap,
como unidades systemd,
arquivos de swap
e configurações de zram.

A desativação do swap
não garante a inexistência
de dados anteriormente
persistidos em armazenamento.

#### 2. Prevenção de montagem automática

Ambientes gráficos Linux
podem utilizar serviços
que permitem a montagem
automática de dispositivos
de armazenamento removíveis.

Esse comportamento representa
um risco quando dispositivos
contendo evidências são
conectados ao sistema.

Dependendo do sistema de arquivos
e das opções utilizadas,
uma montagem pode produzir
alterações em metadados
ou estruturas internas.

Para reduzir esse risco,
recomenda-se desabilitar
a montagem automática
na sessão utilizada
para análise forense.

No ambiente Xfce,
essa configuração pode
ser realizada pelo
gerenciador de configurações
do sistema ou por mecanismos
de política de dispositivos.

O serviço udisks2
também pode ser avaliado
conforme as necessidades
do laboratório.

Entretanto, sua desativação
pode afetar funcionalidades
legítimas do ambiente gráfico.

A configuração deve ser
validada antes da conexão
de dispositivos de evidência.

#### 3. Montagem somente leitura

A montagem somente leitura
constitui uma medida
de proteção destinada
a impedir alterações
convencionais no sistema
de arquivos montado.

Antes da montagem,
o dispositivo deve ser
identificado utilizando:

```bash
lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINTS
```
Para criar o ponto
de montagem:

```bash
sudo mkdir -p /mnt/evidencia
```
Para montar uma partição
EXT4 sem recuperação
automática do journal:

```bash
sudo mount -t ext4 \
-o ro,noload \
/dev/sdX1 /mnt/evidencia
```
Nesse exemplo:

    
- -t ext4 define
    o tipo do sistema de arquivos.

    
- ro solicita
    montagem somente leitura.

    
- noload impede
    o carregamento e a recuperação
    do journal do EXT4.

    
- /dev/sdX1
    representa a partição
    de origem.

O identificador do dispositivo
deve ser substituído
somente após confirmação
de sua correspondência
com a evidência.

As opções de montagem
variam conforme
o sistema de arquivos.

O parâmetro noload
não deve ser aplicado
indiscriminadamente
a outros formatos.

#### Verificação da montagem

Após a montagem,
as opções podem
ser verificadas por:

```bash
findmnt /mnt/evidencia
```
A desmontagem pode
ser realizada utilizando:

```bash
sudo umount /mnt/evidencia
```
A montagem somente leitura
não substitui um bloqueador
físico de escrita.

Quando a preservação
do dispositivo original
for essencial, recomenda-se
utilizar bloqueadores
de escrita apropriados
e procedimentos de
aquisição verificados.

#### 4. Criação de usuário forense

A utilização de uma conta
específica contribui
para a separação
das atividades de análise
e administração do sistema.

Para o ambiente,
foi definido o usuário:

```bash
analista
```
A existência da conta
pode ser verificada por:

```bash
id analista
```
Caso não exista,
pode ser criada por:

```bash
sudo useradd -m -s /bin/bash analista
```
A definição da senha
deve ser realizada por:

```bash
sudo passwd analista
```
O usuário deve utilizar
apenas os privilégios
necessários às suas atividades.

A inclusão automática
em grupos administrativos
não é recomendada
sem justificativa operacional.

#### 5. Controle de permissões

Os diretórios de trabalho
devem possuir permissões
compatíveis com
a confidencialidade
das evidências.

Para impedir acesso
de usuários não autorizados,
pode ser utilizado:

```bash
sudo chmod 700 /home/analista/casos
sudo chmod 700 /home/analista/evidencias
sudo chmod 700 /home/analista/relatorios
```
O proprietário pode
ser configurado por:

```bash
sudo chown -R analista:analista \
/home/analista/casos \
/home/analista/evidencias \
/home/analista/relatorios
```
A utilização de permissões
restritivas reduz
a exposição dos dados
a outros usuários locais.

Entretanto, permissões
convencionais não impedem
alterações por processos
com privilégios administrativos.

#### 6. Proteção das evidências

A proteção das evidências
deve considerar:

    
- Preservação do material original.
    
- Utilização de cópias de trabalho.
    
- Verificação de hashes.
    
- Controle de acesso.
    
- Registro de operações.
    
- Armazenamento seguro.
    
- Separação entre origem e resultados.

Os arquivos originais
não devem ser utilizados
como destino de operações
de recuperação, extração
ou modificação.

A análise deve ocorrer
preferencialmente
sobre cópias verificadas.

% ============================================================
% ARQUIVO: estrutura_diretorios.txt
% ============================================================

### estrutura\_diretorios.txt

#### Organização do ambiente forense

A organização padronizada
dos diretórios facilita
a administração dos casos,
a separação das evidências
e a documentação dos resultados.

Para o ambiente Kali Linux,
foram definidos três
diretórios principais:

    
- \textasciitilde/casos
    
- \textasciitilde/evidencias
    
- \textasciitilde/relatorios

Esses diretórios são
associados à conta
analista.

#### 1. Diretório de casos

O diretório casos
é destinado à organização
administrativa e técnica
das investigações.

Cada investigação deve
possuir um identificador
individual.

Exemplo:

```bash
/home/analista/casos/CASO-001
```
O diretório pode conter:

    
- Identificação do caso.
    
- Escopo da investigação.
    
- Registros de procedimentos.
    
- Anotações técnicas.
    
- Cronologia de eventos.
    
- Informações de cadeia de custódia.

#### 2. Diretório de evidências

O diretório evidencias
é destinado ao armazenamento
organizado dos materiais
digitais utilizados
nas investigações.

Exemplo:

```bash
/home/analista/evidencias/CASO-001
```
Recomenda-se separar
as evidências preservadas
das cópias utilizadas
durante as análises.

Uma estrutura possível é:

```bash
/home/analista/evidencias/CASO-001/
    originais/
    trabalho/
    hashes/
```
O subdiretório
originais
é destinado às cópias
forenses preservadas.

O subdiretório
trabalho
é destinado às cópias
utilizadas nas análises.

O subdiretório
hashes
armazena os registros
de verificação
de integridade.

A utilização do termo
originais
não significa que
o arquivo armazenado
seja necessariamente
o dispositivo físico
original da investigação.

#### 3. Diretório de relatórios

O diretório relatorios
é destinado ao armazenamento
dos resultados documentais
produzidos durante
a investigação.

Exemplo:

```bash
/home/analista/relatorios/CASO-001
```
Podem ser armazenados:

    
- Relatórios técnicos.
    
- Resultados de ferramentas.
    
- Registros de execução.
    
- Capturas de tela.
    
- Linhas do tempo.
    
- Tabelas de artefatos.
    
- Conclusões investigativas.

#### Criação dos diretórios

Os diretórios principais
podem ser criados por:

```bash
mkdir -p  /casos
mkdir -p  /evidencias
mkdir -p  /relatorios
```
Para configurar
permissões restritivas:

```bash
chmod 700  /casos
chmod 700  /evidencias
chmod 700  /relatorios
```
Para verificar:

```bash
ls -ld  /casos  /evidencias  /relatorios
```
#### Estrutura consolidada

A organização do ambiente
pode ser representada por:

```bash
/home/analista/
|
+-- casos/
|   |
|   +-- CASO-001/
|
+-- evidencias/
|   |
|   +-- CASO-001/
|       |
|       +-- originais/
|       +-- trabalho/
|       +-- hashes/
|
+-- relatorios/
    |
    +-- CASO-001/
```
Essa organização contribui
para a separação lógica
dos materiais e facilita
a identificação dos arquivos
relacionados a cada caso.

#### Controle de acesso

As permissões dos diretórios
devem impedir acesso
de usuários não autorizados.

O modo 700
permite acesso completo
ao proprietário e
restringe os demais usuários.

A verificação pode
ser realizada por:

```bash
stat -c '%A %U:%G %n' \
/home/analista/casos \
/home/analista/evidencias \
/home/analista/relatorios
```
A proteção dos diretórios
deve ser complementada
por mecanismos de backup,
criptografia e auditoria
conforme os requisitos
da investigação.

% ============================================================
% ARQUIVO: setup_forense.sh
% ============================================================

### setup\_forense.sh

#### Objetivo da automação

A automação das configurações
pós-instalação permite
padronizar procedimentos
e reduzir inconsistências
decorrentes da execução manual.

Para o ambiente Kali Linux,
foi desenvolvido um script Bash
destinado à preparação
da estação forense.

O script contempla:

    
- Verificação de privilégios administrativos.
    
- Verificação do sistema operacional.
    
- Atualização dos índices de pacotes.
    
- Instalação das ferramentas forenses.
    
- Instalação do Volatility 3.
    
- Desativação do swap.
    
- Ajuste persistente do arquivo fstab.
    
- Configuração de usuário específico.
    
- Criação dos diretórios de trabalho.
    
- Aplicação de permissões restritivas.
    
- Desativação da montagem automática
    na sessão Xfce do usuário.
    
- Registro das versões instaladas.
    
- Produção de log de configuração.

A execução deve ocorrer
em uma estação de laboratório
previamente preparada,
sem dispositivos originais
de evidência conectados.

#### Código-fonte do script

O conteúdo do arquivo
setup\_forense.sh
é apresentado a seguir.

```bash
#!/usr/bin/env bash

set -Eeuo pipefail
umask 077

FORENSIC_USER="analista"
FORENSIC_HOME="/home/$FORENSIC_USER"

VOL_DIR="/opt/volatility3"
VOL_REPO="https://github.com/volatilityfoundation/volatility3.git"

LOG_DIR="/var/log/setup-forense"
LOG_FILE="$LOG_DIR/setup-$(date +%Y%m%d-%H%M%S).log"

PACKAGES=(
    autopsy
    sleuthkit
    foremost
    binwalk
    git
    python3
    python3-venv
    python3-pip
)

log() 
    printf '[%s] %s\n' \
        "$(date '+%Y-%m-%d %H:%M:%S')" \
        "$*"

fatal() 
    log "ERRO: $*"
    exit 1

on_error() 
    local exit_code=$?
    log "Falha na linha $BASH_LINENO[0]."
    log "Codigo de saida: $exit_code"
    exit "$exit_code"

trap on_error ERR

if [[ "$EUID" -ne 0 ]]; then
    echo "Execute como administrador:"
    echo "sudo bash setup_forense.sh"
    exit 1
fi

install -d -m 0700 "$LOG_DIR"
touch "$LOG_FILE"
chmod 0600 "$LOG_FILE"

exec > >(tee -a "$LOG_FILE") 2>&1

log "Iniciando preparacao forense."

if [[ ! -f /etc/os-release ]]; then
    fatal "Identificacao do sistema indisponivel."
fi

source /etc/os-release

if [[ "$ID:-" != "kali" ]]; then
    fatal "Este script requer Kali Linux."
fi

log "Sistema identificado: $PRETTY_NAME:-Kali Linux"

log "Atualizando indices APT."

apt-get update

log "Instalando ferramentas forenses."

apt-get install -y "$PACKAGES[@]"

log "Configurando Volatility 3."

if [[ ! -d "$VOL_DIR/.git" ]]; then

    if [[ -e "$VOL_DIR" ]]; then
        fatal "Diretorio Volatility ja existe."
    fi

    git clone "$VOL_REPO" "$VOL_DIR"

else
    log "Repositorio Volatility existente."
fi

if [[ ! -d "$VOL_DIR/.venv" ]]; then
    python3 -m venv "$VOL_DIR/.venv"
fi

"$VOL_DIR/.venv/bin/python" \
    -m pip install "$VOL_DIR"

cat > /usr/local/bin/volatility3 <<'EOF'
#!/usr/bin/env bash
exec /opt/volatility3/.venv/bin/python \
/opt/volatility3/vol.py "$@"
EOF

chmod 0755 /usr/local/bin/volatility3

log "Volatility 3 configurado."

log "Desativando swap."

swapoff -a

FSTAB="/etc/fstab"
BACKUP="/etc/fstab.backup-forense"

if [[ ! -f "$BACKUP" ]]; then
    cp -a "$FSTAB" "$BACKUP"
fi

awk '

    if ($0   /^[[:space:]]*#/) 
        print
        next
    

    if (NF >= 3 && $3 == "swap") 
        print "# FORENSE_SWAP_DISABLED " $0
        next
    

    print

' "$FSTAB" > "$FSTAB.forense.tmp"

chmod --reference="$FSTAB" "$FSTAB.forense.tmp"
chown --reference="$FSTAB" "$FSTAB.forense.tmp"

mv "$FSTAB.forense.tmp" "$FSTAB"

log "Entradas de swap do fstab desativadas."

if ! id "$FORENSIC_USER" >/dev/null 2>&1; then

    log "Criando usuario $FORENSIC_USER."

    useradd -m \
        -s /bin/bash \
        "$FORENSIC_USER"

    log "Definir senha posteriormente com passwd."

else
    log "Usuario $FORENSIC_USER existente."
fi

FORENSIC_HOME="$(getent passwd "$FORENSIC_USER" \
    | cut -d: -f6)"

if [[ -z "$FORENSIC_HOME" ]]; then
    fatal "Diretorio home nao identificado."
fi

log "Criando estrutura de trabalho."

DIRECTORIES=(
    "$FORENSIC_HOME/casos"
    "$FORENSIC_HOME/evidencias"
    "$FORENSIC_HOME/relatorios"
)

for directory in "$DIRECTORIES[@]"; do

    install -d \
        -o "$FORENSIC_USER" \
        -g "$(id -gn "$FORENSIC_USER")" \
        -m 0700 \
        "$directory"

done

log "Configurando preferencias do Xfce."

XFCE_DIR="$FORENSIC_HOME/.config/xfce4/xfconf/xfce-perchannel-xml"

install -d \
    -o "$FORENSIC_USER" \
    -g "$(id -gn "$FORENSIC_USER")" \
    -m 0700 \
    "$XFCE_DIR"

# O arquivo e criado somente se nao existir.
# Configuracoes existentes devem ser preservadas.

THUNAR_FILE="$XFCE_DIR/thunar-volman.xml"

if [[ ! -e "$THUNAR_FILE" ]]; then

    cat > "$THUNAR_FILE" <<'EOF'
<?xml version="1.0" encoding="UTF-8"?>
<channel name="thunar-volman" version="1.0">
  <property name="automount-drives" type="bool" value="false"/>
  <property name="automount-media" type="bool" value="false"/>
  <property name="autobrowse" type="bool" value="false"/>
</channel>
EOF

    chown "$FORENSIC_USER:$(id -gn "$FORENSIC_USER")" \
        "$THUNAR_FILE"

    chmod 0600 "$THUNAR_FILE"

else
    log "Configuracao Xfce existente preservada."
fi

log "Registrando versoes das ferramentas."

VERSIONS_FILE="$LOG_DIR/versoes.txt"

    echo "Sistema:"
    cat /etc/os-release

    echo
    echo "Kernel:"
    uname -r

    echo
    echo "Pacotes:"
    dpkg-query -W \
        autopsy \
        sleuthkit \
        foremost \
        binwalk

    echo
    echo "Volatility 3:"
    "$VOL_DIR/.venv/bin/python" \
        -m pip show volatility3

    echo
    echo "Commit Volatility:"
    git -C "$VOL_DIR" rev-parse HEAD

 > "$VERSIONS_FILE"

chmod 0600 "$VERSIONS_FILE"

log "Verificando swap."

swapon --show

log "Verificando diretorios."

for directory in "$DIRECTORIES[@]"; do
    stat -c '%A %U:%G %n' "$directory"
done

log "Verificando Volatility."

volatility3 --help >/dev/null

log "Preparacao concluida."
log "Log: $LOG_FILE"
log "Versoes: $VERSIONS_FILE"

echo
echo "ATENCAO:"
echo "1. Verificar unidades swap adicionais."
echo "2. Validar automount na sessao grafica."
echo "3. Definir senha do usuario analista."
echo "4. Validar protecao contra escrita."
echo "5. Reiniciar antes da utilizacao."
```
#### Procedimento de execução

O arquivo deve ser salvo
com o nome:

```bash
setup_forense.sh
```
Para atribuir permissão
de execução:

```bash
chmod +x setup_forense.sh
```
A execução deve ocorrer
com privilégios administrativos:

```bash
sudo ./setup_forense.sh
```
O script executa operações
que modificam a configuração
do sistema operacional.

Por esse motivo, recomenda-se
a criação de snapshot
antes da execução.

#### Validação após a execução

Após a conclusão,
devem ser realizadas
verificações específicas.

**Pacotes instalados:**

```bash
dpkg-query -W \
autopsy sleuthkit foremost binwalk
```
**Volatility 3:**

```bash
volatility3 --help
```
**Swap:**

```bash
swapon --show
```
**Usuário:**

```bash
id analista
```
**Diretórios:**

```bash
ls -ld \
/home/analista/casos \
/home/analista/evidencias \
/home/analista/relatorios
```
**Logs:**

```bash
sudo ls -l /var/log/setup-forense/
```
A ausência de entradas
em swapon --show
indica que não existem
áreas de swap ativas
no momento da consulta.

Entretanto, a verificação
deve ser repetida
após a reinicialização.

#### Limitações da automação

A automação não elimina
a necessidade de validação
técnica do ambiente.

Algumas configurações
dependem de características
específicas do sistema,
incluindo:

    
- Serviços de montagem automática.
    
- Configurações de sessões gráficas.
    
- Dispositivos de armazenamento.
    
- Unidades systemd.
    
- Mecanismos de zram.
    
- Políticas de acesso.
    
- Disponibilidade de pacotes APT.

A criação do arquivo
de configuração do Xfce
não garante que todas
as formas de montagem
automática estejam desativadas.

Caso exista configuração
anterior, ela será preservada
pelo script e deverá ser
verificada manualmente.

Da mesma forma,
a desativação do swap
no arquivo /etc/fstab
não abrange automaticamente
todas as possíveis fontes
de ativação desse recurso.

A utilização de bloqueadores
físicos de escrita permanece
recomendada para aquisição
de evidências em dispositivos
de armazenamento originais.

% ============================================================
% ARQUIVO: flag_atividade4.txt
% ============================================================

### flag\_atividade4.txt

A atividade estabelece
a seguinte frase exata
como marcador de conclusão:

center

minipage0.85\textwidth
\centering
**Kali Linux preparado para investigações forenses**
minipage

center

 

## Conclusão

O desenvolvimento do presente trabalho
permitiu estabelecer uma visão integrada
dos fundamentos organizacionais,
metodológicos e operacionais
relacionados à segurança da informação
e à investigação forense digital.

A análise das equipes Red Team,
Blue Team e Purple Team demonstrou
que a proteção dos ambientes
computacionais depende da atuação
coordenada de diferentes competências.

As atividades ofensivas autorizadas
contribuem para identificar
vulnerabilidades, avaliar controles
e demonstrar possíveis caminhos
de comprometimento dos sistemas.

As atividades defensivas,
por sua vez, concentram-se
na prevenção, no monitoramento,
na detecção de ameaças
e na resposta aos incidentes.

A integração promovida
pela abordagem Purple Team
permite transformar os resultados
das avaliações ofensivas
em melhorias concretas
dos mecanismos de proteção,
contribuindo para o
aperfeiçoamento contínuo
da postura de segurança
das organizações.

No âmbito da forense computacional,
verificou-se que a confiabilidade
de uma investigação depende
da aplicação de procedimentos
sistemáticos de identificação,
preservação, aquisição,
análise e documentação
das evidências digitais.

Os princípios de integridade,
autenticidade, rastreabilidade
e reprodutibilidade representam
elementos fundamentais
para assegurar que os resultados
obtidos possam ser examinados
e tecnicamente fundamentados.

A cadeia de custódia destacou-se
como um mecanismo essencial
para documentar o histórico
de identificação, coleta,
armazenamento, transferência
e tratamento das evidências.

Sua aplicação contribui
para demonstrar a continuidade
da custódia e reduzir
questionamentos relacionados
à procedência e à integridade
dos materiais examinados.

A comparação entre investigações
corporativas e judiciais
evidenciou que, embora ambas
possam utilizar técnicas
forenses semelhantes,
seus objetivos, requisitos
procedimentais e contextos
de utilização apresentam
diferenças relevantes.

As investigações corporativas
costumam estar associadas
à resposta a incidentes,
à apuração de ocorrências
internas e à proteção
dos ativos organizacionais.

As investigações judiciais
exigem atenção específica
aos requisitos legais,
à documentação da cadeia
de custódia e à apresentação
de resultados tecnicamente
fundamentados.

Quanto à preparação
do ambiente computacional,
a análise das modalidades
de execução do Kali Linux
demonstrou que instalações
Bare Metal, máquinas virtuais
e sistemas Live Boot
apresentam características
distintas de desempenho,
isolamento, portabilidade
e acesso ao hardware.

A utilização de máquinas
virtuais mostrou-se
adequada à organização
de ambientes laboratoriais,
principalmente pela
flexibilidade de configuração,
pela possibilidade de
restauração de estados
e pela facilidade de
reprodução dos procedimentos.

A documentação da instalação
do Kali Linux 2026.3
estabeleceu uma configuração
de referência para execução
das ferramentas especializadas,
considerando os recursos
computacionais necessários,
a configuração de rede,
a identificação do sistema
e os parâmetros temporais.

A análise das configurações
pós-instalação demonstrou
que a preparação de uma
estação forense exige
medidas adicionais à
instalação convencional
do sistema operacional.

A utilização das ferramentas
Autopsy, The Sleuth Kit,
Foremost, Binwalk e Volatility 3
amplia as possibilidades
de investigação de sistemas
de arquivos, recuperação
de dados, análise de
estruturas binárias
e exame de memória.

Entretanto, a eficiência
dessas ferramentas depende
da seleção adequada
dos procedimentos
e da interpretação técnica
dos resultados produzidos.

As medidas relacionadas
à desativação do swap,
à prevenção de montagem
automática, ao acesso
somente leitura e ao
controle de permissões
contribuem para reduzir
riscos de alteração
ou exposição das evidências.

A organização dos diretórios
de casos, evidências
e relatórios também
favorece a separação
dos materiais, a identificação
dos procedimentos executados
e a manutenção de registros
investigativos estruturados.

O desenvolvimento do script
setup\_forense.sh
demonstrou a aplicabilidade
da automação na padronização
de ambientes computacionais
destinados à análise forense.

A automação permite
concentrar procedimentos
administrativos em um
processo documentado,
reduzindo a repetição
de operações manuais
e facilitando a verificação
das configurações aplicadas.

Contudo, a utilização
de scripts não elimina
a necessidade de validação
dos resultados, revisão
das permissões e verificação
dos controles de proteção
das evidências.

Também se verificou
que mecanismos lógicos
de montagem somente leitura
não substituem necessariamente
bloqueadores físicos de escrita,
especialmente em procedimentos
de aquisição de dispositivos
originais.

De maneira geral,
as quatro atividades
demonstraram que a segurança
da informação e a forense
computacional constituem
áreas complementares,
cuja aplicação exige
conhecimento técnico,
planejamento operacional
e documentação adequada.

A capacidade de identificar
vulnerabilidades, detectar
incidentes, preservar evidências
e reconstruir acontecimentos
depende da integração
entre pessoas, processos,
ferramentas e controles
de segurança.

Conclui-se, portanto,
que a confiabilidade
de uma investigação digital
não é determinada
exclusivamente pela
sofisticação das ferramentas,
mas pela consistência
dos procedimentos adotados,
pela preservação da integridade
dos dados e pela possibilidade
de reproduzir e verificar
os resultados apresentados.

O trabalho consolida,
assim, uma base conceitual
e operacional para
o aprofundamento de
atividades de segurança
defensiva, resposta
a incidentes e investigação
forense digital,
destacando a importância
da atuação ética,
da autorização prévia
e da observância
dos requisitos técnicos
e legais aplicáveis.

 

## Referências Bibliográficas

    
- BRASIL.
    **Decreto-Lei n.º 3.689,
    de 3 de outubro de 1941**.
    Código de Processo Penal.
    Brasília, DF, 1941.
    Disponível em:
    <https://www.planalto.gov.br/ccivil_03/decreto-lei/del3689.htm>.
    Acesso em: 26 out. 2026.

    
- BRASIL.
    **Lei n.º 13.964,
    de 24 de dezembro de 2019**.
    Aperfeiçoa a legislação penal
    e processual penal.
    Brasília, DF, 2019.
    Disponível em:
    <https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2019/lei/l13964.htm>.
    Acesso em: 26 out. 2026.

    
- CASEY, Eoghan.
    **Digital Evidence and Computer Crime:
    Forensic Science, Computers, and the Internet**.
    3. ed.
    Waltham: Academic Press, 2011.

    
- CARRIER, Brian.
    **File System Forensic Analysis**.
    Boston: Addison-Wesley Professional, 2005.

    
- INTERNATIONAL ORGANIZATION FOR STANDARDIZATION.
    **ISO/IEC 27037:2012:
    Information technology --- Security techniques
    --- Guidelines for identification, collection,
    acquisition and preservation of digital evidence**.
    Geneva: ISO, 2012.

    
- INTERNATIONAL ORGANIZATION FOR STANDARDIZATION.
    **ISO/IEC 27042:2015:
    Information technology --- Security techniques
    --- Guidelines for the analysis and
    interpretation of digital evidence**.
    Geneva: ISO, 2015.

    
- KALI LINUX.
    **Kali Linux Documentation**.
    Offensive Security.
    Disponível em:
    <https://www.kali.org/docs/>.
    Acesso em: 26 out. 2026.

    
- KALI LINUX.
    **Get Kali: Official Kali Linux Downloads**.
    Offensive Security.
    Disponível em:
    <https://www.kali.org/get-kali/>.
    Acesso em: 26 out. 2026.

    
- KALI LINUX.
    **Kali Linux Network Repositories**.
    Offensive Security.
    Disponível em:
    <https://www.kali.org/docs/general-use/kali-linux-sources-list-repositories/>.
    Acesso em: 26 out. 2026.

    
- KALI LINUX.
    **Kali Linux Metapackages**.
    Offensive Security.
    Disponível em:
    <https://www.kali.org/docs/general-use/metapackages/>.
    Acesso em: 26 out. 2026.

    
- KALI LINUX.
    **Kali Linux 2026.3:
    Official Release Files**.
    Offensive Security, 2026.
    Disponível em:
    <https://cdimage.kali.org/kali-2026.3/>.
    Acesso em: 26 out. 2026.

    
- KALI LINUX.
    **Kali Linux Tools**.
    Offensive Security.
    Disponível em:
    <https://www.kali.org/tools/>.
    Acesso em: 26 out. 2026.

    
- MITRE CORPORATION.
    **MITRE ATT\&CK:
    Adversarial Tactics, Techniques,
    and Common Knowledge**.
    Disponível em:
    <https://attack.mitre.org/>.
    Acesso em: 26 out. 2026.

    
- NATIONAL INSTITUTE OF STANDARDS
    AND TECHNOLOGY.
    **Guide to Integrating Forensic
    Techniques into Incident Response**.
    NIST Special Publication 800-86.
    Gaithersburg: NIST, 2006.
    Disponível em:
    <https://doi.org/10.6028/NIST.SP.800-86>.
    Acesso em: 26 out. 2026.

    
- NATIONAL INSTITUTE OF STANDARDS
    AND TECHNOLOGY.
    **Computer Security Incident Handling Guide**.
    NIST Special Publication 800-61,
    Revision 2.
    Gaithersburg: NIST, 2012.
    Disponível em:
    <https://doi.org/10.6028/NIST.SP.800-61r2>.
    Acesso em: 26 out. 2026.

    
- NATIONAL INSTITUTE OF STANDARDS
    AND TECHNOLOGY.
    **Incident Response Recommendations
    and Considerations for Cybersecurity
    Risk Management: A CSF 2.0 Community Profile**.
    NIST Special Publication 800-61,
    Revision 3.
    Gaithersburg: NIST, 2025.
    Disponível em:
    <https://doi.org/10.6028/NIST.SP.800-61r3>.
    Acesso em: 26 out. 2026.

    
- ORACLE.
    **Oracle VM VirtualBox User Manual**.
    Oracle Corporation.
    Disponível em:
    <https://www.virtualbox.org/manual/>.
    Acesso em: 26 out. 2026.

    
- SLEUTH KIT.
    **The Sleuth Kit:
    Open Source Digital Forensics Tools**.
    Disponível em:
    <https://www.sleuthkit.org/sleuthkit/>.
    Acesso em: 26 out. 2026.

    
- AUTOPSY.
    **Autopsy:
    Digital Forensics Platform**.
    Disponível em:
    <https://www.autopsy.com/>.
    Acesso em: 26 out. 2026.

    
- FOREMOST.
    **Foremost:
    File Recovery and Data Carving Tool**.
    Kali Linux Tools.
    Disponível em:
    <https://www.kali.org/tools/foremost/>.
    Acesso em: 26 out. 2026.

    
- REFACTRING.
    **Binwalk:
    Firmware Analysis Tool**.
    Repositório oficial do projeto.
    Disponível em:
    <https://github.com/ReFirmLabs/binwalk>.
    Acesso em: 26 out. 2026.

    
- VOLATILITY FOUNDATION.
    **Volatility 3:
    Advanced Memory Forensics Framework**.
    Repositório oficial do projeto.
    Disponível em:
    <https://github.com/volatilityfoundation/volatility3>.
    Acesso em: 26 out. 2026.

    
- VOLATILITY FOUNDATION.
    **Volatility 3 Documentation**.
    Disponível em:
    <https://volatility3.readthedocs.io/>.
    Acesso em: 26 out. 2026.

    
- SCARFONE, Karen;
    MELL, Peter.
    **Guide to Intrusion Detection
    and Prevention Systems (IDPS)**.
    NIST Special Publication 800-94.
    Gaithersburg: NIST, 2007.
    Disponível em:
    <https://doi.org/10.6028/NIST.SP.800-94>.
    Acesso em: 26 out. 2026.
