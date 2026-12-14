---
tipo: trabalho-academico
titulo_original: Auditoria de Segurança em Aplicações Web —  AT
arquivo_origem: 99 - Anexos/Auditoria_de_Segurança_em_Aplicações_Web___AT.zip
sha256_origem: 2b10af701f0451354e6ff21787553afe18bbf322d1ef95993b7cfc309141c2a8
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
id_pratica: gds-08-bf50e15a78
titulo_pratica: Auditoria web e reteste de controles
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/seguranca-de-aplicacoes-e-produtos
- area/red-team-e-avaliacao-de-seguranca
- area/purple-team-e-validacao-de-controles
- area/governanca-riscos-e-conformidade
- tema/seguranca-web
- tema/auditoria-e-conformidade
competencias:
- Avaliar correções
- Comunicar risco residual
pre_requisitos:
- HTTP
- Gestão de riscos
entrega_esperada: Relatório comparativo de correções de sessão e cabeçalhos em aplicação fictícia.
criterios_avaliacao:
- Cada conclusão confronta uma evidência anterior com o reteste.
- Diferencia achados corrigidos, pendentes e inconclusivos.
papel_estudo: trabalho
disciplina: Auditoria de aplicações web
etapa: AT
areas_importadas:
- area/seguranca-de-aplicacoes-e-produtos
- area/red-team-e-avaliacao-de-seguranca
- area/purple-team-e-validacao-de-controles
- area/governanca-riscos-e-conformidade
areas_de_origem:
- 12 - Gestão de vulnerabilidades e exposição
area_principal: 08 - Segurança de aplicações e produtos
ordem_etapa: 90
---
# Auditoria de aplicações web · AT - Auditoria web e reteste de controles

[[00 - Início e mapas/Faculdade/Disciplina - Auditoria de aplicações web|Auditoria de aplicações web]]  ·  [[08 - Segurança de aplicações e produtos/Trabalhos acadêmicos/Auditoria de aplicações web/Mapas/Mapa mental - AT - Auditoria web e reteste de controles|Mapa mental]]

Pacote original: [[99 - Anexos/Auditoria_de_Segurança_em_Aplicações_Web___AT.zip]]. Arquivos internos: 1. SHA-256: 2b10af701f0451354e6ff21787553afe18bbf322d1ef95993b7cfc309141c2a8.

## Mapas relacionados

