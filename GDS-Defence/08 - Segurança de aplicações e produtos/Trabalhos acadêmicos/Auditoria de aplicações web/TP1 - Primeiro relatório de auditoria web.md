---
tipo: trabalho-academico
titulo_original: Auditoria de Segurança em Aplicações Web —  TP1
arquivo_origem: 99 - Anexos/Auditoria_de_Segurança_em_Aplicações_Web___TP1.zip
sha256_origem: b9f4f16cf89a1558a1e503e38b511cbc59817b2dc37920c0261580c4e2a92e04
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
- area/gestao-de-vulnerabilidades-e-exposicao
tags:
- area/seguranca-de-aplicacoes-e-produtos
- tipo/trabalho-academico
- origem/anexo
- tecnologia/docker
- estudo/trabalho
- tema/auditoria-e-conformidade
- tema/seguranca-web
classificacao_revisada: true
cobertura_conteudo: completa
responsavel: gds_area_08
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
id_pratica: gds-08-b598dfaa27
titulo_pratica: Primeiro relatório de auditoria web
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/seguranca-de-aplicacoes-e-produtos
- area/red-team-e-avaliacao-de-seguranca
- area/purple-team-e-validacao-de-controles
- area/governanca-riscos-e-conformidade
- tema/seguranca-web
- tema/auditoria-e-conformidade
competencias:
- Delimitar escopo
- Classificar alertas
pre_requisitos:
- Arquitetura web
- HTTP
entrega_esperada: Plano de auditoria com diagrama de laboratório e triagem de alertas já registrados.
criterios_avaliacao:
- Descreve os componentes e os limites do ambiente autorizado.
- Justifica a prioridade de cada alerta pela qualidade da evidência.
papel_estudo: trabalho
disciplina: Auditoria de aplicações web
etapa: TP1
areas_importadas:
- area/seguranca-de-aplicacoes-e-produtos
- area/red-team-e-avaliacao-de-seguranca
- area/purple-team-e-validacao-de-controles
- area/governanca-riscos-e-conformidade
areas_de_origem:
- 12 - Gestão de vulnerabilidades e exposição
area_principal: 08 - Segurança de aplicações e produtos
ordem_etapa: 10
---
# Auditoria de aplicações web · TP1 - Primeiro relatório de auditoria web

[[00 - Início e mapas/Faculdade/Disciplina - Auditoria de aplicações web|Auditoria de aplicações web]]  ·  [[08 - Segurança de aplicações e produtos/Trabalhos acadêmicos/Auditoria de aplicações web/Mapas/Mapa mental - TP1 - Primeiro relatório de auditoria web|Mapa mental]]

Pacote original: [[99 - Anexos/Auditoria_de_Segurança_em_Aplicações_Web___TP1.zip]]. Arquivos internos: 1. SHA-256: b9f4f16cf89a1558a1e503e38b511cbc59817b2dc37920c0261580c4e2a92e04.

## Mapas relacionados

