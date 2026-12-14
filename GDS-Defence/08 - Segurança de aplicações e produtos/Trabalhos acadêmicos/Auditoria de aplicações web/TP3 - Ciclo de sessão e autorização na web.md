---
tipo: trabalho-academico
titulo_original: Auditoria de Segurança em Aplicações Web —  TP3
arquivo_origem: 99 - Anexos/Auditoria_de_Segurança_em_Aplicações_Web___TP3.zip
sha256_origem: 8676d8bec1e8252c20b1be175dbdfc296a1ccd9f06c127a78224b6d65740b085
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
- area/identidade-e-acesso
tags:
- area/seguranca-de-aplicacoes-e-produtos
- tipo/trabalho-academico
- origem/anexo
- estudo/trabalho
- tema/autorizacao
- tema/autenticacao
- tema/seguranca-web
classificacao_revisada: true
cobertura_conteudo: completa
responsavel: gds_area_08
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
id_pratica: gds-08-5c0ea51fd4
titulo_pratica: Ciclo de sessão e autorização na web
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/seguranca-de-aplicacoes-e-produtos
- area/red-team-e-avaliacao-de-seguranca
- area/purple-team-e-validacao-de-controles
- area/governanca-riscos-e-conformidade
- tema/seguranca-web
- tema/auditoria-e-conformidade
competencias:
- Revisar permissões
- Analisar sessões
pre_requisitos:
- Cookies e sessões
- Autenticação
entrega_esperada: Diagrama de sessão com matriz de permissões por perfil.
criterios_avaliacao:
- Distingue autenticação de autorização em cada etapa.
- Estabelece quando uma sessão deve ser invalidada e como comprovar.
papel_estudo: trabalho
disciplina: Auditoria de aplicações web
etapa: TP3
temas_anteriores:
- tema/auditoria-e-conformidade
areas_importadas:
- area/seguranca-de-aplicacoes-e-produtos
- area/red-team-e-avaliacao-de-seguranca
- area/purple-team-e-validacao-de-controles
- area/governanca-riscos-e-conformidade
areas_de_origem:
- 06 - Identidade e acesso
area_principal: 08 - Segurança de aplicações e produtos
ordem_etapa: 30
---
# Auditoria de aplicações web · TP3 - Ciclo de sessão e autorização na web

[[00 - Início e mapas/Faculdade/Disciplina - Auditoria de aplicações web|Auditoria de aplicações web]]  ·  [[08 - Segurança de aplicações e produtos/Trabalhos acadêmicos/Auditoria de aplicações web/Mapas/Mapa mental - TP3 - Ciclo de sessão e autorização na web|Mapa mental]]

Pacote original: [[99 - Anexos/Auditoria_de_Segurança_em_Aplicações_Web___TP3.zip]]. Arquivos internos: 1. SHA-256: 8676d8bec1e8252c20b1be175dbdfc296a1ccd9f06c127a78224b6d65740b085.

## Mapas relacionados