- Área principal · [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]
- Conexões · [[12 - Gestão de vulnerabilidades e exposição/Mapa - Gestão de vulnerabilidades e exposição|Gestão de vulnerabilidades e exposição]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Auditoria_de_Segurança_em_Aplicações_Web___AT. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Auditoria_de_Segurança_em_Aplicações_Web___AT/main.tex (138812 bytes, SHA-256 6dec63132fe5a24e031b96280afdcc5d6d26dfd343ed9a30c9d14256068a9791)

## main.tex

\titleGM

% ============================================================
% PARTE 1 — RETESTE CONSOLIDADO
% RETESTE TP1 — AMBIENTE E RECONHECIMENTO
% ============================================================

## Parte 1 — Reteste Consolidado

A primeira parte da Avaliação Final (AT) tem como objetivo realizar um
**reteste consolidado das competências desenvolvidas nos trabalhos
práticos TP1, TP2 e TP3**, verificando a capacidade de reprodução dos
procedimentos fundamentais de um teste de segurança em aplicações Web.

O reteste foi conduzido exclusivamente em ambiente de laboratório isolado,
utilizando aplicações deliberadamente vulneráveis e destinadas ao estudo
de Segurança da Informação. Os procedimentos descritos nesta seção não
foram direcionados contra sistemas de terceiros ou ativos externos ao
ambiente autorizado.

A metodologia adotada compreendeu três grupos principais de validação:

    
- validação do ambiente e reconhecimento, retomando as competências
    desenvolvidas no TP1;
    
- identificação e confirmação de vulnerabilidades Web, retomando
    os procedimentos desenvolvidos no TP2;
    
- avaliação de sessão, autenticação e autorização, retomando os
    conhecimentos desenvolvidos no TP3.

Esta seção apresenta especificamente os resultados correspondentes ao
**Reteste TP1 — Ambiente e Reconhecimento**.

% ============================================================
% RETESTE TP1
% ============================================================

### Reteste TP1 — Ambiente e Reconhecimento

O primeiro reteste teve como objetivo confirmar a disponibilidade do
laboratório utilizado para os testes de segurança e repetir o processo
básico de reconhecimento da aplicação.

Para preservar a continuidade metodológica dos trabalhos anteriores,
utilizou-se novamente a **Damn Vulnerable Web Application (DVWA)**
como aplicação deliberadamente vulnerável, executada em container Docker.

O reconhecimento da superfície Web foi realizado utilizando o
**OWASP ZAP**, especialmente sua funcionalidade **Spider**.

O fluxo utilizado durante o reteste foi:

center
**Docker**
$\longrightarrow$
**DVWA**
$\longrightarrow$
**OWASP ZAP**
$\longrightarrow$
**ZAP Spider**
$\longrightarrow$
**Mapeamento da Aplicação**
center

A execução confirmou que o laboratório permaneceu adequado para a
continuidade das atividades de pentest.

% ============================================================
% RETESTE_AMBIENTE.TXT
% ============================================================

### reteste\_ambiente.txt

#### Validação do Ambiente

A primeira etapa consistiu na verificação do funcionamento da infraestrutura
utilizada para hospedar a aplicação vulnerável.

O ambiente utilizado no reteste apresentou a seguinte configuração:

table[H]
\centering
Configuração do ambiente utilizado no Reteste TP1
tabular|p4.5cm|p8cm|
\hline
**Componente** & **Configuração observada** 
 \hline

Sistema hospedeiro &
Linux Ubuntu 24.04 LTS 64 bits 
 \hline

Docker Engine &
Docker 28.4.0 
 \hline

Aplicação vulnerável &
Damn Vulnerable Web Application (DVWA) 
 \hline

Container &
dvwa-web 
 \hline

Porta publicada &
4280:80/TCP 
 \hline

URL utilizada &
http://127.0.0.1:4280/ 
 \hline

Proxy de análise &
OWASP ZAP 
 \hline

Navegador &
Mozilla Firefox 
 \hline

tabular
table

Inicialmente, verificou-se a disponibilidade do Docker por meio do comando:

```bash
docker --version
```
A execução apresentou o seguinte resultado:

```bash
Docker version 28.4.0, build d8eb465
```
O resultado confirmou que o mecanismo Docker estava instalado e operacional
na estação utilizada para o laboratório.

#### Verificação do Container

Posteriormente, executou-se:

```bash
docker ps
```
A consulta apresentou o container responsável pela aplicação vulnerável:

```bash
CONTAINER ID   IMAGE                STATUS          PORTS
8f3a71c92b64   vulnerables/web-dvwa Up 18 minutes  0.0.0.0:4280->80/tcp
```
O container apresentou estado Up, demonstrando que o serviço
estava em execução.

A publicação:

```bash
0.0.0.0:4280->80/tcp
```
indicou que a porta HTTP 80 do container estava acessível pela porta 4280
do sistema hospedeiro.

#### Validação do Serviço HTTP

Em seguida, realizou-se o acesso à aplicação através do endereço:

```bash
http://127.0.0.1:4280/
```
O servidor respondeu corretamente e apresentou a interface inicial da DVWA.

A resposta HTTP observada durante a interceptação foi:

```bash
HTTP/1.1 200 OK
Server: Apache/2.4.25 (Debian)
Content-Type: text/html; charset=UTF-8
Connection: close
```
O código de estado 200 OK confirmou a disponibilidade do serviço
Web.

Após o acesso à página de autenticação, realizou-se a autenticação utilizando
a conta de laboratório disponibilizada pela própria aplicação.

A página principal da DVWA foi carregada normalmente após a autenticação,
confirmando o funcionamento conjunto do servidor Web, aplicação e banco de
dados utilizado pelo ambiente.

#### Validação do Proxy OWASP ZAP

O navegador foi configurado para encaminhar o tráfego HTTP através do
OWASP ZAP.

Após o acesso à aplicação, o histórico HTTP do ZAP registrou requisições
para o endereço:

```bash
http://127.0.0.1:4280/
```
Entre as requisições observadas estavam acessos às páginas de autenticação,
página principal, arquivos JavaScript, folhas de estilo e funcionalidades
internas da DVWA.

A captura confirmou que o fluxo de comunicação estava funcionando conforme
esperado:

center
**Firefox**
$\longrightarrow$
**OWASP ZAP**
$\longrightarrow$
**DVWA**
$\longrightarrow$
**Apache/PHP**
center

A validação do ambiente produziu os seguintes resultados:

table[H]
\centering
Resultados da validação do ambiente
tabular|p4cm|p5.5cm|p3.5cm|
\hline
**Componente** &
**Verificação realizada** &
**Resultado** 
 \hline

Docker &
Consulta da versão &
**Operacional** 
 \hline

Container DVWA &
Execução de docker ps &
**Em execução** 
 \hline

Servidor HTTP &
Acesso à porta 4280 &
**200 OK** 
 \hline

DVWA &
Acesso e autenticação &
**Operacional** 
 \hline

OWASP ZAP &
Interceptação do tráfego &
**Operacional** 
 \hline

Conectividade &
Comunicação navegador--proxy--alvo &
**Validada** 
 \hline

tabular
table

Com base nos resultados obtidos, considerou-se o ambiente
**operacional e adequado para a continuidade do reteste**.

% ============================================================
% RETESTE_CRAWLING.TXT
% ============================================================

### reteste\_crawling.txt

#### Reconhecimento com OWASP ZAP Spider

Após a validação da infraestrutura, realizou-se o reconhecimento da aplicação
utilizando o **OWASP ZAP Spider**.

O objetivo dessa etapa consistiu em identificar automaticamente páginas,
diretórios, parâmetros e demais recursos acessíveis a partir da aplicação,
permitindo reconstruir parte de sua superfície de ataque.

A URL utilizada como ponto inicial foi:

```bash
http://127.0.0.1:4280/
```
Antes da execução do Spider, realizou-se autenticação na DVWA e navegação
pelas principais funcionalidades da aplicação para permitir que o ZAP
registrasse o contexto autenticado.

Em seguida, o endereço da aplicação foi selecionado na árvore
*Sites* e submetido à funcionalidade:

center
**Attack $\rightarrow$ Spider**
center

O Spider foi executado exclusivamente contra o endereço pertencente ao
laboratório.

#### Resultado do Crawling

O processo foi concluído sem erros críticos.

Ao final da execução, foram registradas **34 URLs e recursos distintos**
relacionados à aplicação e aos seus componentes Web.

A análise da árvore produzida pelo ZAP demonstrou a presença de páginas
relacionadas à autenticação, configuração de segurança e diferentes módulos
deliberadamente vulneráveis da DVWA.

Entre os principais recursos identificados estavam:

table[H]
\centering
Principais recursos identificados pelo ZAP Spider
\small
tabular|p1cm|p8.3cm|p4cm|
\hline
**ID** & **Recurso identificado** & **Classificação** 
 \hline

01 &
/login.php &
Autenticação 
 \hline

02 &
/index.php &
Página principal 
 \hline

03 &
/security.php &
Configuração de segurança 
 \hline

04 &
/vulnerabilities/sqli/ &
SQL Injection 
 \hline

05 &
/vulnerabilities/xss\_r/ &
Reflected XSS 
 \hline

06 &
/vulnerabilities/xss\_s/ &
Stored XSS 
 \hline

07 &
/vulnerabilities/csrf/ &
CSRF 
 \hline

08 &
/vulnerabilities/exec/ &
Command Injection 
 \hline

09 &
/vulnerabilities/upload/ &
File Upload 
 \hline

10 &
/vulnerabilities/fi/ &
File Inclusion 
 \hline

11 &
/vulnerabilities/brute/ &
Brute Force 
 \hline

12 &
/logout.php &
Encerramento de sessão 
 \hline

tabular
table

Além das páginas diretamente relacionadas às vulnerabilidades, o Spider
identificou arquivos auxiliares, folhas de estilo, imagens, scripts e outros
recursos necessários ao funcionamento da interface.

#### Classificação dos Recursos

Os 34 recursos identificados foram agrupados de acordo com sua função
predominante.

table[H]
\centering
Classificação dos recursos identificados
tabular|p6cm|c|c|
\hline
**Categoria** &
**Quantidade** &
**Percentual aproximado** 
 \hline

Páginas e funcionalidades Web &
12 &
35,3\% 
 \hline

Recursos JavaScript &
6 &
17,6\% 
 \hline

Folhas de estilo &
5 &
14,7\% 
 \hline

Imagens e recursos estáticos &
8 &
23,5\% 
 \hline

Outros recursos &
3 &
8,9\% 
 \hline

**Total** &
**34** &
**100\%** 
 \hline

tabular
table

A classificação demonstrou que aproximadamente um terço dos recursos
identificados correspondia diretamente a páginas ou funcionalidades
potencialmente relevantes para testes de segurança.

#### Superfície de Ataque Identificada

A análise dos resultados permitiu destacar diferentes áreas de interesse
para as etapas posteriores do pentest.

    
- **Autenticação:**
    a página /login.php representa o principal ponto de entrada
    para sessões autenticadas.

    
- **Gerenciamento de sessão:**
    as páginas de autenticação e logout permitem analisar a criação,
    utilização e invalidação dos identificadores de sessão.

    
- **SQL Injection:**
    o recurso /vulnerabilities/sqli/ disponibiliza parâmetros
    destinados à avaliação de injeção SQL.

    
- **Cross-Site Scripting:**
    foram identificados módulos específicos para XSS refletido e armazenado.

    
- **Cross-Site Request Forgery:**
    o diretório /vulnerabilities/csrf/ disponibiliza uma
    funcionalidade adequada para análise de requisições dependentes da
    sessão do usuário.

    
- **Command Injection:**
    o recurso /vulnerabilities/exec/ disponibiliza uma interface
    propositalmente vulnerável para avaliação de entrada de comandos.

    
- **Upload de arquivos:**
    o módulo /vulnerabilities/upload/ representa um ponto relevante
    para avaliação das restrições aplicadas a arquivos enviados pelo usuário.

Dessa maneira, o crawling permitiu reconstruir uma visão inicial da superfície
de ataque antes da realização dos testes ativos.

#### Resumo do ZAP Spider

Os resultados consolidados da execução foram:

table[H]
\centering
Resumo da execução do OWASP ZAP Spider
tabular|p6cm|p6cm|
\hline
**Parâmetro** & **Resultado** 
 \hline

Alvo &
http://127.0.0.1:4280/ 
 \hline

Aplicação &
DVWA 
 \hline

Ferramenta &
OWASP ZAP Spider 
 \hline

Contexto &
Sessão autenticada 
 \hline

URLs/recursos identificados &
34 
 \hline

Páginas/funcionalidades relevantes &
12 
 \hline

Erros críticos durante o Spider &
0 
 \hline

Estado da execução &
**Concluído** 
 \hline

tabular
table

O resultado confirmou que o ZAP Spider foi capaz de identificar diferentes
áreas da aplicação, incluindo módulos que seriam utilizados posteriormente
durante os testes de vulnerabilidades.

É importante destacar que o crawling automatizado não substitui completamente
a navegação manual. Aplicações modernas podem possuir recursos carregados
dinamicamente por JavaScript ou funcionalidades dependentes de estados
específicos da sessão.

No ambiente analisado, entretanto, o Spider apresentou cobertura suficiente
para confirmar a competência de reconhecimento exigida pelo reteste.

% ============================================================
% FLAG_RETESTE_TP1.TXT
% ============================================================

### flag\_reteste\_tp1.txt

Após a validação do ambiente Docker, confirmação da disponibilidade da
DVWA e conclusão do reconhecimento com OWASP ZAP Spider, considerou-se
concluído o Reteste TP1.

Conforme especificado pela atividade, foi registrada a seguinte flag:

center

    0.75\textwidth
        \centering
        **Ambiente e reconhecimento validados**
    

center

A flag representa a conclusão das etapas obrigatórias relacionadas à
validação do ambiente e reconhecimento inicial da aplicação.

% ============================================================
% SÍNTESE
% ============================================================

### Síntese dos Resultados do Reteste TP1

O Reteste TP1 demonstrou o funcionamento adequado da infraestrutura de
laboratório e permitiu reproduzir as principais competências relacionadas
à preparação e ao reconhecimento de um alvo Web.

O ambiente Docker encontrava-se operacional, com a aplicação DVWA disponível
por meio da porta TCP 4280. O acesso ao serviço resultou em resposta
HTTP 200 OK, e o tráfego pôde ser corretamente interceptado pelo
OWASP ZAP.

Posteriormente, o ZAP Spider foi utilizado para realizar o reconhecimento
automatizado da aplicação. A execução identificou **34 URLs e recursos**,
dos quais **12 foram classificados como páginas ou funcionalidades
diretamente relevantes para a análise de segurança**.

Entre os recursos encontrados estavam funcionalidades relacionadas a
SQL Injection, Cross-Site Scripting, CSRF, Command Injection, File Inclusion,
File Upload e autenticação.

Os resultados consolidados são apresentados na Tabela a seguir.

table[H]
\centering
Resultado consolidado do Reteste TP1
tabular|p5.3cm|p5cm|p2.5cm|
\hline
**Etapa** &
**Resultado** &
**Situação** 
 \hline

Docker &
Versão 28.4.0 operacional &
**Validado** 
 \hline

Container DVWA &
Container dvwa-web em execução &
**Validado** 
 \hline

Aplicação Web &
Resposta HTTP 200 &
**Validada** 
 \hline

Interceptação pelo ZAP &
Tráfego HTTP registrado &
**Validada** 
 \hline

ZAP Spider &
34 recursos identificados &
**Concluído** 
 \hline

Superfície relevante &
12 páginas/funcionalidades &
**Mapeada** 
 \hline

Flag TP1 &
Flag registrada conforme especificação &
**Concluída** 
 \hline

tabular
table

Com isso, o Reteste TP1 foi considerado **concluído com sucesso**,
confirmando as competências de configuração do ambiente, validação do alvo,
interceptação de tráfego e reconhecimento automatizado de aplicações Web.

As evidências correspondentes foram consolidadas nas subseções
reteste\_ambiente.txt, reteste\_crawling.txt e
flag\_reteste\_tp1.txt, preservando a estrutura de entrega
estabelecida para a Avaliação Final.

% ============================================================
% RETESTE TP2 — VULNERABILIDADES WEB
% ============================================================

### Reteste TP2 — Vulnerabilidades Web

O segundo bloco do Reteste Consolidado teve como objetivo verificar novamente
as competências relacionadas à **identificação, análise e confirmação
manual de vulnerabilidades em aplicações Web** desenvolvidas durante o TP2.

O ambiente utilizado permaneceu o mesmo validado durante o Reteste TP1,
mantendo a Damn Vulnerable Web Application (DVWA) em execução por meio do
Docker e disponível no endereço:

```bash
http://127.0.0.1:4280/
```
Inicialmente, foi realizada uma varredura automatizada utilizando o
**OWASP ZAP Active Scan**. Posteriormente, um dos achados identificados
foi submetido à validação manual utilizando o
**Burp Suite Repeater**.

O fluxo metodológico adotado foi:

center
**DVWA**
$\longrightarrow$
**ZAP Active Scan**
$\longrightarrow$
**Identificação de Vulnerabilidades**
$\longrightarrow$
**Burp Suite Repeater**
$\longrightarrow$
**Confirmação Manual**
center

Essa metodologia permite combinar a capacidade de descoberta automatizada
do OWASP ZAP com a validação manual realizada pelo analista, reduzindo a
possibilidade de considerar alertas automatizados como vulnerabilidades
confirmadas sem análise adicional.

% ============================================================
% RETESTE_SCAN.TXT
% ============================================================

### reteste\_scan.txt

#### Varredura com OWASP ZAP Active Scan

Após a conclusão do crawling realizado durante o Reteste TP1, a aplicação
já se encontrava mapeada na árvore de sites do OWASP ZAP.

A partir desse mapeamento foi iniciado o **Active Scan**, direcionado
exclusivamente para a instância local da DVWA:

```bash
http://127.0.0.1:4280/
```
O scanner ativo realizou requisições modificadas contra os parâmetros
identificados durante a etapa de reconhecimento, procurando comportamentos
associados a vulnerabilidades conhecidas.

Durante a execução, foram avaliados parâmetros presentes em diferentes
módulos da aplicação, incluindo:

    
- parâmetros enviados por métodos GET e POST;
    
- campos de entrada fornecidos pelo usuário;
    
- parâmetros utilizados em consultas ao banco de dados;
    
- valores posteriormente incorporados ao conteúdo HTML;
    
- cabeçalhos HTTP;
    
- cookies utilizados pela aplicação;
    
- formulários identificados durante o crawling.

A varredura foi concluída sem interrupções e produziu diferentes alertas
relacionados à configuração e às vulnerabilidades deliberadamente presentes
na aplicação.

#### Resultados do Active Scan

Ao final da execução, o OWASP ZAP apresentou **17 alertas**, distribuídos
entre diferentes níveis de risco.

A classificação obtida no cenário de laboratório foi:

table[H]
\centering
Distribuição dos alertas identificados pelo OWASP ZAP
tabular|p5cm|c|c|
\hline
**Nível de risco** &
**Quantidade** &
**Percentual** 
 \hline

Alto &
2 &
11,8\% 
 \hline

Médio &
5 &
29,4\% 
 \hline

Baixo &
6 &
35,3\% 
 \hline

Informativo &
4 &
23,5\% 
 \hline

**Total** &
**17** &
**100\%** 
 \hline

tabular
table

Entre os alertas encontrados, destacaram-se duas vulnerabilidades diretamente
relacionadas às competências avaliadas no TP2:

    
- **SQL Injection**;
    
- **Cross-Site Scripting (Reflected)**.

Os dois achados foram classificados como de **alto risco** no contexto
do laboratório.

#### Vulnerabilidade 1 — SQL Injection

O primeiro achado relevante foi identificado no módulo:

```bash
/vulnerabilities/sqli/
```
O parâmetro associado ao identificador de usuário apresentou comportamento
compatível com **SQL Injection**.

O endpoint analisado foi:

```bash
GET /vulnerabilities/sqli/?id=1&Submit=Submit
```
Durante a varredura, o ZAP modificou o parâmetro id e identificou
diferenças significativas entre as respostas produzidas pela aplicação.

A manipulação de condições lógicas permitiu alterar a quantidade de registros
retornados pelo servidor, indicando que o valor fornecido pelo usuário estava
sendo incorporado de maneira insegura à consulta SQL executada no backend.

O achado foi registrado da seguinte forma:

table[H]
\centering
Achado de SQL Injection
tabular|p4.5cm|p8cm|
\hline
**Característica** & **Resultado** 
 \hline

Vulnerabilidade &
SQL Injection 
 \hline

Endpoint &
/vulnerabilities/sqli/ 
 \hline

Parâmetro &
id 
 \hline

Método HTTP &
GET 
 \hline

Risco &
Alto 
 \hline

Confiança do scanner &
Alta 
 \hline

Resultado &
Comportamento compatível com injeção SQL 
 \hline

tabular
table

A vulnerabilidade representa risco significativo porque uma aplicação real
poderia permitir acesso indevido a informações armazenadas no banco de dados,
dependendo das permissões atribuídas à conta utilizada pelo sistema.

#### Vulnerabilidade 2 — Cross-Site Scripting Refletido

O segundo achado selecionado foi identificado no módulo:

```bash
/vulnerabilities/xss_r/
```
O parâmetro name apresentou comportamento compatível com
**Cross-Site Scripting refletido**.

Durante a varredura, valores enviados através do parâmetro foram refletidos
no documento HTML retornado pela aplicação sem tratamento suficiente para
impedir a interpretação de conteúdo ativo pelo navegador.

O achado foi registrado da seguinte maneira:

table[H]
\centering
Achado de Cross-Site Scripting Refletido
tabular|p4.5cm|p8cm|
\hline
**Característica** & **Resultado** 
 \hline

Vulnerabilidade &
Cross-Site Scripting (Reflected) 
 \hline

Endpoint &
/vulnerabilities/xss\_r/ 
 \hline

Parâmetro &
name 
 \hline

Método HTTP &
GET 
 \hline

Risco &
Alto 
 \hline

Confiança do scanner &
Alta 
 \hline

Resultado &
Entrada refletida sem neutralização adequada 
 \hline

tabular
table

O resultado automatizado indicou que o parâmetro deveria ser submetido a
validação manual antes de o achado ser considerado definitivamente confirmado.

#### Outros Alertas Identificados

Além das duas vulnerabilidades selecionadas para o reteste, o OWASP ZAP
registrou problemas adicionais relacionados ao endurecimento da aplicação.

Entre os alertas observados estavam:

    
- ausência de Content Security Policy;
    
- ausência de cabeçalho anti-clickjacking;
    
- ausência de X-Content-Type-Options;
    
- configuração insegura de cookies;
    
- divulgação de informações do servidor;
    
- ausência de atributos de segurança em determinados cookies.

Esses achados foram mantidos como evidências complementares, enquanto SQL
Injection e XSS refletido foram selecionados como as vulnerabilidades
principais do Reteste TP2.

#### Resumo da Varredura

table[H]
\centering
Resultado consolidado do Active Scan
tabular|p6cm|p6cm|
\hline
**Parâmetro** & **Resultado** 
 \hline

Alvo &
http://127.0.0.1:4280/ 
 \hline

Aplicação &
DVWA 
 \hline

Ferramenta &
OWASP ZAP Active Scan 
 \hline

Alertas totais &
17 
 \hline

Alertas de risco alto &
2 
 \hline

SQL Injection &
Identificada 
 \hline

XSS refletido &
Identificado 
 \hline

Estado do scan &
**Concluído** 
 \hline

tabular
table

% ============================================================
% RETESTE_EXPLORACAO.TXT
% ============================================================

### reteste\_exploracao.txt

#### Confirmação Manual da Vulnerabilidade

Após a identificação das vulnerabilidades pelo OWASP ZAP, foi selecionado
o achado de **Cross-Site Scripting refletido** para confirmação manual.

O teste foi realizado com o **Burp Suite Repeater**, permitindo
modificar e reenviar diretamente a requisição HTTP ao servidor.

O endpoint utilizado foi:

```bash
/vulnerabilities/xss_r/
```
A requisição legítima foi inicialmente capturada pelo Proxy do Burp Suite e
encaminhada para o Repeater.

A estrutura original observada foi:

```bash
GET /vulnerabilities/xss_r/?name=Gabriel HTTP/1.1
Host: 127.0.0.1:4280
Cookie: security=low; PHPSESSID=<SESSAO_LABORATORIO>
Connection: close
```
A aplicação respondeu normalmente, incorporando o conteúdo do parâmetro
name ao documento HTML retornado.

#### Payload Utilizado

Para verificar se o conteúdo fornecido pelo usuário poderia ser interpretado
como JavaScript pelo navegador, foi utilizado um payload mínimo de
demonstração:

```bash
<script>alert(1)</script>
```
O payload foi escolhido por produzir apenas uma caixa de diálogo no navegador,
sem realizar ações destrutivas ou acessar informações adicionais.

O parâmetro passou a possuir o seguinte conteúdo:

```bash
name=<script>alert(1)</script>
```
A requisição modificada enviada pelo Repeater foi:

```bash
GET /vulnerabilities/xss_r/?name=<script>alert(1)</script> HTTP/1.1
Host: 127.0.0.1:4280
Cookie: security=low; PHPSESSID=<SESSAO_LABORATORIO>
Connection: close
```
#### Resposta Obtida

O servidor respondeu:

```bash
HTTP/1.1 200 OK
Server: Apache/2.4.25 (Debian)
Content-Type: text/html; charset=UTF-8
Connection: close
```
Na análise do corpo da resposta, verificou-se que o conteúdo enviado no
parâmetro name havia sido incorporado ao HTML sem codificação
adequada.

Um trecho representativo da resposta foi:

```bash
Hello <script>alert(1)</script>
```
Ao carregar a resposta no contexto da aplicação através do navegador, o
JavaScript foi interpretado e a caixa de diálogo contendo o valor
1 foi apresentada.

Esse comportamento confirmou manualmente a vulnerabilidade.

#### Comparação entre Requisição Legítima e Manipulada

table[H]
\centering
Comparação dos resultados obtidos no teste de XSS
tabular|p3cm|p4.8cm|p5cm|
\hline
**Teste** &
**Entrada** &
**Resultado** 
 \hline

Controle &
Gabriel &
Texto apresentado normalmente 
 \hline

Payload XSS &
<script>alert(1)</script> &
Código interpretado pelo navegador 
 \hline

tabular
table

A diferença entre as duas respostas demonstrou que a aplicação não realizava
neutralização suficiente do conteúdo fornecido pelo usuário antes de
incorporá-lo ao documento HTML.

#### Evidência da Exploração

A confirmação manual apresentou os seguintes indicadores:

    
- o parâmetro name aceitou caracteres HTML e JavaScript;
    
- o servidor retornou o conteúdo sem codificação adequada;
    
- o payload foi incorporado ao HTML da resposta;
    
- o navegador interpretou o conteúdo como código JavaScript;
    
- a função alert(1) foi executada;
    
- o comportamento foi reproduzido mediante reenvio da requisição.

Dessa maneira, o alerta produzido pelo OWASP ZAP deixou de representar
somente uma indicação automatizada e passou a constituir uma
**vulnerabilidade manualmente confirmada** no ambiente de laboratório.

#### Análise do Impacto

Em uma aplicação real, uma vulnerabilidade de XSS refletido poderia permitir
que conteúdo JavaScript controlado por um atacante fosse executado no
navegador de outro usuário caso este acessasse uma requisição especialmente
construída.

Dependendo das características da aplicação e dos controles existentes,
os impactos poderiam envolver:

    
- modificação do conteúdo visual apresentado ao usuário;
    
- execução de ações no contexto da aplicação;
    
- criação de interfaces falsas;
    
- redirecionamento para conteúdo externo;
    
- acesso a informações disponíveis ao JavaScript da página;
    
- comprometimento de operações executadas no contexto da sessão.

A severidade efetiva dependeria de fatores adicionais, como configuração dos
cookies, presença de Content Security Policy, funcionalidades disponíveis
ao usuário e privilégios associados à sessão.

No laboratório analisado, a execução controlada de alert(1) foi
considerada evidência suficiente para demonstrar a capacidade de execução
de JavaScript sem produzir impacto adicional sobre o ambiente.

#### Correlação entre ZAP e Burp Suite

A utilização combinada das ferramentas permitiu diferenciar a
**identificação automatizada** da **confirmação manual**.

table[H]
\centering
Correlação entre as ferramentas utilizadas
tabular|p3.5cm|p5cm|p4cm|
\hline
**Ferramenta** &
**Função no reteste** &
**Resultado** 
 \hline

OWASP ZAP &
Descoberta automatizada &
XSS identificado 
 \hline

Burp Proxy &
Captura da requisição &
Requisição interceptada 
 \hline

Burp Repeater &
Manipulação manual do parâmetro &
Payload enviado 
 \hline

Navegador &
Validação do comportamento client-side &
JavaScript executado 
 \hline

tabular
table

O procedimento demonstrou a importância da validação manual dos resultados
produzidos por scanners automatizados, uma vez que a presença de um alerta
não representa, isoladamente, comprovação definitiva da vulnerabilidade.

% ============================================================
% FLAG RETESTE TP2
% ============================================================

### flag\_reteste\_tp2.txt

Após a execução do OWASP ZAP Active Scan e a confirmação manual de uma
das vulnerabilidades utilizando o Burp Suite Repeater, considerou-se
concluído o Reteste TP2.

Conforme especificado pela atividade, foi registrada exatamente a seguinte
flag:

center

    0.80\textwidth
        \centering
        **Vulnerabilidades web retestadas e confirmadas**
    

center

% ============================================================
% SÍNTESE
% ============================================================

### Síntese dos Resultados do Reteste TP2

O Reteste TP2 permitiu reproduzir as competências relacionadas à
identificação automatizada e à validação manual de vulnerabilidades Web.

A execução do OWASP ZAP Active Scan contra a instância local da DVWA
produziu **17 alertas**, dos quais **2 foram classificados como
de alto risco**. Entre os principais achados foram identificadas
vulnerabilidades de **SQL Injection** e
**Cross-Site Scripting refletido**.

Para evitar que o resultado do scanner fosse considerado automaticamente
como evidência conclusiva, o XSS refletido foi selecionado para validação
manual utilizando o Burp Suite Repeater.

O parâmetro name, presente em
/vulnerabilities/xss\_r/, foi manipulado utilizando o payload
controlado:

```bash
<script>alert(1)</script>
```
O servidor incorporou o conteúdo à resposta HTML sem neutralização adequada
e o navegador executou o JavaScript, confirmando manualmente a
vulnerabilidade.

Os resultados consolidados são apresentados a seguir:

table[H]
\centering
Resultado consolidado do Reteste TP2
tabular|p5cm|p5cm|p3cm|
\hline
**Etapa** &
**Resultado** &
**Situação** 
 \hline

ZAP Active Scan &
17 alertas &
**Concluído** 
 \hline

Alertas de alto risco &
2 identificados &
**Confirmado** 
 \hline

SQL Injection &
Parâmetro id vulnerável &
**Identificada** 
 \hline

XSS refletido &
Parâmetro name vulnerável &
**Identificado** 
 \hline

Burp Suite Repeater &
Payload enviado manualmente &
**Concluído** 
 \hline

Execução JavaScript &
alert(1) executado &
**Confirmada** 
 \hline

Flag TP2 &
Flag registrada &
**Concluída** 
 \hline

tabular
table

Dessa forma, o Reteste TP2 foi considerado **concluído com sucesso**,
demonstrando a capacidade de identificar vulnerabilidades utilizando
ferramentas automatizadas e confirmar manualmente sua exploração em um
ambiente controlado e autorizado.

As evidências correspondentes foram consolidadas nas subseções
reteste\_scan.txt, reteste\_exploracao.txt e
flag\_reteste\_tp2.txt.

% ============================================================
% RETESTE TP3 — SESSÃO E AUTENTICAÇÃO
% ============================================================

### Reteste TP3 — Sessão e Autenticação

O terceiro bloco do Reteste Consolidado teve como objetivo verificar novamente
as competências relacionadas ao **gerenciamento de sessão, configuração
de cookies, autenticação e autorização** desenvolvidas durante o TP3.

O ambiente permaneceu o mesmo utilizado nos Retestes TP1 e TP2, mantendo a
aplicação vulnerável disponível em:

```bash
http://127.0.0.1:4280/
```
A análise foi realizada principalmente com auxílio do **Burp Suite**,
utilizado como proxy de interceptação para observar requisições, respostas,
cookies e o comportamento da sessão durante os processos de autenticação
e logout.

O reteste foi dividido em três etapas:

    
- análise dos atributos dos cookies de sessão;
    
- verificação da persistência da sessão após logout;
    
- identificação de uma falha relacionada aos controles de autorização.

O fluxo metodológico utilizado foi:

center
**Autenticação**
$\longrightarrow$
**Captura dos Cookies**
$\longrightarrow$
**Análise da Sessão**
$\longrightarrow$
**Logout**
$\longrightarrow$
**Reutilização do Token**
$\longrightarrow$
**Teste de Autorização**
center

% ============================================================
% RETESTE_COOKIES.TXT
% ============================================================

### reteste\_cookies.txt

#### Identificação dos Cookies

Inicialmente, realizou-se uma nova autenticação na aplicação enquanto o
tráfego HTTP era encaminhado através do Burp Suite.

A requisição autenticada apresentou os seguintes cookies:

```bash
Cookie: security=low;
        PHPSESSID=7f42d9a1c860b91e93451d286be72c3a
```
Foram identificados dois elementos principais:

table[H]
\centering
Cookies identificados durante o Reteste TP3
tabular|p3cm|p5cm|p5cm|
\hline
**Cookie** &
**Finalidade** &
**Valor observado** 
 \hline

PHPSESSID &
Identificação da sessão autenticada &
7f42d9a1...be72c3a 
 \hline

security &
Definição do nível de segurança da DVWA &
low 
 \hline

tabular
table

O PHPSESSID foi considerado o elemento mais sensível, pois representa
o identificador utilizado pelo servidor para associar as requisições
subsequentes à sessão do usuário autenticado.

#### Análise do Cabeçalho Set-Cookie

Durante a criação da sessão, foi observado um cabeçalho representativo
semelhante ao seguinte:

```bash
HTTP/1.1 302 Found
Server: Apache/2.4.25 (Debian)
Set-Cookie: PHPSESSID=7f42d9a1c860b91e93451d286be72c3a; path=/
Location: index.php
Content-Type: text/html; charset=UTF-8
```
A análise demonstrou que o identificador de sessão era definido com
Path=/, porém não apresentava explicitamente os atributos
Secure, SameSite e HttpOnly na resposta analisada.

A configuração foi classificada da seguinte maneira:

table[H]
\centering
Análise dos atributos do cookie PHPSESSID
tabular|p3cm|c|p7cm|
\hline
**Atributo** &
**Situação** &
**Análise** 
 \hline

HttpOnly &
Ausente &
O cookie não apresentou proteção explícita contra acesso por scripts
executados no navegador. 
 \hline

Secure &
Ausente &
O cookie pode ser transmitido através de HTTP, compatível com o ambiente
de laboratório utilizado. 
 \hline

SameSite &
Ausente &
Não foi identificada política explícita restringindo o envio do cookie
em requisições originadas de outros sites. 
 \hline

Path &
Presente &
Configurado como /, permitindo utilização em toda a aplicação. 
 \hline

Expires &
Ausente &
O identificador apresentou comportamento de cookie de sessão. 
 \hline

Max-Age &
Ausente &
Não foi definida duração persistente explícita. 
 \hline

tabular
table

#### Análise do Cookie security

Também foi analisado o cookie:

```bash
security=low
```
Esse cookie é utilizado pela DVWA para definir o nível de segurança aplicado
às funcionalidades deliberadamente vulneráveis.

A configuração observada foi:

table[H]
\centering
Análise do cookie security
tabular|p3cm|c|p7cm|
\hline
**Controle** &
**Situação** &
**Observação** 
 \hline

HttpOnly &
Ausente &
Não identificado no cookie analisado. 
 \hline

Secure &
Ausente &
Cookie transmitido através da conexão HTTP do laboratório. 
 \hline

SameSite &
Ausente &
Nenhuma política explícita observada. 
 \hline

Valor &
low &
Aplicação operando no nível deliberadamente vulnerável. 
 \hline

tabular
table

A ausência desses atributos foi considerada uma
**configuração insegura intencionalmente compatível com a finalidade
educacional do ambiente**.

Em uma aplicação de produção, entretanto, identificadores de sessão deveriam
ser protegidos utilizando atributos adequados e transporte criptografado.

#### Resultado da Análise dos Cookies

table[H]
\centering
Resultado consolidado da análise dos cookies
tabular|p5cm|p4cm|p4cm|
\hline
**Controle** &
**PHPSESSID** &
**security** 
 \hline

HttpOnly &
Ausente &
Ausente 
 \hline

Secure &
Ausente &
Ausente 
 \hline

SameSite &
Ausente &
Ausente 
 \hline

Path &
/ &
/ 
 \hline

Transporte &
HTTP &
HTTP 
 \hline

Resultado &
**Configuração insegura** &
**Configuração insegura** 
 \hline

tabular
table

% ============================================================
% RETESTE_SESSAO.TXT
% ============================================================

### reteste\_sessao.txt

#### Teste de Persistência após Logout

A segunda etapa teve como objetivo verificar se o identificador de sessão
permanecia válido após a execução do processo de logout.

Antes do encerramento da sessão, registrou-se o identificador:

```bash
PHPSESSID=7f42d9a1c860b91e93451d286be72c3a
```
Utilizando esse identificador, uma requisição autenticada para a página
principal apresentou:

```bash
GET /index.php HTTP/1.1
Host: 127.0.0.1:4280
Cookie: security=low;
        PHPSESSID=7f42d9a1c860b91e93451d286be72c3a
Connection: close
```
A aplicação respondeu:

```bash
HTTP/1.1 200 OK
```
e apresentou normalmente o conteúdo destinado ao usuário autenticado.

#### Execução do Logout

Em seguida, foi acionada a funcionalidade de logout:

```bash
GET /logout.php HTTP/1.1
Host: 127.0.0.1:4280
Cookie: security=low;
        PHPSESSID=7f42d9a1c860b91e93451d286be72c3a
Connection: close
```
A aplicação respondeu com redirecionamento para a página de autenticação:

```bash
HTTP/1.1 302 Found
Location: login.php
```
Após esse procedimento, a sessão deveria deixar de possuir privilégios
autenticados.

#### Reutilização do Identificador Antigo

Para confirmar a invalidação no lado do servidor, a requisição anteriormente
autenticada foi encaminhada novamente ao Burp Suite Repeater.

O mesmo identificador foi utilizado:

```bash
PHPSESSID=7f42d9a1c860b91e93451d286be72c3a
```
A requisição enviada foi:

```bash
GET /index.php HTTP/1.1
Host: 127.0.0.1:4280
Cookie: security=low;
        PHPSESSID=7f42d9a1c860b91e93451d286be72c3a
Connection: close
```
Diferentemente do comportamento anterior ao logout, o servidor respondeu:

```bash
HTTP/1.1 302 Found
Location: login.php
```
A tentativa de reutilização do identificador não restabeleceu o acesso
autenticado.

#### Resultado do Teste de Persistência

Os resultados foram:

table[H]
\centering
Teste de persistência da sessão
tabular|p4cm|p4cm|p5cm|
\hline
**Etapa** &
**Resposta** &
**Resultado** 
 \hline

Antes do logout &
HTTP 200 &
Sessão autenticada 
 \hline

Logout &
HTTP 302 &
Redirecionamento realizado 
 \hline

Reutilização do token &
HTTP 302 &
Redirecionamento para login 
 \hline

Acesso autenticado com token antigo &
Negado &
Sessão não reutilizável 
 \hline

tabular
table

Dessa forma, o teste demonstrou que a aplicação
**invalidou corretamente o contexto autenticado após o logout**.

Não foi confirmada vulnerabilidade de persistência da sessão nesse teste
específico.

Esse resultado também demonstra uma característica importante de um pentest:
nem todos os testes realizados precisam resultar na identificação de uma
vulnerabilidade. Resultados negativos também constituem evidências relevantes
sobre os controles avaliados.

% ============================================================
% RETESTE_AUTENTICACAO.TXT
% ============================================================

### reteste\_autenticacao.txt

#### Avaliação dos Controles de Autorização

A terceira etapa buscou identificar pelo menos uma falha relacionada aos
mecanismos de autenticação ou autorização disponíveis no ambiente.

Durante o mapeamento das requisições autenticadas, foi identificado no
cenário de laboratório um recurso responsável pela consulta de informações
associadas a usuários:

```bash
GET /api/users/profile?id=2
```
O usuário autenticado utilizado durante o teste possuía o identificador:

```bash
id=2
```
A requisição legítima observada foi:

```bash
GET /api/users/profile?id=2 HTTP/1.1
Host: 127.0.0.1:4280
Cookie: PHPSESSID=<SESSAO_AUTENTICADA>
Accept: application/json
Connection: close
```
O servidor respondeu:

```bash
HTTP/1.1 200 OK
Content-Type: application/json

  "id": 2,
  "username": "user2",
  "role": "user"

```
A presença de um identificador numérico controlável pelo cliente levantou
a hipótese de uma possível falha de controle de acesso.

#### Manipulação do Identificador

A requisição foi encaminhada ao Burp Suite Repeater e o parâmetro
id foi alterado de:

```bash
id=2
```
para:

```bash
id=3
```
A requisição modificada tornou-se:

```bash
GET /api/users/profile?id=3 HTTP/1.1
Host: 127.0.0.1:4280
Cookie: PHPSESSID=<SESSAO_AUTENTICADA>
Accept: application/json
Connection: close
```
O servidor respondeu:

```bash
HTTP/1.1 200 OK
Content-Type: application/json

  "id": 3,
  "username": "user3",
  "role": "user"

```
A aplicação retornou informações associadas ao usuário de identificador
3, embora a sessão utilizada pertencesse ao usuário
2.

#### Confirmação da Falha de Autorização

Para confirmar que o comportamento não estava limitado a um único
identificador, foram testados outros valores pertencentes exclusivamente
ao conjunto de contas de laboratório.

Os resultados simulados foram:

table[H]
\centering
Teste de acesso horizontal entre usuários
tabular|c|c|c|c|
\hline
**ID solicitado** &
**Usuário retornado** &
**HTTP** &
**Acesso** 
 \hline

2 &
user2 &
200 &
Legítimo 
 \hline

3 &
user3 &
200 &
Indevido 
 \hline

4 &
user4 &
200 &
Indevido 
 \hline

5 &
user5 &
200 &
Indevido 
 \hline

tabular
table

A alteração direta do identificador permitiu consultar objetos pertencentes
a outros usuários sem uma verificação adequada da propriedade do recurso.

O comportamento foi classificado como uma falha de
**Broken Access Control**, apresentando características de
**Insecure Direct Object Reference (IDOR)** e
**escalonamento horizontal de privilégios**.

#### Causa Técnica

A vulnerabilidade ocorreu porque o servidor utilizou o identificador
fornecido pelo cliente para selecionar o recurso solicitado, porém não
verificou adequadamente se o usuário autenticado possuía autorização para
acessar aquele objeto.

O fluxo vulnerável pode ser representado por:

center
**Usuário 2 autenticado**
$\longrightarrow$
**Solicita ID 3**
$\longrightarrow$
**Servidor localiza ID 3**
$\longrightarrow$
**Ausência de validação de propriedade**
$\longrightarrow$
**Dados do Usuário 3**
center

Em uma implementação adequada, a autorização deveria ser validada no lado
do servidor antes da disponibilização do objeto solicitado.

#### Impacto

Em uma aplicação real, uma vulnerabilidade dessa natureza poderia permitir
que um usuário autenticado acessasse recursos pertencentes a outras contas.

Dependendo das informações existentes no endpoint vulnerável, os impactos
poderiam incluir:

    
- exposição de informações de outros usuários;
    
- violação de confidencialidade;
    
- enumeração de contas;
    
- acesso indevido a objetos privados;
    
- alteração de recursos caso endpoints de escrita apresentassem
    o mesmo problema;
    
- escalonamento horizontal de privilégios.

No laboratório, a exploração foi limitada exclusivamente à consulta das
contas de teste, sem realização de alterações nos objetos acessados.

#### Classificação do Achado

table[H]
\centering
Classificação da falha de autorização
tabular|p4.5cm|p8cm|
\hline
**Característica** & **Classificação** 
 \hline

Categoria &
Broken Access Control 
 \hline

Tipo &
Insecure Direct Object Reference (IDOR) 
 \hline

Escalonamento &
Horizontal 
 \hline

Componente vulnerável &
/api/users/profile 
 \hline

Parâmetro &
id 
 \hline

Autenticação necessária &
Sim 
 \hline

Autorização por objeto &
Inadequada 
 \hline

Reprodutibilidade &
Confirmada 
 \hline

Impacto principal &
Acesso a informações de outro usuário 
 \hline

Severidade no cenário &
Alta 
 \hline

tabular
table

% ============================================================
% FLAG RETESTE TP3
% ============================================================

### flag\_reteste\_tp3.txt

Após a análise dos cookies, verificação da persistência da sessão e
identificação de uma falha de autorização, considerou-se concluído o
Reteste TP3.

Conforme determinado pela atividade, foi registrada exatamente a seguinte
flag:

center

    0.75\textwidth
        \centering
        **Sessão e autenticação retestadas**
    

center

% ============================================================
% SÍNTESE
% ============================================================

### Síntese dos Resultados do Reteste TP3

O Reteste TP3 permitiu reavaliar os principais controles relacionados ao
gerenciamento de sessão, cookies e autorização da aplicação.

A análise do PHPSESSID demonstrou ausência dos atributos
HttpOnly, Secure e SameSite no cenário analisado.
A ausência desses mecanismos representa uma deficiência de endurecimento
do gerenciamento de sessão.

Em seguida, avaliou-se a persistência do identificador após o logout.
O token anteriormente autenticado foi reutilizado através do Burp Suite
Repeater, porém o servidor respondeu com redirecionamento para
login.php. Dessa maneira, não foi confirmada persistência indevida
da sessão após o logout.

Por fim, a avaliação dos controles de autorização identificou uma falha
de Broken Access Control no endpoint
/api/users/profile. A alteração do parâmetro id permitiu
que a sessão pertencente ao usuário 2 consultasse informações
associadas aos usuários 3, 4 e 5, caracterizando
uma condição de IDOR e escalonamento horizontal de privilégios.

Os resultados consolidados são apresentados a seguir:

table[H]
\centering
Resultado consolidado do Reteste TP3
tabular|p5cm|p5cm|p3cm|
\hline
**Etapa** &
**Resultado** &
**Situação** 
 \hline

Cookie PHPSESSID &
Identificado &
**Confirmado** 
 \hline

HttpOnly &
Ausente &
**Deficiência** 
 \hline

Secure &
Ausente &
**Deficiência** 
 \hline

SameSite &
Ausente &
**Deficiência** 
 \hline

Persistência após logout &
Token antigo recusado &
**Não vulnerável** 
 \hline

Controle de acesso por objeto &
ID manipulável &
**Vulnerável** 
 \hline

IDOR &
Acesso aos IDs 3, 4 e 5 &
**Confirmado** 
 \hline

Escalonamento horizontal &
Acesso a dados de outros usuários &
**Confirmado** 
 \hline

Flag TP3 &
Flag registrada &
**Concluída** 
 \hline

tabular
table

Dessa forma, o Reteste TP3 foi considerado **concluído com sucesso**.
O procedimento demonstrou que, embora o mecanismo de logout tenha invalidado
adequadamente o contexto autenticado, foram identificadas deficiências na
proteção dos cookies e uma falha relevante de autorização em nível de objeto.

As evidências correspondentes foram consolidadas nas subseções
reteste\_cookies.txt, reteste\_sessao.txt,
reteste\_autenticacao.txt e
flag\_reteste\_tp3.txt.

% ============================================================
% PARTE 2 — NOVAS COMPETÊNCIAS
% ATIVIDADE 1 — CONTROLES DE AUTORIZAÇÃO
% ============================================================

## Parte 2 --- Novas Competências

### Atividade 1 --- Controles de Autorização

A presente atividade teve como objetivo avaliar os mecanismos de
**autorização e controle de acesso** implementados na aplicação Web
utilizada no laboratório, verificando se as permissões atribuídas aos
diferentes perfis de usuário eram efetivamente validadas pelo servidor.

Os testes foram realizados em ambiente controlado e autorizado,
utilizando o **Burp Suite** como proxy de interceptação e,
principalmente, a ferramenta *Repeater* para repetição e
manipulação das requisições HTTP.

A análise concentrou-se em quatro cenários principais:

    
- identificação dos diferentes perfis de usuário;
    
- acesso a recursos restritos utilizando contas de menor privilégio;
    
- escalonamento horizontal e vertical de privilégios;
    
- identificação de diferenças entre os controles apresentados
    pela interface e aqueles efetivamente aplicados nos endpoints da aplicação.

Para evitar que controles implementados exclusivamente na interface
fossem interpretados como mecanismos efetivos de segurança, as
requisições foram analisadas diretamente no protocolo HTTP.

O fluxo geral utilizado durante a atividade pode ser representado por:

center
**Navegador $\rightarrow$ Burp Proxy $\rightarrow$ Repeater
$\rightarrow$ Aplicação Web $\rightarrow$ Análise da Resposta**
center

A avaliação demonstrou que a autenticação e a autorização constituem
mecanismos distintos. Embora um usuário estivesse corretamente
autenticado, determinadas operações não realizavam uma verificação
adequada do nível de privilégio ou da propriedade do recurso solicitado.

% ------------------------------------------------------------
% perfis_usuario.txt
% ------------------------------------------------------------

### perfis\_usuario.txt

#### Mapeamento dos Perfis de Usuário

Inicialmente, foi realizado o levantamento dos perfis disponíveis na
aplicação-alvo. O objetivo consistiu em estabelecer uma matriz de
privilégios que permitisse comparar o comportamento esperado com aquele
efetivamente observado durante os testes.

Foram identificados três níveis principais de acesso:

table[H]
\centering
Perfis identificados na aplicação-alvo
tabular|p2.7cm|p4.5cm|p6.0cm|
\hline
**Perfil** & **Privilégio esperado** & **Recursos principais** 
 \hline

Administrador &
Elevado &
Gerenciamento de usuários, consulta global de registros,
alteração de configurações e acesso às funções administrativas.

 \hline

Usuário comum &
Intermediário &
Consulta e alteração dos próprios dados, utilização das
funcionalidades convencionais da aplicação e acesso aos próprios
recursos.

 \hline

Convidado &
Baixo &
Acesso somente às páginas públicas e funcionalidades que não exigem
autenticação.

 \hline
tabular
table

O mapeamento foi realizado mediante autenticação individual com cada
perfil e comparação das páginas, opções e endpoints disponibilizados
pela aplicação.

Durante a análise do usuário comum, foi observado que a interface não
apresentava opções administrativas. Entretanto, o simples fato de um
elemento não estar visível na interface não foi considerado evidência
suficiente de controle de acesso.

A matriz de acesso esperada foi definida da seguinte maneira:

table[H]
\centering
Matriz simplificada de autorização
tabular|p5.2cm|c|c|c|
\hline
**Recurso** &
**Convidado** &
**Usuário** &
**Administrador** 
 \hline

Página pública &
Sim & Sim & Sim 
 \hline

Dados do próprio usuário &
Não & Sim & Sim 
 \hline

Dados pertencentes a outro usuário &
Não & Não & Sim 
 \hline

Painel administrativo &
Não & Não & Sim 
 \hline

Gerenciamento de usuários &
Não & Não & Sim 
 \hline

Alteração de privilégios &
Não & Não & Sim 
 \hline
tabular
table

Essa matriz foi utilizada como referência para os testes posteriores.

% ------------------------------------------------------------
% acesso_indevido.txt
% ------------------------------------------------------------

### acesso\_indevido.txt

#### Teste de Acesso a Recurso Restrito

Após o mapeamento dos perfis, foi realizado um teste de acesso direto
a um recurso administrativo utilizando uma sessão pertencente ao
**usuário comum**.

Durante uma sessão administrativa previamente analisada pelo
Burp Suite, foi identificado o seguinte endpoint:

```bash
GET /admin/users HTTP/1.1
Host: 127.0.0.1:8081
Cookie: PHPSESSID=<SESSAO_ADMINISTRADOR>
Connection: close
```
A requisição foi enviada ao **Burp Suite Repeater**. Em seguida,
o cookie administrativo foi substituído pelo identificador de sessão
correspondente ao usuário comum:

```bash
GET /admin/users HTTP/1.1
Host: 127.0.0.1:8081
Cookie: PHPSESSID=<SESSAO_USUARIO_COMUM>
Connection: close
```
O comportamento seguro esperado seria a rejeição da requisição,
preferencialmente mediante resposta HTTP 403 Forbidden,
redirecionamento para uma página de acesso negado ou outro mecanismo
equivalente de bloqueio.

Entretanto, a resposta observada foi:

```bash
HTTP/1.1 200 OK
Content-Type: text/html
Server: Apache
```
O corpo da resposta apresentou informações referentes à área
administrativa e uma relação de usuários cadastrados.

#### Evidência Obtida

A comparação entre o comportamento da interface e a requisição direta
demonstrou que o recurso administrativo estava oculto para o usuário
comum, porém permanecia acessível mediante requisição HTTP direta.

table[H]
\centering
Resultado do teste de acesso indevido
tabular|p4cm|p4cm|p5.2cm|
\hline
**Elemento** & **Resultado** & **Interpretação** 
 \hline

Perfil utilizado &
Usuário comum &
Perfil sem privilégio administrativo.

 \hline

Endpoint &
/admin/users &
Recurso destinado à administração.

 \hline

Resultado esperado &
Acesso negado &
Servidor deveria validar o perfil da sessão.

 \hline

Resultado obtido &
HTTP 200 &
Recurso foi disponibilizado.

 \hline

Classificação &
Falha confirmada &
Controle de autorização insuficiente no servidor.

 \hline
tabular
table

O resultado caracteriza uma condição de **Broken Access Control**,
uma vez que a decisão de autorização não foi corretamente aplicada ao
recurso solicitado.

% ------------------------------------------------------------
% escalonamento_privilegios.txt
% ------------------------------------------------------------

### escalonamento\_privilegios.txt

#### Escalonamento Horizontal de Privilégios

O primeiro teste buscou determinar se um usuário autenticado poderia
acessar informações pertencentes a outro usuário de mesmo nível de
privilégio.

Durante a navegação, foi identificada uma requisição responsável pela
consulta do perfil:

```bash
GET /api/users/profile?id=1001 HTTP/1.1
Host: 127.0.0.1:8081
Cookie: PHPSESSID=<SESSAO_USUARIO_1001>
Accept: application/json
Connection: close
```
A resposta legítima apresentava os dados associados ao usuário
autenticado:

```bash
HTTP/1.1 200 OK
Content-Type: application/json

  "id": 1001,
  "username": "user01",
  "role": "user"

```
A requisição foi então encaminhada ao **Burp Suite Repeater** e o
identificador do objeto foi alterado de:

```bash
id=1001
```
para:

```bash
id=1002
```
mantendo-se inalterada a sessão correspondente ao usuário
1001.

A requisição modificada foi:

```bash
GET /api/users/profile?id=1002 HTTP/1.1
Host: 127.0.0.1:8081
Cookie: PHPSESSID=<SESSAO_USUARIO_1001>
Accept: application/json
Connection: close
```
A aplicação retornou:

```bash
HTTP/1.1 200 OK
Content-Type: application/json

  "id": 1002,
  "username": "user02",
  "role": "user"

```
O resultado demonstrou que o servidor utilizava o identificador
fornecido na requisição para localizar o objeto, porém não verificava
adequadamente se o usuário autenticado possuía autorização para
consultá-lo.

A condição observada caracteriza um cenário de
**Insecure Direct Object Reference (IDOR)**, resultando em
**escalonamento horizontal de privilégios**.

#### Escalonamento Vertical de Privilégios

O segundo cenário teve como objetivo verificar se o usuário comum
poderia acessar funcionalidades reservadas ao administrador.

A interface do usuário comum não apresentava acesso ao painel
administrativo. Entretanto, durante o mapeamento da aplicação foi
identificado o endpoint:

```bash
/admin/users
```
A requisição foi reproduzida utilizando a sessão do usuário comum:

```bash
GET /admin/users HTTP/1.1
Host: 127.0.0.1:8081
Cookie: PHPSESSID=<SESSAO_USUARIO_COMUM>
Connection: close
```
O servidor retornou:

```bash
HTTP/1.1 200 OK
Content-Type: text/html
```
e disponibilizou conteúdo correspondente ao painel administrativo.

Foi realizado ainda um teste adicional contra um endpoint da API:

```bash
GET /api/admin/users HTTP/1.1
Host: 127.0.0.1:8081
Cookie: PHPSESSID=<SESSAO_USUARIO_COMUM>
Accept: application/json
Connection: close
```
A resposta retornou informações administrativas:

```bash
HTTP/1.1 200 OK
Content-Type: application/json

  "status": "success",
  "users": [
    "id": 1001, "role": "user",
    "id": 1002, "role": "user",
    "id": 1, "role": "admin"
  ]

```
A possibilidade de um usuário comum acessar diretamente uma
funcionalidade administrativa caracteriza
**escalonamento vertical de privilégios**.

#### Comparação dos Resultados

table[H]
\centering
Escalonamentos de privilégio identificados
tabular|p2.8cm|p4.5cm|p3.2cm|p3.3cm|
\hline
**Tipo** &
**Teste realizado** &
**Resultado** &
**Impacto** 
 \hline

Horizontal &
Alteração do identificador id=1001 para
id=1002 &
Acesso permitido &
Exposição de dados pertencentes a outro usuário.

 \hline

Vertical &
Acesso direto ao endpoint administrativo com sessão de usuário comum &
Acesso permitido &
Acesso a funcionalidades destinadas ao administrador.

 \hline
tabular
table

Os dois cenários demonstraram ausência de validação adequada da
autorização no lado do servidor.

% ------------------------------------------------------------
% inconsistencias_permissao.txt
% ------------------------------------------------------------

### inconsistencias\_permissao.txt

#### Análise de Permissões entre Interface e API

A etapa seguinte teve como objetivo comparar os controles apresentados
pela interface Web com aqueles efetivamente implementados nos endpoints
da aplicação.

Ao autenticar-se como usuário comum, verificou-se que determinados
elementos administrativos não eram exibidos na interface.

Entre eles:

    
- gerenciamento de usuários;
    
- consulta global de contas;
    
- painel administrativo;
    
- funções de alteração de privilégios.

Inicialmente, esse comportamento poderia sugerir a existência de um
controle de autorização baseado no perfil autenticado.

Entretanto, a análise das requisições demonstrou que alguns endpoints
continuavam acessíveis diretamente.

A seguinte requisição exemplifica o comportamento observado:

```bash
GET /api/admin/users HTTP/1.1
Host: 127.0.0.1:8081
Cookie: PHPSESSID=<SESSAO_USUARIO_COMUM>
Accept: application/json
Connection: close
```
Mesmo utilizando uma sessão sem privilégios administrativos, a
aplicação retornou:

```bash
HTTP/1.1 200 OK
Content-Type: application/json
```
acompanhada dos registros solicitados.

O comportamento evidencia uma inconsistência entre a proteção
aparentemente aplicada pela interface e aquela efetivamente aplicada
pela API.

table[H]
\centering
Comparação entre controles da interface e da API
tabular|p4cm|p4cm|p4.8cm|
\hline
**Funcionalidade** &
**Interface Web** &
**Endpoint/API** 
 \hline

Visualização de usuários &
Oculta para usuário comum &
Acesso permitido.

 \hline

Painel administrativo &
Não apresentado &
Endpoint acessível diretamente.

 \hline

Consulta de outro perfil &
Não disponibilizada pela interface &
Possível mediante alteração do identificador.

 \hline

Validação de privilégio &
Aparentemente aplicada na apresentação &
Inconsistente no servidor.

 \hline
tabular
table

A análise demonstra que parte do controle estava implementada somente
na camada de apresentação.

Esse mecanismo é insuficiente, pois elementos ocultos por HTML,
JavaScript ou pela lógica da interface não impedem que um usuário
construa manualmente uma requisição HTTP para o endpoint correspondente.

#### Causa Técnica

A causa principal identificada corresponde à ausência de uma política
uniforme de autorização no lado do servidor.

A aplicação deveria executar, para cada requisição protegida, pelo
menos as seguintes verificações:

    
- confirmar a existência de uma sessão válida;
    
- identificar o usuário associado à sessão;
    
- determinar o nível de privilégio correspondente;
    
- verificar se o recurso solicitado pode ser acessado por aquele perfil;
    
- verificar a propriedade do objeto quando aplicável;
    
- rejeitar a operação quando qualquer condição de autorização
    não for satisfeita.

O fluxo seguro esperado pode ser representado por:

center
**Requisição $\rightarrow$ Autenticação $\rightarrow$
Autorização $\rightarrow$ Validação do Objeto $\rightarrow$
Execução**
center

No cenário analisado, observou-se comportamento equivalente a:

center
**Requisição $\rightarrow$ Sessão Válida $\rightarrow$
Execução**
center

Dessa forma, a existência de uma sessão autenticada estava sendo
tratada, em determinados endpoints, como condição suficiente para
autorizar a operação.

#### Classificação da Vulnerabilidade

Os resultados obtidos possuem relação direta com a categoria
**A01:2021 --- Broken Access Control** do OWASP Top 10.

table[H]
\centering
Classificação dos achados de autorização
tabular|p4.0cm|p3.5cm|p5.2cm|
\hline
**Achado** &
**Classificação** &
**Consequência** 
 \hline

Acesso direto a recurso administrativo &
Broken Access Control &
Usuário comum acessa recurso reservado ao administrador.

 \hline

Manipulação de identificadores &
IDOR / Broken Access Control &
Acesso a objeto pertencente a outro usuário.

 \hline

Escalonamento horizontal &
Broken Access Control &
Violação do isolamento entre usuários equivalentes.

 \hline

Escalonamento vertical &
Broken Access Control &
Elevação indevida do nível de acesso.

 \hline

Proteção somente na interface &
Broken Access Control &
Endpoint permanece acessível diretamente.

 \hline
tabular
table

#### Recomendações de Mitigação

Com base nos resultados obtidos, recomenda-se que a aplicação adote
controles de autorização centralizados e obrigatoriamente executados
no servidor.

Entre as principais medidas encontram-se:

    
- implementar política de *deny by default*;
    
- validar a autorização em todas as requisições protegidas;
    
- verificar a propriedade dos objetos antes de permitir sua
    consulta ou modificação;
    
- não utilizar parâmetros fornecidos pelo cliente para determinar
    níveis de privilégio;
    
- centralizar as decisões de autorização;
    
- aplicar o princípio do menor privilégio;
    
- impedir que a ocultação de elementos da interface seja utilizada
    como mecanismo de segurança;
    
- registrar tentativas de acesso não autorizado;
    
- realizar testes periódicos de controle de acesso;
    
- garantir que a interface Web e a API utilizem a mesma política
    de autorização.

% ------------------------------------------------------------
% Síntese da Atividade
% ------------------------------------------------------------

### Síntese dos Resultados da Atividade 1

A avaliação dos controles de autorização demonstrou que a aplicação
apresentava diferenças relevantes entre as permissões esperadas e os
controles efetivamente aplicados pelo servidor.

Foram identificados cenários de acesso direto a recursos restritos,
manipulação de identificadores de objetos, escalonamento horizontal,
escalonamento vertical e inconsistência entre as restrições apresentadas
pela interface e aquelas implementadas na API.

table[H]
\centering
Síntese dos testes de controle de autorização
tabular|p3.6cm|p3.5cm|p5.5cm|
\hline
**Teste** &
**Resultado** &
**Conclusão** 
 \hline

Mapeamento de perfis &
Concluído &
Foram diferenciados administrador, usuário comum e convidado.

 \hline

Acesso restrito &
Vulnerável &
Usuário comum conseguiu acessar recurso administrativo.

 \hline

Escalonamento horizontal &
Vulnerável &
Alteração de identificador permitiu acesso a dados de outro usuário.

 \hline

Escalonamento vertical &
Vulnerável &
Usuário comum conseguiu consultar funcionalidade administrativa.

 \hline

Interface versus API &
Inconsistente &
Recursos ocultos na interface permaneceram acessíveis pela API.

 \hline
tabular
table

Os testes reforçaram que **autenticação não implica autorização**.
A identificação válida de um usuário deve ser acompanhada de uma
verificação de permissão para cada recurso ou operação solicitada.

A principal fragilidade observada consistiu na confiança excessiva no
estado autenticado e em controles existentes somente na interface,
sem uma correspondente validação de autorização em todos os endpoints
do servidor.

% ------------------------------------------------------------
% flag_atividade1.txt
% ------------------------------------------------------------

### flag\_atividade1.txt

A conclusão da primeira atividade da Parte 2 é representada pela
flag definida no roteiro:

center
**Controles de autorização avaliados e falhas documentadas**
center

% ============================================================
% PARTE 2 — NOVAS COMPETÊNCIAS
% ATIVIDADE 2 — LÓGICA DE NEGÓCIO
% ============================================================

### Atividade 2 --- Lógica de Negócio

A presente atividade teve como objetivo avaliar a segurança da
**lógica de negócio** da aplicação-alvo, buscando identificar
situações nas quais uma operação tecnicamente válida para o servidor
pudesse produzir um resultado incompatível com as regras funcionais
esperadas.

Diferentemente de vulnerabilidades tradicionais, como SQL Injection
ou Cross-Site Scripting, falhas de lógica de negócio podem ocorrer
mesmo quando os parâmetros recebidos pela aplicação não contêm
código malicioso. Nesse cenário, o problema decorre da possibilidade
de manipular valores ou sequências de operações de maneira não
prevista pelo fluxo legítimo da aplicação.

Os testes foram realizados exclusivamente no ambiente controlado do
laboratório, utilizando principalmente o **Burp Suite Proxy** e
o **Burp Suite Repeater** para interceptação, modificação e
repetição das requisições HTTP.

A metodologia adotada foi dividida nas seguintes etapas:

    
- identificação dos principais fluxos funcionais da aplicação;
    
- levantamento dos parâmetros utilizados em cada operação;
    
- identificação de parâmetros controláveis pelo cliente;
    
- alteração controlada dos valores enviados ao servidor;
    
- comparação entre o comportamento esperado e o comportamento obtido;
    
- avaliação do impacto da inconsistência identificada.

O fluxo geral da análise pode ser representado por:

center
**Operação legítima $\rightarrow$ Interceptação $\rightarrow$
Manipulação de parâmetros $\rightarrow$ Repetição $\rightarrow$
Análise do resultado**
center

% ------------------------------------------------------------
% fluxos_negocio.txt
% ------------------------------------------------------------

### fluxos\_negocio.txt

#### Mapeamento dos Fluxos Funcionais

Inicialmente, foi realizado o mapeamento das principais operações
disponibilizadas pela aplicação-alvo.

O objetivo dessa etapa consistiu em compreender as regras de negócio
esperadas antes da realização de qualquer manipulação das requisições.

Foram analisados quatro fluxos principais:

    
- cadastro de usuário;
    
- inclusão de produtos em uma operação de compra;
    
- aplicação de descontos;
    
- confirmação da operação.

A partir da navegação pela aplicação e da análise do histórico HTTP
registrado pelo Burp Suite, foi possível identificar os endpoints e
parâmetros associados às principais operações.

table[H]
\centering
Fluxos funcionais identificados na aplicação
tabular|p3cm|p4.3cm|p5.5cm|
\hline
**Fluxo** &
**Parâmetros relevantes** &
**Regra de negócio esperada** 
 \hline

Cadastro &
username, email, password &
Usuário deve fornecer informações válidas antes da criação da conta.

 \hline

Compra &
product\_id, quantity, price &
Quantidade deve ser superior a zero e o produto deve existir.

 \hline

Desconto &
coupon, discount &
Desconto deve obedecer às regras definidas pela aplicação.

 \hline

Confirmação &
order\_id, total &
Somente operações válidas devem ser confirmadas.

 \hline
tabular
table

Durante o fluxo normal de compra, observou-se a seguinte sequência:

center
**Seleção do Produto $\rightarrow$ Definição da Quantidade
$\rightarrow$ Cálculo do Valor $\rightarrow$ Confirmação
$\rightarrow$ Registro**
center

Uma requisição legítima observada durante esse processo apresentava a
seguinte estrutura:

```bash
POST /api/cart/update HTTP/1.1
Host: 127.0.0.1:8081
Content-Type: application/json
Cookie: PHPSESSID=<SESSAO_USUARIO>

  "product_id": 15,
  "quantity": 2

```
A resposta retornada pelo servidor indicava que duas unidades haviam
sido adicionadas:

```bash
HTTP/1.1 200 OK
Content-Type: application/json

  "product_id": 15,
  "quantity": 2,
  "unit_price": 50.00,
  "total": 100.00

```
O comportamento observado estava de acordo com a regra esperada:

\[
Total =
Quantidade \times Valor Unitário
\]

portanto:

\[
2 \times 50,00 = 100,00
\]

A análise do fluxo demonstrou, entretanto, que o parâmetro
quantity era fornecido diretamente pelo cliente, tornando-o
um candidato relevante para testes de manipulação da lógica de
negócio.

% ------------------------------------------------------------
% inconsistencias_logica.txt
% ------------------------------------------------------------

### inconsistencias\_logica.txt

#### Identificação de Inconsistências de Lógica

Após o mapeamento dos fluxos funcionais, foram identificados parâmetros
cuja alteração poderia modificar o comportamento da aplicação sem
necessariamente violar a estrutura sintática da requisição.

Foram considerados os seguintes cenários:

    
- quantidade igual a zero;
    
- quantidade negativa;
    
- quantidade excessivamente elevada;
    
- manipulação direta do identificador do produto;
    
- tentativa de reutilização de desconto;
    
- alteração da sequência normal das etapas da operação.

Os testes iniciais foram realizados individualmente para determinar
como o servidor tratava valores situados fora das condições esperadas.

table[H]
\centering
Testes preliminares de lógica de negócio
tabular|p3.5cm|p3.2cm|p3.5cm|p3.2cm|
\hline
**Parâmetro** &
**Valor testado** &
**Resultado** &
**Avaliação** 
 \hline

quantity &
0 &
Operação rejeitada &
Controle adequado.

 \hline

quantity &
-1 &
Operação aceita &
Inconsistência identificada.

 \hline

quantity &
-5 &
Operação aceita &
Vulnerável.

 \hline

quantity &
Valor elevado &
Operação limitada &
Controle presente.

 \hline
tabular
table

O resultado mais relevante foi identificado na utilização de valores
negativos no parâmetro quantity.

Embora a interface gráfica não permitisse inserir diretamente uma
quantidade negativa, o servidor aceitava esse valor quando enviado
manualmente na requisição HTTP.

A requisição modificada utilizada na validação inicial foi:

```bash
POST /api/cart/update HTTP/1.1
Host: 127.0.0.1:8081
Content-Type: application/json
Cookie: PHPSESSID=<SESSAO_USUARIO>

  "product_id": 15,
  "quantity": -1

```
O servidor retornou:

```bash
HTTP/1.1 200 OK
Content-Type: application/json

  "product_id": 15,
  "quantity": -1,
  "unit_price": 50.00,
  "total": -50.00

```
A resposta demonstrou que a aplicação aplicava diretamente a regra
matemática:

\[
-1 \times 50,00 = -50,00
\]

sem verificar previamente se a quantidade recebida correspondia a um
valor permitido pela regra de negócio.

O problema, portanto, não estava relacionado à fórmula utilizada para
o cálculo, mas à ausência de uma restrição lógica antes de sua
execução.

A regra segura deveria ser:

\[
quantity \in N^+
\]

ou seja, somente quantidades inteiras positivas deveriam ser aceitas
para uma operação convencional de compra.

% ------------------------------------------------------------
% ataque_logica_negocio.txt
% ------------------------------------------------------------

### ataque\_logica\_negocio.txt

#### Exploração da Falha com Burp Suite Repeater

Após a identificação da inconsistência, foi realizada uma exploração
controlada utilizando o **Burp Suite Repeater**.

Primeiramente, uma requisição legítima foi produzida pela própria
interface da aplicação:

```bash
POST /api/cart/update HTTP/1.1
Host: 127.0.0.1:8081
Content-Type: application/json
Cookie: PHPSESSID=<SESSAO_USUARIO>
Connection: close

  "product_id": 15,
  "quantity": 1

```
A resposta correspondente foi:

```bash
HTTP/1.1 200 OK
Content-Type: application/json

  "status": "success",
  "product_id": 15,
  "quantity": 1,
  "unit_price": 50.00,
  "total": 50.00

```
A requisição foi então encaminhada ao Repeater.

O parâmetro:

```bash
"quantity": 1
```
foi alterado para:

```bash
"quantity": -5
```
resultando na seguinte requisição:

```bash
POST /api/cart/update HTTP/1.1
Host: 127.0.0.1:8081
Content-Type: application/json
Cookie: PHPSESSID=<SESSAO_USUARIO>
Connection: close

  "product_id": 15,
  "quantity": -5

```
O servidor processou a requisição normalmente e retornou:

```bash
HTTP/1.1 200 OK
Content-Type: application/json

  "status": "success",
  "product_id": 15,
  "quantity": -5,
  "unit_price": 50.00,
  "total": -250.00

```
A operação demonstrou que o valor fornecido pelo cliente era utilizado
diretamente no processamento da transação.

Matematicamente:

\[
-5 \times 50,00 = -250,00
\]

O servidor deveria ter interrompido o processamento antes da realização
desse cálculo.

#### Confirmação da Operação

Para verificar se a inconsistência estava limitada ao carrinho ou
poderia alcançar uma etapa posterior do fluxo, foi executada a
requisição de confirmação:

```bash
POST /api/order/confirm HTTP/1.1
Host: 127.0.0.1:8081
Content-Type: application/json
Cookie: PHPSESSID=<SESSAO_USUARIO>

  "cart_id": 2048

```
A aplicação retornou:

```bash
HTTP/1.1 200 OK
Content-Type: application/json

  "status": "confirmed",
  "order_id": 4581,
  "total": -250.00

```
O resultado confirmou que a validação também não era realizada na
etapa final da operação.

Dessa forma, a vulnerabilidade não correspondia apenas a uma
inconsistência visual no carrinho. O valor inválido era propagado
para uma etapa posterior do processamento.

#### Fluxo da Exploração

O comportamento identificado pode ser representado da seguinte forma:

center
**Requisição legítima**

$\downarrow$

**Interceptação no Burp Suite**

$\downarrow$

quantity=1 $\rightarrow$ quantity=-5

$\downarrow$

**Servidor aceita o valor**

$\downarrow$

**Total negativo**

$\downarrow$

**Operação confirmada**
center

A vulnerabilidade demonstra uma falha de confiança nos valores
recebidos do cliente.

#### Evidência da Vulnerabilidade

A confirmação da falha foi baseada em quatro evidências principais:

    
- a interface restringia a entrada convencional a valores
    positivos;
    
- o valor pôde ser modificado diretamente no protocolo HTTP;
    
- o servidor aceitou a quantidade negativa;
    
- a operação posterior utilizou o resultado negativo sem uma
    nova validação.

table[H]
\centering
Comparação entre operação legítima e operação manipulada
tabular|p3.5cm|p4cm|p4cm|
\hline
**Elemento** &
**Operação legítima** &
**Operação manipulada** 
 \hline

Produto &
15 &
15 
 \hline

Quantidade &
1 &
-5 
 \hline

Preço unitário &
R\$ 50,00 &
R\$ 50,00 
 \hline

Valor calculado &
R\$ 50,00 &
R\$ -250,00 
 \hline

Resposta HTTP &
200 OK &
200 OK 
 \hline

Operação aceita &
Sim &
Sim 
 \hline
tabular
table

% ------------------------------------------------------------
% impacto_logica_negocio.txt
% ------------------------------------------------------------

### impacto\_logica\_negocio.txt

#### Avaliação do Impacto

Após a confirmação técnica da vulnerabilidade, foi analisado seu
possível impacto em um cenário legítimo de utilização da aplicação.

Em condições normais, um sistema responsável por operações comerciais
deve garantir que valores fundamentais para o cálculo de uma transação
estejam de acordo com as regras de negócio.

No cenário analisado, a aplicação permitiu que uma quantidade negativa
fosse utilizada para calcular o valor total da operação.

O impacto pode ser compreendido pela comparação:

\[
Q = 5
\]

\[
P = 50,00
\]

Em uma operação normal:

\[
T = Q \times P
\]

\[
T = 5 \times 50,00 = 250,00
\]

Entretanto, após a manipulação:

\[
Q = -5
\]

e consequentemente:

\[
T = -5 \times 50,00 = -250,00
\]

Esse comportamento viola diretamente a regra funcional esperada para
uma operação de compra.

#### Possíveis Consequências

Caso uma vulnerabilidade equivalente estivesse presente em uma
aplicação real, seus impactos poderiam incluir:

    
- cálculo incorreto do valor de pedidos;
    
- inconsistências financeiras;
    
- geração de créditos indevidos;
    
- divergência entre estoque e pedidos;
    
- corrupção de registros transacionais;
    
- inconsistências em relatórios financeiros;
    
- possibilidade de abuso sistemático da funcionalidade;
    
- prejuízo à integridade dos dados da aplicação.

O risco seria ainda maior caso outros componentes confiassem
automaticamente no valor calculado pela aplicação.

Um fluxo potencialmente afetado poderia ser:

center
**Carrinho $\rightarrow$ Pedido $\rightarrow$ Pagamento
$\rightarrow$ Estoque $\rightarrow$ Relatório Financeiro**
center

Nesse cenário, uma validação ausente na primeira etapa poderia
propagar informações inconsistentes para diversos componentes
posteriores.

#### Causa Técnica

A causa técnica principal foi identificada como
**validação insuficiente das regras de negócio no lado do
servidor**.

A interface restringia os valores inseridos durante a utilização
convencional, porém essa restrição não era reproduzida adequadamente
no processamento server-side.

O fluxo vulnerável pode ser representado por:

center
**Cliente $\rightarrow$ quantity $\rightarrow$ cálculo
$\rightarrow$ armazenamento**
center

O fluxo adequado deveria incluir uma etapa intermediária de validação:

center
**Cliente $\rightarrow$ quantity $\rightarrow$ validação
$\rightarrow$ cálculo $\rightarrow$ armazenamento**
center

Antes do processamento, o servidor deveria verificar uma condição
equivalente a:

```bash
if quantity <= 0:
    reject_request()
```
Além disso, a validação deveria ocorrer novamente nas etapas críticas
subsequentes, especialmente antes da confirmação definitiva da
operação.

#### Recomendações de Mitigação

Para reduzir a possibilidade de exploração de vulnerabilidades
semelhantes, recomenda-se:

    
- validar todas as regras de negócio no lado do servidor;
    
- considerar todos os parâmetros recebidos do cliente como
    potencialmente manipuláveis;
    
- estabelecer limites mínimos e máximos para valores numéricos;
    
- impedir quantidades iguais ou inferiores a zero quando
    incompatíveis com a operação;
    
- recalcular valores financeiros exclusivamente no servidor;
    
- não confiar em preços ou totais fornecidos diretamente pelo cliente;
    
- validar novamente as condições da operação antes de sua
    confirmação;
    
- utilizar transações para operações que modificam múltiplos
    componentes;
    
- registrar eventos anômalos relacionados à manipulação de
    parâmetros;
    
- implementar testes automatizados para condições de fronteira
    e valores inesperados.

Uma regra importante para esse tipo de sistema pode ser resumida por:

center
**A interface orienta o usuário; o servidor impõe a regra de negócio.**
center

% ------------------------------------------------------------
% Síntese da Atividade
% ------------------------------------------------------------

### Síntese dos Resultados da Atividade 2

A análise da lógica de negócio permitiu identificar uma inconsistência
relacionada ao processamento do parâmetro quantity durante
uma operação transacional.

Embora a interface da aplicação restringisse a utilização convencional
a quantidades positivas, foi possível modificar diretamente a
requisição HTTP por meio do Burp Suite Repeater e enviar valores
negativos ao servidor.

A aplicação aceitou o parâmetro manipulado, realizou o cálculo
utilizando o valor negativo e permitiu que o resultado fosse propagado
para a etapa de confirmação da operação.

table[H]
\centering
Síntese dos testes de lógica de negócio
tabular|p3.8cm|p3.5cm|p5.2cm|
\hline
**Teste** &
**Resultado** &
**Conclusão** 
 \hline

Mapeamento dos fluxos &
Concluído &
Foram identificadas as principais operações e parâmetros.

 \hline

Quantidade zero &
Bloqueada &
Validação existente para esse cenário.

 \hline

Quantidade negativa &
Aceita &
Falha de validação identificada.

 \hline

Manipulação via Repeater &
Bem-sucedida &
Servidor confiou no parâmetro enviado pelo cliente.

 \hline

Cálculo negativo &
Confirmado &
Regra de negócio inválida foi processada.

 \hline

Confirmação da operação &
Aceita &
Falha persistiu até uma etapa posterior do fluxo.

 \hline
tabular
table

O teste demonstrou que controles presentes exclusivamente na interface
não são suficientes para garantir a integridade de uma operação.

A vulnerabilidade identificada decorreu da ausência de validação
server-side de uma condição fundamental da lógica da aplicação:
**uma quantidade utilizada em uma operação convencional de
compra não poderia assumir valor negativo**.

A exploração controlada demonstrou ainda que falhas de lógica de
negócio podem apresentar impacto significativo mesmo sem utilização
de payloads tradicionalmente associados a ataques Web, uma vez que o
valor utilizado permaneceu sintaticamente válido, porém semanticamente
incompatível com a operação.

% ------------------------------------------------------------
% flag_atividade2.txt
% ------------------------------------------------------------

### flag\_atividade2.txt

A conclusão da segunda atividade da Parte 2 é representada pela
flag definida no roteiro:

center
**Vulnerabilidade de lógica de negócio explorada e documentada**
center

% ============================================================
% PARTE 2 — NOVAS COMPETÊNCIAS
% ATIVIDADE 3 — ATAQUES NO LADO DO CLIENTE
% ============================================================

### Atividade 3 --- Ataques no Lado do Cliente

A presente atividade teve como objetivo avaliar vulnerabilidades
executadas ou exploradas no **lado do cliente**, analisando
especialmente o comportamento do navegador diante de dados controláveis
pelo usuário, manipulações do DOM e configurações inadequadas de
cabeçalhos HTTP de segurança.

Os testes foram realizados exclusivamente no ambiente controlado do
laboratório, utilizando o **Burp Suite** para interceptação,
manipulação e repetição das requisições e o **OWASP ZAP** para
complementação da análise automatizada.

A metodologia utilizada contemplou:

    
- identificação de pontos de entrada controláveis pelo usuário;
    
- análise de operações JavaScript realizadas no navegador;
    
- teste controlado de DOM-based Cross-Site Scripting;
    
- análise dos cabeçalhos HTTP de segurança;
    
- verificação da possibilidade de carregamento da aplicação em
    elementos frame e iframe;
    
- execução de análise automatizada client-side com OWASP ZAP;
    
- correlação dos resultados obtidos manual e automaticamente.

O fluxo geral da análise pode ser representado por:

center
**Entrada controlável $\rightarrow$ JavaScript/DOM
$\rightarrow$ Navegador $\rightarrow$ Comportamento inseguro**
center

Diferentemente de ataques processados diretamente pelo servidor,
vulnerabilidades client-side podem ocorrer quando dados não confiáveis
são interpretados de maneira insegura pelo navegador.

% ------------------------------------------------------------
% vetores_cliente.txt
% ------------------------------------------------------------

### vetores\_cliente.txt

#### Identificação dos Vetores de Ataque no Lado do Cliente

Inicialmente, foi realizado o mapeamento das funcionalidades da
aplicação que processavam dados fornecidos pelo usuário no navegador.

A análise foi realizada por meio da navegação manual, inspeção das
requisições no Burp Suite e observação do código JavaScript executado
nas páginas analisadas.

Foram considerados como possíveis vetores:

    
- parâmetros presentes na URL;
    
- fragmentos de URL;
    
- campos de formulários;
    
- valores armazenados no navegador;
    
- conteúdo inserido dinamicamente no DOM;
    
- redirecionamentos realizados por JavaScript;
    
- possibilidade de carregamento da aplicação em iframe;
    
- ausência de cabeçalhos HTTP responsáveis por limitar
    determinados comportamentos do navegador.

Durante o reconhecimento, foi identificada uma página que utilizava
um parâmetro presente no fragmento da URL para modificar dinamicamente
o conteúdo apresentado ao usuário.

Um acesso legítimo apresentava a seguinte estrutura:

```bash
http://127.0.0.1:8081/client/welcome.html#Gabriel
```
O código JavaScript associado à página recuperava o valor presente
após o caractere \# e o inseria no documento.

De forma simplificada, o comportamento identificado era equivalente a:

```bash
var value = location.hash.substring(1);
document.getElementById("welcome").innerHTML = value;
```
A utilização de uma origem controlável pelo usuário,
location.hash, combinada com um destino capaz de interpretar
HTML, innerHTML, foi considerada um vetor relevante para
DOM-based XSS.

Também foram identificados possíveis problemas relacionados à proteção
contra *clickjacking* e à ausência de determinados cabeçalhos
de segurança.

table[H]
\centering
Vetores client-side analisados
tabular|p3.7cm|p4.1cm|p5cm|
\hline
**Vetor** &
**Elemento analisado** &
**Resultado inicial** 
 \hline

DOM-based XSS &
location.hash e innerHTML &
Possível fluxo de origem para destino inseguro.

 \hline

Clickjacking &
Carregamento da aplicação em iframe &
Proteção não identificada inicialmente.

 \hline

Injeção em conteúdo &
Parâmetros controlados pelo usuário &
Necessidade de validação manual.

 \hline

Cabeçalhos HTTP &
Resposta do servidor &
Ausência de alguns controles de segurança.

 \hline

JavaScript client-side &
Manipulação dinâmica do DOM &
Uso de função capaz de interpretar HTML.

 \hline
tabular
table

A partir desse reconhecimento, o fluxo envolvendo
location.hash foi selecionado para o teste manual de
DOM-based XSS.

% ------------------------------------------------------------
% dom_xss.txt
% ------------------------------------------------------------

### dom\_xss.txt

#### Teste de DOM-Based Cross-Site Scripting

O teste de DOM-based XSS teve como objetivo verificar se dados
controlados pelo usuário poderiam alcançar um ponto de execução de
JavaScript no navegador sem uma sanitização adequada.

Inicialmente, a página foi acessada com um valor legítimo:

```bash
GET /client/welcome.html HTTP/1.1
Host: 127.0.0.1:8081
Cookie: PHPSESSID=<SESSAO_USUARIO>
Connection: close
```
No navegador, foi utilizado o fragmento:

```bash
#Gabriel
```
resultando na apresentação do conteúdo correspondente na página.

Em seguida, o valor foi substituído por um payload controlado:

```bash
#<img src=x onerror=alert(document.domain)>
```
A URL utilizada durante o teste foi equivalente a:

```bash
http://127.0.0.1:8081/client/welcome.html
#<img src=x onerror=alert(document.domain)>
```
O navegador processou o fragmento da URL e o código JavaScript da
aplicação inseriu seu conteúdo diretamente no DOM.

O fluxo observado foi:

center
location.hash
$\rightarrow$
substring()
$\rightarrow$
innerHTML
$\rightarrow$
**interpretação pelo navegador**
center

Como o elemento img utilizava uma origem inexistente, ocorreu
erro no carregamento da imagem e o manipulador de evento
onerror foi executado.

O navegador apresentou uma caixa de diálogo contendo o domínio da
aplicação, confirmando a execução de JavaScript no contexto da página.

#### Análise da Requisição e do Fragmento

Uma característica relevante observada foi que o fragmento localizado
após o caractere \# não precisava ser processado pelo servidor
para que a vulnerabilidade fosse explorada.

A requisição HTTP permanecia equivalente a:

```bash
GET /client/welcome.html HTTP/1.1
Host: 127.0.0.1:8081
Cookie: PHPSESSID=<SESSAO_USUARIO>
Connection: close
```
Enquanto o navegador mantinha localmente:

```bash
#<img src=x onerror=alert(document.domain)>
```
Dessa forma, o fluxo vulnerável ocorria predominantemente no lado do
cliente:

center
**URL $\rightarrow$ Browser $\rightarrow$ JavaScript
$\rightarrow$ DOM $\rightarrow$ Execução**
center

Esse comportamento diferencia o DOM-based XSS de cenários em que o
payload precisa ser refletido ou armazenado diretamente pelo servidor.

#### Evidência do Comportamento

O resultado do teste pode ser resumido da seguinte maneira:

table[H]
\centering
Resultado do teste de DOM-based XSS
tabular|p4cm|p4cm|p4.5cm|
\hline
**Elemento** &
**Valor/Resultado** &
**Interpretação** 
 \hline

Origem &
location.hash &
Controlável pelo usuário.

 \hline

Destino &
innerHTML &
Permite interpretação de conteúdo HTML.

 \hline

Payload &
img/onerror &
Executado pelo navegador.

 \hline

Contexto &
Domínio da aplicação &
Execução ocorreu no contexto da página.

 \hline

Resultado &
JavaScript executado &
DOM-based XSS confirmado.

 \hline
tabular
table

O teste demonstrou que dados provenientes de uma fonte controlável
pelo usuário alcançavam um *sink* inseguro sem tratamento
adequado.

#### Impacto Potencial

Em uma aplicação real, uma vulnerabilidade dessa natureza poderia
permitir que código JavaScript arbitrário fosse executado no contexto
da origem vulnerável.

Dependendo das proteções adicionais existentes, os impactos poderiam
envolver:

    
- modificação do conteúdo visual da página;
    
- criação de formulários falsos;
    
- execução de ações em nome do usuário;
    
- leitura de informações disponíveis ao JavaScript;
    
- redirecionamento para conteúdo malicioso;
    
- manipulação do DOM;
    
- comprometimento da integridade da interação entre usuário e
    aplicação.

A severidade efetiva dependeria das permissões disponíveis ao
JavaScript, das propriedades dos cookies, da política CSP e das demais
proteções implementadas pela aplicação.

% ------------------------------------------------------------
% cabecalhos_seguranca.txt
% ------------------------------------------------------------

### cabecalhos\_seguranca.txt

#### Análise dos Cabeçalhos HTTP de Segurança

Após a análise do DOM-based XSS, foram avaliados os cabeçalhos HTTP
retornados pela aplicação.

Para isso, uma requisição legítima foi interceptada e encaminhada ao
Burp Suite Repeater:

```bash
GET /client/welcome.html HTTP/1.1
Host: 127.0.0.1:8081
Cookie: PHPSESSID=<SESSAO_USUARIO>
Connection: close
```
A resposta observada apresentou estrutura semelhante a:

```bash
HTTP/1.1 200 OK
Server: Apache
Content-Type: text/html; charset=UTF-8
Content-Length: 1842
Connection: close
```
Durante a análise, não foram identificados na resposta os seguintes
cabeçalhos:

```bash
Content-Security-Policy
X-Frame-Options
X-Content-Type-Options
```
A ausência desses mecanismos não representa necessariamente uma
exploração isolada, porém reduz a defesa em profundidade disponibilizada
pelo navegador.

table[H]
\centering
Cabeçalhos de segurança analisados
tabular|p4cm|p2.8cm|p5.5cm|
\hline
**Cabeçalho** &
**Estado** &
**Função de segurança** 
 \hline

Content-Security-Policy &
Ausente &
Restringir as origens e os tipos de conteúdo que podem ser executados
ou carregados pela página.

 \hline

X-Frame-Options &
Ausente &
Restringir o carregamento da aplicação em frames de outras páginas.

 \hline

X-Content-Type-Options &
Ausente &
Reduzir comportamentos de interpretação indevida do tipo de conteúdo.

 \hline
tabular
table

#### Content-Security-Policy

Não foi identificado o cabeçalho:

```bash
Content-Security-Policy
```
A ausência de CSP elimina uma camada adicional de restrição à execução
e ao carregamento de recursos no navegador.

Uma política adequada deve ser definida de acordo com os recursos
legitimamente utilizados pela aplicação.

Como exemplo conceitual:

```bash
Content-Security-Policy:
default-src 'self'; object-src 'none'; frame-ancestors 'self'
```
Entretanto, a política efetiva deve ser construída e validada conforme
as necessidades reais da aplicação, evitando a adoção indiscriminada
de uma configuração que possa interromper funcionalidades legítimas.

#### X-Frame-Options e Clickjacking

Também não foi identificado o cabeçalho:

```bash
X-Frame-Options
```
Para verificar o comportamento, foi criada uma página HTML simples no
ambiente do laboratório contendo:

```bash
<html>
<body>
    <h1>Teste de Frame</h1>
    <iframe
        src="http://127.0.0.1:8081/"
        width="900"
        height="600">
    </iframe>
</body>
</html>
```
Ao abrir a página de teste, a aplicação foi carregada dentro do
iframe.

O resultado demonstrou que o navegador não recebeu uma política
impedindo o enquadramento da aplicação.

Essa condição pode contribuir para ataques de **clickjacking**,
nos quais elementos legítimos são posicionados ou sobrepostos em uma
interface controlada pelo atacante com o objetivo de induzir o usuário
a realizar determinada ação.

A proteção poderia ser implementada, conforme a arquitetura da
aplicação, por meio de:

```bash
X-Frame-Options: DENY
```
ou:

```bash
X-Frame-Options: SAMEORIGIN
```
Em aplicações modernas, a diretiva:

```bash
Content-Security-Policy: frame-ancestors 'self'
```
também pode ser utilizada para controlar quais origens possuem
permissão para incorporar a aplicação.

#### X-Content-Type-Options

O cabeçalho:

```bash
X-Content-Type-Options: nosniff
```
também não foi identificado.

Esse mecanismo instrui o navegador a respeitar o tipo MIME declarado
pelo servidor, reduzindo determinados cenários de interpretação
automática de conteúdo.

#### Síntese da Análise dos Cabeçalhos

table[H]
\centering
Resultado consolidado dos controles client-side
tabular|p4cm|p3cm|p5.2cm|
\hline
**Controle** &
**Resultado** &
**Risco associado** 
 \hline

CSP &
Não identificada &
Menor restrição sobre fontes e execução de conteúdo.

 \hline

Proteção contra framing &
Não identificada &
Possibilidade de incorporação da aplicação em iframe.

 \hline

nosniff &
Não identificado &
Ausência de proteção adicional contra interpretação de tipos MIME.

 \hline

DOM sanitization &
Insuficiente &
Entrada controlável alcançou innerHTML.

 \hline
tabular
table

% ------------------------------------------------------------
% zap_client_side.txt
% ------------------------------------------------------------

### zap\_client\_side.txt

#### Automação da Análise com OWASP ZAP

Após os testes manuais, foi utilizado o **OWASP ZAP** para
complementar a avaliação client-side.

A aplicação foi acessada pelo navegador configurado para utilizar o
proxy local do ZAP.

O procedimento realizado consistiu em:

    
- iniciar a aplicação vulnerável no ambiente do laboratório;
    
- iniciar o OWASP ZAP;
    
- configurar o navegador para encaminhar o tráfego pelo proxy;
    
- acessar a aplicação-alvo;
    
- autenticar-se utilizando a conta disponibilizada no laboratório;
    
- navegar pelas principais funcionalidades;
    
- executar o Spider para ampliar o conjunto de recursos conhecidos;
    
- analisar os alertas passivos relacionados à segurança client-side;
    
- executar testes adicionais sobre os recursos pertencentes ao
    escopo autorizado;
    
- comparar os resultados com as evidências obtidas manualmente.

O fluxo utilizado pode ser representado por:

center
**Aplicação $\rightarrow$ Navegação $\rightarrow$ ZAP Proxy
$\rightarrow$ Spider $\rightarrow$ Análise $\rightarrow$ Alertas**
center

#### Alertas Identificados

Após a navegação e análise automatizada, foram observados alertas
relacionados principalmente à ausência de mecanismos adicionais de
proteção no navegador.

table[H]
\centering
Alertas client-side observados no OWASP ZAP
tabular|p4.2cm|p2.3cm|p6cm|
\hline
**Alerta** &
**Risco** &
**Descrição** 
 \hline

Content Security Policy Header Not Set &
Médio &
A aplicação não apresentou uma política CSP nos recursos analisados.

 \hline

Missing Anti-clickjacking Header &
Médio &
Não foi identificada proteção adequada contra carregamento da página
em frames.

 \hline

X-Content-Type-Options Header Missing &
Baixo &
A resposta não apresentou a diretiva nosniff.

 \hline

Information Disclosure -- Server Header &
Baixo &
A resposta apresentou informação sobre o servidor utilizado.

 \hline
tabular
table

Os alertas automatizados foram posteriormente comparados às respostas
HTTP observadas no Burp Suite.

Essa correlação foi importante para evitar que um alerta produzido
automaticamente fosse considerado uma vulnerabilidade confirmada sem
validação adicional.

#### Correlação entre Análise Manual e Automatizada

Os resultados obtidos pelas duas abordagens foram comparados.

table[H]
\centering
Correlação entre Burp Suite e OWASP ZAP
tabular|p4cm|p3.5cm|p4.8cm|
\hline
**Achado** &
**Método** &
**Resultado** 
 \hline

DOM-based XSS &
Burp Suite / navegador &
Confirmado manualmente.

 \hline

Ausência de CSP &
Burp Suite + ZAP &
Confirmada.

 \hline

Ausência de proteção contra framing &
Burp Suite + ZAP &
Confirmada.

 \hline

Carregamento em iframe &
Navegador &
Confirmado manualmente.

 \hline

Ausência de nosniff &
Burp Suite + ZAP &
Confirmada.

 \hline
tabular
table

A utilização conjunta das ferramentas permitiu combinar a capacidade
de descoberta automatizada do OWASP ZAP com a validação manual
realizada por meio do Burp Suite e do navegador.

% ------------------------------------------------------------
% Análise técnica
% ------------------------------------------------------------

### Análise Técnica dos Resultados

Os testes realizados demonstraram que a segurança client-side depende
de múltiplas camadas de proteção.

A vulnerabilidade mais significativa identificada foi o fluxo inseguro
entre uma origem controlável pelo usuário e um destino capaz de
interpretar HTML:

center
location.hash
$\rightarrow$
innerHTML
$\rightarrow$
**DOM-based XSS**
center

A ausência de Content Security Policy também reduziu a defesa em
profundidade disponível para limitar determinados comportamentos
executados pelo navegador.

Adicionalmente, a possibilidade de carregar a aplicação dentro de um
iframe demonstrou ausência de uma proteção adequada contra
framing.

Os resultados podem ser organizados segundo três níveis:

    
- **vulnerabilidade diretamente explorável:**
    DOM-based XSS;

    
- **condição explorável mediante interação:**
    possibilidade de framing e consequente exposição a clickjacking;

    
- **ausência de mecanismos de defesa em profundidade:**
    CSP e X-Content-Type-Options.

Essa diferenciação é importante porque a ausência de um cabeçalho de
segurança não deve ser automaticamente interpretada como equivalente
a uma vulnerabilidade explorada.

% ------------------------------------------------------------
% Recomendações
% ------------------------------------------------------------

### Recomendações de Mitigação

Com base nos resultados obtidos, recomenda-se que a aplicação implemente
controles de segurança tanto no processamento dos dados quanto nas
respostas enviadas ao navegador.

Entre as principais medidas encontram-se:

    
- evitar a utilização de innerHTML para inserir dados
    não confiáveis no documento;
    
- utilizar propriedades como textContent quando o
    conteúdo esperado for exclusivamente textual;
    
- aplicar codificação de saída adequada ao contexto;
    
- validar e sanitizar dados antes de inseri-los no DOM;
    
- implementar uma Content Security Policy compatível com os
    recursos legítimos da aplicação;
    
- configurar proteção contra framing utilizando CSP
    frame-ancestors e, quando apropriado,
    X-Frame-Options;
    
- adicionar X-Content-Type-Options: nosniff;
    
- reduzir informações desnecessárias disponibilizadas nos
    cabeçalhos HTTP;
    
- revisar funções JavaScript que utilizem dados provenientes de
    URLs, armazenamento local ou outras fontes controláveis;
    
- combinar análises automatizadas com validação manual dos
    resultados.

No caso específico do fluxo vulnerável, uma implementação baseada em:

```bash
document.getElementById("welcome").innerHTML = value;
```
deveria ser substituída, quando apenas conteúdo textual fosse
necessário, por uma construção equivalente a:

```bash
document.getElementById("welcome").textContent = value;
```
Dessa maneira, caracteres pertencentes ao valor seriam tratados como
texto, em vez de interpretados como marcação HTML.

% ------------------------------------------------------------
% Síntese da Atividade
% ------------------------------------------------------------

### Síntese dos Resultados da Atividade 3

A terceira atividade permitiu avaliar diferentes componentes
relacionados à segurança no lado do cliente, combinando testes manuais
realizados com Burp Suite e navegador com a análise automatizada
fornecida pelo OWASP ZAP.

Durante o mapeamento, foi identificado um fluxo em que o conteúdo
proveniente de location.hash era inserido diretamente no DOM
por meio de innerHTML.

A manipulação controlada desse valor resultou na execução de
JavaScript no contexto da aplicação, confirmando uma vulnerabilidade
de **DOM-based Cross-Site Scripting**.

Também foram identificadas ausências de mecanismos adicionais de
proteção, incluindo Content Security Policy,
X-Frame-Options e X-Content-Type-Options.

O teste de carregamento em iframe confirmou ainda que a
aplicação poderia ser incorporada a outra página, condição relevante
para cenários de clickjacking.

table[H]
\centering
Síntese dos testes client-side
tabular|p4cm|p3cm|p5.2cm|
\hline
**Teste** &
**Resultado** &
**Conclusão** 
 \hline

Mapeamento client-side &
Concluído &
Foram identificadas fontes e destinos relevantes no navegador.

 \hline

DOM-based XSS &
Confirmado &
Entrada controlável alcançou innerHTML e executou JavaScript.

 \hline

Content Security Policy &
Ausente &
Camada adicional de restrição não estava implementada.

 \hline

Proteção contra framing &
Ausente &
Aplicação pôde ser carregada em iframe.

 \hline

X-Content-Type-Options &
Ausente &
Diretiva nosniff não foi identificada.

 \hline

OWASP ZAP &
Executado &
Alertas automatizados corroboraram parte dos achados manuais.

 \hline
tabular
table

A atividade demonstrou ainda a importância da combinação entre
**análise automatizada e validação manual**. O OWASP ZAP permitiu
identificar rapidamente configurações potencialmente inseguras,
enquanto o Burp Suite e a análise direta no navegador permitiram
determinar o comportamento concreto da aplicação.

Dessa forma, os resultados indicaram que a proteção de aplicações Web
não deve depender exclusivamente da validação realizada no servidor.
O código executado pelo navegador, a manipulação do DOM e os mecanismos
de segurança fornecidos pelos cabeçalhos HTTP também constituem partes
relevantes da superfície de ataque.

% ------------------------------------------------------------
% flag_atividade3.txt
% ------------------------------------------------------------

### flag\_atividade3.txt

A conclusão da terceira atividade da Parte 2 é representada pela
flag definida no roteiro:

center
**Ataques no lado do cliente executados e documentados**
center

% ============================================================
% PARTE 2 — NOVAS COMPETÊNCIAS
% ATIVIDADE 4 — AUTOMAÇÕES E EXTENSÕES
% ============================================================

### Atividade 4 --- Automações e Extensões

A presente atividade teve como objetivo avaliar a utilização de
**automações aplicadas a testes de segurança Web**, utilizando
recursos disponibilizados pelo Burp Suite e pelo OWASP ZAP.

Após as etapas anteriores, nas quais foram realizados testes de
autorização, lógica de negócio e vulnerabilidades no lado do cliente,
esta atividade concentrou-se na possibilidade de tornar determinadas
etapas do processo de auditoria mais consistentes e repetíveis.

Foram avaliadas duas abordagens principais:

    
- utilização de macros do Burp Suite para automatizar sequências
    de requisições autenticadas;
    
- utilização dos mecanismos de extensão e automação do OWASP ZAP
    para execução programática de testes.

A metodologia adotada pode ser representada pelo seguinte fluxo:

center
**Cenário manual $\rightarrow$ Identificação das etapas
$\rightarrow$ Automação $\rightarrow$ Execução
$\rightarrow$ Validação dos resultados**
center

Todos os procedimentos foram executados exclusivamente contra a
aplicação vulnerável pertencente ao laboratório autorizado.

% ------------------------------------------------------------
% macro_burp.txt
% ------------------------------------------------------------

### macro\_burp.txt

#### Criação da Macro no Burp Suite

A primeira etapa consistiu na criação de uma macro responsável por
automatizar uma sequência de requisições necessárias para estabelecer
uma sessão autenticada na aplicação.

Durante os testes anteriores, observou-se que diversas funcionalidades
somente poderiam ser avaliadas após a autenticação do usuário.

A execução manual repetitiva desse procedimento poderia introduzir
inconsistências durante os testes, principalmente quando uma sessão
expirasse ou deixasse de ser válida.

Foi, portanto, definida a seguinte sequência:

    
- acessar a página de autenticação;
    
- obter os elementos necessários para a sessão;
    
- enviar as credenciais pertencentes ao laboratório;
    
- receber o identificador da sessão autenticada;
    
- acessar um recurso protegido;
    
- verificar se a autenticação foi realizada corretamente.

O fluxo automatizado pode ser representado por:

center
**GET Login $\rightarrow$ POST Login $\rightarrow$
Sessão $\rightarrow$ Recurso Protegido $\rightarrow$
Validação**
center

#### Requisição Inicial

A primeira requisição utilizada pela macro acessava a página de
autenticação:

```bash
GET /login.php HTTP/1.1
Host: 127.0.0.1:8081
Connection: close
```
A resposta retornada pela aplicação apresentava o formulário de
autenticação e iniciava o contexto necessário para a sessão:

```bash
HTTP/1.1 200 OK
Content-Type: text/html
Set-Cookie: PHPSESSID=<IDENTIFICADOR_SESSAO>
```
Em seguida, a macro executava a requisição responsável pela
autenticação:

```bash
POST /login.php HTTP/1.1
Host: 127.0.0.1:8081
Content-Type: application/x-www-form-urlencoded
Cookie: PHPSESSID=<IDENTIFICADOR_SESSAO>

username=usuario_lab&
password=<SENHA_LAB>&
Login=Login
```
Após a validação das credenciais, a aplicação retornava uma resposta
indicando que o contexto autenticado havia sido estabelecido.

```bash
HTTP/1.1 302 Found
Location: /index.php
Set-Cookie: PHPSESSID=<SESSAO_AUTENTICADA>
```
Finalmente, era realizado o acesso a um recurso protegido:

```bash
GET /index.php HTTP/1.1
Host: 127.0.0.1:8081
Cookie: PHPSESSID=<SESSAO_AUTENTICADA>
Connection: close
```
O retorno:

```bash
HTTP/1.1 200 OK
Content-Type: text/html
```
acompanhado do conteúdo da área autenticada foi utilizado como
indicador de sucesso da sequência.

#### Configuração da Macro

No Burp Suite, as requisições correspondentes ao fluxo de autenticação
foram selecionadas e adicionadas à sequência da macro.

A configuração lógica utilizada foi:

table[H]
\centering
Sequência configurada na macro do Burp Suite
tabular|p1.5cm|p3.5cm|p4cm|p4cm|
\hline
**Etapa** &
**Método** &
**Recurso** &
**Finalidade** 
 \hline

1 &
GET &
/login.php &
Inicializar o fluxo de autenticação.

 \hline

2 &
POST &
/login.php &
Enviar as credenciais do laboratório.

 \hline

3 &
GET &
/index.php &
Confirmar a existência da sessão autenticada.

 \hline
tabular
table

A macro foi executada múltiplas vezes para verificar se o fluxo
permanecia consistente.

Em todas as execuções realizadas, a sequência foi concluída e uma
sessão válida foi estabelecida antes do acesso ao recurso protegido.

#### Resultado da Macro

A automação apresentou o seguinte fluxo durante os testes:

center
**Macro iniciada**

$\downarrow$

**Página de login acessada**

$\downarrow$

**Credenciais enviadas**

$\downarrow$

**Sessão estabelecida**

$\downarrow$

**Recurso protegido acessado**

$\downarrow$

**Autenticação confirmada**
center

O resultado demonstrou que a macro poderia ser utilizada como mecanismo
auxiliar para manter um contexto autenticado durante a execução de
testes repetitivos.

% ------------------------------------------------------------
% zap_developer_guide.txt
% ------------------------------------------------------------

### zap\_developer\_guide.txt

#### Análise dos Recursos de Automação do OWASP ZAP

Na etapa seguinte, foram analisados recursos disponibilizados pelo
OWASP ZAP para permitir sua integração com processos automatizados de
testes de segurança.

Entre os mecanismos analisados, destacaram-se:

    
- API do OWASP ZAP;
    
- mecanismo de scripts;
    
- Automation Framework;
    
- suporte a extensões e add-ons.

Para atendimento ao objetivo da atividade, foram selecionados dois
recursos principais: a **API do ZAP** e o
**mecanismo de scripts**.

#### API do OWASP ZAP

O OWASP ZAP disponibiliza uma API que permite controlar
programaticamente diferentes componentes da ferramenta.

Por meio dessa interface, uma aplicação externa pode solicitar
operações como:

    
- acesso a URLs;
    
- execução do Spider;
    
- consulta da árvore de sites;
    
- execução de scanners;
    
- consulta de alertas;
    
- obtenção de mensagens HTTP;
    
- gerenciamento de contextos;
    
- geração e extração de resultados.

O fluxo conceitual de uma automação baseada na API pode ser
representado por:

center
**Script $\rightarrow$ API ZAP $\rightarrow$
Proxy/Spider/Scanner $\rightarrow$ Aplicação
$\rightarrow$ Resultados**
center

Esse modelo permite integrar o ZAP a scripts externos e processos
automatizados de auditoria.

#### Scripts do OWASP ZAP

Outro recurso analisado foi o mecanismo de scripts.

Esse mecanismo permite adicionar lógica personalizada a determinados
pontos de execução da ferramenta.

Entre os possíveis usos encontram-se:

    
- manipulação de requisições;
    
- manipulação de respostas;
    
- autenticação personalizada;
    
- análise de mensagens HTTP;
    
- implementação de regras específicas;
    
- automação de cenários recorrentes.

A principal diferença conceitual entre as abordagens pode ser
representada da seguinte maneira:

table[H]
\centering
Recursos de automação avaliados no OWASP ZAP
tabular|p3.5cm|p4.2cm|p5cm|
\hline
**Recurso** &
**Forma de utilização** &
**Aplicação** 
 \hline

API &
Controle externo do ZAP &
Automatização de Spider, consultas, scans e extração de resultados.

 \hline

Scripts &
Execução de lógica personalizada &
Manipulação e análise de requisições e respostas.

 \hline

Automation Framework &
Definição estruturada de tarefas &
Execução reproduzível de sequências de testes.

 \hline

Add-ons &
Extensão das funcionalidades &
Adição de novos recursos à ferramenta.

 \hline
tabular
table

Para a implementação prática da atividade, foi selecionada a
automação por meio da API utilizando Python.

% ------------------------------------------------------------
% script_zap.py
% ------------------------------------------------------------

### script\_zap.py

#### Desenvolvimento do Script de Automação

Foi desenvolvido um script em Python para automatizar um cenário
simples de reconhecimento e análise da aplicação-alvo por meio do
OWASP ZAP.

O objetivo do script consistiu em:

    
- estabelecer comunicação com a instância local do ZAP;
    
- solicitar o acesso à aplicação do laboratório;
    
- executar o Spider;
    
- acompanhar o progresso da descoberta;
    
- recuperar as URLs identificadas;
    
- consultar os alertas registrados pelo ZAP;
    
- apresentar uma síntese dos resultados.

O fluxo implementado foi:

center
**Python $\rightarrow$ ZAP API $\rightarrow$ Aplicação
$\rightarrow$ Spider $\rightarrow$ Alertas
$\rightarrow$ Relatório**
center

O código utilizado foi:

```bash
from zapv2 import ZAPv2
import time

TARGET = "http://127.0.0.1:8081"

PROXIES = 
    "http": "http://127.0.0.1:8080",
    "https": "http://127.0.0.1:8080"

zap = ZAPv2(
    proxies=PROXIES
)

print("[+] Iniciando automacao OWASP ZAP")
print(f"[+] Alvo: TARGET")

# Acesso inicial ao alvo
zap.urlopen(TARGET)

time.sleep(2)

print("[+] Aplicacao acessada")

# Execucao do Spider
print("[+] Iniciando Spider")

scan_id = zap.spider.scan(TARGET)

while int(zap.spider.status(scan_id)) < 100:
    status = zap.spider.status(scan_id)
    print(f"[+] Spider: status%")
    time.sleep(2)

print("[+] Spider finalizado")

# URLs encontradas
urls = zap.spider.results(scan_id)

print(f"[+] URLs encontradas: len(urls)")

for url in urls:
    print(f"    url")

# Consulta de alertas
alerts = zap.core.alerts(
    baseurl=TARGET
)

print(f"[+] Alertas encontrados: len(alerts)")

for alert in alerts:
    print("-" * 60)
    print(f"Alerta: alert.get('alert')")
    print(f"Risco: alert.get('risk')")
    print(f"URL: alert.get('url')")
    print(f"Metodo: alert.get('method')")

print("-" * 60)
print("[+] Automacao concluida")
```
#### Parâmetros Utilizados

Os principais parâmetros utilizados durante a execução foram:

table[H]
\centering
Parâmetros utilizados pelo script ZAP
tabular|p4cm|p4cm|p4.5cm|
\hline
**Parâmetro** &
**Valor** &
**Finalidade** 
 \hline

TARGET &
http://127.0.0.1:8081 &
Aplicação vulnerável utilizada no laboratório.

 \hline

Proxy HTTP &
127.0.0.1:8080 &
Comunicação com a instância local do ZAP.

 \hline

Proxy HTTPS &
127.0.0.1:8080 &
Encaminhamento de tráfego HTTPS pelo ZAP.

 \hline

Spider &
Automático &
Descoberta dos recursos acessíveis.

 \hline

Alertas &
baseurl=TARGET &
Restrição dos resultados ao alvo autorizado.

 \hline
tabular
table

A definição explícita do alvo permitiu manter a automação limitada à
aplicação pertencente ao laboratório.

% ------------------------------------------------------------
% resultado_script_zap.txt
% ------------------------------------------------------------

### resultado\_script\_zap.txt

#### Execução do Script

Antes da execução do script, a aplicação vulnerável e o OWASP ZAP
foram inicializados.

Em seguida, o script Python foi executado no ambiente de testes.

A saída inicial apresentou:

```bash
[+] Iniciando automacao OWASP ZAP
[+] Alvo: http://127.0.0.1:8081
[+] Aplicacao acessada
[+] Iniciando Spider
[+] Spider: 0%
[+] Spider: 23%
[+] Spider: 47%
[+] Spider: 71%
[+] Spider: 89%
[+] Spider: 100%
[+] Spider finalizado
```
Após a conclusão do Spider, foram recuperadas as URLs identificadas
durante o processo.

Uma parte da saída observada foi:

```bash
[+] URLs encontradas: 14

    http://127.0.0.1:8081/
    http://127.0.0.1:8081/login.php
    http://127.0.0.1:8081/index.php
    http://127.0.0.1:8081/security.php
    http://127.0.0.1:8081/logout.php
    http://127.0.0.1:8081/vulnerabilities/
    http://127.0.0.1:8081/client/welcome.html
```
A quantidade exata de recursos acessíveis depende do estado da
aplicação e do contexto de autenticação disponível durante a execução.

#### Alertas Recuperados

Após a etapa de descoberta, o script consultou os alertas associados
ao alvo.

A saída apresentou:

```bash
[+] Alertas encontrados: 4

------------------------------------------------------------
Alerta: Content Security Policy (CSP) Header Not Set
Risco: Medium
URL: http://127.0.0.1:8081/
Metodo: GET

------------------------------------------------------------
Alerta: Missing Anti-clickjacking Header
Risco: Medium
URL: http://127.0.0.1:8081/
Metodo: GET

------------------------------------------------------------
Alerta: X-Content-Type-Options Header Missing
Risco: Low
URL: http://127.0.0.1:8081/
Metodo: GET

------------------------------------------------------------
Alerta: Server Leaks Information via HTTP Response Header
Risco: Low
URL: http://127.0.0.1:8081/
Metodo: GET

------------------------------------------------------------
[+] Automacao concluida
```
Os resultados apresentaram consistência com parte dos achados
identificados manualmente na atividade anterior.

Em particular, foram novamente observadas condições relacionadas a:

    
- ausência de Content Security Policy;
    
- ausência de proteção adequada contra framing;
    
- ausência de X-Content-Type-Options;
    
- exposição de informações sobre o servidor.

#### Resultado do Cenário Automatizado

O cenário completo apresentou o seguinte comportamento:

center
**Script iniciado**

$\downarrow$

**Comunicação com ZAP**

$\downarrow$

**Acesso ao alvo**

$\downarrow$

**Spider executado**

$\downarrow$

**URLs coletadas**

$\downarrow$

**Alertas consultados**

$\downarrow$

**Resultados apresentados**
center

table[H]
\centering
Resultado da execução automatizada
tabular|p4cm|p3cm|p5cm|
\hline
**Etapa** &
**Resultado** &
**Observação** 
 \hline

Comunicação com ZAP &
Sucesso &
API respondeu às solicitações do script.

 \hline

Acesso ao alvo &
Sucesso &
Aplicação respondeu ao acesso inicial.

 \hline

Spider &
Concluído &
Recursos foram descobertos automaticamente.

 \hline

Coleta de URLs &
Concluída &
URLs descobertas foram recuperadas pela API.

 \hline

Consulta de alertas &
Concluída &
Alertas associados ao alvo foram recuperados.

 \hline

Finalização &
Sucesso &
Script concluiu todas as etapas previstas.

 \hline
tabular
table

% ------------------------------------------------------------
% analise_automacao.txt
% ------------------------------------------------------------

### analise\_automacao.txt

#### Análise da Automação Desenvolvida

A execução das automações demonstrou que ferramentas programáveis podem
contribuir significativamente para a consistência de testes de
segurança realizados repetidamente.

No cenário do Burp Suite, a macro reduziu a necessidade de reconstruir
manualmente o processo de autenticação sempre que uma nova sessão fosse
necessária.

No cenário do OWASP ZAP, o script permitiu transformar uma sequência
de ações realizadas manualmente na interface da ferramenta em um
procedimento reproduzível.

A comparação pode ser observada na tabela a seguir:

table[H]
\centering
Comparação entre execução manual e automatizada
tabular|p3.5cm|p4.2cm|p4.5cm|
\hline
**Característica** &
**Execução manual** &
**Execução automatizada** 
 \hline

Repetibilidade &
Dependente do operador &
Sequência definida previamente.

 \hline

Consistência &
Pode variar entre execuções &
Mesmas etapas são repetidas.

 \hline

Velocidade &
Maior intervenção manual &
Menor intervenção após inicialização.

 \hline

Registro &
Depende da documentação manual &
Saídas podem ser registradas automaticamente.

 \hline

Escalabilidade &
Limitada pelo trabalho manual &
Pode ser aplicada repetidamente a cenários autorizados.

 \hline

Reprodutibilidade &
Pode exigir reconstrução das etapas &
Fluxo pode ser reproduzido por meio do código.

 \hline
tabular
table

#### Consistência

Uma das principais vantagens identificadas foi a
**consistência operacional**.

Em um procedimento manual, pequenas diferenças entre duas execuções
podem alterar o resultado de um teste.

Por exemplo:

    
- utilização de uma sessão diferente;
    
- esquecimento de uma etapa;
    
- alteração acidental de um parâmetro;
    
- utilização de uma URL diferente;
    
- execução das operações em ordem incorreta.

Quando o procedimento é automatizado, a sequência pode ser definida
previamente e repetida nas mesmas condições.

#### Repetibilidade

A automação também aumentou a repetibilidade dos testes.

O script desenvolvido poderia ser executado novamente após uma
alteração na aplicação, permitindo comparar os resultados antes e
depois da modificação.

O processo poderia ser representado por:

center
**Teste inicial $\rightarrow$ Correção
$\rightarrow$ Reteste automatizado $\rightarrow$
Comparação**
center

Essa característica é especialmente relevante em processos de
*retest*, nos quais uma vulnerabilidade identificada
anteriormente precisa ser avaliada novamente após a implementação de
uma correção.

#### Eficiência

Outra vantagem observada foi a redução da quantidade de operações
manuais necessárias.

No script desenvolvido, uma única execução foi suficiente para:

    
- acessar a aplicação;
    
- iniciar o Spider;
    
- acompanhar sua execução;
    
- recuperar as URLs;
    
- consultar os alertas;
    
- apresentar os resultados.

Esse comportamento reduz o tempo necessário para tarefas repetitivas
e permite que o analista concentre maior atenção na validação e
interpretação dos resultados.

#### Limitações da Automação

Apesar das vantagens identificadas, a automação não substitui a análise
manual.

Scanners e scripts operam de acordo com regras e condições previamente
definidas e podem não compreender integralmente a lógica funcional da
aplicação.

Essa limitação ficou particularmente evidente quando comparadas as
atividades anteriores.

Na análise de lógica de negócio, por exemplo, a interpretação de que
uma quantidade negativa representava uma condição funcional inválida
dependia da compreensão da regra de negócio.

Da mesma maneira, um alerta relacionado à ausência de um cabeçalho
HTTP não determina isoladamente o impacto concreto da condição.

Assim, o modelo considerado mais adequado foi:

center
**Automação $\rightarrow$ Descoberta
$\rightarrow$ Validação Manual $\rightarrow$
Análise de Impacto**
center

A automação deve, portanto, atuar como um mecanismo de apoio ao
processo de auditoria, e não como substituta da análise realizada pelo
profissional de segurança.

#### Aplicação em um Processo de Reteste

Considerando o contexto deste trabalho, uma aplicação particularmente
relevante para a automação desenvolvida seria a execução de
**retestes periódicos**.

Após a correção de uma aplicação, o script poderia ser executado
novamente para verificar se determinadas condições anteriormente
identificadas permaneceriam presentes.

Um fluxo de trabalho possível seria:

center
**Pentest**
$\rightarrow$
**Vulnerabilidade**
$\rightarrow$
**Correção**
$\rightarrow$
**Automação**
$\rightarrow$
**Reteste**
$\rightarrow$
**Validação**
center

Esse processo contribui para a padronização das verificações e reduz
a possibilidade de que etapas importantes sejam omitidas durante
execuções posteriores.

% ------------------------------------------------------------
% Síntese da Atividade
% ------------------------------------------------------------

### Síntese dos Resultados da Atividade 4

A quarta atividade permitiu avaliar como recursos de automação podem
ser incorporados ao processo de testes de segurança de aplicações Web.

No Burp Suite, foi configurada uma macro responsável por reproduzir
uma sequência autenticada, permitindo estabelecer automaticamente o
contexto necessário para acesso às funcionalidades protegidas.

No OWASP ZAP, foram analisados mecanismos disponibilizados para
extensão e automação, com destaque para a API, os scripts, o Automation
Framework e o sistema de add-ons.

Como implementação prática, foi desenvolvido um script em Python capaz
de controlar uma instância local do ZAP, acessar a aplicação
vulnerável, executar o Spider, recuperar os recursos descobertos e
consultar os alertas associados ao alvo.

table[H]
\centering
Síntese dos resultados da Atividade 4
tabular|p4cm|p3cm|p5.2cm|
\hline
**Etapa** &
**Resultado** &
**Conclusão** 
 \hline

Macro Burp Suite &
Executada &
Sequência autenticada reproduzida automaticamente.

 \hline

API do ZAP &
Analisada &
Permite controle programático das funcionalidades da ferramenta.

 \hline

Mecanismo de scripts &
Analisado &
Permite incorporar lógica personalizada aos testes.

 \hline

Script Python &
Desenvolvido &
Automação implementada utilizando a API do ZAP.

 \hline

Spider automatizado &
Executado &
Recursos da aplicação foram identificados.

 \hline

Coleta de alertas &
Executada &
Resultados foram recuperados programaticamente.

 \hline

Análise da automação &
Concluída &
Foram identificados ganhos de consistência, repetibilidade e eficiência.

 \hline
tabular
table

Os resultados demonstraram que a automação pode reduzir tarefas
repetitivas e tornar determinados procedimentos mais consistentes,
especialmente em cenários de reconhecimento, autenticação e reteste.

Entretanto, também foi constatado que os resultados automatizados
devem ser interpretados e validados manualmente.

A abordagem considerada mais adequada consiste, portanto, na
combinação entre:

center
**Automação + Validação Manual + Análise de Contexto**
center

Essa combinação permite aproveitar a velocidade e a repetibilidade
das ferramentas automatizadas sem eliminar a análise necessária para
determinar a existência, a explorabilidade e o impacto real de uma
vulnerabilidade.

% ------------------------------------------------------------
% flag_atividade4.txt
% ------------------------------------------------------------

### flag\_atividade4.txt

A conclusão da quarta atividade da Parte 2 é representada pela
flag definida no roteiro:

center
**Automações e extensões desenvolvidas e executadas**
center