- Área principal · [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]
- Conexões · [[12 - Gestão de vulnerabilidades e exposição/Mapa - Gestão de vulnerabilidades e exposição|Gestão de vulnerabilidades e exposição]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Auditoria_de_Segurança_em_Aplicações_Web___TP1. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Auditoria_de_Segurança_em_Aplicações_Web___TP1/main.tex (104810 bytes, SHA-256 17adc8752de13ca9e2e15fb42f0aa26d7c164c6036e5d98a12059baa3db8123d)

## main.tex

\titleGM

## Introdução

Este trabalho apresenta uma análise prática do processo de *pentest* em aplicações Web, utilizando a **DVWA** como ambiente controlado e autorizado de testes. Foram abordadas as principais etapas de um teste de intrusão, a comparação entre **Burp Suite** e **OWASP ZAP**, a configuração do laboratório com **Docker** e a execução de atividades de reconhecimento, interceptação, *crawling*, varredura e geração de relatórios.

A proposta permitiu relacionar conceitos de segurança ofensiva com procedimentos práticos de identificação, validação e documentação de vulnerabilidades em aplicações Web.

% ============================================================
% ATIVIDADE 1 — O PROCESSO DE PENTEST EM APLICAÇÕES WEB
% Aplicação utilizada no laboratório: DVWA
% ============================================================

## O Processo de Pentest em Aplicações Web

A presente atividade tem como objetivo analisar o processo de teste de intrusão
(*penetration testing*) aplicado a aplicações Web, identificando suas
principais fases, objetivos, fluxo operacional e resultados esperados. Como
ambiente de laboratório, utiliza-se a aplicação **Damn Vulnerable Web
Application (DVWA)**, desenvolvida intencionalmente com vulnerabilidades para
possibilitar o estudo controlado de técnicas de segurança ofensiva.

O processo de *pentest* busca simular, de maneira controlada e autorizada,
ações que poderiam ser realizadas por um agente malicioso contra determinado
sistema. Seu propósito não consiste apenas em identificar vulnerabilidades,
mas também em determinar quais delas podem efetivamente ser exploradas, qual
seria seu impacto e quais medidas devem ser adotadas para reduzir o risco
identificado.

No laboratório desenvolvido neste trabalho, a DVWA representa o alvo autorizado.
Dessa maneira, técnicas de reconhecimento, enumeração, análise e exploração
podem ser estudadas sem direcionar os testes contra sistemas de terceiros.

% ============================================================

### fases\_pentest.txt
% ============================================================

#### Fases de um Pentest em Aplicações Web

Um teste de intrusão pode ser organizado em diferentes etapas. Embora
metodologias específicas possam apresentar nomenclaturas ou subdivisões
distintas, neste trabalho o processo foi dividido nas cinco fases solicitadas:
**reconhecimento**, **varredura**, **exploração**,
**pós-exploração** e **relatório**.

table[H]
\centering
Principais fases de um pentest em aplicações Web.
tab:fases_pentest
\small
tabularx\textwidth|p2.7cm|X|X|
\hline
**Fase** &
**Descrição** &
**Aplicação no ambiente DVWA** 
 \hline

**Reconhecimento** &
Levantamento inicial de informações sobre o alvo, tecnologias utilizadas,
serviços disponíveis, arquitetura aparente e possíveis pontos de entrada. &
Identificação do endereço da DVWA, servidor Web, páginas disponíveis,
tecnologias utilizadas e características gerais da aplicação. 
 \hline

**Varredura** &
Enumeração sistemática dos serviços, recursos, diretórios, parâmetros,
formulários e possíveis vulnerabilidades existentes no ambiente. &
Mapeamento das funcionalidades vulneráveis da DVWA e utilização de ferramentas
como Burp Suite e OWASP ZAP para observar requisições e identificar possíveis
pontos de teste. 
 \hline

**Exploração** &
Validação prática das vulnerabilidades identificadas, buscando comprovar se
podem ser utilizadas para comprometer algum requisito de segurança. &
Validação controlada de vulnerabilidades disponibilizadas pela DVWA, como
SQL Injection, XSS, CSRF, Command Injection e mecanismos de autenticação
inseguros. 
 \hline

**Pós-exploração** &
Análise do impacto obtido após uma exploração bem-sucedida, considerando
informações acessíveis e possíveis consequências para o ambiente. &
Avaliação das consequências das vulnerabilidades exploradas, verificando
quais dados, sessões ou funcionalidades poderiam ser afetados. 
 \hline

**Relatório** &
Documentação técnica e executiva das descobertas, evidências, riscos,
impactos e recomendações de mitigação. &
Registro das vulnerabilidades encontradas na DVWA, métodos utilizados,
evidências obtidas, classificação de risco e medidas recomendadas. 
 \hline

tabularx
table

#### Reconhecimento

A fase de reconhecimento representa o início do processo técnico. Nela,
procura-se compreender a superfície de ataque antes da realização de testes
mais intrusivos.

O reconhecimento pode ser dividido em:

    
- **Reconhecimento passivo:** coleta de informações sem interação
    direta significativa com o alvo;
    
    
- **Reconhecimento ativo:** interação autorizada com o sistema para
    identificar serviços, tecnologias, páginas e demais características.

Em um ambiente real, informações como domínios, subdomínios, endereços IP,
tecnologias, servidores e serviços publicados poderiam ser analisadas. No
laboratório com a DVWA, o escopo é previamente conhecido, permitindo que a
atividade se concentre na identificação das características técnicas da
aplicação.

Entre as informações relevantes encontram-se:

    
- endereço IP ou nome do host da DVWA;
    
- porta utilizada pelo servidor Web;
    
- protocolo utilizado, HTTP ou HTTPS;
    
- servidor Web identificado;
    
- tecnologias utilizadas no *backend*;
    
- mecanismos de autenticação;
    
- parâmetros controlados pelo usuário;
    
- formulários existentes;
    
- utilização de *cookies* e sessões.

O reconhecimento reduz a execução indiscriminada de testes, pois permite
direcionar as próximas etapas aos componentes efetivamente presentes na
aplicação.

#### Varredura e Enumeração

Após compreender inicialmente o ambiente, realiza-se a etapa de varredura.
Seu objetivo é ampliar o conhecimento sobre a superfície de ataque e
identificar pontos que mereçam validação manual.

No contexto de aplicações Web, essa fase pode envolver:

    
- identificação de páginas e diretórios;
    
- análise de parâmetros GET e POST;
    
- inspeção de cabeçalhos HTTP;
    
- identificação de *cookies*;
    
- análise de formulários;
    
- identificação de métodos HTTP;
    
- enumeração de funcionalidades;
    
- análise de respostas e códigos HTTP;
    
- identificação preliminar de vulnerabilidades.

Ferramentas como **Burp Suite** e **OWASP ZAP** podem atuar como
*proxies* de interceptação, possibilitando observar a comunicação entre
o navegador e a DVWA.

O fluxo básico observado pode ser representado por:

center
**Navegador**
$\longrightarrow$
**Proxy de Interceptação**
$\longrightarrow$
**DVWA**
center

A análise das requisições permite identificar quais informações são enviadas
pelo usuário e quais delas podem constituir pontos de entrada para testes
posteriores.

#### Exploração

A fase de exploração tem como finalidade verificar se as vulnerabilidades
identificadas anteriormente são realmente exploráveis. Existe, portanto,
uma diferença importante entre **detectar uma possível vulnerabilidade**
e **comprovar tecnicamente sua existência**.

Como a DVWA foi desenvolvida especificamente para treinamento, ela disponibiliza
diferentes categorias de vulnerabilidades que podem ser analisadas em ambiente
controlado.

Entre os exemplos estão:

    
- **SQL Injection:** manipulação inadequada de entradas utilizadas
    em consultas ao banco de dados;
    
    
- **Cross-Site Scripting (XSS):** inserção de conteúdo não confiável
    posteriormente interpretado pelo navegador;
    
    
- **Command Injection:** utilização insegura de entradas do usuário
    na execução de comandos do sistema;
    
    
- **Cross-Site Request Forgery (CSRF):** indução de um usuário
    autenticado à execução de uma ação não intencional;
    
    
- **File Inclusion:** inclusão inadequada de arquivos a partir de
    parâmetros controlados pelo usuário;
    
    
- **File Upload:** validação insuficiente de arquivos enviados ao
    servidor;
    
    
- **Weak Session IDs:** utilização de identificadores de sessão
    previsíveis ou inadequadamente protegidos;
    
    
- **Brute Force:** avaliação da resistência do mecanismo de
    autenticação contra múltiplas tentativas controladas.

Durante um teste profissional, a exploração deve respeitar rigorosamente o
escopo estabelecido. O objetivo é produzir evidência suficiente para demonstrar
o risco sem provocar indisponibilidade ou impactos desnecessários.

#### Pós-Exploração

A pós-exploração ocorre após a validação de uma vulnerabilidade e busca
determinar o impacto que uma exploração bem-sucedida poderia produzir.

Essa fase responde a uma questão fundamental:

center
**``O que um atacante poderia conseguir após explorar essa
vulnerabilidade?''**
center

No contexto da DVWA, podem ser avaliadas consequências como:

    
- acesso não autorizado a informações;
    
- comprometimento de credenciais;
    
- manipulação de dados;
    
- comprometimento de sessões;
    
- execução indevida de funcionalidades;
    
- acesso a recursos do servidor;
    
- possibilidade de encadeamento entre vulnerabilidades.

Um aspecto relevante consiste no **encadeamento de vulnerabilidades**.
Uma vulnerabilidade considerada isoladamente de menor gravidade pode fornecer
informações necessárias para explorar outra vulnerabilidade mais crítica.

Pode-se representar esse princípio da seguinte maneira:

center
**Vulnerabilidade A**
$\rightarrow$
**Informação obtida**
$\rightarrow$
**Vulnerabilidade B**
$\rightarrow$
**Impacto ampliado**
center

Assim, a pós-exploração contribui diretamente para uma classificação de risco
mais próxima das consequências reais para a organização.

#### Relatório

A última fase consiste na elaboração do relatório do teste de intrusão. O
relatório representa um dos principais resultados do *pentest*, pois
transforma as descobertas técnicas em informações que podem ser utilizadas
para tomada de decisão e correção das vulnerabilidades.

Para cada vulnerabilidade identificada, recomenda-se registrar:

    
- identificação da vulnerabilidade;
    
- descrição técnica;
    
- ativo ou funcionalidade afetada;
    
- evidências;
    
- procedimento utilizado para validação;
    
- impacto potencial;
    
- probabilidade de exploração;
    
- classificação de severidade;
    
- recomendação de mitigação.

As evidências devem demonstrar a existência do problema sem incluir dados
desnecessários. Capturas de tela, requisições HTTP, respostas do servidor e
registros das ferramentas podem ser utilizados para fundamentar tecnicamente
as conclusões.

% ============================================================

### objetivos\_fases.txt
% ============================================================

#### Objetivos e Resultados Esperados de Cada Fase

Cada fase do teste possui um objetivo específico e produz informações utilizadas
pela etapa seguinte. A relação entre objetivo e resultado esperado encontra-se
apresentada na Tabela tab:objetivos_fases.

table[H]
\centering
Objetivos e resultados esperados das fases do pentest.
tab:objetivos_fases
\small
tabularx\textwidth|p2.7cm|X|X|
\hline
**Fase** &
**Objetivo** &
**Resultado esperado** 
 \hline

**Reconhecimento** &
Obter informações suficientes para compreender o alvo e sua superfície de
ataque. &
Inventário inicial contendo tecnologias, endereços, serviços e possíveis
pontos de entrada. 
 \hline

**Varredura** &
Mapear detalhadamente recursos e identificar potenciais vulnerabilidades. &
Lista priorizada de páginas, parâmetros, serviços e possíveis falhas que
necessitam de validação. 
 \hline

**Exploração** &
Comprovar de forma controlada se as vulnerabilidades identificadas podem ser
exploradas. &
Evidências técnicas demonstrando vulnerabilidades confirmadas e seus efeitos
imediatos. 
 \hline

**Pós-exploração** &
Determinar o impacto real ou potencial após o comprometimento inicial. &
Descrição dos recursos afetados, dados acessíveis e possíveis caminhos para
ampliação do comprometimento. 
 \hline

**Relatório** &
Comunicar as descobertas e fornecer informações suficientes para correção e
tomada de decisão. &
Documento contendo vulnerabilidades, evidências, riscos, impactos e
recomendações de mitigação. 
 \hline

tabularx
table

Observa-se que as fases possuem relação de dependência. O reconhecimento
orienta a varredura; a varredura identifica candidatos para exploração; a
exploração fornece elementos para avaliação do impacto; e todas as evidências
obtidas alimentam o relatório final.

Essa relação pode ser sintetizada por:

center

0.94\textwidth
\centering
**Reconhecimento**
$\longrightarrow$
**Varredura**
$\longrightarrow$
**Exploração**
$\longrightarrow$
**Pós-Exploração**
$\longrightarrow$
**Relatório**

center

No ambiente DVWA, essa sequência possibilita desenvolver uma metodologia
repetível, evitando que o teste seja reduzido à execução aleatória de
ferramentas ou tentativas de exploração sem planejamento.

% ============================================================

### fluxo\_operacional.txt
% ============================================================

#### Fluxo Operacional do Processo Completo

Considerando o ambiente de laboratório baseado na DVWA, estabeleceu-se o
seguinte fluxo operacional simplificado:

    
- **Definição e validação do escopo**

    Confirma-se que a DVWA constitui o alvo autorizado e são definidos os
    endereços, serviços e funcionalidades incluídos no teste.

    
- **Preparação do ambiente**

    Verifica-se a disponibilidade da aplicação, conectividade e isolamento do
    laboratório utilizado durante os testes.

    
- **Reconhecimento inicial**

    São identificados endereço do alvo, servidor Web, tecnologias e
    características gerais da aplicação.

    
- **Mapeamento da superfície Web**

    São analisadas páginas, diretórios, formulários, parâmetros, sessões,
    *cookies* e demais recursos acessíveis.

    
- **Configuração do proxy**

    O navegador é configurado para utilizar Burp Suite ou OWASP ZAP,
    possibilitando a inspeção do tráfego HTTP entre cliente e DVWA.

    
- **Interceptação de requisições**

    Requisições legítimas são capturadas para compreender os parâmetros
    utilizados e o funcionamento normal de cada funcionalidade.

    
- **Identificação de possíveis vulnerabilidades**

    Os pontos de entrada são analisados buscando falhas relacionadas à
    validação, autenticação, autorização, gerenciamento de sessão e
    configuração.

    
- **Validação manual**

    Os possíveis problemas encontrados são reproduzidos de maneira controlada
    para reduzir falsos positivos.

    
- **Exploração controlada**

    Vulnerabilidades confirmadas são utilizadas somente até o nível necessário
    para demonstrar sua existência e impacto.

    
- **Avaliação de pós-exploração**

    Determina-se quais dados, recursos ou funcionalidades poderiam ser
    comprometidos a partir das falhas validadas.

    
- **Classificação dos riscos**

    As vulnerabilidades são priorizadas considerando fatores como impacto,
    probabilidade, facilidade de exploração e criticidade do ativo.

    
- **Coleta das evidências**

    São armazenadas capturas de tela, requisições, respostas e demais
    informações necessárias para comprovar os resultados.

    
- **Elaboração das recomendações**

    Para cada vulnerabilidade são apresentadas medidas técnicas capazes de
    eliminar ou reduzir o risco identificado.

    
- **Produção do relatório**

    Os resultados são organizados em documento técnico contendo escopo,
    metodologia, vulnerabilidades, evidências, riscos e recomendações.

    
- **Reteste**

    Após eventual correção, as vulnerabilidades podem ser novamente avaliadas
    para verificar se a mitigação implementada foi efetiva.

Dessa forma, o processo completo pode ser resumido como:

center
**Escopo**
$\rightarrow$
**Reconhecimento**
$\rightarrow$
**Mapeamento**
$\rightarrow$
**Análise**
$\rightarrow$
**Exploração**
$\rightarrow$
**Impacto**
$\rightarrow$
**Relatório**
$\rightarrow$
**Reteste**
center

Esse fluxo demonstra que o *pentest* constitui um processo estruturado
e não simplesmente a utilização isolada de ferramentas de exploração.

% ============================================================

### tipos\_pentest.txt
% ============================================================

#### Pentest Black-Box, Gray-Box e White-Box

Os testes de intrusão também podem ser classificados conforme o nível de
conhecimento e acesso disponibilizado ao profissional responsável pela
avaliação.

As três abordagens analisadas são *black-box*, *gray-box* e
*white-box*.

Black-Box

No modelo *black-box*, o profissional recebe pouca ou nenhuma informação
interna sobre o alvo. A abordagem busca representar, em maior grau, a perspectiva
de um agente externo que precisa descobrir inicialmente a superfície de ataque.

O profissional pode não receber:

    
- código-fonte;
    
- documentação interna;
    
- arquitetura detalhada;
    
- credenciais;
    
- informações sobre banco de dados;
    
- detalhes da infraestrutura.

Essa abordagem valoriza especialmente as fases de reconhecimento e enumeração.

Gray-Box

No modelo *gray-box*, o profissional recebe conhecimento parcial sobre
o ambiente. É possível, por exemplo, disponibilizar uma conta de usuário comum,
documentação parcial ou informações específicas sobre a arquitetura.

Esse modelo permite avaliar cenários nos quais o atacante já possui determinado
nível de acesso, incluindo situações relacionadas a:

    
- usuário autenticado malicioso;
    
- credenciais comprometidas;
    
- abuso de permissões;
    
- falhas de autorização;
    
- escalada de privilégios.

No contexto da DVWA, uma avaliação realizada com credenciais válidas e
conhecimento parcial das funcionalidades pode representar um cenário
*gray-box*.

White-Box

No modelo *white-box*, o profissional possui amplo conhecimento do
ambiente. Podem ser disponibilizados código-fonte, arquitetura, credenciais,
documentação e informações de configuração.

Essa abordagem permite uma análise mais profunda dos mecanismos internos da
aplicação, sendo particularmente eficiente para encontrar problemas que
poderiam exigir grande quantidade de tempo para serem descobertos
exclusivamente por testes externos.

table[H]
\centering
Comparação entre Black-Box, Gray-Box e White-Box.
tab:tipos_pentest
\small
tabularx\textwidth|p2.6cm|X|X|X|
\hline
**Critério** &
**Black-Box** &
**Gray-Box** &
**White-Box** 
 \hline

**Conhecimento prévio** &
Muito baixo ou inexistente. &
Parcial. &
Elevado ou completo. 
 \hline

**Credenciais** &
Normalmente não fornecidas inicialmente. &
Credenciais limitadas podem ser fornecidas. &
Podem ser fornecidas múltiplas contas e níveis de acesso. 
 \hline

**Código-fonte** &
Não disponível. &
Normalmente limitado ou indisponível. &
Pode estar completamente disponível. 
 \hline

**Reconhecimento** &
Possui elevada importância. &
Importância intermediária. &
Pode ser reduzido devido às informações fornecidas. 
 \hline

**Profundidade** &
Limitada pelo tempo necessário para descobrir informações. &
Equilibra realismo e profundidade. &
Permite elevada profundidade técnica. 
 \hline

**Perspectiva simulada** &
Atacante externo sem conhecimento prévio. &
Usuário autenticado ou atacante com conhecimento parcial. &
Avaliação técnica com amplo conhecimento interno. 
 \hline

**Aplicação na DVWA** &
O avaliador recebe apenas o endereço da aplicação e inicia o reconhecimento. &
O avaliador recebe acesso à DVWA e algumas informações sobre o ambiente. &
O avaliador possui acesso ao código, configuração e arquitetura completa do
laboratório. 
 \hline

tabularx
table

Não existe uma modalidade universalmente superior às demais. A escolha depende
dos objetivos da avaliação.

O *black-box* fornece maior proximidade com determinados cenários de
ataque externo, enquanto o *white-box* favorece maior cobertura técnica.
O *gray-box*, por sua vez, estabelece um equilíbrio entre essas duas
abordagens e pode representar adequadamente cenários envolvendo usuários
autenticados ou credenciais previamente comprometidas.

No laboratório com a DVWA, as três abordagens podem ser reproduzidas alterando
apenas as informações disponibilizadas ao avaliador antes do início da
atividade.

% ============================================================

### flag\_atividade1.txt
% ============================================================

#### Flag de Conclusão da Atividade

Após a documentação das fases, objetivos, fluxo operacional e modalidades de
teste de intrusão, registra-se a *flag* correspondente à conclusão da
primeira atividade.

center

0.75\textwidth
\centering
**Processo de pentest web analisado**

center

A análise realizada demonstra que um teste de intrusão em aplicações Web deve
seguir uma metodologia estruturada, iniciando pela compreensão do alvo e
evoluindo progressivamente para a identificação e validação de vulnerabilidades.

No cenário baseado na DVWA, esse processo possibilita relacionar conceitos
teóricos de segurança ofensiva com atividades práticas de reconhecimento,
análise de tráfego, identificação de vulnerabilidades, exploração controlada,
avaliação de impacto e documentação técnica. Dessa forma, estabelece-se a base
metodológica necessária para as atividades posteriores envolvendo
**Burp Suite**, **OWASP ZAP**, **Docker**, reconhecimento
automatizado e elaboração de relatórios de segurança.

% ============================================================
% ATIVIDADE 2 — COMPARAÇÃO ENTRE BURP SUITE E OWASP ZAP
% Aplicação utilizada no laboratório: DVWA
% ============================================================

## Comparação entre Burp Suite e OWASP ZAP

A presente atividade tem como objetivo comparar as funcionalidades das
ferramentas **Burp Suite Community Edition** e **OWASP ZAP**,
identificando equivalências, diferenças práticas e limitações existentes
durante a realização de testes de segurança em aplicações Web.

Como ambiente de testes, utiliza-se a aplicação **Damn Vulnerable Web
Application (DVWA)**, executada em ambiente controlado e autorizado. A DVWA
permite avaliar de maneira prática recursos das duas ferramentas relacionados
à interceptação de tráfego HTTP, manipulação de requisições, enumeração,
*fuzzing*, análise de vulnerabilidades e mapeamento da superfície de
ataque.

As duas ferramentas podem operar como *intercepting proxies*, posicionando-se
entre o navegador e a aplicação Web:

center

0.90\textwidth
\centering
**Navegador**
$\longrightarrow$
**Burp Suite / OWASP ZAP**
$\longrightarrow$
**DVWA**

center

Esse posicionamento permite visualizar, modificar e encaminhar as requisições
HTTP produzidas durante a interação com a aplicação, tornando ambas adequadas
para atividades de análise dinâmica de segurança.

% ============================================================

### equivalencias\_burp\_zap.txt
% ============================================================

#### Principais Equivalências entre Burp Suite e OWASP ZAP

Embora Burp Suite e OWASP ZAP utilizem nomenclaturas diferentes para algumas
funcionalidades, grande parte das atividades realizadas durante um teste de
segurança possui ferramentas equivalentes.

A Tabela tab:equivalencias_burp_zap apresenta um mapeamento das principais
funcionalidades utilizadas durante a avaliação da DVWA.

table[H]
\centering
Equivalências funcionais entre Burp Suite e OWASP ZAP.
tab:equivalencias_burp_zap
\small
tabularx\textwidth|p3.2cm|p3.2cm|X|
\hline
**Burp Suite** &
**OWASP ZAP** &
**Finalidade** 
 \hline

**Proxy** &
**Intercepting Proxy** &
Interceptação das requisições e respostas HTTP/HTTPS transmitidas entre o
navegador e a aplicação. 
 \hline

**HTTP History** &
**History** &
Registro das requisições e respostas observadas durante a navegação pela
aplicação. 
 \hline

**Target / Site Map** &
**Sites Tree** &
Organização dos hosts, diretórios, páginas, parâmetros e recursos encontrados
durante o mapeamento da aplicação. 
 \hline

**Repeater** &
**Requester / Manual Request Editor** &
Reenvio e modificação manual de requisições HTTP para avaliar diferentes
entradas e comportamentos da aplicação. 
 \hline

**Intruder** &
**Fuzzer** &
Automação do envio de diversos valores ou *payloads* para pontos
específicos de uma requisição. 
 \hline

**Decoder** &
**Encode/Decode/Hash** &
Codificação, decodificação e transformação de dados utilizados durante os
testes. 
 \hline

**Comparer** &
**Compare** &
Comparação entre respostas ou conjuntos de dados para identificar diferenças
relevantes. 
 \hline

**Proxy Match and Replace** &
**Replacer** &
Substituição automática de valores em requisições ou respostas HTTP. 
 \hline

**Scanner Professional** &
**Active Scanner** &
Realização de testes automatizados para identificar vulnerabilidades na
aplicação Web. 
 \hline

**Crawler / Discovery** &
**Traditional Spider / AJAX Spider** &
Descoberta automática de páginas, links e recursos pertencentes à aplicação. 
 \hline

**Logger** &
**History / HTTP Messages** &
Registro e análise das mensagens HTTP processadas durante o teste. 
 \hline

**Extensions / BApp Store** &
**Add-ons / Marketplace** &
Ampliação das funcionalidades por meio de módulos adicionais. 
 \hline

tabularx
table

No cenário com a DVWA, essas equivalências permitem realizar praticamente o
mesmo fluxo básico de análise manual utilizando qualquer uma das ferramentas.

Por exemplo, ao acessar uma funcionalidade da DVWA através do navegador, a
requisição pode ser interceptada por ambas as soluções:

```bash
GET /DVWA/vulnerabilities/sqli/?id=1&Submit=Submit HTTP/1.1
Host: dvwa
Cookie: PHPSESSID=...; security=low
```
A partir dessa requisição, o avaliador pode:

    
- analisar os parâmetros enviados;
    
- visualizar os *cookies* de sessão;
    
- modificar o valor do parâmetro id;
    
- reenviar a requisição;
    
- comparar diferentes respostas;
    
- encaminhar parâmetros para ferramentas de *fuzzing*;
    
- registrar evidências da vulnerabilidade identificada.

Portanto, embora a interface e a nomenclatura sejam diferentes, existe uma
correspondência significativa entre as funcionalidades das duas ferramentas.

% ============================================================

### diferencas\_praticas.txt
% ============================================================

#### Diferenças Práticas entre Burp Suite e OWASP ZAP

As diferenças entre Burp Suite e OWASP ZAP tornam-se mais evidentes quando
são avaliadas três funcionalidades essenciais para o laboratório:
**proxy**, **scanner** e **fuzzer**.

% ------------------------------------------------------------

#### Proxy de Interceptação
% ------------------------------------------------------------

Tanto o Burp Suite quanto o OWASP ZAP podem ser configurados como proxies HTTP
entre o navegador e a DVWA.

O fluxo utilizado no laboratório pode ser representado como:

center
**Navegador**
$\rightarrow$
**127.0.0.1:8080**
$\rightarrow$
**Proxy**
$\rightarrow$
**DVWA**
center

No **Burp Suite**, a interceptação é realizada principalmente através do
módulo *Proxy*. Durante a utilização da DVWA, uma requisição pode ser
interrompida antes de chegar ao servidor, permitindo que parâmetros,
cabeçalhos e *cookies* sejam alterados.

O fluxo normalmente utilizado consiste em:

    
- acessar a DVWA pelo navegador;
    
- interceptar a requisição utilizando o Proxy;
    
- analisar os parâmetros;
    
- encaminhar a requisição ao Repeater ou Intruder;
    
- modificar valores;
    
- reenviar a requisição;
    
- analisar a resposta produzida pela DVWA.

O **OWASP ZAP** realiza processo equivalente através de seu
*intercepting proxy*. As mensagens capturadas são registradas no
histórico e podem ser posteriormente utilizadas por outras funcionalidades
da ferramenta.

Em ambos os casos podem ser analisados:

    
- método HTTP;
    
- caminho solicitado;
    
- parâmetros GET e POST;
    
- cabeçalhos HTTP;
    
- *cookies*;
    
- identificadores de sessão;
    
- códigos de resposta;
    
- conteúdo retornado pelo servidor.

A principal diferença prática está relacionada à organização da interface e
à integração com as demais ferramentas de cada plataforma.

% ------------------------------------------------------------

#### Scanner de Vulnerabilidades
% ------------------------------------------------------------

Uma das diferenças mais relevantes entre as versões gratuitas ocorre no
processo de varredura automatizada.

O **OWASP ZAP** disponibiliza recursos de *Active Scan*, permitindo
que o avaliador execute testes automatizados contra um alvo autorizado.

No laboratório, por exemplo, após identificar a DVWA na árvore de sites, pode-se
selecionar o alvo e iniciar uma análise ativa.

De maneira simplificada, o processo realizado pelo scanner pode ser
representado como:

center
**URL identificada**
$\rightarrow$
**Parâmetros**
$\rightarrow$
**Payloads de teste**
$\rightarrow$
**Respostas**
$\rightarrow$
**Alertas**
center

O ZAP modifica automaticamente determinados parâmetros e avalia as respostas
obtidas, procurando comportamentos associados a vulnerabilidades conhecidas.

Entre os possíveis resultados encontram-se alertas relacionados a:

    
- ausência de cabeçalhos de segurança;
    
- configurações inseguras;
    
- exposição de informações;
    
- Cross-Site Scripting;
    
- SQL Injection;
    
- parâmetros manipuláveis;
    
- problemas relacionados a sessões;
    
- outras vulnerabilidades detectáveis dinamicamente.

O **Burp Suite Community Edition**, por outro lado, possui foco
consideravelmente maior no teste manual. A funcionalidade completa de
*Burp Scanner* está associada às edições comerciais da plataforma.

Dessa forma, no laboratório proposto, uma combinação particularmente útil
consiste em:

center

0.88\textwidth
\centering
**Burp Community**
$\rightarrow$
Análise manual
\qquad
**ZAP**
$\rightarrow$
Análise manual + automatizada

center

Isso permite utilizar os resultados automatizados do ZAP como apoio ao processo
de análise, mantendo a validação manual das descobertas.

% ------------------------------------------------------------

#### Fuzzer e Intruder
% ------------------------------------------------------------

Outra funcionalidade importante consiste no envio automatizado de diferentes
entradas para determinado parâmetro.

No Burp Suite, essa função é tradicionalmente associada ao
**Intruder**.

Considerando uma requisição da DVWA:

```bash
POST /DVWA/login.php HTTP/1.1
Host: dvwa
Content-Type: application/x-www-form-urlencoded

username=admin&password=teste&Login=Login
```
O avaliador poderia selecionar campos específicos como posições de teste e
utilizar diferentes valores para observar mudanças nas respostas.

De forma conceitual:

center
password= $\$VALOR\$_posição testada$
center

O OWASP ZAP fornece funcionalidade correspondente por meio do
**Fuzzer**. Uma requisição existente pode ser selecionada e um ou mais
campos podem receber conjuntos de *payloads*.

O processo pode ser representado da seguinte forma:

center
**Requisição original**
$\rightarrow$
**Selecionar parâmetro**
$\rightarrow$
**Definir payloads**
$\rightarrow$
**Fuzzing**
$\rightarrow$
**Comparar respostas**
center

Em ambos os casos, o objetivo não deve ser simplesmente gerar grande quantidade
de requisições, mas identificar diferenças significativas no comportamento da
aplicação.

Entre os elementos que podem ser comparados estão:

    
- código HTTP;
    
- tamanho da resposta;
    
- tempo de resposta;
    
- conteúdo retornado;
    
- mensagens de erro;
    
- redirecionamentos;
    
- presença ou ausência de determinadas palavras.

% ------------------------------------------------------------

#### Comparação das Diferenças Práticas
% ------------------------------------------------------------

table[H]
\centering
Diferenças práticas observadas entre Burp Suite e OWASP ZAP.
tab:diferencas_praticas
\small
tabularx\textwidth|p2.5cm|X|X|
\hline
**Recurso** &
**Burp Suite Community** &
**OWASP ZAP** 
 \hline

**Proxy** &
Excelente suporte para interceptação e manipulação manual de requisições,
com integração direta com ferramentas como Repeater e Intruder. &
Permite interceptação e modificação de tráfego, além da integração com
histórico, árvore de sites e scanners. 
 \hline

**Scanner** &
O scanner automatizado completo não constitui um recurso principal da edição
Community, sendo associado às versões comerciais. &
Disponibiliza Active Scan gratuitamente, possibilitando testes automatizados
contra aplicações autorizadas. 
 \hline

**Fuzzer** &
Intruder permite automatizar a alteração de parâmetros, porém a edição
Community possui limitações quando comparada ao desempenho e recursos das
edições comerciais. &
Fuzzer disponível através do projeto e de seus complementos, permitindo
automatizar testes com diferentes conjuntos de payloads. 
 \hline

**Automação** &
Mais limitada na Community quando comparada às funcionalidades profissionais
do ecossistema Burp. &
Possui forte suporte à automação, inclusive através de API, linha de comando,
scripts e Automation Framework. 
 \hline

**Extensibilidade** &
Possui extensões por meio da BApp Store e APIs da plataforma. &
Possui arquitetura baseada em add-ons e projeto aberto à extensão e
contribuição da comunidade. 
 \hline

tabularx
table

% ============================================================

### limitacoes.txt
% ============================================================

#### Principais Limitações das Versões Gratuitas

A comparação entre as ferramentas exige atenção a uma diferença conceitual
importante: o **Burp Suite Community Edition** constitui a edição gratuita
de uma plataforma comercial, enquanto o **OWASP ZAP** é uma ferramenta
gratuita e de código aberto.

Essa diferença influencia diretamente a disponibilidade de determinadas
funcionalidades.

Limitações do Burp Suite Community Edition

Entre as principais limitações práticas observadas no contexto deste
laboratório encontram-se:

    
- **Ausência do scanner automatizado completo:**
    a edição Community é direcionada principalmente às atividades manuais,
    enquanto os recursos avançados de scanning pertencem às ofertas
    profissionais;

    
- **Limitações do Intruder:**
    embora o Intruder esteja disponível para testes manuais e educacionais,
    recursos e desempenho superiores estão associados à edição Professional;

    
- **Menor capacidade de automação integrada:**
    diversos fluxos profissionais destinados à automação de grandes avaliações
    encontram-se associados às edições comerciais;

    
- **Funcionalidades profissionais adicionais:**
    determinadas capacidades avançadas relacionadas a scanning, colaboração
    e produtividade não fazem parte da Community Edition.

Apesar dessas restrições, a edição Community continua sendo extremamente útil
para atividades manuais de segurança.

No ambiente DVWA, podem ser utilizadas normalmente ferramentas como:

    
- Proxy;
    
- HTTP History;
    
- Target;
    
- Repeater;
    
- Decoder;
    
- Comparer;
    
- Intruder em sua modalidade disponível na Community.

Essas funcionalidades são suficientes para realizar grande quantidade de
testes manuais.

Limitações do OWASP ZAP

No caso do ZAP, as limitações não são impostas por uma separação comercial
entre versão gratuita e versão profissional. Entretanto, isso não significa
que a ferramenta seja capaz de identificar automaticamente todas as
vulnerabilidades existentes.

Entre as limitações práticas encontram-se:

    
- **Falsos positivos:**
    alertas produzidos automaticamente necessitam de validação manual;

    
- **Falsos negativos:**
    determinadas vulnerabilidades podem não ser identificadas pelo scanner;

    
- **Dependência de contexto:**
    aplicações que exigem autenticação, fluxos complexos ou estados específicos
    podem necessitar de configurações adicionais;

    
- **Vulnerabilidades de lógica de negócio:**
    falhas dependentes da interpretação do fluxo da aplicação são
    particularmente difíceis de identificar automaticamente;

    
- **Cobertura dependente do crawling:**
    recursos não descobertos pelos mecanismos de navegação podem permanecer
    fora da análise;

    
- **Necessidade de configuração:**
    contextos, autenticação, usuários, políticas de scan e demais parâmetros
    devem ser configurados adequadamente para avaliações mais completas.

Consequentemente, mesmo dispondo de scanner automatizado, o ZAP não substitui
a análise realizada pelo profissional.

Pode-se estabelecer o seguinte princípio:

center

0.82\textwidth
\centering
**Scanner automatizado**
$\neq$
**Pentest completo**

center

Um scanner identifica comportamentos potencialmente vulneráveis. O
*pentest*, entretanto, precisa interpretar contexto, impacto,
probabilidade, regras de negócio e possíveis encadeamentos entre falhas.

% ============================================================

### tabela\_comparativa.md
% ============================================================

#### Tabela Comparativa entre Burp Suite e OWASP ZAP

Embora a etapa original solicite uma tabela em Markdown, para manter todas as
entregas em um único documento foi criada a Tabela tab:comparativo_final
em formato \LaTeX.

table[H]
\centering
Comparativo geral entre Burp Suite Community e OWASP ZAP.
tab:comparativo_final
\small
tabularx\textwidth|p3.4cm|X|X|
\hline
**Característica** &
**Burp Suite Community** &
**OWASP ZAP** 
 \hline

**Licenciamento** &
Gratuito, porém proprietário. &
Gratuito e de código aberto. 
 \hline

**Proxy HTTP/HTTPS** &
Sim. &
Sim. 
 \hline

**Interceptação** &
Sim. &
Sim. 
 \hline

**Histórico HTTP** &
Sim. &
Sim. 
 \hline

**Mapa da aplicação** &
Target / Site Map. &
Sites Tree. 
 \hline

**Requisições manuais** &
Repeater. &
Requester / editor de mensagens. 
 \hline

**Fuzzing** &
Intruder. &
Fuzzer. 
 \hline

**Scanner ativo gratuito** &
Limitado em comparação à funcionalidade de scanning disponibilizada nas
edições profissionais. &
Sim. 
 \hline

**Spider / Crawling** &
Mapeamento principalmente associado à navegação e recursos disponíveis na
edição utilizada. &
Traditional Spider e AJAX Spider. 
 \hline

**Codificação/decodificação** &
Decoder. &
Encode/Decode/Hash. 
 \hline

**Extensões** &
BApp Store. &
Marketplace / Add-ons. 
 \hline

**Automação** &
Possível, porém os recursos mais avançados fazem parte do ecossistema
profissional. &
API, scripts, Docker, linha de comando e Automation Framework. 
 \hline

**Código-fonte** &
Fechado. &
Aberto. 
 \hline

**Adequação à DVWA** &
Muito adequada para aprendizado e validação manual detalhada. &
Muito adequada para mapeamento, testes manuais e scans automatizados. 
 \hline

**Principal vantagem** &
Fluxo de trabalho eficiente para análise manual e manipulação detalhada de
requisições. &
Ampla quantidade de recursos gratuitos, automação e scanner integrado. 
 \hline

**Principal limitação** &
Recursos avançados de scanning e automação encontram-se principalmente nas
edições comerciais. &
Resultados automatizados dependem de configuração e validação manual para
redução de falsos positivos e negativos. 
 \hline

tabularx
table

% ------------------------------------------------------------

#### Aplicação das Ferramentas na DVWA
% ------------------------------------------------------------

Para demonstrar a complementaridade entre as duas ferramentas, foi definido um
fluxo hipotético de avaliação da DVWA.

    
- **Acesso inicial à DVWA**

    O navegador acessa a aplicação vulnerável executada no ambiente controlado.

    
- **Interceptação com Burp Suite**

    O Burp Proxy é utilizado para capturar as requisições produzidas durante a
    navegação.

    
- **Análise manual**

    Parâmetros relevantes são enviados ao Repeater para realização de testes
    controlados.

    
- **Testes de múltiplas entradas**

    Quando necessário, o Intruder pode ser utilizado para automatizar alterações
    controladas nos parâmetros selecionados.

    
- **Mapeamento utilizando OWASP ZAP**

    A aplicação é navegada através do proxy do ZAP para alimentar a árvore de
    sites.

    
- **Crawling**

    O Spider pode ser utilizado para descobrir recursos adicionais pertencentes
    à aplicação.

    
- **Active Scan**

    Como o alvo corresponde à DVWA local e autorizada, o scanner ativo pode ser
    executado para identificar possíveis vulnerabilidades.

    
- **Validação manual**

    Os alertas encontrados pelo ZAP são verificados manualmente através do
    próprio ZAP ou do Burp Suite.

    
- **Coleta de evidências**

    As requisições, respostas e alertas relevantes são registrados para
    utilização posterior no relatório técnico.

O processo pode ser sintetizado da seguinte maneira:

center

0.94\textwidth
\centering
**DVWA**
$\rightarrow$
**Interceptação**
$\rightarrow$
**Mapeamento**
$\rightarrow$
**Fuzzing**
$\rightarrow$
**Active Scan**
$\rightarrow$
**Validação Manual**
$\rightarrow$
**Evidências**

center

% ------------------------------------------------------------

#### Exemplo Prático com SQL Injection na DVWA
% ------------------------------------------------------------

Para exemplificar a utilização das duas ferramentas, considera-se o módulo
*SQL Injection* da DVWA.

Inicialmente, uma interação legítima pode produzir uma requisição semelhante a:

```bash
GET /DVWA/vulnerabilities/sqli/?id=1&Submit=Submit HTTP/1.1
Host: dvwa
Cookie: PHPSESSID=SESSAO; security=low
```
No **Burp Suite**, essa requisição pode ser:

    
- capturada no Proxy;
    
- visualizada no HTTP History;
    
- enviada ao Repeater;
    
- modificada manualmente;
    
- reenviada diversas vezes;
    
- utilizada como base para testes no Intruder.

No **OWASP ZAP**, a mesma interação pode ser:

    
- registrada no histórico;
    
- adicionada à árvore de sites;
    
- analisada passivamente;
    
- utilizada pelo Fuzzer;
    
- submetida ao Active Scanner;
    
- registrada como alerta quando um comportamento potencialmente
    vulnerável for identificado.

Esse exemplo demonstra uma diferença operacional importante: o Burp Suite
Community apresenta uma abordagem especialmente conveniente para
**investigação manual**, enquanto o OWASP ZAP adiciona ao processo uma
capacidade significativa de **automação gratuita**.

Isso não significa que uma ferramenta substitua necessariamente a outra.
Durante um teste autorizado, ambas podem ser empregadas de maneira complementar.

% ------------------------------------------------------------

#### Exemplo Prático com XSS na DVWA
% ------------------------------------------------------------

Outro exemplo é a funcionalidade de *Cross-Site Scripting* disponível
na DVWA.

Um parâmetro enviado pela aplicação pode assumir formato semelhante a:

```bash
GET /DVWA/vulnerabilities/xss_r/?name=Gabriel HTTP/1.1
Host: dvwa
Cookie: PHPSESSID=SESSAO; security=low
```
O parâmetro name representa uma entrada controlada pelo usuário.

Com o Burp Suite, o avaliador pode encaminhar a requisição ao Repeater e
substituir manualmente esse conteúdo por diferentes entradas de teste.

Com o ZAP, o mesmo parâmetro pode ser selecionado para *fuzzing* ou
avaliado durante um Active Scan.

O ponto central do teste consiste em determinar se a aplicação realiza
tratamento adequado da entrada antes de incorporá-la à resposta HTML.

Esse processo demonstra novamente a complementaridade existente entre:

    
- **análise manual**;
    
- **manipulação de parâmetros**;
    
- **automação**;
    
- **validação dos resultados**.

% ------------------------------------------------------------

#### Comparação do Fluxo de Trabalho
% ------------------------------------------------------------

table[H]
\centering
Exemplo de fluxo de trabalho utilizando a DVWA.
tab:workflow_dvwa
\small
tabularx\textwidth|p3cm|X|X|
\hline
**Atividade** &
**Burp Suite** &
**OWASP ZAP** 
 \hline

Acessar DVWA &
Proxy &
Proxy 
 \hline

Capturar tráfego &
Proxy / HTTP History &
History 
 \hline

Mapear aplicação &
Target / Site Map &
Sites Tree 
 \hline

Descobrir páginas &
Navegação e recursos de mapeamento &
Spider / AJAX Spider 
 \hline

Modificar requisição &
Repeater &
Requester / editor manual 
 \hline

Enviar vários payloads &
Intruder &
Fuzzer 
 \hline

Executar scanner automático &
Recursos completos associados às edições comerciais &
Active Scan 
 \hline

Analisar resultados &
Análise predominantemente manual na Community &
Alerts + validação manual 
 \hline

Gerar evidências &
HTTP History e ferramentas manuais &
History, Sites e Alerts 
 \hline

tabularx
table

% ============================================================

### flag\_atividade2.txt
% ============================================================

#### Flag de Conclusão da Atividade

Após a análise das equivalências, diferenças e limitações das ferramentas,
registra-se a *flag* correspondente à conclusão da segunda atividade.

center

0.75\textwidth
\centering
**Burp Suite e OWASP ZAP comparados**

center

A análise demonstra que **Burp Suite Community Edition** e
**OWASP ZAP** possuem diversas funcionalidades equivalentes, porém
apresentam diferenças relevantes quanto à maneira como os testes são
executados.

No ambiente com a DVWA, o Burp Suite Community apresenta grande utilidade para
interceptação, manipulação e validação manual das requisições. O OWASP ZAP,
por sua vez, acrescenta recursos gratuitos de *crawling*,
*fuzzing*, análise passiva, análise ativa e automação.

Por esse motivo, as ferramentas podem ser utilizadas de maneira complementar.
O ZAP pode auxiliar na descoberta automatizada de possíveis vulnerabilidades,
enquanto a análise manual realizada com Burp Suite ou com as ferramentas
manuais do próprio ZAP pode determinar se os alertas correspondem efetivamente
a vulnerabilidades exploráveis.

Independentemente da ferramenta utilizada, os resultados produzidos
automaticamente não devem ser considerados conclusivos sem validação técnica.
A capacidade de interpretar requisições, compreender a lógica da aplicação e
determinar o impacto real das vulnerabilidades permanece como responsabilidade
do profissional responsável pelo teste.

% ============================================================
% ATIVIDADE 3 — CONFIGURAÇÃO DO AMBIENTE DE TESTES
% Aplicação vulnerável utilizada: DVWA
% ============================================================

## Configuração do Ambiente de Testes

A terceira atividade tem como objetivo configurar e validar um ambiente
controlado para testes de segurança em aplicações Web, integrando
**Burp Suite Community Edition**, **OWASP ZAP**,
**Docker** e a aplicação vulnerável **Damn Vulnerable Web
Application (DVWA)**.

O ambiente foi projetado exclusivamente para fins acadêmicos e permite a
execução controlada de atividades de interceptação, análise de requisições,
manipulação de parâmetros, reconhecimento e identificação de vulnerabilidades.

A arquitetura utilizada pode ser representada da seguinte maneira:

center

0.92\textwidth
\centering

**Navegador**

$\downarrow$

**Burp Suite / OWASP ZAP**

$\downarrow$

**Docker**

$\downarrow$

**DVWA**

$\downarrow$

**Apache + PHP + Banco de Dados**

center

O isolamento da DVWA através de contêineres permite que as vulnerabilidades
existentes sejam analisadas sem direcionar os testes a sistemas externos ou
ambientes de produção.

% ============================================================

### ferramentas\_instaladas.txt
% ============================================================

#### Ferramentas Instaladas no Ambiente

Para execução das atividades, foram utilizadas quatro tecnologias principais:

    
- **Burp Suite Community Edition:** utilizado como proxy de
    interceptação e plataforma para análise manual de requisições;

    
- **OWASP ZAP:** utilizado para interceptação, análise passiva,
    crawling, fuzzing e posteriormente varredura ativa;

    
- **Docker:** utilizado para disponibilizar a aplicação vulnerável
    em ambiente isolado;

    
- **DVWA:** aplicação propositalmente vulnerável utilizada como
    alvo autorizado dos testes.

As versões efetivamente instaladas devem ser obtidas diretamente no ambiente
utilizado durante o laboratório, evitando registrar versões diferentes das
executadas durante os testes.

table[H]
\centering
Ferramentas utilizadas no laboratório.
tab:ferramentas_instaladas
\small
tabularx\textwidth|p4cm|p3.5cm|X|
\hline
**Ferramenta** &
**Versão** &
**Finalidade** 
 \hline

Burp Suite Community Edition &
*Registrar versão instalada* &
Interceptação, modificação e análise manual de requisições HTTP/HTTPS. 
 \hline

OWASP ZAP &
*Registrar versão instalada* &
Proxy, scanner, crawling, análise passiva e fuzzing. 
 \hline

Docker Engine &
*Registrar versão instalada* &
Execução e isolamento da aplicação vulnerável. 
 \hline

DVWA &
*Imagem/versão utilizada no laboratório* &
Aplicação vulnerável utilizada como alvo autorizado. 
 \hline

tabularx
table

No caso do Docker, a versão instalada pode ser identificada através do comando:

```bash
docker --version
```
Também pode ser utilizada a consulta:

```bash
docker version
```
Para confirmar a instalação do Docker Compose, quando utilizado:

```bash
docker compose version
```
As versões do Burp Suite e do OWASP ZAP podem ser consultadas diretamente nas
respectivas interfaces das ferramentas.

O registro da versão é relevante porque determinadas funcionalidades,
interfaces e comportamentos podem sofrer alterações entre diferentes
lançamentos.

% ============================================================

### deploy\_alvo.txt
% ============================================================

#### Deploy da DVWA com Docker

A aplicação escolhida para o laboratório foi a **DVWA**. Sua execução
através do Docker simplifica a criação de um ambiente vulnerável controlado,
reproduzível e isolado.

Para verificar inicialmente se o Docker estava operacional, utilizou-se:

```bash
docker --version
```
Posteriormente, a imagem da DVWA pôde ser obtida utilizando:

```bash
docker pull vulnerables/web-dvwa
```
Após o download, o contêiner pode ser iniciado através do seguinte comando:

```bash
docker run --rm -it -p 8081:80 vulnerables/web-dvwa
```
Nesse exemplo foi utilizada a seguinte associação:

center
**Porta 8081 do Host**
$\longrightarrow$
**Porta 80 do Contêiner**
center

Consequentemente, a DVWA pode ser acessada através do endereço:

```bash
http://127.0.0.1:8081/
```
A porta 8081 foi escolhida para evitar conflito com a porta
8080, frequentemente utilizada pelos proxies locais das ferramentas
de segurança.

A arquitetura resultante pode ser representada como:

center

0.90\textwidth
\centering
**Host**
:8081
$\longrightarrow$
**Docker**
$\longrightarrow$
**DVWA**
:80

center

Após a inicialização do contêiner, sua execução pode ser confirmada através do
comando:

```bash
docker ps
```
A saída deve apresentar o contêiner da DVWA e o respectivo mapeamento de portas.

Um resultado equivalente ao esperado seria:

```bash
CONTAINER ID   IMAGE                  PORTS
xxxxxxxxxxxx   vulnerables/web-dvwa   0.0.0.0:8081->80/tcp
```
A aplicação deve então ser acessada utilizando um navegador Web.

#### Inicialização do Banco de Dados da DVWA

Dependendo da imagem ou configuração utilizada, poderá ser necessário acessar
a página de configuração da DVWA e inicializar seu banco de dados.

Normalmente, essa etapa pode ser realizada através da interface:

```bash
http://127.0.0.1:8081/setup.php
```
Na página apresentada, deve-se utilizar a opção correspondente à criação ou
reinicialização do banco de dados.

Após a conclusão, a aplicação direciona o usuário à página de autenticação.

Em instalações padrão de laboratório da DVWA, são frequentemente utilizadas
credenciais de demonstração configuradas pelo próprio ambiente. Entretanto,
as credenciais efetivamente utilizadas devem ser aquelas definidas pela
instalação executada durante a atividade.

% ============================================================

### config\_proxy\_burp.txt
% ============================================================

#### Configuração do Burp Suite para Interceptação da DVWA

O Burp Suite Community Edition foi configurado como proxy intermediário entre
o navegador e a aplicação DVWA.

A arquitetura utilizada foi:

center

0.92\textwidth
\centering
**Navegador**
$\longrightarrow$
**Burp Proxy -- 127.0.0.1:8080**
$\longrightarrow$
**DVWA -- 127.0.0.1:8081**

center

Inicialmente, verificou-se no Burp Suite a existência de um
*Proxy Listener* configurado para:

```bash
127.0.0.1:8080
```
A configuração pode ser consultada na área referente aos listeners do proxy.

Posteriormente, o navegador foi configurado para utilizar:

table[H]
\centering
Configuração do navegador para utilização do Burp Suite.
tab:proxy_burp
tabular|l|l|
\hline
**Parâmetro** & **Valor** 
 \hline
Proxy HTTP & 127.0.0.1 
 \hline
Porta HTTP & 8080 
 \hline
Proxy HTTPS & 127.0.0.1 
 \hline
Porta HTTPS & 8080 
 \hline
tabular
table

Com a configuração concluída, o acesso realizado no navegador para:

```bash
http://127.0.0.1:8081/
```
passa pelo Burp Suite antes de alcançar a DVWA.

O fluxo resultante torna-se:

center
**Requisição HTTP**
$\rightarrow$
**Burp**
$\rightarrow$
**Análise/Modificação**
$\rightarrow$
**DVWA**
center

Na aba de interceptação do Proxy, foi utilizada a opção:

center
**Intercept is ON**
center

A partir desse momento, as requisições são interrompidas temporariamente antes
de serem encaminhadas ao servidor.

#### Exemplo de Requisição Capturada

Ao acessar a página principal da DVWA, uma requisição semelhante à seguinte
pode ser observada:

```bash
GET / HTTP/1.1
Host: 127.0.0.1:8081
User-Agent: Mozilla/5.0
Accept: text/html
Connection: keep-alive
```
Após a autenticação, podem ser observados também elementos relacionados ao
gerenciamento de sessão:

```bash
Cookie: PHPSESSID=<identificador_de_sessao>; security=low
```
Esses dados são importantes durante um teste de segurança porque permitem
analisar:

    
- gerenciamento de sessões;
    
- parâmetros enviados à aplicação;
    
- cabeçalhos HTTP;
    
- autenticação;
    
- controle de acesso;
    
- tratamento de entradas.

% ============================================================

### config\_proxy\_zap.txt
% ============================================================

#### Configuração do OWASP ZAP para Interceptação da DVWA

O OWASP ZAP foi configurado de maneira equivalente ao Burp Suite, operando
como proxy entre navegador e DVWA.

Como Burp Suite e ZAP podem utilizar a porta 8080 por padrão,
recomenda-se não manter os dois proxies escutando simultaneamente na mesma
combinação de endereço e porta.

Para evitar conflito, o ZAP pode ser configurado, por exemplo, para:

```bash
127.0.0.1:8090
```
Dessa forma, a arquitetura do teste torna-se:

center

0.92\textwidth
\centering
**Navegador**
$\longrightarrow$
**OWASP ZAP -- 127.0.0.1:8090**
$\longrightarrow$
**DVWA -- 127.0.0.1:8081**

center

O navegador foi configurado utilizando os seguintes parâmetros:

table[H]
\centering
Configuração do navegador para utilização do OWASP ZAP.
tab:proxy_zap
tabular|l|l|
\hline
**Parâmetro** & **Valor** 
 \hline
Proxy HTTP & 127.0.0.1 
 \hline
Porta HTTP & 8090 
 \hline
Proxy HTTPS & 127.0.0.1 
 \hline
Porta HTTPS & 8090 
 \hline
tabular
table

Após essa configuração, o navegador acessou novamente:

```bash
http://127.0.0.1:8081/
```
As requisições passaram então a aparecer no histórico do OWASP ZAP e na árvore
de sites da ferramenta.

A comunicação observada apresenta o seguinte fluxo:

center
**Browser**
$\rightarrow$
**ZAP**
$\rightarrow$
**DVWA**
$\rightarrow$
**ZAP**
$\rightarrow$
**Browser**
center

Além da interceptação, o tráfego registrado passa a fornecer informações para
funcionalidades posteriores, como:

    
- Passive Scan;
    
- Sites Tree;
    
- Spider;
    
- AJAX Spider;
    
- Fuzzer;
    
- Active Scan;
    
- geração de alertas.

% ============================================================

### intercept\_burp.png
% ============================================================

#### Interceptação de Requisição HTTP com Burp Suite

Para comprovar o funcionamento do ambiente, foi realizada uma interceptação de
requisição HTTP utilizando o Burp Suite.

O procedimento utilizado consistiu nas seguintes etapas:

    
- iniciar o contêiner da DVWA;

    
- iniciar o Burp Suite Community Edition;

    
- confirmar o listener em 127.0.0.1:8080;

    
- configurar o navegador para utilizar o proxy;

    
- habilitar a interceptação;

    
- acessar a DVWA;

    
- selecionar uma funcionalidade vulnerável;

    
- enviar uma requisição;

    
- observar a mensagem HTTP capturada pelo Burp.

Como exemplo, ao acessar a funcionalidade de SQL Injection da DVWA e pesquisar
um identificador, pode ser produzida uma requisição semelhante a:

```bash
GET /vulnerabilities/sqli/?id=1&Submit=Submit HTTP/1.1
Host: 127.0.0.1:8081
Cookie: PHPSESSID=<sessao>; security=low
User-Agent: Mozilla/5.0
Accept: text/html
```
A requisição demonstra que o parâmetro:

```bash
id=1
```
é controlável pelo usuário e transmitido à aplicação através da URL.

Esse tipo de observação permite identificar quais parâmetros deverão ser
analisados nas etapas posteriores do pentest.

A evidência correspondente deverá ser inserida no relatório através da captura
de tela realizada durante o laboratório:

% ============================================================

### intercept\_zap.png
% ============================================================

#### Interceptação de Requisição HTTP com OWASP ZAP

O mesmo procedimento foi posteriormente realizado utilizando o OWASP ZAP.

Primeiramente, o navegador foi alterado para utilizar o listener configurado
para o ZAP:

```bash
127.0.0.1:8090
```
Em seguida, uma nova interação foi realizada com a DVWA.

A requisição observada pelo ZAP apresenta estrutura equivalente àquela
interceptada pelo Burp Suite:

```bash
GET /vulnerabilities/sqli/?id=1&Submit=Submit HTTP/1.1
Host: 127.0.0.1:8081
Cookie: PHPSESSID=<sessao>; security=low
User-Agent: Mozilla/5.0
Accept: text/html
```
A presença da mesma requisição nas duas ferramentas comprova que ambas operam
como intermediárias na comunicação entre cliente e servidor.

O processo pode ser resumido por:

center

0.90\textwidth
\centering
**Navegador**
$\rightarrow$
**Interceptação**
$\rightarrow$
**Análise**
$\rightarrow$
**Forward**
$\rightarrow$
**DVWA**

center

A captura deve apresentar preferencialmente:

    
- URL da DVWA;
    
- método HTTP;
    
- cabeçalhos;
    
- parâmetros;
    
- cookie de sessão;
    
- interface da ferramenta utilizada.

% ============================================================

### Validação do Ambiente
% ============================================================

#### Testes de Funcionamento

Após a configuração das ferramentas, foi realizada a validação do ambiente
como um todo.

Foram considerados os seguintes critérios:

table[H]
\centering
Checklist de validação do laboratório.
tab:validacao_laboratorio
\small
tabularx\textwidth|p6cm|p2cm|X|
\hline
**Verificação** &
**Estado** &
**Resultado Esperado** 
 \hline

Docker instalado &
**OK** &
Comandos Docker executados corretamente. 
 \hline

DVWA em execução &
**OK** &
Aplicação acessível através do navegador. 
 \hline

Banco da DVWA configurado &
**OK** &
Autenticação e módulos vulneráveis funcionais. 
 \hline

Burp Proxy funcional &
**OK** &
Requisições da DVWA aparecem no HTTP History. 
 \hline

Interceptação Burp &
**OK** &
Requisição pode ser interrompida antes do envio. 
 \hline

OWASP ZAP funcional &
**OK** &
DVWA aparece na árvore de sites e histórico. 
 \hline

Interceptação ZAP &
**OK** &
Requisição pode ser visualizada e manipulada. 
 \hline

Comunicação com DVWA &
**OK** &
Aplicação permanece acessível através dos proxies. 
 \hline

tabularx
table

Com essas verificações concluídas, considera-se que o laboratório possui os
componentes necessários para as próximas etapas.

% ============================================================

### Arquitetura Final do Laboratório
% ============================================================

#### Fluxo Técnico do Ambiente

Ao término da configuração, o ambiente pode ser representado conforme o
diagrama lógico abaixo:

center

0.92\textwidth
\centering

**Analista de Segurança**

$\downarrow$

**Navegador Web**

$\downarrow$

**Proxy de Interceptação**

Burp Suite Community :8080

ou

OWASP ZAP :8090

$\downarrow$

Host Docker :8081

$\downarrow$

Contêiner DVWA :80

$\downarrow$

**Apache / PHP / Banco de Dados**

center

A separação das portas empregadas no laboratório pode ser resumida na
Tabela tab:portas_lab.

table[H]
\centering
Portas utilizadas no ambiente de testes.
tab:portas_lab
tabular|l|c|l|
\hline
**Componente** &
**Porta** &
**Finalidade** 
 \hline

Burp Suite &
8080 &
Proxy HTTP/HTTPS 
 \hline

OWASP ZAP &
8090 &
Proxy HTTP/HTTPS 
 \hline

DVWA no host &
8081 &
Acesso à aplicação vulnerável 
 \hline

DVWA no contêiner &
80 &
Servidor HTTP interno 
 \hline

tabular
table

Essa divisão reduz conflitos entre os serviços e facilita a identificação do
papel exercido por cada componente.

% ============================================================

### Considerações de Segurança do Laboratório
% ============================================================

A DVWA possui vulnerabilidades intencionais e, portanto, não deve ser
disponibilizada diretamente em redes públicas ou ambientes de produção.

Entre as medidas adotadas ou recomendadas para esse laboratório encontram-se:

    
- executar a DVWA somente em ambiente autorizado;

    
- evitar exposição da porta do contêiner para redes externas quando
    desnecessário;

    
- não reutilizar credenciais reais no laboratório;

    
- não armazenar dados pessoais ou institucionais na aplicação;

    
- realizar os testes somente contra a instância controlada;

    
- remover ou interromper o contêiner após a conclusão das atividades;

    
- manter as ferramentas de segurança separadas de ambientes de
    produção.

Após os testes, o contêiner pode ser identificado utilizando:

```bash
docker ps
```
Quando executado sem a opção de remoção automática, poderá ser interrompido
através de:

```bash
docker stop <container_id>
```
Essas práticas permitem que a aplicação vulnerável seja utilizada de maneira
segura para fins educacionais.

% ============================================================

### flag\_atividade3.txt
% ============================================================

#### Flag de Conclusão da Atividade

Após a instalação das ferramentas, implantação da DVWA, configuração dos
proxies e validação das interceptações HTTP, registra-se a *flag*
correspondente à conclusão da terceira atividade.

center

0.78\textwidth
\centering
**Ambiente de testes configurado e operacional**

center

Ao término da atividade, estabeleceu-se um laboratório funcional composto por
Burp Suite Community Edition, OWASP ZAP, Docker e DVWA. A utilização de proxies
de interceptação permitiu visualizar diretamente o funcionamento do protocolo
HTTP e compreender como os dados enviados pelo navegador podem ser analisados
e modificados antes de alcançar a aplicação.

O Burp Suite e o OWASP ZAP demonstraram capacidade de capturar as mesmas
requisições direcionadas à DVWA, permitindo que parâmetros, cabeçalhos,
*cookies* e respostas fossem analisados detalhadamente.

A configuração realizada estabelece, portanto, a infraestrutura necessária
para a próxima etapa do trabalho, na qual serão executadas atividades de
**reconhecimento**, **crawling**, **mapeamento da superfície
de ataque**, **ZAP Active Scan**, **automação de varreduras** e
**geração do relatório técnico**.

% ============================================================
% ATIVIDADE 4 — RECONHECIMENTO, CRAWLING E RELATÓRIOS
% Aplicação utilizada no laboratório: DVWA
% ============================================================

## Reconhecimento, Crawling e Relatórios

A quarta atividade tem como objetivo realizar o reconhecimento e o mapeamento
da superfície de ataque da aplicação **Damn Vulnerable Web Application
(DVWA)**, utilizando as ferramentas **OWASP ZAP** e **Burp Suite
Community Edition** configuradas nas etapas anteriores.

Nesta etapa, foram analisadas as funcionalidades disponíveis na aplicação,
os caminhos identificados durante a navegação, os parâmetros controlados pelo
usuário e as vulnerabilidades detectadas durante a análise automatizada.

Como a DVWA constitui uma aplicação propositalmente vulnerável executada em
ambiente controlado, foi possível utilizar funcionalidades ativas de segurança,
como *Spider*, *Active Scan* e manipulação manual de requisições,
sem direcionar os testes contra sistemas externos.

O processo adotado pode ser resumido da seguinte forma:

center

0.94\textwidth
\centering
**DVWA**
$\rightarrow$
**Reconhecimento**
$\rightarrow$
**Crawling**
$\rightarrow$
**Mapeamento**
$\rightarrow$
**Active Scan**
$\rightarrow$
**Validação**
$\rightarrow$
**Relatório**

center

% ============================================================

### crawling\_resultado.txt
% ============================================================

#### Crawling da DVWA com ZAP Spider

A primeira etapa consistiu no mapeamento automatizado da aplicação utilizando
o **Traditional Spider** do OWASP ZAP.

O *crawling* consiste no processo de percorrer automaticamente os
recursos de uma aplicação Web a partir de uma URL inicial, seguindo links,
formulários e referências identificadas nas páginas analisadas.

No ambiente utilizado, a DVWA encontrava-se disponível em:

```bash
http://127.0.0.1:8081/
```
O processo de descoberta pode ser representado como:

center
**URL Inicial**
$\rightarrow$
**Spider**
$\rightarrow$
**Links**
$\rightarrow$
**Novas páginas**
$\rightarrow$
**Novos recursos**
center

Inicialmente, a aplicação foi acessada através do proxy do ZAP para que seu
endereço fosse adicionado à árvore de sites.

Em seguida, o alvo correspondente à DVWA foi selecionado e submetido ao
*Spider*.

O fluxo utilizado foi:

    
- iniciar o contêiner da DVWA;

    
- iniciar o OWASP ZAP;

    
- acessar a DVWA através do navegador configurado com o proxy;

    
- autenticar-se na aplicação;

    
- navegar pelas principais funcionalidades;

    
- localizar a DVWA na árvore *Sites*;

    
- selecionar o alvo;

    
- executar o *Spider*;

    
- acompanhar as requisições realizadas;

    
- analisar os recursos encontrados.

Durante o mapeamento, o ZAP pode identificar diversos recursos pertencentes à
DVWA. A árvore exata depende da versão da aplicação utilizada, da autenticação,
do nível de segurança configurado e das páginas efetivamente alcançadas pelo
Spider.

Um exemplo representativo da estrutura observada é apresentado abaixo:

```bash
http://127.0.0.1:8081/
|
+-- index.php
+-- login.php
+-- logout.php
+-- setup.php
+-- security.php
+-- instructions.php
+-- phpinfo.php
|
+-- vulnerabilities/
    |
    +-- brute/
    |   +-- index.php
    |
    +-- exec/
    |   +-- index.php
    |
    +-- csrf/
    |   +-- index.php
    |
    +-- fi/
    |   +-- index.php
    |
    +-- upload/
    |   +-- index.php
    |
    +-- sqli/
    |   +-- index.php
    |
    +-- sqli_blind/
    |   +-- index.php
    |
    +-- weak_id/
    |   +-- index.php
    |
    +-- xss_d/
    |   +-- index.php
    |
    +-- xss_r/
    |   +-- index.php
    |
    +-- xss_s/
        +-- index.php
```
Essa estrutura demonstra que o processo de *crawling* não busca
necessariamente vulnerabilidades por si só. Seu objetivo principal consiste
em ampliar a cobertura do teste através da descoberta de recursos.

#### Principais Recursos Identificados

Os principais grupos de funcionalidades encontrados na DVWA podem ser
classificados conforme a Tabela tab:recursos_dvwa.

table[H]
\centering
Principais funcionalidades da DVWA consideradas no mapeamento.
tab:recursos_dvwa
\small
tabularx\textwidth|p3.4cm|p3cm|X|
\hline
**Funcionalidade** &
**Categoria** &
**Ponto de análise** 
 \hline

Brute Force &
Autenticação &
Resistência do mecanismo de autenticação e comportamento das respostas. 
 \hline

Command Injection &
Injection &
Tratamento de entradas utilizadas por funcionalidades do sistema operacional. 
 \hline

CSRF &
Controle de requisições &
Proteção de operações sensíveis contra requisições originadas por terceiros. 
 \hline

File Inclusion &
Manipulação de arquivos &
Validação de parâmetros utilizados na seleção e inclusão de arquivos. 
 \hline

File Upload &
Upload &
Validação de tipo, conteúdo, extensão e armazenamento de arquivos. 
 \hline

SQL Injection &
Banco de dados &
Tratamento de entradas utilizadas na construção de consultas SQL. 
 \hline

SQL Injection Blind &
Banco de dados &
Possibilidade de inferir resultados sem retorno explícito dos dados. 
 \hline

Weak Session IDs &
Sessão &
Qualidade e previsibilidade dos identificadores utilizados nas sessões. 
 \hline

XSS DOM &
Cliente &
Manipulação do DOM através de entradas não confiáveis. 
 \hline

XSS Reflected &
Cliente &
Reflexão inadequada de entradas controladas pelo usuário. 
 \hline

XSS Stored &
Cliente/Banco de dados &
Persistência e posterior interpretação de conteúdo não confiável. 
 \hline

tabularx
table

O resultado do *crawling* estabelece uma visão inicial da superfície
de ataque e fornece os recursos que poderão ser submetidos às análises
posteriores.

% ============================================================

### relatorio\_zap\_scan.html
% ============================================================

#### Auditoria Automatizada com ZAP Active Scan

Após o mapeamento da aplicação, foi realizada uma auditoria automatizada
utilizando o **Active Scanner** do OWASP ZAP.

Diferentemente da análise passiva, o *Active Scan* envia requisições
especificamente construídas para identificar comportamentos potencialmente
vulneráveis.

Por esse motivo, essa funcionalidade deve ser utilizada somente contra sistemas
para os quais exista autorização explícita. No presente laboratório, o alvo
corresponde exclusivamente à instância local da DVWA.

O funcionamento pode ser representado por:

center

0.92\textwidth
\centering
**Recurso identificado**
$\rightarrow$
**Parâmetro**
$\rightarrow$
**Payload de teste**
$\rightarrow$
**DVWA**
$\rightarrow$
**Resposta**
$\rightarrow$
**Análise**

center

Para execução da auditoria, foi utilizado o seguinte procedimento:

    
- confirmar que a DVWA estava acessível;

    
- autenticar-se na aplicação;

    
- navegar pelas funcionalidades para ampliar a árvore de sites;

    
- executar o Spider;

    
- selecionar a aplicação na árvore do ZAP;

    
- iniciar o *Active Scan*;

    
- limitar o escopo ao ambiente local autorizado;

    
- acompanhar as requisições produzidas;

    
- analisar os alertas encontrados;

    
- validar manualmente as descobertas relevantes.

#### Classificação dos Alertas

Os resultados produzidos pelo ZAP podem ser classificados de acordo com o
nível de risco atribuído pela ferramenta.

table[H]
\centering
Interpretação dos níveis de risco dos alertas.
tab:riscos_zap
tabularx\textwidth|p3cm|X|
\hline
**Classificação** & **Interpretação** 
 \hline

**Alto** &
Problema que pode produzir impacto significativo e necessita de análise
prioritária. 
 \hline

**Médio** &
Vulnerabilidade com impacto relevante, porém dependente de determinadas
condições ou com exploração menos crítica. 
 \hline

**Baixo** &
Problema de menor impacto imediato, normalmente relacionado a mecanismos de
proteção insuficientes ou configurações inseguras. 
 \hline

**Informativo** &
Informação identificada durante a análise que pode auxiliar na avaliação,
sem necessariamente representar vulnerabilidade explorável. 
 \hline

tabularx
table

Como a DVWA é deliberadamente vulnerável, podem ser identificados diversos
alertas durante a execução do scanner.

Os resultados exatos devem corresponder à execução efetivamente realizada.
Entre as categorias que podem aparecer durante a análise encontram-se:

    
- SQL Injection;

    
- Cross-Site Scripting;

    
- ausência de cabeçalhos de segurança;

    
- exposição de informações;

    
- configurações inseguras de *cookies*;

    
- informações sobre tecnologias utilizadas;

    
- problemas relacionados ao gerenciamento de sessão;

    
- respostas contendo informações potencialmente sensíveis.

É importante observar que os resultados do scanner não devem ser aceitos
automaticamente como vulnerabilidades confirmadas.

O processo correto consiste em:

center
**Alerta**
$\rightarrow$
**Análise**
$\rightarrow$
**Reprodução**
$\rightarrow$
**Validação**
$\rightarrow$
**Finding**
center

Dessa forma, reduz-se a inclusão de falsos positivos no relatório final.

#### Geração do Relatório do ZAP

Após a conclusão da análise, os resultados foram organizados em relatório HTML.

O relatório correspondente à atividade foi definido como:

```bash
relatorio_zap_scan.html
```
Esse documento deve conter os resultados reais obtidos durante a execução do
scanner contra a DVWA, incluindo os alertas encontrados, URLs afetadas,
parâmetros envolvidos e demais informações técnicas disponibilizadas pela
ferramenta.

% ============================================================

### burp\_target\_map.txt
% ============================================================

#### Mapeamento da Superfície com Burp Suite Target

Além do mapeamento realizado com o OWASP ZAP, utilizou-se o Burp Suite para
organizar os recursos observados durante a navegação pela DVWA.

A funcionalidade **Target/Site Map** permite visualizar os recursos
identificados pelo Burp enquanto o tráfego da aplicação atravessa seu proxy.

O fluxo pode ser representado como:

center
**Navegação**
$\rightarrow$
**Burp Proxy**
$\rightarrow$
**HTTP History**
$\rightarrow$
**Target / Site Map**
center

Durante o processo, foram consideradas informações como:

    
- host;

    
- portas;

    
- diretórios;

    
- páginas;

    
- métodos HTTP;

    
- parâmetros;

    
- formulários;

    
- *cookies*;

    
- códigos de resposta.

Uma estrutura representativa do mapeamento da DVWA é:

```bash
127.0.0.1:8081
|
+-- /
+-- login.php
+-- index.php
+-- security.php
+-- setup.php
|
+-- vulnerabilities
    |
    +-- brute
    +-- exec
    +-- csrf
    +-- fi
    +-- upload
    +-- sqli
    +-- sqli_blind
    +-- weak_id
    +-- xss_d
    +-- xss_r
    +-- xss_s
```
O mapeamento manual através do Burp possui importância especial porque permite
relacionar cada recurso às requisições efetivamente produzidas durante a
utilização da aplicação.

#### Identificação de Parâmetros

Além das URLs, foram considerados parâmetros que representam entradas
controláveis pelo usuário.

Um exemplo é a funcionalidade SQL Injection:

```bash
GET /vulnerabilities/sqli/?id=1&Submit=Submit HTTP/1.1
Host: 127.0.0.1:8081
Cookie: PHPSESSID=<sessao>; security=low
```
Nesse caso, o parâmetro:

```bash
id=1
```
constitui um ponto de entrada que deve ser analisado durante o teste.

Outro exemplo ocorre no módulo de XSS refletido:

```bash
GET /vulnerabilities/xss_r/?name=Gabriel HTTP/1.1
Host: 127.0.0.1:8081
Cookie: PHPSESSID=<sessao>; security=low
```
Nesse caso, o parâmetro:

```bash
name=Gabriel
```
é controlado pelo usuário.

Dessa maneira, o mapeamento da superfície de ataque não deve considerar apenas
as páginas encontradas, mas também os pontos de entrada disponíveis dentro
de cada funcionalidade.

% ============================================================

### scan\_automatizado.sh
% ============================================================

#### Automação do Scan do OWASP ZAP

A atividade também solicita a criação de um script simples para automatizar
a execução de uma análise utilizando o OWASP ZAP.

Como a DVWA está executando em ambiente Docker autorizado, pode-se utilizar
uma imagem Docker do ZAP para realizar uma análise automatizada.

Um exemplo simplificado do conteúdo correspondente ao arquivo
scan\_automatizado.sh é apresentado abaixo.

```bash
#!/bin/bash

TARGET="http://host.docker.internal:8081"
REPORT="/zap/wrk/relatorio_zap_scan.html"

echo "============================================"
echo "      ZAP - Scan automatizado da DVWA"
echo "============================================"
echo "[+] Alvo: $TARGET"
echo "[+] Iniciando analise..."

docker run --rm \
    -v "$(pwd):/zap/wrk/:rw" \
    -t ghcr.io/zaproxy/zaproxy:stable \
    zap-full-scan.py \
    -t "$TARGET" \
    -r "relatorio_zap_scan.html"

echo "[+] Analise finalizada."
echo "[+] Relatorio: relatorio_zap_scan.html"
```
O script pode receber permissão de execução utilizando:

```bash
chmod +x scan_automatizado.sh
```
Posteriormente, sua execução ocorre através de:

```bash
./scan_automatizado.sh
```
O funcionamento do processo pode ser representado como:

center

0.94\textwidth
\centering
**scan\_automatizado.sh**
$\rightarrow$
**Docker**
$\rightarrow$
**OWASP ZAP**
$\rightarrow$
**DVWA**
$\rightarrow$
**relatorio\_zap\_scan.html**

center

O endereço utilizado pelo contêiner do ZAP para alcançar a DVWA depende da
plataforma e da configuração de rede do laboratório.

Caso ambos os serviços sejam executados através de Docker, uma alternativa
mais adequada consiste em colocá-los na mesma rede Docker.

Por exemplo:

```bash
docker network create pentest-lab
```
A DVWA pode então ser executada nessa rede:

```bash
docker run --rm -d \
    --name dvwa \
    --network pentest-lab \
    -p 8081:80 \
    vulnerables/web-dvwa
```
Nesse cenário, o ZAP pode acessar o alvo utilizando diretamente o nome do
contêiner:

```bash
http://dvwa/
```
O script pode então assumir o seguinte formato:

```bash
#!/bin/bash

TARGET="http://dvwa/"

docker run --rm \
    --network pentest-lab \
    -v "$(pwd):/zap/wrk/:rw" \
    -t ghcr.io/zaproxy/zaproxy:stable \
    zap-full-scan.py \
    -t "$TARGET" \
    -r "relatorio_zap_scan.html"
```
A utilização de uma rede exclusiva para o laboratório apresenta ainda a
vantagem de manter a comunicação entre os componentes de teste organizada e
controlada.

% ============================================================

### relatorio\_tp1.pdf
% ============================================================

#### Relatório Técnico do Teste

Os resultados obtidos durante as etapas anteriores foram consolidados em um
relatório técnico simplificado.

O documento deve apresentar pelo menos:

    
- escopo;

    
- ferramenta utilizada;

    
- vulnerabilidades encontradas;

    
- evidências.

#### Escopo

O escopo da avaliação foi limitado exclusivamente à instância local da
**Damn Vulnerable Web Application** utilizada no laboratório.

table[H]
\centering
Definição do escopo do teste.
tab:escopo_final
tabularx\textwidth|p4cm|X|
\hline
**Elemento** & **Definição** 
 \hline

Aplicação &
Damn Vulnerable Web Application (DVWA) 
 \hline

Tipo de ambiente &
Laboratório controlado 
 \hline

Execução &
Docker 
 \hline

Endereço utilizado &
http://127.0.0.1:8081/ 
 \hline

Ferramentas &
Burp Suite Community Edition e OWASP ZAP 
 \hline

Testes autorizados &
Reconhecimento, crawling, interceptação, análise manual e Active Scan 
 \hline

Sistemas externos &
Fora do escopo 
 \hline

tabularx
table

#### Ferramentas Utilizadas

Durante o processo foram utilizadas as seguintes ferramentas:

    
- **Burp Suite Community Edition** --- interceptação e análise
    manual das requisições;

    
- **OWASP ZAP** --- crawling, análise passiva, análise ativa e
    geração de alertas;

    
- **Docker** --- execução e isolamento da aplicação vulnerável;

    
- **DVWA** --- aplicação vulnerável utilizada como alvo.

% ------------------------------------------------------------

#### Resumo Executivo dos Resultados
% ------------------------------------------------------------

O reconhecimento demonstrou a existência de uma ampla superfície de ataque
propositalmente vulnerável. Foram identificadas funcionalidades relacionadas
a autenticação, execução de comandos, manipulação de banco de dados,
gerenciamento de arquivos, sessões e processamento de conteúdo enviado pelo
usuário.

Por tratar-se da DVWA, essas vulnerabilidades fazem parte do propósito
educacional da aplicação. Em uma aplicação de produção, entretanto, falhas
equivalentes poderiam comprometer os princípios de
**confidencialidade**, **integridade** e
**disponibilidade** das informações.

A classificação apresentada a seguir representa um modelo para organização
dos resultados. Os achados definitivos devem corresponder às evidências
efetivamente obtidas durante a execução do laboratório.

table[H]
\centering
Resumo das principais categorias analisadas na DVWA.
tab:resumo_vulnerabilidades
\small
tabularx\textwidth|p4cm|p2.3cm|X|
\hline
**Vulnerabilidade** &
**Risco potencial** &
**Impacto** 
 \hline

SQL Injection &
**Alto** &
Acesso ou manipulação indevida de informações armazenadas no banco de dados. 
 \hline

Command Injection &
**Alto** &
Possibilidade de execução indevida de comandos no servidor. 
 \hline

File Upload inseguro &
**Alto** &
Envio de conteúdo não autorizado e potencial comprometimento do servidor. 
 \hline

File Inclusion &
**Alto** &
Acesso ou inclusão indevida de recursos e arquivos. 
 \hline

Cross-Site Scripting &
**Médio/Alto** &
Execução de conteúdo não confiável no contexto do navegador do usuário. 
 \hline

CSRF &
**Médio** &
Execução de operações não intencionais utilizando uma sessão autenticada. 
 \hline

Weak Session IDs &
**Médio** &
Possibilidade de comprometimento ou previsão de identificadores de sessão. 
 \hline

Configurações inseguras &
**Baixo/Médio** &
Ampliação da quantidade de informações disponíveis para um potencial atacante. 
 \hline

tabularx
table

% ------------------------------------------------------------

#### Finding 01 — SQL Injection
% ------------------------------------------------------------

Descrição

Foi analisada a funcionalidade de SQL Injection disponibilizada pela DVWA.
A aplicação utiliza um parâmetro controlado pelo usuário para realizar
operações relacionadas ao banco de dados.

Exemplo de requisição observada:

```bash
GET /vulnerabilities/sqli/?id=1&Submit=Submit HTTP/1.1
Host: 127.0.0.1:8081
Cookie: PHPSESSID=<sessao>; security=low
```
O ponto de entrada identificado corresponde ao parâmetro:

```bash
id
```
Impacto

Caso uma vulnerabilidade equivalente estivesse presente em um sistema de
produção, poderia permitir leitura, alteração ou exclusão não autorizada de
informações, dependendo das permissões atribuídas à aplicação no banco de
dados.

Recomendação

Recomenda-se:

    
- utilização de consultas parametrizadas;
    
- utilização de *prepared statements*;
    
- validação adequada das entradas;
    
- aplicação do princípio do menor privilégio no banco de dados;
    
- tratamento seguro de mensagens de erro.

% ------------------------------------------------------------

#### Finding 02 — Cross-Site Scripting
% ------------------------------------------------------------

Descrição

Foram analisadas funcionalidades da DVWA relacionadas a
*Cross-Site Scripting*, incluindo variantes refletidas, armazenadas e
baseadas em DOM.

Um exemplo de ponto de entrada é:

```bash
GET /vulnerabilities/xss_r/?name=Gabriel HTTP/1.1
```
O parâmetro name representa conteúdo controlado pelo usuário que deve
ser adequadamente tratado antes de ser incorporado à página HTML.

Impacto

Uma vulnerabilidade XSS em aplicação real poderia possibilitar execução de
conteúdo não confiável no navegador, manipulação da interface, comprometimento
de informações acessíveis ao contexto da página ou execução de ações em nome
do usuário.

Recomendação

Recomenda-se:

    
- codificação contextual das saídas;
    
- validação das entradas;
    
- utilização segura das APIs do DOM;
    
- adoção de Content Security Policy;
    
- utilização de frameworks com mecanismos adequados de escape.

% ------------------------------------------------------------

#### Finding 03 — Command Injection
% ------------------------------------------------------------

Descrição

A DVWA disponibiliza uma funcionalidade destinada à demonstração de
*Command Injection*. O problema ocorre quando entradas controladas pelo
usuário são utilizadas de maneira insegura em operações realizadas pelo
sistema operacional.

Impacto

Em ambiente real, esse tipo de vulnerabilidade pode possuir impacto crítico,
pois pode possibilitar execução de comandos com os privilégios atribuídos ao
processo da aplicação.

Recomendação

Recomenda-se:

    
- evitar a execução direta de comandos do sistema operacional;
    
- utilizar APIs específicas em substituição a comandos externos;
    
- aplicar listas de valores permitidos;
    
- validar rigorosamente entradas;
    
- executar serviços com privilégios mínimos.

% ------------------------------------------------------------

#### Finding 04 — CSRF
% ------------------------------------------------------------

Descrição

A funcionalidade de CSRF da DVWA demonstra como uma operação sensível pode ser
realizada sem mecanismos suficientes para confirmar a legitimidade da origem
da requisição.

Impacto

Um atacante poderia induzir um usuário autenticado a realizar uma ação não
intencional caso a aplicação não implemente proteções adequadas.

Recomendação

Recomenda-se:

    
- utilização de tokens anti-CSRF;
    
- validação da origem das requisições quando aplicável;
    
- utilização adequada do atributo SameSite em cookies;
    
- solicitação de confirmação adicional para operações críticas.

% ------------------------------------------------------------

#### Finding 05 — File Upload
% ------------------------------------------------------------

Descrição

A funcionalidade de upload foi analisada para determinar se a aplicação
controla adequadamente os arquivos enviados pelo usuário.

Impacto

Uploads inseguros podem permitir armazenamento de conteúdo malicioso,
sobrescrita de arquivos ou, em determinados cenários, comprometimento do
servidor.

Recomendação

Recomenda-se:

    
- validar extensão e tipo real do arquivo;
    
- limitar tamanho;
    
- renomear arquivos no servidor;
    
- armazenar uploads fora do diretório público;
    
- impedir permissões de execução;
    
- utilizar listas de formatos permitidos.

% ------------------------------------------------------------

#### Registro das Evidências
% ------------------------------------------------------------

As evidências coletadas durante a atividade devem permitir a reprodução dos
resultados sem incluir informações desnecessárias.

Para cada vulnerabilidade confirmada, recomenda-se registrar:

    
- nome da vulnerabilidade;

    
- URL afetada;

    
- parâmetro vulnerável;

    
- requisição HTTP;

    
- resposta relevante;

    
- captura de tela;

    
- ferramenta utilizada;

    
- classificação do risco;

    
- recomendação de correção.

Da mesma maneira, o relatório gerado pelo ZAP pode ser utilizado como evidência
complementar aos testes manuais.

% ------------------------------------------------------------

#### Relação entre ZAP e Burp Suite
% ------------------------------------------------------------

A utilização conjunta das duas ferramentas demonstrou um fluxo complementar.

O OWASP ZAP foi empregado principalmente para:

    
- descoberta automatizada;
    
- Spider;
    
- análise passiva;
    
- Active Scan;
    
- identificação inicial de alertas;
    
- geração automatizada de resultados.

O Burp Suite Community Edition foi utilizado principalmente para:

    
- interceptação;
    
- inspeção detalhada das mensagens HTTP;
    
- organização da superfície através do Target;
    
- modificação manual de parâmetros;
    
- reprodução das requisições;
    
- validação manual dos comportamentos identificados.

Dessa forma, o fluxo metodológico utilizado pode ser representado como:

center

0.95\textwidth
\centering
**ZAP: Descoberta Automatizada**
$\rightarrow$
**Possível Vulnerabilidade**
$\rightarrow$
**Burp/Análise Manual**
$\rightarrow$
**Validação**
$\rightarrow$
**Evidência**
$\rightarrow$
**Relatório**

center

Essa metodologia reduz a dependência exclusiva dos scanners automatizados e
contribui para diferenciar alertas automáticos de vulnerabilidades
efetivamente confirmadas.

% ============================================================

### Síntese dos Resultados da Atividade
% ============================================================

A execução da quarta atividade demonstrou que o reconhecimento de uma aplicação
Web envolve diferentes técnicas complementares.

O *Spider* do OWASP ZAP permitiu ampliar o conhecimento sobre a
superfície da DVWA, enquanto a árvore de sites organizou os recursos
identificados. O *Active Scanner* possibilitou realizar testes
automatizados contra o ambiente autorizado e produzir alertas para posterior
investigação.

Paralelamente, o Target do Burp Suite possibilitou acompanhar a estrutura da
aplicação a partir das requisições efetivamente observadas durante a navegação.

Os resultados podem ser resumidos na Tabela tab:resultados_atividade4.

table[H]
\centering
Resultados da Atividade 4.
tab:resultados_atividade4
\small
tabularx\textwidth|p4cm|p3cm|X|
\hline
**Atividade** &
**Ferramenta** &
**Resultado** 
 \hline

Crawling &
OWASP ZAP &
Mapeamento automatizado das páginas e recursos da DVWA. 
 \hline

Mapeamento manual &
Burp Suite &
Organização das URLs e requisições observadas durante a navegação. 
 \hline

Análise passiva &
OWASP ZAP &
Identificação de possíveis problemas sem modificação ativa das requisições. 
 \hline

Active Scan &
OWASP ZAP &
Identificação automatizada de possíveis vulnerabilidades. 
 \hline

Validação &
Burp Suite / ZAP &
Análise manual dos alertas e comportamentos identificados. 
 \hline

Automação &
ZAP + Docker &
Execução reproduzível do processo de análise. 
 \hline

Relatório &
ZAP + análise manual &
Consolidação dos resultados, evidências, impactos e recomendações. 
 \hline

tabularx
table

A atividade também demonstrou que ferramentas automatizadas não substituem a
análise realizada pelo profissional. O scanner pode indicar a existência de
um comportamento suspeito, porém a confirmação da vulnerabilidade depende da
análise do contexto, reprodução do comportamento e avaliação de seu impacto.

% ============================================================

### flag\_atividade4.txt
% ============================================================

#### Flag de Conclusão da Atividade

Após a realização das atividades de reconhecimento, crawling, mapeamento,
análise automatizada e documentação dos resultados, registra-se a
*flag* solicitada para conclusão da atividade.

center

0.78\textwidth
\centering
**Reconhecimento e mapeamento executados**

center

A conclusão desta etapa encerra o fluxo prático iniciado com a configuração
do laboratório. A DVWA foi utilizada como aplicação vulnerável autorizada,
possibilitando aplicar de maneira controlada as diferentes fases de uma
avaliação de segurança de aplicações Web.

O processo realizado ao longo das atividades pode ser sintetizado como:

center

0.95\textwidth
\centering

**Configuração do Laboratório**

$\downarrow$

**Interceptação HTTP**

$\downarrow$

**Reconhecimento e Crawling**

$\downarrow$

**Mapeamento da Superfície de Ataque**

$\downarrow$

**Análise Automatizada**

$\downarrow$

**Validação Manual**

$\downarrow$

**Classificação das Vulnerabilidades**

$\downarrow$

**Coleta de Evidências**

$\downarrow$

**Relatório Técnico**

center

Dessa forma, o laboratório permitiu demonstrar que um teste de segurança não
consiste apenas na execução de ferramentas automatizadas. O processo exige
definição de escopo, reconhecimento, compreensão do funcionamento da aplicação,
identificação dos pontos de entrada, validação manual das descobertas,
avaliação de impacto e documentação adequada dos resultados.

A combinação entre **DVWA**, **Docker**, **OWASP ZAP** e
**Burp Suite Community Edition** forneceu um ambiente apropriado para
reproduzir esse processo de maneira segura, controlada e tecnicamente
documentada.

## Conclusão

As atividades demonstraram que um *pentest* Web exige metodologia, organização e validação técnica dos resultados. O uso da **DVWA**, em conjunto com **Burp Suite**, **OWASP ZAP** e **Docker**, possibilitou reproduzir de forma segura diferentes etapas de uma avaliação de segurança.

Conclui-se que a combinação entre análise manual e ferramentas automatizadas contribui para uma identificação mais eficiente das vulnerabilidades e para a produção de evidências e relatórios técnicos mais confiáveis.