- Área principal · [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]
- Conexões · [[06 - Identidade e acesso/Mapa - Identidade e acesso|Identidade e acesso]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Auditoria_de_Segurança_em_Aplicações_Web___TP3. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Auditoria_de_Segurança_em_Aplicações_Web___TP3/main.tex (77542 bytes, SHA-256 8fcfa189b74e7cbaf8326bb6f73062205ad81b1f6bf8141fee8bc2d5440adc97)

## main.tex

\titleGM

% ============================================================
% ATIVIDADE 1 — GERENCIAMENTO DE SESSÃO
% ============================================================

## Introdução 

Este trabalho apresenta uma análise prática de vulnerabilidades em aplicações web utilizando o ambiente controlado **OWASP Broken Web Applications (OWASP BWA)**, com apoio das ferramentas **Burp Suite** e **OWASP ZAP**. Foram abordados aspectos de gerenciamento de sessão, ataques server-side, vulnerabilidades baseadas em XML, autenticação e autorização. As atividades tiveram como objetivo compreender o funcionamento dessas falhas, identificar seus possíveis impactos e relacioná-las às categorias do **OWASP Top 10 (2021)**, sempre em um ambiente propositalmente vulnerável e destinado a fins educacionais.

## Gerenciamento de Sessão

### Objetivo

Esta atividade teve como objetivo analisar os mecanismos de gerenciamento de sessão
presentes nas aplicações vulneráveis disponibilizadas pelo ambiente
**OWASP Broken Web Applications (OWASP BWA)**. Para a execução dos testes,
foi utilizada principalmente a aplicação **DVWA (Damn Vulnerable Web
Application)**, complementada, quando necessário, por outras aplicações presentes
no laboratório.

A análise foi conduzida com auxílio do **Burp Suite**, utilizado como proxy
de interceptação entre o navegador e a aplicação alvo. Dessa forma, foi possível
observar cookies, identificadores de sessão, atributos de segurança e o
comportamento das sessões durante autenticação, navegação e logout.

Os testes foram realizados exclusivamente em ambiente vulnerável e controlado,
com o propósito de identificar problemas relacionados a:

    
- geração e utilização de identificadores de sessão;
    
- configuração de cookies;
    
- aleatoriedade e previsibilidade dos tokens;
    
- fixação de sessão;
    
- persistência da sessão após logout;
    
- exposição de identificadores utilizados para autenticação.

% ------------------------------------------------------------

### sessao\_cookies\_tokens.txt

#### Identificação dos Cookies e Tokens de Sessão

Inicialmente, o navegador utilizado no laboratório foi configurado para encaminhar
o tráfego HTTP da aplicação através do proxy do **Burp Suite**. Após o acesso
ao DVWA e a realização da autenticação, as requisições foram analisadas por meio
das funcionalidades *Proxy* e *HTTP History*.

Durante a análise, observou-se a utilização do cookie PHPSESSID, responsável
por associar as requisições subsequentes à sessão mantida pelo servidor. Também
foi identificado o cookie security, utilizado pelo DVWA para armazenar
o nível de segurança selecionado na aplicação.

Um exemplo representativo do cabeçalho HTTP observado é apresentado a seguir:

```bash
GET /dvwa/ HTTP/1.1
Host: <IP-OWASP-BWA>
Cookie: security=low; PHPSESSID=<ID_DE_SESSAO>
Connection: close
```
Os valores reais dos identificadores de sessão devem ser tratados como evidências
do laboratório e, quando o relatório for compartilhado, recomenda-se sua
anonimização.

table[H]
\centering
Cookies identificados durante a análise do DVWA
tabular|l|l|p7cm|
\hline
**Cookie/Token** & **Finalidade** & **Observação** 
 \hline

PHPSESSID &
Identificação da sessão &
Associado à sessão PHP estabelecida entre o cliente e o servidor. 
 \hline

security &
Configuração da aplicação &
Mantém o nível de segurança selecionado no DVWA, como
low, medium ou high. 
 \hline

tabular
table

A análise demonstrou que o PHPSESSID constitui o principal elemento
sensível do gerenciamento de sessão observado. Caso esse valor seja obtido por
um atacante enquanto ainda estiver válido, existe a possibilidade de tentativa
de reutilização da sessão, dependendo dos controles implementados pelo servidor.

% ------------------------------------------------------------

### analise\_atributos\_cookies.txt

#### Análise dos Atributos de Segurança

Após a identificação dos cookies, foram analisados os cabeçalhos
Set-Cookie enviados pelo servidor. Foram considerados principalmente os
atributos HttpOnly, Secure, SameSite, Path,
Expires e Max-Age.

Esses atributos exercem papel importante na redução da superfície de ataque
relacionada ao gerenciamento de sessão.

table[H]
\centering
Principais atributos de segurança de cookies
tabular|l|p5cm|p5cm|
\hline
**Atributo** & **Finalidade** & **Risco relacionado à ausência** 
 \hline

HttpOnly &
Impede que scripts executados no navegador acessem diretamente o cookie. &
Pode facilitar o comprometimento do identificador de sessão em determinados
cenários de Cross-Site Scripting (XSS). 
 \hline

Secure &
Determina que o cookie seja enviado apenas através de conexões HTTPS. &
O cookie poderá ser transmitido através de HTTP caso a aplicação permita
comunicação não criptografada. 
 \hline

SameSite &
Controla o envio do cookie em requisições originadas de outros sites. &
Pode aumentar a exposição a determinados cenários de Cross-Site Request
Forgery (CSRF). 
 \hline

Expires &
Define uma data absoluta para expiração do cookie. &
Cookies com duração excessiva podem ampliar a janela de utilização indevida. 
 \hline

Max-Age &
Define por quanto tempo o cookie deverá permanecer válido. &
Valores excessivos podem aumentar o período de exposição de uma sessão. 
 \hline

tabular
table

No ambiente legado do OWASP BWA/DVWA, a configuração observada deve ser comparada
com as recomendações modernas de segurança. Quando atributos como
HttpOnly, Secure ou SameSite não estiverem presentes,
essa condição deverá ser registrada como deficiência de endurecimento do cookie,
considerando também que o OWASP BWA foi desenvolvido deliberadamente para
apresentar configurações vulneráveis.

A classificação utilizada na análise é apresentada a seguir:

table[H]
\centering
Avaliação dos atributos observados no laboratório
tabular|l|c|p7cm|
\hline
**Controle** & **Avaliação** & **Interpretação** 
 \hline

HttpOnly &
Verificar &
Deve ser confirmada diretamente no cabeçalho Set-Cookie capturado. 
 \hline

Secure &
Verificar &
Sua ausência é particularmente relevante quando a aplicação pode operar
através de HTTP. 
 \hline

SameSite &
Verificar &
Aplicações antigas podem não definir explicitamente esse atributo. 
 \hline

Validade &
Verificar &
Deve-se determinar se o cookie é de sessão ou possui expiração persistente. 
 \hline

Transporte HTTPS &
Limitado &
O OWASP BWA pode disponibilizar aplicações vulneráveis por HTTP, característica
compatível com sua finalidade laboratorial. 
 \hline

tabular
table

Dessa maneira, evitou-se registrar como fato um atributo que não tenha sido
efetivamente observado na captura. A evidência definitiva deverá corresponder ao
cabeçalho Set-Cookie obtido durante a execução prática.

% ------------------------------------------------------------

### sequencer\_resultado.txt

#### Avaliação dos Tokens com Burp Suite Sequencer

Para avaliar a qualidade dos identificadores de sessão, foi utilizado o
**Burp Suite Sequencer**. A funcionalidade permite coletar uma amostra de
tokens emitidos pela aplicação e realizar análises estatísticas sobre sua
distribuição.

O procedimento adotado consistiu nas seguintes etapas:

    
- identificar uma resposta responsável pela emissão ou renovação do
    identificador de sessão;
    
- encaminhar a requisição correspondente ao *Sequencer*;
    
- selecionar o cookie PHPSESSID como token analisado;
    
- iniciar a captura de múltiplas amostras;
    
- aguardar uma quantidade suficiente de tokens para análise estatística;
    
- executar a análise dos resultados fornecidos pelo Burp Suite.

Durante o teste, a análise concentrou-se principalmente na identificação de
padrões repetitivos, caracteres constantes, distribuição inadequada e possíveis
reduções de entropia.

table[H]
\centering
Critérios considerados na análise do Sequencer
tabular|l|p8cm|
\hline
**Critério** & **Descrição** 
 \hline

Diversidade &
Verificação da ocorrência de tokens diferentes entre as sessões analisadas. 
 \hline

Distribuição &
Análise da distribuição dos caracteres e posições presentes nos tokens. 
 \hline

Entropia &
Estimativa da quantidade de imprevisibilidade presente no identificador. 
 \hline

Repetição &
Busca por valores ou segmentos recorrentes entre diferentes tokens. 
 \hline

Previsibilidade &
Avaliação da existência de relações aparentemente determinísticas entre tokens
consecutivos. 
 \hline

tabular
table

O resultado quantitativo definitivo deve corresponder ao relatório produzido
pelo *Sequencer* durante a execução prática. Portanto, não se atribuiu
artificialmente um valor de entropia ao experimento.

Caso o Burp Suite classifique a qualidade da aleatoriedade como inadequada, o
resultado constitui indício de que o mecanismo de geração dos identificadores
pode permitir redução do espaço de busca. Por outro lado, uma avaliação
estatística satisfatória não garante, isoladamente, a segurança da sessão, pois
a aplicação ainda pode apresentar falhas relacionadas à transmissão,
invalidação ou armazenamento do token.

% ------------------------------------------------------------

### vulnerabilidades\_sessao.txt

#### Fixação e Previsibilidade de Sessão

A análise seguinte buscou determinar se a aplicação apresentava comportamento
compatível com **Session Fixation**. Esse tipo de vulnerabilidade ocorre
quando a aplicação permite que um identificador de sessão conhecido previamente
continue sendo utilizado após uma alteração relevante do estado de autenticação.

Para realizar a verificação, foi comparado o valor do PHPSESSID antes e
depois da autenticação.

O procedimento de teste foi estruturado da seguinte maneira:

    
- acessar a aplicação sem autenticação;
    
- registrar o identificador de sessão inicialmente fornecido;
    
- realizar a autenticação com a conta de laboratório;
    
- capturar novamente os cookies enviados pela aplicação;
    
- comparar o identificador anterior com o identificador autenticado;
    
- verificar se houve regeneração do identificador.

O comportamento esperado em uma implementação robusta consiste na geração de um
novo identificador após a autenticação ou qualquer mudança significativa de
privilégio.

table[H]
\centering
Critérios utilizados no teste de fixação de sessão
tabular|p5cm|p4cm|p4cm|
\hline
**Situação** & **Comportamento seguro** &
**Comportamento potencialmente vulnerável** 
 \hline

Antes da autenticação &
Sessão anônima &
Sessão anônima 
 \hline

Após autenticação &
Novo identificador &
Manutenção do mesmo identificador 
 \hline

Elevação de privilégio &
Regeneração recomendada &
Manutenção do identificador anterior 
 \hline

Logout &
Invalidação da sessão &
Token continua aceito pelo servidor 
 \hline

tabular
table

Se o identificador permanecer inalterado após a autenticação e puder ser
previamente controlado ou conhecido por outro agente, o comportamento poderá
caracterizar uma condição de fixação de sessão.

A previsibilidade foi avaliada separadamente por meio do Burp Suite Sequencer.
Assim, evitou-se concluir que um token seria previsível apenas pela observação
visual de sua estrutura.

As principais condições de risco consideradas foram:

    
- ausência de regeneração do identificador após autenticação;
    
- reutilização de identificadores previamente estabelecidos;
    
- geração de tokens com baixa aleatoriedade;
    
- exposição de cookies através de transporte inseguro;
    
- ausência de atributos defensivos;
    
- invalidação inadequada da sessão.

% ------------------------------------------------------------

### persistencia\_sessao.txt

#### Teste de Persistência Após Logout

O teste de persistência teve como objetivo determinar se o servidor invalida
corretamente uma sessão quando o usuário executa a funcionalidade de
*logout*.

Antes do encerramento da sessão, uma requisição autenticada foi capturada pelo
Burp Suite e encaminhada ao *Repeater*. O valor do
PHPSESSID utilizado nessa requisição foi preservado exclusivamente para
o teste controlado.

Em seguida, foi executado o logout normalmente pela interface da aplicação.
Após o encerramento, a requisição anteriormente capturada foi reenviada através
do Burp Suite Repeater sem alteração do identificador original.

O teste permitiu diferenciar dois comportamentos:

table[H]
\centering
Interpretação do teste de persistência de sessão
tabular|p5cm|p8cm|
\hline
**Resultado** & **Interpretação** 
 \hline

Requisição recusada ou redirecionada para autenticação &
O servidor aparentemente invalidou a sessão anterior, representando o
comportamento esperado. 
 \hline

Requisição continua autenticada &
O identificador anterior permanece válido mesmo após o logout, indicando
possível falha de invalidação da sessão. 
 \hline

Novo cookie emitido &
Deve-se verificar se o token anterior foi efetivamente invalidado no servidor,
pois apenas remover ou substituir o cookie no navegador não garante a
invalidação da sessão. 
 \hline

tabular
table

A análise é particularmente importante porque o simples desaparecimento do
cookie no navegador não comprova que a sessão foi destruída no servidor. Para
validar o controle de segurança, é necessário verificar se o identificador
anterior deixa efetivamente de conceder acesso aos recursos autenticados.

Como evidência, deverão ser preservadas no relatório as capturas das requisições
realizadas antes e depois do logout, demonstrando o código HTTP, eventual
redirecionamento e comportamento apresentado pela aplicação.

% ------------------------------------------------------------

### Síntese dos Resultados

Os testes realizados nesta atividade permitiram estruturar uma análise do ciclo
de vida das sessões no ambiente OWASP BWA, abrangendo desde a emissão do
identificador até sua invalidação.

table[H]
\centering
Síntese da análise de gerenciamento de sessão
tabular|p4cm|p4cm|p5cm|
\hline
**Teste** & **Ferramenta** & **Objetivo** 
 \hline

Cookies e tokens &
Burp Proxy &
Identificar os elementos responsáveis pela manutenção da sessão. 
 \hline

Atributos dos cookies &
Burp Proxy &
Avaliar HttpOnly, Secure, SameSite e validade. 
 \hline

Aleatoriedade &
Burp Sequencer &
Avaliar estatisticamente a qualidade dos identificadores emitidos. 
 \hline

Fixação de sessão &
Proxy / Repeater &
Verificar a regeneração do identificador após autenticação. 
 \hline

Persistência &
Burp Repeater &
Verificar se tokens anteriores continuam válidos após logout. 
 \hline

tabular
table

A atividade demonstra que a segurança de uma sessão não depende exclusivamente
da complexidade do token. Um mecanismo adequado deve combinar
**identificadores imprevisíveis**, **transporte seguro**,
**atributos defensivos nos cookies**, **regeneração após mudanças de
estado** e **invalidação efetiva no encerramento da sessão**.

Como o OWASP BWA reúne aplicações propositalmente vulneráveis e versões legadas,
os resultados específicos obtidos durante a execução prática devem ser
registrados de acordo com as evidências efetivamente observadas, evitando que
valores ou comportamentos não testados sejam apresentados como resultados
experimentais.

% ------------------------------------------------------------

### flag\_atividade1.txt

A conclusão da primeira atividade é representada pela flag definida no roteiro
do projeto:

center

    0.85\textwidth
        \centering
        **Gerenciamento de sessão analisado e vulnerabilidades identificadas**
    

center

Com isso, considera-se concluída a documentação correspondente à
**Atividade 1 --- Gerenciamento de Sessão**, contemplando a identificação
dos mecanismos de sessão, análise dos atributos de cookies, avaliação de
aleatoriedade, investigação de fixação e verificação da persistência após logout.

% ============================================================
% ATIVIDADE 2 — ATAQUES SERVER-SIDE E REDIRECIONAMENTOS
% ============================================================

## Ataques Server-Side e Redirecionamentos Inseguros

### Objetivo

Esta atividade teve como objetivo analisar vulnerabilidades relacionadas ao
processamento de dados no lado do servidor no ambiente controlado
**OWASP Broken Web Applications (OWASP BWA)**. Foram consideradas
principalmente vulnerabilidades de **Path Traversal**, **Server-Side
Request Forgery (SSRF)** e **redirecionamentos inseguros**.

A aplicação **DVWA (Damn Vulnerable Web Application)** foi utilizada
principalmente para os testes relacionados à manipulação de caminhos e inclusão
de arquivos. Outras aplicações vulneráveis presentes no OWASP BWA podem ser
empregadas quando apresentarem endpoints mais adequados para SSRF ou
redirecionamentos.

O **Burp Suite** foi utilizado para interceptação, manipulação e repetição
das requisições HTTP, permitindo observar de forma controlada como parâmetros
fornecidos pelo cliente eram processados pelo servidor.

Os testes tiveram como objetivos específicos:

    
- identificar parâmetros processados diretamente pelo servidor;
    
- verificar possibilidades de manipulação de caminhos;
    
- analisar funcionalidades capazes de realizar requisições server-side;
    
- identificar parâmetros utilizados como destinos de redirecionamento;
    
- avaliar os controles aplicados aos dados fornecidos pelo cliente;
    
- correlacionar os resultados com o OWASP Top 10 (2021).

% ------------------------------------------------------------

### pontos\_server\_side.txt

#### Identificação dos Pontos Suscetíveis a Ataques Server-Side

Inicialmente, foi realizado o mapeamento das funcionalidades disponíveis nas
aplicações do laboratório. O tráfego HTTP foi encaminhado através do
**Burp Proxy**, permitindo identificar parâmetros que influenciavam
diretamente operações executadas no servidor.

Durante essa etapa, foram priorizados parâmetros relacionados a:

    
- nomes e caminhos de arquivos;
    
- páginas carregadas dinamicamente;
    
- URLs externas;
    
- parâmetros de retorno;
    
- destinos de redirecionamento;
    
- funcionalidades de importação ou consulta remota.

No DVWA, uma funcionalidade particularmente relevante é a vulnerabilidade de
**File Inclusion**, na qual o parâmetro page influencia o recurso
processado pela aplicação.

Uma requisição representativa possui a seguinte estrutura:

```bash
GET /dvwa/vulnerabilities/fi/?page=include.php HTTP/1.1
Host: <IP-OWASP-BWA>
Cookie: security=low; PHPSESSID=<ID_DE_SESSAO>
Connection: close
```
O parâmetro:

```bash
page=include.php
```
constitui um ponto de interesse porque o valor fornecido pelo cliente é utilizado
para determinar o arquivo que será processado pelo servidor.

table[H]
\centering
Pontos de entrada relevantes para ataques server-side
tabular|p3.5cm|p3.5cm|p6cm|
\hline
**Entrada** & **Possível ataque** & **Descrição** 
 \hline

Parâmetro de arquivo &
Path Traversal &
Manipulação do caminho utilizado pelo servidor para acessar arquivos. 
 \hline

Parâmetro de página &
File Inclusion &
Possibilidade de carregar recursos diferentes dos originalmente previstos. 
 \hline

Parâmetro contendo URL &
SSRF &
Pode permitir que o servidor realize requisições para destinos controlados
pelo usuário. 
 \hline

Parâmetro de retorno &
Open Redirect &
Pode permitir o redirecionamento do navegador para destinos externos não
validados. 
 \hline

tabular
table

A identificação desses parâmetros demonstra a importância de não confiar em
valores fornecidos pelo cliente para determinar diretamente recursos acessados
pelo servidor.

% ------------------------------------------------------------

### ssrf\_path\_traversal.txt

#### Teste de Path Traversal com Burp Suite Repeater

Para demonstrar um ataque server-side de maneira reproduzível no DVWA, foi
selecionado o teste de **Path Traversal** sobre a funcionalidade vulnerável
de inclusão de arquivos.

Primeiramente, uma requisição legítima foi interceptada utilizando o Burp Suite.
Em seguida, a requisição foi encaminhada para o módulo **Repeater**, onde
o parâmetro page pôde ser modificado manualmente.

A requisição original apresentava um valor semelhante a:

```bash
GET /dvwa/vulnerabilities/fi/?page=include.php HTTP/1.1
Host: <IP-OWASP-BWA>
Cookie: security=low; PHPSESSID=<ID_DE_SESSAO>
Connection: close
```
Para verificar a existência de Path Traversal, foi utilizado, no ambiente
controlado do laboratório, um payload destinado à leitura de um arquivo local
não pertencente ao diretório esperado pela aplicação:

```bash
../../../../../../etc/passwd
```
A requisição modificada assumiu a seguinte estrutura:

```bash
GET /dvwa/vulnerabilities/fi/?page=../../../../../../etc/passwd HTTP/1.1
Host: <IP-OWASP-BWA>
Cookie: security=low; PHPSESSID=<ID_DE_SESSAO>
Connection: close
```
O objetivo desse teste foi verificar se o servidor normalizava e validava o
caminho recebido antes de acessar o recurso solicitado.

Caso a aplicação vulnerável permita a leitura do arquivo, a resposta pode
apresentar entradas características de sistemas Unix/Linux, como:

```bash
root:x:0:0:root:/root:/bin/bash
...
```
A presença de conteúdo pertencente ao arquivo solicitado constitui evidência de
que a aplicação permitiu atravessar a estrutura de diretórios prevista.

table[H]
\centering
Estrutura do teste de Path Traversal
tabular|p4cm|p9cm|
\hline
**Elemento** & **Valor/Descrição** 
 \hline

Aplicação &
DVWA no ambiente OWASP BWA. 
 \hline

Funcionalidade &
File Inclusion. 
 \hline

Parâmetro &
page. 
 \hline

Ferramenta &
Burp Suite Repeater. 
 \hline

Payload &
../../../../../../etc/passwd 
 \hline

Objetivo &
Verificar se o servidor restringe o acesso aos arquivos pertencentes ao
diretório autorizado. 
 \hline

Evidência esperada &
Conteúdo de arquivo localizado fora do diretório originalmente destinado à
funcionalidade. 
 \hline

tabular
table

O comportamento vulnerável decorre da utilização de dados controlados pelo
cliente na construção do caminho de arquivo sem uma validação suficientemente
restritiva.

#### Análise de SSRF

Em funcionalidades que recebem uma URL e posteriormente realizam uma requisição
a partir do próprio servidor, também deve ser considerada a possibilidade de
**Server-Side Request Forgery (SSRF)**.

Uma estrutura hipotética de endpoint vulnerável poderia apresentar o seguinte
formato:

```bash
GET /fetch?url=http://servidor-laboratorio/recurso HTTP/1.1
Host: <IP-OWASP-BWA>
```
Nesse cenário, o teste deve determinar se a aplicação aceita destinos arbitrários
e se consegue alcançar recursos que não seriam diretamente acessíveis pelo
cliente.

É importante diferenciar SSRF de Open Redirect. No SSRF, a requisição ao destino
é realizada pelo **servidor**. No Open Redirect, normalmente é o
**navegador do usuário** que recebe uma instrução para acessar outro
endereço.

% ------------------------------------------------------------

### redirecionamentos\_inseguros.txt

#### Identificação e Teste de Redirecionamentos Inseguros

A etapa seguinte consistiu na identificação de parâmetros relacionados a
redirecionamentos. Foram procurados nomes comuns, tais como:

```bash
url
redirect
redirect_uri
return
returnUrl
next
destination
continue
```
As requisições contendo esses parâmetros podem ser interceptadas pelo Burp Suite
e encaminhadas ao Repeater para determinar se o destino pode ser controlado
diretamente pelo cliente.

Como exemplo conceitual, uma aplicação poderia apresentar:

```bash
GET /redirect?url=/pagina-interna HTTP/1.1
Host: <IP-OWASP-BWA>
```
Durante o teste controlado, o parâmetro pode ser substituído por um domínio
reservado para documentação:

```bash
GET /redirect?url=https://example.com/ HTTP/1.1
Host: <IP-OWASP-BWA>
```
Caso a aplicação aceite o destino sem validação, uma resposta característica
poderá apresentar:

```bash
HTTP/1.1 302 Found
Location: https://example.com/
```
Nesse caso, o comportamento demonstra que o destino do redirecionamento pode ser
influenciado pelo cliente.

table[H]
\centering
Critérios de avaliação de redirecionamentos
tabular|p4cm|p4cm|p5cm|
\hline
**Teste** & **Comportamento seguro** &
**Comportamento inseguro** 
 \hline

URL externa &
Bloqueada ou rejeitada &
Aceita diretamente. 
 \hline

Domínio não autorizado &
Rejeitado &
Utilizado no cabeçalho Location. 
 \hline

Caminho interno &
Permitido quando previsto &
Utilizado sem qualquer controle de destino. 
 \hline

Validação &
Allowlist ou regra equivalente &
Ausência de validação adequada. 
 \hline

tabular
table

Redirecionamentos inseguros podem ser empregados para aumentar a credibilidade
de ataques de phishing, pois o endereço inicial pode pertencer a um domínio
legítimo antes de encaminhar o usuário para outro destino.

% ------------------------------------------------------------

### zap\_decision\_tree.txt

#### Aplicação do ZAP Authentication Decision Tree

O **ZAP Authentication Decision Tree** foi utilizado como referência para
definir a estratégia de autenticação necessária antes da execução dos testes
sobre endpoints protegidos.

A primeira decisão consiste em determinar se a funcionalidade analisada exige
uma sessão autenticada.

No cenário do DVWA, as páginas vulneráveis normalmente são acessadas após a
autenticação. Portanto, o scanner ou proxy precisa manter o contexto de sessão
correspondente ao usuário utilizado no laboratório.

A lógica adotada pode ser representada da seguinte forma:

center
tabularc
**Endpoint exige autenticação?** 

$\downarrow$ 

**Sim** 

$\downarrow$ 

**Identificar o mecanismo de autenticação** 

$\downarrow$ 

**Autenticação baseada em formulário** 

$\downarrow$ 

**Identificar parâmetros de usuário e senha** 

$\downarrow$ 

**Identificar indicador de sessão autenticada** 

$\downarrow$ 

**Manter contexto autenticado durante os testes**
tabular
center

No DVWA, o fluxo de autenticação é baseado em formulário e posteriormente
mantido por meio da sessão PHP.

Assim, a abordagem selecionada para o cenário consiste em:

    
- identificar a página responsável pela autenticação;
    
- identificar os parâmetros enviados pelo formulário;
    
- autenticar utilizando exclusivamente as credenciais do laboratório;
    
- identificar o cookie de sessão retornado;
    
- verificar uma página acessível apenas quando autenticado;
    
- utilizar essa condição para confirmar o estado da sessão;
    
- executar os testes mantendo o contexto autenticado.

table[H]
\centering
Decisão de autenticação aplicada ao cenário
tabular|p4cm|p8cm|
\hline
**Elemento** & **Decisão** 
 \hline

Autenticação necessária &
Sim, para as funcionalidades protegidas utilizadas no DVWA. 
 \hline

Tipo principal &
Autenticação baseada em formulário. 
 \hline

Estado da sessão &
Mantido por cookie de sessão. 
 \hline

Contexto &
Usuário autenticado no ambiente de laboratório. 
 \hline

Estratégia &
Preservar a sessão durante a execução das requisições modificadas. 
 \hline

tabular
table

A utilização de uma estratégia adequada de autenticação é necessária para evitar
falsos negativos. Caso o scanner perca a sessão durante a análise, uma resposta
de redirecionamento para a página de login poderia ser interpretada
incorretamente como bloqueio do payload.

% ------------------------------------------------------------

### owasp\_server\_side.txt

#### Correlação com o OWASP Top 10 (2021)

As vulnerabilidades avaliadas foram correlacionadas às categorias do
**OWASP Top 10 (2021)**.

O Path Traversal possui relação direta com problemas de controle de acesso quando
permite que o usuário ultrapasse os limites de recursos que deveria poder
acessar. Dependendo da implementação e da causa técnica, também pode envolver
falhas de validação e desenho.

O SSRF possui categoria própria no OWASP Top 10 de 2021:
**A10:2021 --- Server-Side Request Forgery**.

Os redirecionamentos inseguros não aparecem como categoria independente no
OWASP Top 10 (2021). Sua classificação deve considerar a implementação e a
consequência concreta da falha, evitando atribuir automaticamente uma categoria
sem analisar sua causa.

table[H]
\centering
Correlação das vulnerabilidades com OWASP Top 10 (2021)
tabular|p4cm|p4cm|p5cm|
\hline
**Vulnerabilidade** & **Categoria relacionada** &
**Justificativa** 
 \hline

Path Traversal &
A01:2021 --- Broken Access Control &
Pode permitir acesso a arquivos e recursos que deveriam permanecer fora do
escopo autorizado ao usuário. 
 \hline

SSRF &
A10:2021 --- Server-Side Request Forgery &
Permite induzir o servidor a realizar requisições para destinos não previstos. 
 \hline

Open Redirect &
Dependente do cenário &
Não possui categoria própria no OWASP Top 10 (2021); sua classificação depende
da causa e do impacto observado. 
 \hline

tabular
table

#### A10:2021 --- Server-Side Request Forgery

Uma vulnerabilidade SSRF ocorre quando a aplicação busca um recurso remoto sem
validar adequadamente o destino fornecido pelo usuário.

O impacto pode ser mais significativo quando o servidor possui acesso a redes ou
serviços que não são diretamente alcançáveis pelo cliente. Dessa maneira, uma
aplicação vulnerável pode funcionar como intermediária para requisições
server-side não autorizadas.

Entre os controles recomendados encontram-se:

    
- utilização de listas de destinos explicitamente permitidos;
    
- validação rigorosa de esquemas, hosts e portas;
    
- bloqueio de destinos internos quando não forem necessários;
    
- segmentação de rede;
    
- aplicação do princípio do menor privilégio;
    
- restrição de comunicação de saída do servidor;
    
- registro e monitoramento das requisições realizadas.

#### A01:2021 --- Broken Access Control

No contexto de Path Traversal, o problema torna-se especialmente relevante quando
a manipulação do caminho permite acessar arquivos que deveriam permanecer fora
do escopo permitido pela aplicação.

Como medidas defensivas, recomenda-se:

    
- evitar utilizar diretamente entradas do usuário na construção de caminhos;
    
- utilizar identificadores indiretos para arquivos;
    
- normalizar caminhos antes de realizar verificações;
    
- estabelecer diretórios-base permitidos;
    
- rejeitar caminhos que escapem do diretório autorizado;
    
- executar a aplicação com privilégios mínimos no sistema operacional.

% ------------------------------------------------------------

### Síntese dos Resultados

A segunda atividade permitiu analisar diferentes situações em que dados
controlados pelo cliente influenciam operações realizadas pelo servidor.

table[H]
\centering
Síntese dos testes server-side
tabular|p3.5cm|p3.5cm|p6cm|
\hline
**Teste** & **Ferramenta** & **Finalidade** 
 \hline

Mapeamento &
Burp Proxy &
Identificar parâmetros potencialmente utilizados em operações server-side. 
 \hline

Path Traversal &
Burp Repeater &
Verificar acesso a arquivos fora do diretório originalmente previsto. 
 \hline

SSRF &
Burp Repeater &
Avaliar se URLs fornecidas pelo cliente podem provocar requisições realizadas
pelo servidor. 
 \hline

Open Redirect &
Proxy / Repeater &
Verificar se o cliente consegue controlar o destino de redirecionamentos. 
 \hline

Autenticação &
ZAP Authentication Decision Tree &
Definir a estratégia para manter acesso aos endpoints protegidos durante a
avaliação. 
 \hline

Classificação &
OWASP Top 10 (2021) &
Relacionar tecnicamente as vulnerabilidades às categorias aplicáveis. 
 \hline

tabular
table

Os testes demonstram que parâmetros aparentemente simples, como nomes de
arquivos, caminhos, URLs e destinos de redirecionamento, podem representar
superfícies relevantes de ataque quando utilizados sem validação adequada.

O uso conjunto do **Burp Proxy**, **Repeater** e da metodologia de
decisão de autenticação possibilitou analisar tanto o fluxo normal das
requisições quanto seu comportamento após a manipulação controlada dos
parâmetros.

% ------------------------------------------------------------

### flag\_atividade2.txt

A conclusão da segunda atividade é representada pela flag definida no roteiro
do projeto:

center

    0.85\textwidth
        \centering
        **Ataques server-side e redirecionamentos explorados**
    

center

% ============================================================
% ATIVIDADE 3 — ATAQUES BASEADOS EM XML
% ============================================================

## Ataques Baseados em XML

### Objetivo

Esta atividade teve como objetivo avaliar vulnerabilidades relacionadas ao
processamento de documentos **XML (Extensible Markup Language)** nas
aplicações vulneráveis disponibilizadas pelo ambiente
**OWASP Broken Web Applications (OWASP BWA)**.

Diferentemente das atividades anteriores, nas quais o DVWA apresenta
funcionalidades diretamente adequadas aos testes propostos, a avaliação de
**XML External Entity (XXE)** requer a utilização de um endpoint que
efetivamente processe conteúdo XML. Dessa forma, foi considerado o ambiente
OWASP BWA de maneira geral, selecionando-se uma aplicação ou serviço vulnerável
que aceite requisições XML.

O **Burp Suite** foi utilizado para interceptar, modificar e reenviar as
requisições através do módulo **Repeater**. A análise concentrou-se no
comportamento do parser XML diante da declaração de entidades externas.

Foram considerados os seguintes cenários:

    
- identificação de endpoints que recebem documentos XML;
    
- processamento de entidades externas;
    
- leitura controlada de arquivo local;
    
- realização de requisições server-side através de entidades XML;
    
- identificação de cenários de Blind XXE;
    
- análise dos impactos associados à configuração insegura do parser.

% ------------------------------------------------------------

### endpoints\_xml.txt

#### Identificação de Endpoints que Processam XML

Inicialmente, foi realizado o mapeamento das requisições HTTP das aplicações
disponíveis no OWASP BWA utilizando o **Burp Proxy**.

A análise procurou identificar endpoints que apresentassem características
indicativas de processamento XML, principalmente:

    
- cabeçalho Content-Type: application/xml;
    
- cabeçalho Content-Type: text/xml;
    
- serviços SOAP;
    
- funcionalidades de importação de arquivos XML;
    
- APIs que aceitam estruturas XML;
    
- parâmetros contendo documentos XML;
    
- upload de formatos baseados em XML;
    
- respostas indicando erros provenientes de parsers XML.

Uma requisição representativa de um endpoint que processa XML pode assumir a
seguinte estrutura:

```bash
POST /<endpoint-xml> HTTP/1.1
Host: <IP-OWASP-BWA>
Content-Type: application/xml
Content-Length: <TAMANHO>

<?xml version="1.0" encoding="UTF-8"?>
<usuario>
    <nome>teste</nome>
</usuario>
```
O primeiro teste consistiu no envio de um documento XML válido e simples,
permitindo verificar se o conteúdo era efetivamente interpretado pelo servidor.

table[H]
\centering
Critérios utilizados para identificar processamento XML
tabular|p4cm|p8.5cm|
\hline
**Indicador** & **Interpretação** 
 \hline

application/xml &
Indica explicitamente que o corpo da requisição contém XML. 
 \hline

text/xml &
Frequentemente utilizado por aplicações legadas e serviços baseados em XML. 
 \hline

SOAP &
Normalmente utiliza envelopes XML para comunicação entre serviços. 
 \hline

Importação XML &
Pode resultar no processamento de documentos controlados pelo usuário. 
 \hline

Erro de parser &
Pode revelar que a entrada foi interpretada por uma biblioteca XML. 
 \hline

DOCTYPE aceito &
Indica que o parser reconheceu uma declaração de tipo de documento, sendo
necessária análise adicional sobre entidades externas. 
 \hline

tabular
table

A simples aceitação de XML não caracteriza uma vulnerabilidade. O risco de XXE
surge quando o parser permite determinadas construções, especialmente
DOCTYPE e entidades externas, sem os controles adequados.

% ------------------------------------------------------------

### xxe\_teste.txt

#### Teste de XML External Entity com Burp Suite Repeater

Após a identificação de um endpoint que processava XML, uma requisição válida
foi interceptada e encaminhada ao **Burp Suite Repeater**.

O conteúdo XML original foi preservado inicialmente para estabelecer uma
requisição de referência. Posteriormente, foi introduzida uma declaração
DOCTYPE contendo uma entidade externa.

O teste controlado utilizou como alvo um arquivo local comum em sistemas
Linux/Unix:

```bash
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE teste [
    <!ENTITY xxe SYSTEM "file:///etc/passwd">
]>
<usuario>
    <nome>&xxe;</nome>
</usuario>
```
A estrutura da requisição enviada através do Repeater foi semelhante a:

```bash
POST /<endpoint-xml> HTTP/1.1
Host: <IP-OWASP-BWA>
Content-Type: application/xml
Content-Length: <TAMANHO>

<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE teste [
    <!ENTITY xxe SYSTEM "file:///etc/passwd">
]>
<usuario>
    <nome>&xxe;</nome>
</usuario>
```
Nesse payload, a entidade denominada xxe referencia:

```bash
file:///etc/passwd
```
Quando o parser permite a resolução de entidades externas, a referência
\&xxe; pode ser substituída pelo conteúdo do recurso durante o
processamento.

Em um cenário vulnerável, a resposta pode apresentar fragmentos semelhantes a:

```bash
root:x:0:0:root:/root:/bin/bash
...
```
A presença desse conteúdo na resposta constitui evidência de que o parser
resolveu a entidade externa e acessou um arquivo local do servidor.

table[H]
\centering
Estrutura do teste básico de XXE
tabular|p4cm|p8.5cm|
\hline
**Elemento** & **Descrição** 
 \hline

Ambiente &
OWASP Broken Web Applications. 
 \hline

Ferramenta &
Burp Suite Repeater. 
 \hline

Entrada &
Documento XML controlado pelo usuário. 
 \hline

Construção analisada &
DOCTYPE com entidade externa. 
 \hline

Recurso de laboratório &
file:///etc/passwd. 
 \hline

Objetivo &
Determinar se o parser permite resolução de entidades externas e leitura de
recursos locais. 
 \hline

Evidência &
Conteúdo do recurso incorporado à resposta da aplicação, quando vulnerável. 
 \hline

tabular
table

Caso o conteúdo do arquivo seja retornado, demonstra-se que a aplicação utiliza
um parser XML configurado de maneira insegura.

% ------------------------------------------------------------

### xxe\_variacoes.txt

#### Variação 1 --- Leitura de Arquivo Local

A primeira variação analisada corresponde à utilização de XXE para leitura de
arquivos locais.

O payload utilizado segue o princípio:

```bash
<!DOCTYPE teste [
    <!ENTITY arquivo SYSTEM "file:///etc/passwd">
]>
```
Posteriormente, a entidade é referenciada em um elemento processado pela
aplicação:

```bash
<usuario>
    <nome>&arquivo;</nome>
</usuario>
```
O fluxo do ataque pode ser representado como:

center
tabularc
**Documento XML enviado** 

$\downarrow$ 

**Parser processa o DOCTYPE** 

$\downarrow$ 

**Entidade externa é encontrada** 

$\downarrow$ 

**Parser acessa o recurso local** 

$\downarrow$ 

**Conteúdo é inserido no documento processado**
tabular
center

Esse comportamento pode causar exposição de arquivos que estejam acessíveis à
conta utilizada pelo processo da aplicação.

A extensão do impacto depende diretamente dos privilégios atribuídos ao serviço.

% ------------------------------------------------------------

#### Variação 2 --- SSRF via XXE

A segunda variação teve como objetivo analisar a possibilidade de utilizar o
parser XML para induzir o servidor a realizar uma requisição HTTP.

Nesse cenário, em vez de utilizar o esquema file://, a entidade externa
referencia um serviço HTTP pertencente ao próprio laboratório:

```bash
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE teste [
    <!ENTITY xxe SYSTEM "http://<SERVIDOR-LABORATORIO>/teste">
]>
<usuario>
    <nome>&xxe;</nome>
</usuario>
```
Caso o parser tente resolver a entidade, a conexão será iniciada pelo
**servidor que processa o XML**, e não pelo navegador utilizado pelo
analista.

O fluxo é representado por:

center
tabularc
**Cliente envia XML** 

$\downarrow$ 

**Aplicação recebe o documento** 

$\downarrow$ 

**Parser identifica entidade externa** 

$\downarrow$ 

**Servidor realiza requisição HTTP** 

$\downarrow$ 

**Servidor de laboratório recebe a conexão**
tabular
center

Essa técnica representa uma associação entre XXE e
**Server-Side Request Forgery (SSRF)**.

table[H]
\centering
Comparação entre XXE local e SSRF via XXE
tabular|p4cm|p4cm|p4.5cm|
\hline
**Característica** &
**Leitura local** &
**SSRF via XXE** 
 \hline

Esquema típico &
file:// &
http:// ou https:// 
 \hline

Recurso acessado &
Arquivo local &
Serviço de rede 
 \hline

Origem do acesso &
Parser XML &
Parser XML / servidor 
 \hline

Impacto principal &
Exposição de arquivos &
Acesso server-side a serviços alcançáveis pelo servidor. 
 \hline

tabular
table

Em um ambiente real, o risco é especialmente relevante quando o servidor possui
acesso a redes internas que não podem ser alcançadas diretamente por usuários
externos.

% ------------------------------------------------------------

#### Variação 3 --- Blind XXE

Também foi considerado o cenário denominado **Blind XXE**.

Em uma vulnerabilidade XXE convencional, o resultado da entidade externa pode
ser incorporado diretamente à resposta HTTP. Entretanto, algumas aplicações
processam a entidade sem apresentar seu conteúdo ao cliente.

Nesse caso, a ausência de conteúdo na resposta não é suficiente para concluir
que o parser rejeitou a entidade.

Para verificar esse comportamento em laboratório, pode ser utilizada uma
entidade que referencia um servidor controlado dentro da rede de testes:

```bash
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE teste [
    <!ENTITY xxe SYSTEM
    "http://<SERVIDOR-CONTROLADO-LABORATORIO>/xxe-teste">
]>
<usuario>
    <nome>&xxe;</nome>
</usuario>
```
O objetivo não é necessariamente receber o conteúdo pela resposta HTTP da
aplicação, mas verificar se o servidor realiza uma conexão externa durante o
processamento.

A análise deve observar:

    
- registros HTTP do servidor controlado;
    
- conexões recebidas durante o teste;
    
- registros DNS, quando aplicável;
    
- diferenças de tempo de resposta;
    
- mensagens de erro produzidas pelo parser.

table[H]
\centering
Diferenças entre XXE convencional e Blind XXE
tabular|p4cm|p4cm|p4.5cm|
\hline
**Característica** &
**XXE Convencional** &
**Blind XXE** 
 \hline

Conteúdo na resposta &
Pode estar presente &
Normalmente ausente. 
 \hline

Detecção &
Resposta HTTP &
Comportamento indireto ou interação externa. 
 \hline

Confirmação &
Conteúdo resolvido &
Conexão ou outro efeito observável. 
 \hline

Complexidade de análise &
Menor &
Maior. 
 \hline

tabular
table

Portanto, a análise de Blind XXE deve considerar evidências indiretas de
processamento da entidade.

% ------------------------------------------------------------

#### Síntese das Variações de XXE

As três variações analisadas utilizam a mesma condição fundamental:
**processamento inseguro de entidades externas pelo parser XML**.

table[H]
\centering
Variações de XXE analisadas
tabular|p3.5cm|p4cm|p5.5cm|
\hline
**Variação** &
**Recurso** &
**Objetivo do teste** 
 \hline

XXE Local &
file:///etc/passwd &
Verificar acesso a arquivos locais. 
 \hline

SSRF via XXE &
Servidor HTTP do laboratório &
Verificar a capacidade do parser de iniciar requisições server-side. 
 \hline

Blind XXE &
Servidor controlado do laboratório &
Identificar processamento de entidades externas mesmo sem retorno direto do
conteúdo. 
 \hline

tabular
table

% ------------------------------------------------------------

### zap\_decision\_tree\_xml.txt

#### Aplicação do ZAP Authentication Decision Tree

O **ZAP Authentication Decision Tree** foi utilizado para determinar como
a autenticação deveria ser tratada durante a análise dos endpoints XML.

A primeira decisão consiste em determinar se o endpoint vulnerável pode ser
acessado anonimamente ou se exige uma sessão autenticada.

A estratégia utilizada pode ser representada por:

center
tabularc
**Endpoint XML exige autenticação?** 

$\downarrow$ 

**Verificar comportamento da aplicação** 

$\downarrow$ 

**Se autenticado: identificar mecanismo** 

$\downarrow$ 

**Estabelecer sessão válida** 

$\downarrow$ 

**Confirmar indicador de autenticação** 

$\downarrow$ 

**Executar teste XXE mantendo a sessão**
tabular
center

Caso o endpoint seja acessível sem autenticação, os testes podem ser realizados
diretamente. Caso contrário, é necessário configurar o contexto de autenticação
antes da avaliação.

table[H]
\centering
Decisões aplicadas ao cenário XML
tabular|p4cm|p8.5cm|
\hline
**Questão** & **Abordagem** 
 \hline

Endpoint exige autenticação? &
Verificar individualmente antes da execução do teste. 
 \hline

Sessão necessária? &
Preservar o cookie ou token correspondente quando necessário. 
 \hline

Como confirmar autenticação? &
Utilizar resposta ou recurso disponível somente para usuário autenticado. 
 \hline

Como evitar falso negativo? &
Confirmar que a sessão permanece válida antes de interpretar a resposta ao
payload XXE. 
 \hline

Payload XML &
Modificar apenas o conteúdo necessário, preservando os demais elementos
esperados pelo endpoint. 
 \hline

tabular
table

Essa abordagem reduz a possibilidade de interpretar uma falha de autenticação
como bloqueio do payload XML.

% ------------------------------------------------------------

### owasp\_xml.txt

#### Correlação com o OWASP Top 10 (2021)

No **OWASP Top 10 (2021)**, XXE deixou de aparecer como categoria
independente, diferentemente do OWASP Top 10 de 2017.

As vulnerabilidades relacionadas a XXE passaram a ser contempladas
principalmente por:

center
**A05:2021 --- Security Misconfiguration**
center

Essa correlação ocorre porque a exploração normalmente depende de parsers XML
configurados de forma insegura, permitindo recursos como resolução de entidades
externas quando eles não são necessários para o funcionamento da aplicação.

Quando XXE é utilizado para provocar requisições realizadas pelo servidor,
também existe relação direta com:

center
**A10:2021 --- Server-Side Request Forgery (SSRF)**
center

table[H]
\centering
Correlação dos ataques XML com OWASP Top 10 (2021)
tabular|p4cm|p4cm|p5cm|
\hline
**Cenário** &
**Categoria OWASP** &
**Justificativa** 
 \hline

XXE &
A05:2021 --- Security Misconfiguration &
O parser permite funcionalidades inseguras que deveriam estar desabilitadas. 
 \hline

Leitura local via XXE &
A05:2021 --- Security Misconfiguration &
Entidades externas permitem ao parser acessar recursos locais indevidamente. 
 \hline

SSRF via XXE &
A10:2021 --- Server-Side Request Forgery &
O parser pode induzir o servidor a realizar requisições para outros serviços. 
 \hline

Blind XXE &
A05:2021 e, dependendo do cenário, A10:2021 &
O processamento inseguro permanece presente mesmo quando o resultado não é
retornado diretamente ao cliente. 
 \hline

tabular
table

% ------------------------------------------------------------

#### Impactos de Segurança

Uma vulnerabilidade XXE pode produzir diferentes impactos dependendo das
permissões do processo responsável pelo parser e da arquitetura da aplicação.

Entre os principais riscos encontram-se:

    
- leitura não autorizada de arquivos locais;
    
- exposição de arquivos de configuração;
    
- exposição de informações sensíveis;
    
- interação com serviços internos;
    
- SSRF;
    
- reconhecimento da infraestrutura interna;
    
- comprometimento da confidencialidade de dados.

A gravidade não deve ser determinada apenas pela existência do processamento de
entidades externas. Deve-se considerar quais recursos o processo consegue
efetivamente acessar.

% ------------------------------------------------------------

#### Medidas de Mitigação

A principal estratégia defensiva consiste em impedir que parsers XML processem
funcionalidades desnecessárias e potencialmente perigosas.

Entre as medidas recomendadas encontram-se:

    
- desabilitar o processamento de entidades externas;
    
- desabilitar DTDs quando não forem necessários;
    
- utilizar bibliotecas e parsers atualizados;
    
- utilizar configurações seguras fornecidas pelas bibliotecas;
    
- validar o formato e a estrutura dos documentos recebidos;
    
- executar serviços utilizando o princípio do menor privilégio;
    
- restringir o acesso do servidor a recursos internos;
    
- aplicar controles de comunicação de saída;
    
- monitorar requisições server-side inesperadas.

Sempre que possível, recomenda-se ainda avaliar se XML é realmente necessário
para a funcionalidade implementada, reduzindo a superfície associada a parsers
complexos.

% ------------------------------------------------------------

### Síntese dos Resultados

A terceira atividade permitiu analisar como configurações inadequadas de parsers
XML podem transformar documentos aparentemente legítimos em vetores para acesso
a recursos locais ou realização de requisições pelo servidor.

table[H]
\centering
Síntese dos testes baseados em XML
tabular|p3.5cm|p3.5cm|p6cm|
\hline
**Teste** &
**Ferramenta** &
**Finalidade** 
 \hline

Mapeamento XML &
Burp Proxy &
Identificar endpoints capazes de processar documentos XML. 
 \hline

XXE &
Burp Repeater &
Verificar se entidades externas são processadas pelo servidor. 
 \hline

Leitura local &
Burp Repeater &
Avaliar se entidades externas podem referenciar arquivos locais. 
 \hline

SSRF via XXE &
Burp Repeater &
Determinar se o parser consegue iniciar requisições HTTP server-side. 
 \hline

Blind XXE &
Repeater / servidor controlado &
Detectar processamento de entidades mesmo sem retorno direto na resposta. 
 \hline

Autenticação &
ZAP Authentication Decision Tree &
Determinar a estratégia necessária para acessar endpoints XML protegidos. 
 \hline

Classificação &
OWASP Top 10 (2021) &
Relacionar os resultados às categorias A05:2021 e A10:2021 quando aplicáveis. 
 \hline

tabular
table

Os testes demonstram que o risco associado ao XML não está relacionado apenas
ao conteúdo apresentado visualmente no documento, mas principalmente às
funcionalidades habilitadas no parser responsável pelo seu processamento.

A possibilidade de resolver entidades externas pode permitir que dados
controlados pelo usuário provoquem operações no contexto do servidor. Dessa
forma, a configuração segura do parser constitui um elemento fundamental para
reduzir a superfície de ataque de aplicações que utilizam XML.

% ------------------------------------------------------------

### flag\_atividade3.txt

A conclusão da terceira atividade é representada pela flag definida no roteiro
do projeto:

center

    0.85\textwidth
        \centering
        **Ataques XML avaliados e documentados**
    

center

% ============================================================
% ATIVIDADE 4 — AUTENTICAÇÃO E AUTORIZAÇÃO
% ============================================================

## Autenticação e Autorização

### Objetivo

Esta atividade teve como objetivo analisar os mecanismos de
**autenticação e autorização** presentes nas aplicações vulneráveis do
ambiente **OWASP Broken Web Applications (OWASP BWA)**, com ênfase na
identificação de falhas relacionadas ao controle de acesso, gerenciamento de
credenciais e validação de privilégios.

A aplicação **DVWA (Damn Vulnerable Web Application)** foi utilizada como
principal ambiente de testes para autenticação, enquanto outras aplicações
vulneráveis presentes no OWASP BWA puderam ser utilizadas para complementar os
cenários de autorização, especialmente em situações envolvendo
**Insecure Direct Object Reference (IDOR)**.

O **Burp Suite** foi empregado para interceptação, manipulação e repetição
de requisições HTTP, permitindo avaliar como a aplicação diferencia usuários
autenticados, usuários não autenticados e diferentes níveis de privilégio.

Os testes contemplaram:

    
- mapeamento dos mecanismos de autenticação;
    
- análise de formulários de login;
    
- avaliação controlada de resistência a tentativas automatizadas;
    
- identificação de falhas de autorização;
    
- manipulação de parâmetros e identificadores;
    
- análise de acesso sem autenticação;
    
- correlação das vulnerabilidades com o OWASP Top 10 (2021).

% ------------------------------------------------------------

### mecanismos\_autenticacao.txt

#### Mapeamento dos Mecanismos de Autenticação

Inicialmente, foi realizado o mapeamento das aplicações disponíveis no
OWASP BWA com o objetivo de identificar os mecanismos utilizados para
autenticação dos usuários.

Durante essa análise, foram considerados os seguintes mecanismos:

    
- autenticação baseada em formulário;
    
- autenticação por cookies de sessão;
    
- autenticação baseada em tokens;
    
- HTTP Basic Authentication;
    
- parâmetros associados à manutenção do estado autenticado.

No DVWA, o principal mecanismo identificado corresponde à
**autenticação baseada em formulário**. O usuário fornece credenciais que
são enviadas ao servidor e, após a validação, uma sessão é associada ao cliente.

Uma requisição representativa de autenticação pode apresentar estrutura
semelhante a:

```bash
POST /dvwa/login.php HTTP/1.1
Host: <IP-OWASP-BWA>
Content-Type: application/x-www-form-urlencoded
Connection: close

username=<USUARIO>&password=<SENHA>&Login=Login
```
Após uma autenticação válida, a sessão passa a ser mantida através do cookie
correspondente ao identificador de sessão da aplicação.

table[H]
\centering
Mecanismos de autenticação analisados
tabular|p4cm|p4cm|p5cm|
\hline
**Mecanismo** &
**Uso no laboratório** &
**Característica** 
 \hline

Formulário &
Presente no DVWA &
Credenciais enviadas através de campos de usuário e senha. 
 \hline

Cookie de sessão &
Presente após autenticação &
Mantém o estado autenticado entre diferentes requisições. 
 \hline

Token &
Dependente da aplicação &
Pode ser utilizado por APIs ou outros serviços presentes no OWASP BWA. 
 \hline

HTTP Basic Auth &
Dependente da aplicação &
Credenciais são transportadas através do cabeçalho
Authorization. 
 \hline

tabular
table

O mapeamento demonstrou que a autenticação não deve ser analisada isoladamente,
pois o acesso após o login depende diretamente da forma como a aplicação
mantém e valida a sessão.

% ------------------------------------------------------------

### bruteforce\_intruder.txt

#### Teste Controlado de Brute-Force com Burp Suite Intruder

O **Burp Suite Intruder** foi utilizado no ambiente controlado para avaliar
como a aplicação reage a múltiplas tentativas consecutivas de autenticação.

Uma requisição de login foi inicialmente capturada através do Burp Proxy e
encaminhada ao módulo **Intruder**.

A estrutura utilizada foi semelhante a:

```bash
POST /dvwa/vulnerabilities/brute/ HTTP/1.1
Host: <IP-OWASP-BWA>
Cookie: security=low; PHPSESSID=<ID_DE_SESSAO>
Content-Type: application/x-www-form-urlencoded

username=admin&password=teste&Login=Login
```
No Intruder, os campos relacionados às credenciais foram identificados como
posições de payload.

Para um teste simples e controlado, manteve-se um usuário conhecido do
laboratório e variou-se apenas o campo de senha:

```bash
username=admin&password=§SENHA§&Login=Login
```
Foi utilizado o tipo de ataque:

center
**Sniper**
center

Esse modo permite variar um único ponto de inserção durante cada ciclo de
requisições.

A lista de teste deve permanecer pequena e limitada ao laboratório, podendo ser
composta por valores como:

```bash
admin
password
123456
letmein
<senha-de-laboratorio>
```
A análise dos resultados considerou principalmente:

    
- código de status HTTP;
    
- tamanho da resposta;
    
- conteúdo da resposta;
    
- presença ou ausência de mensagem de erro;
    
- mudança de localização;
    
- criação ou alteração de sessão;
    
- existência de mecanismos de bloqueio.

table[H]
\centering
Configuração do teste no Burp Suite Intruder
tabular|p4cm|p8.5cm|
\hline
**Elemento** & **Configuração** 
 \hline

Ferramenta &
Burp Suite Intruder. 
 \hline

Aplicação &
DVWA no OWASP BWA. 
 \hline

Tipo de ataque &
Sniper. 
 \hline

Campo variável &
Senha. 
 \hline

Usuário &
Conta conhecida do laboratório. 
 \hline

Payloads &
Lista curta e controlada de senhas de teste. 
 \hline

Indicador de sucesso &
Mudança significativa na resposta, autenticação válida ou alteração da sessão. 
 \hline

tabular
table

A ausência de controles como limitação de tentativas, atraso progressivo,
bloqueio temporário ou mecanismos adicionais de autenticação pode facilitar
ataques automatizados contra credenciais.

No entanto, a existência de um formulário de login por si só não caracteriza uma
vulnerabilidade. O risco surge quando o sistema permite grande quantidade de
tentativas sem mecanismos adequados de proteção.

% ------------------------------------------------------------

### falhas\_autorizacao.txt

#### Teste de Falhas de Autorização

Após a autenticação, a análise passou a verificar se a aplicação validava
adequadamente quais recursos cada usuário possuía permissão para acessar.

Uma das principais vulnerabilidades consideradas foi
**Insecure Direct Object Reference (IDOR)**, situação em que a aplicação
expõe identificadores de objetos e não verifica corretamente se o usuário
solicitante possui autorização para acessá-los.

Um exemplo conceitual de requisição é apresentado a seguir:

```bash
GET /perfil.php?id=10 HTTP/1.1
Host: <IP-OWASP-BWA>
Cookie: PHPSESSID=<SESSAO_USUARIO_A>
```
Caso o identificador id=10 corresponda ao próprio usuário, a requisição
pode ser legítima.

O teste consiste em modificar apenas o identificador:

```bash
GET /perfil.php?id=11 HTTP/1.1
Host: <IP-OWASP-BWA>
Cookie: PHPSESSID=<SESSAO_USUARIO_A>
```
Caso o servidor forneça dados pertencentes a outro usuário sem validar a
permissão do solicitante, o comportamento caracteriza uma falha de autorização.

table[H]
\centering
Critérios utilizados na análise de IDOR
tabular|p4cm|p4cm|p5cm|
\hline
**Teste** &
**Comportamento seguro** &
**Comportamento vulnerável** 
 \hline

Objeto próprio &
Acesso permitido &
Acesso permitido. 
 \hline

Objeto de outro usuário &
Acesso negado &
Conteúdo retornado ao usuário não autorizado. 
 \hline

ID inexistente &
Erro controlado &
Exposição excessiva de informações internas. 
 \hline

Manipulação de parâmetro &
Autorização validada no servidor &
Parâmetro aceito sem verificação de propriedade. 
 \hline

tabular
table

A vulnerabilidade não depende de o identificador ser numérico. UUIDs,
nomes de arquivo, códigos e outros identificadores também podem ser afetados
caso o servidor não valide a autorização.

% ------------------------------------------------------------

#### Acesso sem Autenticação

Também foi avaliada a possibilidade de acessar diretamente páginas ou endpoints
que normalmente deveriam exigir autenticação.

Para isso, uma requisição autenticada foi capturada e enviada ao
**Burp Suite Repeater**.

Posteriormente, o cookie de sessão foi removido:

```bash
GET /recurso-protegido HTTP/1.1
Host: <IP-OWASP-BWA>
Connection: close
```
O comportamento esperado é que o servidor:

    
- rejeite a requisição;
    
- redirecione para a página de login; ou
    
- retorne um código de acesso não autorizado.

Caso o conteúdo protegido continue sendo disponibilizado mesmo sem uma sessão
válida, existe uma falha direta de controle de acesso.

% ------------------------------------------------------------

### controles\_autorizacao.txt

#### Análise dos Controles de Autorização

A etapa seguinte concentrou-se na identificação de controles fracos ou ausentes
que pudessem permitir acesso indevido a funcionalidades ou recursos.

Foram analisados principalmente:

    
- parâmetros numéricos sequenciais;
    
- identificadores manipuláveis;
    
- parâmetros indicando níveis de privilégio;
    
- recursos administrativos;
    
- endpoints acessíveis diretamente;
    
- controles implementados apenas na interface;
    
- validações realizadas exclusivamente no cliente.

Um exemplo particularmente inseguro seria a utilização de um parâmetro controlado
pelo cliente para definir diretamente o nível de acesso:

```bash
role=user
```
Caso a substituição por:

```bash
role=admin
```
seja suficiente para obter privilégios superiores, o sistema estaria confiando
em um dado controlado pelo usuário para realizar uma decisão de autorização.

Outro cenário ocorre quando a interface oculta determinada funcionalidade, mas
o endpoint continua acessível diretamente:

```bash
GET /admin/ HTTP/1.1
Host: <IP-OWASP-BWA>
Cookie: PHPSESSID=<SESSAO_USUARIO_COMUM>
```
A ausência de um botão ou link na interface não constitui um mecanismo de
controle de acesso. A autorização deve ser validada pelo servidor em todas as
requisições relevantes.

table[H]
\centering
Controles de autorização avaliados
tabular|p4cm|p4cm|p5cm|
\hline
**Controle** &
**Implementação adequada** &
**Condição insegura** 
 \hline

Propriedade do objeto &
Validada no servidor &
Confiança apenas no identificador recebido. 
 \hline

Privilégio &
Determinado pelo servidor &
Controlado por parâmetro manipulável. 
 \hline

Recurso administrativo &
Verificação de função/perfil &
Acesso direto possível por usuário comum. 
 \hline

Sessão &
Validada em cada operação protegida &
Recurso acessível sem sessão válida. 
 \hline

Interface &
Utilizada apenas para apresentação &
Ocultação de elementos tratada como segurança. 
 \hline

tabular
table

% ------------------------------------------------------------

#### IDs Sequenciais

Identificadores sequenciais merecem atenção porque podem facilitar a descoberta
de outros objetos existentes na aplicação.

Um exemplo seria:

```bash
?id=100
?id=101
?id=102
```
A utilização de IDs sequenciais não constitui, isoladamente, uma
vulnerabilidade.

O problema ocorre quando a aplicação presume que um identificador difícil de
adivinhar representa controle de acesso.

Mesmo quando são utilizados identificadores aleatórios, como UUIDs, o servidor
ainda deve verificar se o usuário possui autorização para acessar o recurso.

Portanto:

center

0.85\textwidth
\centering
**Identificação de objeto não substitui autorização.**

center

% ------------------------------------------------------------

#### Escalada Vertical e Horizontal

As falhas de autorização podem ser classificadas de acordo com o tipo de acesso
indevido obtido.

table[H]
\centering
Tipos de escalada de privilégio
tabular|p4cm|p8.5cm|
\hline
**Tipo** & **Descrição** 
 \hline

Horizontal &
Usuário acessa dados ou recursos pertencentes a outro usuário com nível de
privilégio equivalente. 
 \hline

Vertical &
Usuário comum obtém acesso a recursos destinados a perfis administrativos ou
mais privilegiados. 
 \hline

tabular
table

Um IDOR envolvendo os dados de outro usuário constitui um exemplo clássico de
**escalada horizontal**.

Já o acesso de um usuário comum a uma página administrativa corresponde a
**escalada vertical**.

% ------------------------------------------------------------

### owasp\_autenticacao.txt

#### Correlação com o OWASP Top 10 (2021)

As vulnerabilidades analisadas nesta atividade possuem forte relação com duas
categorias principais do **OWASP Top 10 (2021)**:

center
**A01:2021 --- Broken Access Control**
center

e

center
**A07:2021 --- Identification and Authentication Failures**
center

table[H]
\centering
Correlação com o OWASP Top 10 (2021)
tabular|p4cm|p4cm|p5cm|
\hline
**Vulnerabilidade** &
**Categoria** &
**Justificativa** 
 \hline

IDOR &
A01:2021 --- Broken Access Control &
Permite acesso a objetos sem validação adequada das permissões. 
 \hline

Acesso sem autenticação &
A01:2021 --- Broken Access Control &
Um recurso protegido pode ser disponibilizado sem a autorização necessária. 
 \hline

Escalada horizontal &
A01:2021 --- Broken Access Control &
Usuário acessa recursos pertencentes a outro usuário. 
 \hline

Escalada vertical &
A01:2021 --- Broken Access Control &
Usuário obtém acesso a funcionalidades destinadas a níveis superiores de
privilégio. 
 \hline

Ausência de proteção contra brute-force &
A07:2021 --- Identification and Authentication Failures &
A aplicação não protege adequadamente o mecanismo de autenticação contra
tentativas automatizadas. 
 \hline

Gerenciamento inadequado de credenciais &
A07:2021 --- Identification and Authentication Failures &
Falhas no processo de identificação ou autenticação podem permitir acesso
indevido. 
 \hline

tabular
table

% ------------------------------------------------------------

#### A01:2021 --- Broken Access Control

O controle de acesso deve garantir que cada usuário consiga executar apenas as
ações para as quais possui autorização.

Quando essa validação é realizada inadequadamente, diferentes tipos de
vulnerabilidades podem surgir, incluindo:

    
- acesso a dados de outros usuários;
    
- modificação de objetos não autorizados;
    
- acesso a funcionalidades administrativas;
    
- manipulação de parâmetros de privilégio;
    
- bypass de controles implementados apenas no cliente;
    
- acesso direto a endpoints protegidos.

Como medidas de mitigação, recomenda-se:

    
- negar acesso por padrão;
    
- validar autorização no servidor;
    
- verificar propriedade dos recursos;
    
- centralizar mecanismos de controle de acesso;
    
- aplicar o princípio do menor privilégio;
    
- registrar tentativas de acesso negado;
    
- executar testes periódicos de autorização.

% ------------------------------------------------------------

#### A07:2021 --- Identification and Authentication Failures

Essa categoria contempla problemas relacionados à identificação do usuário,
proteção de credenciais e gerenciamento do processo de autenticação.

Entre os controles recomendados encontram-se:

    
- aplicação de políticas adequadas de credenciais;
    
- proteção contra ataques automatizados;
    
- limitação de tentativas de autenticação;
    
- utilização de autenticação multifator quando apropriado;
    
- armazenamento seguro de credenciais;
    
- invalidação adequada das sessões;
    
- proteção contra reutilização indevida de identificadores;
    
- monitoramento de tentativas anômalas de login.

A autenticação determina **quem é o usuário**, enquanto a autorização
determina **o que esse usuário pode fazer**. Dessa forma, os dois controles
são complementares e devem ser implementados de maneira independente.

% ------------------------------------------------------------

### Síntese dos Resultados

A quarta atividade permitiu analisar os mecanismos responsáveis por validar a
identidade dos usuários e controlar seus privilégios dentro das aplicações
vulneráveis do OWASP BWA.

table[H]
\centering
Síntese dos testes de autenticação e autorização
tabular|p3.5cm|p3.5cm|p6cm|
\hline
**Teste** &
**Ferramenta** &
**Finalidade** 
 \hline

Mapeamento de autenticação &
Burp Proxy &
Identificar formulários, cookies, tokens e outros mecanismos utilizados pela
aplicação. 
 \hline

Brute-force controlado &
Burp Intruder &
Avaliar a existência de mecanismos contra múltiplas tentativas de autenticação. 
 \hline

IDOR &
Burp Repeater &
Verificar acesso a objetos pertencentes a outros usuários. 
 \hline

Acesso sem autenticação &
Burp Repeater &
Testar se recursos protegidos exigem uma sessão válida. 
 \hline

Escalada de privilégio &
Proxy / Repeater &
Avaliar controles de autorização horizontal e vertical. 
 \hline

Classificação &
OWASP Top 10 (2021) &
Relacionar as falhas às categorias A01:2021 e A07:2021. 
 \hline

tabular
table

Os testes demonstraram que autenticação e autorização representam controles
distintos.

Uma aplicação pode autenticar corretamente um usuário e ainda permanecer
vulnerável caso não valide o acesso a cada recurso solicitado.

Da mesma forma, controles de autorização adequados não compensam mecanismos
fracos de autenticação.

A proteção efetiva depende da combinação de:

    
- autenticação robusta;
    
- gerenciamento seguro de sessão;
    
- autorização server-side;
    
- validação de propriedade dos recursos;
    
- aplicação do princípio do menor privilégio;
    
- monitoramento de comportamentos anômalos.

% ------------------------------------------------------------

### flag\_atividade4.txt

A conclusão da quarta atividade é representada pela flag definida no roteiro
do projeto:

center

    0.85\textwidth
        \centering
        **Autenticação e autorização testadas e falhas documentadas**
    

center

## Conclusão 

A execução das atividades permitiu compreender, de forma prática, como falhas em sessões, validação de entradas, processamento XML, autenticação e autorização podem comprometer a segurança de aplicações web. O uso do **Burp Suite**, do **OWASP ZAP** e das aplicações vulneráveis do **OWASP BWA** possibilitou analisar requisições, manipular parâmetros e validar diferentes cenários de ataque em ambiente controlado. Os resultados reforçam a importância da adoção de controles de segurança adequados durante todo o ciclo de desenvolvimento e operação das aplicações, especialmente em conformidade com as recomendações do **OWASP Top 10**.
