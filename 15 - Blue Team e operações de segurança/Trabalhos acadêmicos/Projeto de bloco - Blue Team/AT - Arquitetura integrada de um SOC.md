---
tipo: trabalho-academico
titulo_original: Projeto de Bloco — Blue Team AT
arquivo_origem: 99 - Anexos/Projeto_de_Bloco__Blue_Team_AT.zip
sha256_origem: d9a0ee3790ec84d9bb4a9c0199a7b883cf5d97219d35139ebb1a809d16f39697
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
- area/arquitetura-e-engenharia-de-seguranca
- area/engenharia-de-deteccao-e-threat-hunting
tags:
- area/blue-team-e-operacoes-de-seguranca
- tipo/trabalho-academico
- origem/anexo
- tecnologia/siem
- tecnologia/wazuh
- estudo/trabalho
- tema/operacoes-de-soc
- tema/arquitetura-de-seguranca
classificacao_revisada: true
cobertura_conteudo: completa
responsavel: gds_area_15
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Cotejar a conversão com o ZIP/PDF original e verificar se tabelas, figuras, código e entregáveis foram preservados.
id_pratica: gds-15-bff1a70144
titulo_pratica: Arquitetura integrada de um SOC
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/blue-team-e-operacoes-de-seguranca
- area/engenharia-de-deteccao-e-threat-hunting
- area/purple-team-e-validacao-de-controles
- area/inteligencia-de-ameacas-e-osint
- area/resposta-a-incidentes
- tema/siem
- tema/threat-intelligence
- tema/operacoes-de-soc
competencias:
- Desenhar integrações
- Medir eficácia
pre_requisitos:
- Sensores de rede
- Gestão de casos
entrega_esperada: Diagrama do fluxo de atendimento com pontos de controle e indicadores operacionais.
criterios_avaliacao:
- Mostra qual dado é transferido e quem responde por cada etapa.
- Define como detectar falhas de integração e medir atrasos.
papel_estudo: trabalho
disciplina: Projeto de bloco - Blue Team
etapa: AT
temas_anteriores:
- tema/inteligencia-de-ameacas
areas_importadas:
- area/blue-team-e-operacoes-de-seguranca
- area/engenharia-de-deteccao-e-threat-hunting
- area/purple-team-e-validacao-de-controles
- area/inteligencia-de-ameacas-e-osint
- area/resposta-a-incidentes
- area/blue-team
areas_de_origem:
- 05 - Arquitetura e engenharia de segurança
- 16 - Engenharia de detecção e threat hunting
area_principal: 15 - Blue Team e operações de segurança
ordem_etapa: 90
---
# Projeto de bloco - Blue Team · AT - Arquitetura integrada de um SOC

[[00 - Início e mapas/Faculdade/Disciplina - Projeto de bloco - Blue Team|Projeto de bloco - Blue Team]]  ·  [[15 - Blue Team e operações de segurança/Trabalhos acadêmicos/Projeto de bloco - Blue Team/Mapas/Mapa mental - AT - Arquitetura integrada de um SOC|Mapa mental]]

Pacote original: [[99 - Anexos/Projeto_de_Bloco__Blue_Team_AT.zip]]. Arquivos internos: 1. SHA-256: d9a0ee3790ec84d9bb4a9c0199a7b883cf5d97219d35139ebb1a809d16f39697.

## Mapas relacionados

- Área principal · [[15 - Blue Team e operações de segurança/Mapa - Blue Team e operações de segurança|Blue Team e operações de segurança]]
- Conexões · [[05 - Arquitetura e engenharia de segurança/Mapa - Arquitetura e engenharia de segurança|Arquitetura e engenharia de segurança]]  ·  [[16 - Engenharia de detecção e threat hunting/Mapa - Engenharia de detecção e threat hunting|Engenharia de detecção e threat hunting]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Projeto_de_Bloco__Blue_Team_AT. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Projeto_de_Bloco__Blue_Team_AT/main.tex (43142 bytes, SHA-256 4c9a6e9de87d0bc3e482aca1607b9ab0f1218a98bb431e18de4ab724c095d250)

## main.tex

\titleGM % Título gerado pelo comando personalizado
 % Geração automática do índice

% ===============================
% Parte I - Configuração do Ambiente de Monitoramento com Snort 3 e Wazuh
% ===============================

## Introdução

A consolidação de um fluxo completo de *Security Operations Center* (SOC) exige mais do que o uso isolado de ferramentas de detecção, monitoramento ou resposta a incidentes. É fundamental compreender como essas tecnologias se integram, compartilham informações e viabilizam decisões coordenadas ao longo do ciclo de vida de um incidente de segurança. Nesse contexto, este trabalho tem como objetivo demonstrar, de forma prática e estruturada, a integração automatizada entre Snort, Wazuh, MISP, TheHive e Cortex, simulando a operação real de um SOC moderno orientado a Blue Team.

O cenário proposto reproduz um fluxo contínuo que inicia na detecção de eventos suspeitos em nível de rede, passa pela agregação e correlação desses alertas, avança para o enriquecimento com inteligência de ameaças e culmina na resposta e encerramento do incidente. A proposta não é apenas validar integrações técnicas, mas também evidenciar como a automação reduz a intervenção manual, melhora o tempo de resposta e aumenta a qualidade da análise realizada pelos analistas de segurança.

Ao integrar sensores de detecção, plataformas de SIEM, repositórios de Threat Intelligence e ferramentas de orquestração e resposta, o trabalho reforça a importância de arquiteturas integradas para ambientes de segurança cibernética. Além disso, busca-se estimular uma visão crítica sobre limitações, falhas de integração e oportunidades de melhoria, aspectos essenciais para a maturidade operacional de um SOC real.

## Parte I -- Configuração do Ambiente de Monitoramento com Snort 3 e Wazuh

Esta parte descreve os procedimentos operacionais para validação de um ambiente básico de monitoramento e detecção de intrusões, integrando o **Snort 3** como IDS de rede e o **Wazuh** como plataforma de monitoramento, correlação e resposta. As etapas foram estruturadas de forma sequencial, simulando a atuação prática de um analista SOC.

### Visão Geral do Ambiente

O ambiente de monitoramento é composto pelos seguintes elementos principais:

tabular|p4cm|p10cm|
\hline
**Componente** & **Função no Ambiente** 

\hline
Snort 3 & Detecção de tráfego de rede suspeito por meio de inspeção de pacotes e regras 

\hline
Wazuh Agent & Coleta de logs, eventos de sistema e monitoramento de integridade 

\hline
Wazuh Manager & Centralização, correlação e visualização dos eventos coletados 

\hline
Sistema Operacional & Hospeda o Snort e o agente Wazuh 

\hline
tabular

0.5cm
**Espaço reservado para imagem:** Diagrama lógico do ambiente Snort + Wazuh.

### Etapa 1 -- Teste Inicial do Snort 3

O primeiro passo consiste em validar o funcionamento do Snort 3 de forma isolada, garantindo que o mecanismo de captura de pacotes esteja operacional.

#### Procedimentos

    
- Acessar o ambiente de laboratório fornecido.
    
- Realizar a instalação do Snort 3 conforme o guia oficial do laboratório.
    
- Executar o Snort em modo de escuta no terminal:

```bash
snort -A console -i eth0
```
- Gerar tráfego de rede simples a partir do próprio host ou de outro sistema, por exemplo:

```bash
ping 8.8.8.8
```
- Observar no terminal se o Snort está capturando e exibindo informações sobre os pacotes trafegados.

#### Resultado Esperado

tabular|p5cm|p9cm|
\hline
**Critério** & **Evidência Esperada** 

\hline
Execução do Snort & Processo ativo sem erros críticos 

\hline
Captura de pacotes & Exibição de eventos ou pacotes no console 

\hline
Interface correta & Uso da interface de rede adequada (ex: eth0) 

\hline
tabular

0.5cm
**Espaço reservado para imagem:** Terminal com Snort 3 em execução capturando pacotes.

### Etapa 2 -- Confirmação do Funcionamento do Wazuh

Nesta etapa, o objetivo é validar se o agente Wazuh está corretamente conectado ao manager e se eventos simples do sistema são detectados e exibidos no painel.

#### Procedimentos

    
- Acessar o painel web do Wazuh por meio do navegador.
    
- Identificar o agente correspondente ao ambiente de laboratório.
    
- Gerar um evento simples no sistema monitorado, como a criação de um arquivo temporário:

```bash
touch /tmp/teste_wazuh.txt
```
- Verificar no dashboard do Wazuh se o evento de criação de arquivo foi registrado.

#### Resultado Esperado

tabular|p5cm|p9cm|
\hline
**Critério** & **Evidência Esperada** 

\hline
Agente conectado & Status ativo no painel do Wazuh 

\hline
Coleta de eventos & Registro de evento de criação de arquivo 

\hline
Visibilidade & Evento visível na interface gráfica 

\hline
tabular

0.5cm
**Espaço reservado para imagem:** Dashboard do Wazuh exibindo evento do sistema.

### Etapa 3 -- Verificação da Integração Básica entre Snort e Wazuh

Após validar os componentes individualmente, inicia-se a análise da integração indireta, observando se o Wazuh consegue coletar informações relacionadas à execução do Snort.

#### Procedimentos

    
- Verificar se o Wazuh está monitorando:
    

        
- Logs de execução do Snort (ex: /var/log/snort/);
        
- Processos em execução relacionados ao Snort;
        
- Eventos indiretos ou correlacionados.
    

    
- Navegar pelos logs locais ou utilizar a interface do Wazuh para buscar referências ao Snort.

#### Pontos de Observação

tabular|p5cm|p9cm|
\hline
**Elemento** & **Análise Esperada** 

\hline
Logs do Snort & Existência e atualização dos arquivos 

\hline
Processos & Snort listado como processo ativo 

\hline
Eventos no Wazuh & Registro ou correlação indireta 

\hline
tabular

0.5cm
**Espaço reservado para imagem:** Visualização de logs do Snort monitorados pelo Wazuh.

### Etapa 4 -- Provocação e Rastreamento de Evento Conjunto

A última etapa busca provocar um evento que gere evidência tanto no Snort quanto no Wazuh, validando a capacidade de monitoramento integrado.

#### Procedimentos

    
- Executar novamente o Snort, preferencialmente com uma regra mínima ou interação simulada.
    
- Verificar se um novo log foi criado ou alterado, como:

```bash
/var/log/snort/snort.log
```
- No painel do Wazuh, confirmar se a alteração do log ou a atividade do processo foi detectada.
    
- Opcionalmente, configurar o Wazuh para monitorar explicitamente o diretório de logs do Snort.

#### Resultado Esperado

tabular|p5cm|p9cm|
\hline
**Critério** & **Evidência Esperada** 

\hline
Evento no Snort & Geração ou modificação de log 

\hline
Detecção no Wazuh & Registro da alteração ou atividade 

\hline
Correlação & Evidência da complementaridade entre as ferramentas 

\hline
tabular

0.5cm
**Espaço reservado para imagem:** Evento do Snort refletido no Wazuh.

% ===============================
% Parte II - Reflexão Estratégica Guiada por Vozes da Comunidade
% ===============================

## Parte II -- Reflexão Estratégica Guiada por Vozes da Comunidade

Esta parte tem como objetivo promover uma reflexão estratégica sobre o papel do Blue Team a partir de experiências reais compartilhadas por profissionais da área, conforme apresentado no livro *Tribe of Hackers: Blue Team*. A abordagem busca conectar teoria, prática e maturidade profissional, indo além da experimentação puramente técnica.

### Objetivo da Atividade

A atividade propõe analisar diferentes perspectivas de profissionais experientes em segurança defensiva, permitindo ao aluno compreender como desafios recorrentes são enfrentados no mundo real e como decisões estratégicas moldam ambientes de segurança mais resilientes.

### Metodologia

O professor seleciona cinco entrevistados distintos do livro para cada aluno. A partir das respostas desses profissionais, realiza-se uma síntese temática para cada pergunta proposta, destacando convergências, divergências e aprendizados centrais.

tabular|p4cm|p10cm|
\hline
**Elemento** & **Descrição** 

\hline
Fonte & Livro *Tribe of Hackers: Blue Team* 

\hline
Amostra & 5 profissionais de Blue Team 

\hline
Abordagem & Análise qualitativa e síntese crítica 

\hline
Resultado esperado & Reflexões estratégicas aplicáveis a ambientes reais 

\hline
tabular

0.5cm
**Espaço reservado para imagem:** Capa do livro ou ilustração conceitual de Blue Team.

### Reconhecimento do Trabalho de Blue Team

Os entrevistados destacam que, embora o Red Team receba maior visibilidade, o sucesso do Blue Team é medido pela **ausência de incidentes graves** e pela **continuidade do negócio**. O reconhecimento interno costuma vir quando processos funcionam silenciosamente e riscos são mitigados antes de se tornarem crises.

tabular|p6cm|p8cm|
\hline
**Ponto enfatizado** & **Visão dos entrevistados** 

\hline
Visibilidade & Baixa, porém estratégica 

\hline
Métrica de sucesso & Resiliência e redução de impacto 

\hline
Valor percebido & Proteção contínua do negócio 

\hline
tabular

### Primeiros Passos em uma SMB com Infraestrutura Primitiva

Quando questionados sobre por onde começariam em uma pequena ou média empresa com apenas um firewall perimetral, os profissionais convergem na priorização de fundamentos básicos antes de soluções complexas.

#### Prioridades Iniciais

    
- Inventário de ativos e compreensão do ambiente.
    
- Centralização de logs e visibilidade mínima.
    
- Aplicação de atualizações e correções básicas.
    
- Definição de processos simples de resposta a incidentes.

tabular|p5cm|p9cm|
\hline
**Área** & **Ação Inicial** 

\hline
Visibilidade & Logging centralizado 

\hline
Higiene & Patches e hardening básico 

\hline
Processos & Procedimentos claros e simples 

\hline
tabular

0.5cm
**Espaço reservado para imagem:** Fluxo básico de segurança em SMB.

### Definição de Blue Team

Os entrevistados definem o Blue Team não apenas como um grupo reativo, mas como um conjunto de profissionais responsáveis por **prevenção, detecção, resposta e melhoria contínua**. Mesmo aqueles que constroem sistemas seguros fazem parte do ecossistema defensivo, ainda que não atuem diretamente em resposta a incidentes.

tabular|p6cm|p8cm|
\hline
**Dimensão** & **Descrição** 

\hline
Prevenção & Redução da superfície de ataque 

\hline
Detecção & Identificação rápida de anomalias 

\hline
Resposta & Contenção e erradicação de incidentes 

\hline
Evolução & Aprendizado contínuo pós-incidente 

\hline
tabular

### Elemento Fundamental para Construção de uma Rede Segura

De forma quase unânime, os profissionais apontam que o principal elemento fundamental é a **visibilidade**. Sem visibilidade adequada, não é possível detectar, responder ou mesmo saber o que proteger.

#### Aspectos Relacionados à Visibilidade

    
- Logs completos e confiáveis.
    
- Monitoramento contínuo.
    
- Conhecimento do comportamento normal do ambiente.

0.5cm
**Espaço reservado para imagem:** Representação de visibilidade em camadas de segurança.

### Reflexão a partir de Marcus J. Carey

Marcus J. Carey menciona a chamada ``escola dos próprios erros'', comum em profissionais que aprendem apenas após falhas reais. O conjunto de vozes apresentadas no livro atua como um **atalho de maturidade**, permitindo aprender com erros, acertos e experiências de outros sem necessariamente sofrer o impacto direto de cada falha.

tabular|p6cm|p8cm|
\hline
**Conceito** & **Contribuição das experiências** 

\hline
Aprendizado coletivo & Redução de erros repetidos 

\hline
Maturidade profissional & Decisões mais embasadas 

\hline
Visão estratégica & Menos improvisação, mais planejamento 

\hline
tabular

### Aprendizado Pessoal e Aplicação Futura

Como futuro membro de um time Blue Team, o principal aprendizado extraído é a importância de construir bases sólidas antes de buscar soluções sofisticadas. Processos simples, visibilidade e consistência são mais eficazes do que ferramentas complexas mal compreendidas.

0.3cm
Esse entendimento reforça a atuação do analista não apenas como operador de ferramentas, mas como agente estratégico na proteção da organização.

% ===============================
% Fim da Parte II
% ===============================

% ===============================
% Parte III - Criação de Regras, Simulação de Ataques e Resposta a Incidentes
% ===============================

## Parte III -- Criação de Regras, Simulação de Ataques e Resposta a Incidentes

Nesta parte, o foco é a atuação prática do analista SOC no ciclo completo de **detecção, alerta e resposta**, utilizando regras personalizadas no Snort 3 integradas ao Wazuh. O objetivo é demonstrar a capacidade do ambiente em identificar comportamentos suspeitos, correlacionar eventos e acionar respostas adequadas.

### Etapa 1 -- Criação de Regras Personalizadas no Snort 3

O primeiro passo consiste na criação de regras customizadas para detectar padrões simples, porém representativos, de atividades potencialmente maliciosas.

#### Procedimentos

    
- Acessar o ambiente onde o Snort 3 está instalado.
    
- Criar ou editar um arquivo de regras personalizado, por exemplo:

```bash
/etc/snort/rules/local.rules
```
- Adicionar as seguintes regras:

#### Exemplos de Regras Criadas

tabular|p4cm|p10cm|
\hline
**Regra** & **Descrição** 

\hline
Conteúdo HTTP & Detecção da palavra ``senha'' em tráfego HTTP 

\hline
Porta 6667 & Identificação de conexões IRC 

\hline
Varredura TCP & Possível tentativa de port scan 

\hline
tabular

```bash
alert tcp any any -> any 80 (
    msg:"HTTP contendo palavra senha";
    content:"senha";
    http_client_body;
    sid:1000001;
)

alert tcp any any -> any 6667 (
    msg:"Conexao IRC detectada";
    sid:1000002;
)

alert tcp any any -> any any (
    flags:S;
    threshold:type both, track by_src, count 10, seconds 5;
    msg:"Possivel varredura de portas TCP";
    sid:1000003;
)
```
- Reiniciar o Snort 3 com as regras ativas.

#### Resultado Esperado

tabular|p5cm|p9cm|
\hline
**Critério** & **Evidência Esperada** 

\hline
Regras carregadas & Snort inicia sem erros 

\hline
SID válido & Identificadores únicos reconhecidos 

\hline
Mensagens & Alertas com descrição clara 

\hline
tabular

0.5cm
**Espaço reservado para imagem:** Arquivo de regras customizadas do Snort.

### Etapa 2 -- Simulação de Eventos no Ambiente

Com as regras ativas, o próximo passo é gerar tráfego que dispare cada um dos alertas configurados.

#### Simulações Realizadas

tabular|p5cm|p9cm|
\hline
**Tipo de Evento** & **Comando de Simulação** 

\hline
HTTP com palavra-chave & curl ou requisição HTTP contendo ``senha'' 

\hline
Conexão IRC & nc ou telnet para porta 6667 

\hline
Varredura TCP & nmap com múltiplas portas 

\hline
tabular

```bash
curl http://servidor_teste/?credencial=senha123

nc 127.0.0.1 6667

nmap -p 1-100 127.0.0.1
```
#### Validação

    
- Observar o terminal onde o Snort está em execução.
    
- Confirmar o disparo dos três alertas configurados.

0.5cm
**Espaço reservado para imagem:** Terminal exibindo alertas do Snort em tempo real.

### Etapa 3 -- Confirmação dos Alertas no Wazuh

Após a geração dos alertas no Snort, é necessário validar se esses eventos foram coletados, processados e exibidos corretamente pelo Wazuh.

#### Procedimentos

    
- Acessar o painel do Wazuh.
    
- Navegar até a seção de eventos ou alertas de segurança.
    
- Localizar os eventos originados pelo Snort.

#### Elementos de Análise

tabular|p5cm|p9cm|
\hline
**Campo** & **Análise** 

\hline
Agente & Host onde o Snort está em execução 

\hline
Tipo de alerta & Correspondente à regra do Snort 

\hline
Timestamp & Horário coerente com a simulação 

\hline
Enriquecimento & IPs, portas ou contexto adicional 

\hline
tabular

0.5cm
**Espaço reservado para imagem:** Dashboard do Wazuh com alertas do Snort.

### Etapa 4 -- Ativação de Respostas no Wazuh

Nesta etapa, demonstra-se a capacidade do Wazuh de apoiar tanto respostas automatizadas quanto ações manuais de um analista SOC.

#### Resposta Automática (Active Response)

    
- Configurar uma resposta ativa no Wazuh para bloquear um IP suspeito.
    
- Associar a resposta a alertas de varredura ou atividade suspeita.

tabular|p6cm|p8cm|
\hline
**Elemento** & **Descrição** 

\hline
Gatilho & Alerta do Snort (ex: port scan) 

\hline
Ação & Bloqueio de IP via firewall 

\hline
Objetivo & Conter a ameaça automaticamente 

\hline
tabular

#### Resposta Manual Simulada

    
- Criar uma anotação ou arquivo local indicando a triagem do alerta.
    
- Registrar informações como SID, IP de origem e decisão tomada.

```bash
echo "Alerta Snort SID 1000003 analisado.
IP de origem identificado como scanner.
Evento classificado e monitorado." > /tmp/triagem_snort.txt
```
0.5cm
**Espaço reservado para imagem:** Evidência de resposta automática e registro manual.

### Integração Snort e Wazuh: Detecção, Alerta e Resposta

A integração entre Snort e Wazuh segue uma lógica clara e progressiva. O Snort atua como sensor de rede, detectando padrões suspeitos e gerando alertas. Esses alertas são coletados pelo Wazuh, que centraliza, correlaciona e enriquece os eventos, permitindo tanto respostas automáticas quanto ações manuais orientadas por análise humana.

0.3cm
Esse fluxo demonstra, de forma prática, como ferramentas distintas se complementam dentro de um SOC, fortalecendo a capacidade de defesa e resposta a incidentes.

% ===============================
% Fim da Parte III
% ===============================

% ===============================
% Parte IV - Integração de Alertas com MISP e Planejamento de Automação
% ===============================

## Parte IV -- Integração de Alertas com MISP e Planejamento de Automação

Esta parte consolida o papel do analista SOC na transformação de alertas técnicos em **Threat Intelligence acionável**. O foco está na reutilização de dados gerados por Snort e Wazuh como **Indicadores de Comprometimento (IoCs)** dentro do MISP, além da reflexão sobre fluxos de integração mais maduros e automatizados.

### Etapa 1 -- Integração de Regras com Snort 3

O primeiro passo consiste na criação de uma regra simples no Snort 3, com o objetivo de gerar um alerta reutilizável como fonte de inteligência.

#### Criação da Regra Customizada

    
- Criar ou editar o arquivo de regras locais do Snort.
    
- Definir uma regra simples, como a captura de pacotes ICMP.

```bash
alert icmp any any -> any any (
    msg:"ICMP detectado - possivel reconhecimento";
    sid:2000001;
)
```
#### Validação da Regra

    
- Executar o Snort com a regra ativa.
    
- Gerar tráfego ICMP simples:

```bash
ping 8.8.8.8
```
- Confirmar a geração do alerta no terminal.

#### Análise para Uso como IoC

O alerta gerado pelo Snort contém dados relevantes que podem ser reaproveitados como IoCs, tais como endereço IP de origem, protocolo e contexto da detecção.

tabular|p5cm|p9cm|
\hline
**Elemento do Alerta** & **Possível Uso no MISP** 

\hline
IP de origem & Indicador de host suspeito 

\hline
Protocolo ICMP & Técnica de reconhecimento 

\hline
Timestamp & Linha do tempo do ataque 

\hline
tabular

0.5cm
**Espaço reservado para imagem:** Alerta ICMP do Snort no terminal.

### Etapa 2 -- Integração entre Simulações de Ataque e Alertas no Wazuh

Nesta etapa, um ataque simples é simulado para gerar eventos que possam ser analisados e convertidos em inteligência estruturada.

#### Simulação de Ataque

    
- Executar uma varredura simples de portas:

```bash
nmap -sS 127.0.0.1
```
- Alternativamente, gerar um login inválido ou atividade suspeita local.

#### Registro e Análise no Wazuh

    
- Acessar o painel do Wazuh.
    
- Identificar os alertas gerados pela simulação.
    
- Selecionar ao menos um alerta relevante para análise detalhada.

tabular|p5cm|p9cm|
\hline
**Campo do Alerta** & **Valor Extraído** 

\hline
IP de origem & Endereço detectado 

\hline
Assinatura & Regra ou descrição do evento 

\hline
Timestamp & Momento da detecção 

\hline
tabular

Esses dados são preparados para serem reutilizados como indicadores no MISP.

0.5cm
**Espaço reservado para imagem:** Alerta de varredura exibido no Wazuh.

### Etapa 3 -- Interação com o MISP

Com os dados extraídos dos alertas, inicia-se a etapa de consolidação da inteligência no MISP.

#### Criação de Evento no MISP

    
- Acessar a interface web do MISP.
    
- Criar um novo evento de Threat Intelligence.
    
- Definir título, descrição e nível de ameaça apropriados.

#### Inserção de Atributos (IoCs)

    
- Inserir no mínimo dois atributos, tais como:
    

        
- Endereço IP suspeito;
        
- Domínio, URL ou hash, se aplicável.
    

tabular|p5cm|p9cm|
\hline
**Tipo de IoC** & **Origem do Dado** 

\hline
IP & Alerta do Snort ou Wazuh 

\hline
Assinatura & Regra de detecção 

\hline
Timestamp & Linha do tempo do incidente 

\hline
tabular

#### Correlação Manual entre Ferramentas

A correlação manual é realizada ao comparar informações provenientes do Snort, Wazuh e MISP, verificando consistência de IPs, horários e padrões de ataque. Esse processo evidencia como dados brutos se transformam em inteligência contextualizada.

0.5cm
**Espaço reservado para imagem:** Evento do MISP com atributos visíveis.

#### Benefícios da Organização no MISP

A centralização dos indicadores no MISP favorece a triagem e a resposta ao permitir histórico, correlação automática e compartilhamento estruturado de inteligência entre equipes e ferramentas.

### Etapa 4 -- Planejamento de Integração Futura entre Ferramentas

Com base nas atividades manuais realizadas, é possível projetar um fluxo de integração mais maduro e automatizado.

#### Fluxo Ideal de Integração

tabular|p5cm|p9cm|
\hline
**Origem** & **Destino e Função** 

\hline
Snort / Wazuh & Geração e correlação de alertas 

\hline
MISP & Consolidação e enriquecimento de IoCs 

\hline
TheHive & Gestão de casos e resposta a incidentes 

\hline
tabular

#### Decisões Passíveis de Automação

    
- Bloqueio automático de IPs já classificados como maliciosos.
    
- Criação automática de casos no TheHive.
    
- Enriquecimento de alertas com inteligência histórica.

0.3cm
Esse planejamento demonstra como a integração entre ferramentas transforma eventos isolados em um processo contínuo de detecção, inteligência e resposta.

% ===============================
% Fim da Parte IV
% ===============================

% ===============================
% Parte V - Integração Completa do Ecossistema SOC: Snort, Wazuh, MISP e TheHive
% ===============================

## Parte V -- Integração Completa do Ecossistema SOC: Snort, Wazuh, MISP e TheHive

Esta parte representa a consolidação do ecossistema SOC, integrando **detecção**, **monitoramento**, **inteligência** e **resposta a incidentes**. O objetivo é demonstrar, de forma prática, como eventos de rede evoluem para casos investigativos completos, apoiados por Threat Intelligence.

### Etapa 1 -- Integração entre Snort e Wazuh para Coleta de Alertas

O primeiro passo consiste em garantir que os alertas gerados pelo Snort sejam corretamente coletados e interpretados pelo Wazuh.

#### Geração de Alertas no Snort

    
- Executar simulações de tráfego para gerar alertas no Snort:

```bash
nmap -sS 127.0.0.1
curl http://servidor_teste
ftp 127.0.0.1
```
#### Monitoramento dos Logs pelo Wazuh

    
- Configurar o agente Wazuh para monitorar os logs do Snort, por exemplo:

```bash
/var/log/snort/
```
- Alternativamente, configurar o envio dos alertas via syslog.

#### Validação da Coleta

    
- Acessar o painel do Wazuh.
    
- Confirmar que os alertas do Snort estão sendo exibidos corretamente.

tabular|p5cm|p9cm|
\hline
**Elemento** & **Validação** 

\hline
Origem do evento & Snort 

\hline
Tipo de alerta & Assinatura de regra 

\hline
Timestamp & Coerente com a simulação 

\hline
tabular

#### Relação com o TheHive

Esse monitoramento estruturado permite que os alertas do Snort, já contextualizados no Wazuh, sejam posteriormente encaminhados ao TheHive de forma padronizada, facilitando a criação automática de casos.

0.5cm
**Espaço reservado para imagem:** Alertas do Snort visíveis no Wazuh.

### Etapa 2 -- Integração entre Wazuh e TheHive para Criação Automática de Casos

Nesta etapa, o Wazuh atua como gatilho para a abertura automática de casos no TheHive.

#### Configuração da Integração

    
- Configurar no Wazuh uma regra ou integração que envie alertas ao TheHive via webhook.
    
- Utilizar uma regra padrão ou customizada, como:
    

        
- Detecção de varredura de portas;
        
- Alerta originado de regra do Snort;
        
- Tentativa de acesso não autorizado.
    

#### Geração e Validação do Caso

    
- Gerar um novo alerta no ambiente.
    
- Verificar no TheHive a criação automática de um novo caso.

tabular|p5cm|p9cm|
\hline
**Campo do Caso** & **Conteúdo Esperado** 

\hline
Título & Descrição do alerta 

\hline
Fonte & Wazuh / Snort 

\hline
Observáveis & IPs, portas, protocolos 

\hline
tabular

0.5cm
**Espaço reservado para imagem:** Caso criado automaticamente no TheHive.

### Etapa 3 -- Integração entre Inteligência (MISP) e Detecção (Snort)

Esta etapa demonstra como a Threat Intelligence retroalimenta a camada de detecção.

#### Criação de Evento no MISP

    
- Acessar o MISP e criar um evento de inteligência.
    
- Inserir indicadores de ameaça, como:
    

        
- IP malicioso;
        
- Domínio suspeito;
        
- Hash de malware.
    

#### Criação de Regra Snort Baseada em IoC

    
- Selecionar um IoC do MISP.
    
- Criar uma regra Snort que detecte esse padrão.

```bash
alert ip any any -> 192.168.1.100 any (
    msg:"Conexao com IP malicioso (IoC MISP)";
    sid:3000001;
)
```
#### Validação do Fluxo

    
- Testar a regra localmente.
    
- Confirmar o alerta no Snort.
    
- Verificar a coleta do alerta no Wazuh.

0.5cm
**Espaço reservado para imagem:** Regra Snort baseada em IoC do MISP.

### Etapa 4 -- Integração entre MISP e TheHive para Enriquecimento de Casos

Nesta etapa, o foco está no enriquecimento de investigações por meio da inteligência centralizada no MISP.

#### Configuração da Integração

    
- Configurar no TheHive a integração com o MISP (URL e chave de API).
    
- Validar a comunicação entre as plataformas.

#### Criação de Caso a partir de Evento do MISP

    
- Utilizar a funcionalidade *Create Case from MISP Event*.
    
- Importar o evento criado no MISP.

#### Validação dos Observáveis

    
- Verificar se os IoCs aparecem como observáveis no TheHive.
    
- Confirmar a associação correta entre evento e caso.

#### Benefícios para a Investigação

Os dados provenientes do MISP enriquecem o caso ao fornecer contexto histórico, relacionamentos e indicadores previamente observados, apoiando decisões mais rápidas e embasadas.

0.5cm
**Espaço reservado para imagem:** Caso do TheHive enriquecido com IoCs do MISP.

### Importância da Integração Automática

A integração automática entre Snort, Wazuh e TheHive reduz o tempo de resposta a incidentes, enquanto o uso do MISP garante que decisões sejam baseadas em inteligência consolidada e compartilhável. Esse modelo transforma eventos isolados em um processo contínuo de defesa e resposta.

% ===============================
% Fim da Parte V
% ===============================

% ===============================
% Parte VI - Fluxo Completo de SOC: Integração Automatizada e Orquestrada
% ===============================

## Parte VI -- Fluxo Completo de SOC: Integração Automatizada entre Snort, Wazuh, MISP, TheHive e Cortex

Esta parte final consolida todas as ferramentas e conceitos trabalhados ao longo do curso em um **fluxo contínuo de operação de um SOC**. O foco não está apenas na execução técnica isolada, mas na compreensão de como os dados trafegam entre as camadas de *detecção*, *inteligência*, *resposta* e *enriquecimento automatizado*, simulando a rotina real de um time Blue Team.

### Visão Geral do Fluxo Operacional

O fluxo implementado segue a lógica apresentada na Tabela tab:fluxo_soc.

table[H]
\centering
tabular|p4cm|p10cm|
\hline
**Ferramenta** & **Função no Fluxo SOC** 

\hline
Snort & Sensor de rede e geração de alertas de detecção 

\hline
Wazuh & Coleta, correlação e normalização de eventos 

\hline
MISP & Armazenamento e correlação de indicadores de ameaça (IoCs) 

\hline
TheHive & Gestão de incidentes e coordenação da resposta 

\hline
Cortex & Enriquecimento automatizado de observáveis 

\hline
tabular
Fluxo funcional de um SOC integrado
tab:fluxo_soc
table

0.5cm
**Espaço reservado para imagem:** Diagrama completo do fluxo SOC integrado.

### Checklist Inicial de Preparação

Antes do início das atividades, foram verificados os seguintes pré-requisitos operacionais:

    
- Snort ativo e exportando alertas via arquivo ou syslog.
    
- Wazuh monitorando os logs do Snort.
    
- MISP acessível com chave de API válida.
    
- TheHive integrado ao MISP.
    
- Cortex disponível com ao menos um analyzer funcional.

Etapa 1 -- Integração Automatizada: Snort $\rightarrow$-> Wazuh

#### Geração de Alerta no Snort

    
- Simular tráfego malicioso para ativar regras do Snort:

```bash
nmap -sS 127.0.0.1
curl http://servidor_teste
ftp 127.0.0.1
```
#### Exportação e Monitoramento de Logs

    
- Configurar o Snort para exportar alertas em:

```bash
/var/log/snort/alert
```
- Configurar o Wazuh para monitorar automaticamente esse caminho.

#### Validação no Wazuh

table[H]
\centering
tabular|p5cm|p9cm|
\hline
**Campo do Alerta** & **Valor Observado** 

\hline
IP de origem & Identificado corretamente 

\hline
Assinatura & Regra Snort associada 

\hline
Data e hora & Coerente com a simulação 

\hline
Tipo de evento & Detecção de rede 

\hline
tabular
table

0.5cm
**Espaço reservado para imagem:** Alerta do Snort capturado no Wazuh.

Etapa 2 -- Integração Automatizada: Wazuh $\rightarrow$-> TheHive

#### Configuração de Envio de Alertas

    
- Configurar o Wazuh para encaminhar alertas críticos ao TheHive via webhook.
    
- Definir regras de severidade ou tipo de evento como gatilho.

#### Criação Automática do Caso

    
- Gerar novamente um alerta no Snort.
    
- Verificar a criação automática de um caso no TheHive.

table[H]
\centering
tabular|p5cm|p9cm|
\hline
**Elemento do Caso** & **Origem** 

\hline
Título & Alerta do Wazuh 

\hline
Descrição & Regra Snort associada 

\hline
Observáveis & IP, porta, protocolo 

\hline
tabular
table

Caso a automação não seja possível, o caso é criado manualmente, descrevendo-se claramente o ponto de falha e os ajustes necessários para correção.

0.5cm
**Espaço reservado para imagem:** Caso criado automaticamente no TheHive.

### Etapa 3 -- Integração de Inteligência: Enriquecimento com MISP

#### Adição de Observáveis

    
- Abrir o caso no TheHive.
    
- Adicionar observáveis como IP de origem ou hash.

#### Consulta ao MISP

    
- Executar o enriquecimento via MISP.
    
- Verificar se existem eventos ou atributos relacionados.

#### Criação Manual de Evento no MISP (se necessário)

    
- Criar um evento no MISP com os IoCs extraídos.
    
- Publicar o evento.
    
- Reexecutar o enriquecimento no TheHive.

0.5cm
**Espaço reservado para imagem:** Enriquecimento do caso no TheHive via MISP.

### Etapa 4 -- Integração com Cortex: Execução de Analyzer

#### Seleção do Observável

    
- Selecionar um observável relevante no TheHive (ex: IP).

#### Execução do Analyzer

    
- Executar um analyzer do Cortex, como:
    

        
- VirusTotal;
        
- MISP Lookup;
        
- Analyzer de reputação de IP.
    

#### Análise do Resultado

    
- Verificar se o resultado é anexado automaticamente ao caso.
    
- Avaliar se o enriquecimento confirma ou descarta a ameaça.

0.5cm
**Espaço reservado para imagem:** Resultado do analyzer do Cortex no TheHive.

### Etapa 5 -- Encerramento do Ciclo de Resposta

#### Documentação das Ações

    
- Registrar no TheHive:
    

        
- Detecção inicial;
        
- Correlação;
        
- Enriquecimento;
        
- Decisão tomada.
    

#### Análise de Impacto

Uma breve análise de impacto ou criticidade é incluída, considerando o contexto, alcance e potencial dano do incidente simulado.

#### Encerramento do Caso

    
- Marcar o caso como resolvido.
    
- Justificar o encerramento com base nas evidências integradas.

### Avaliação Final do Fluxo

O fluxo automatizado demonstrou a eficiência da integração entre ferramentas, reduzindo o tempo de resposta e aumentando a qualidade das decisões. Entre os pontos fortes destacam-se a centralização da inteligência e o enriquecimento automático. As principais dificuldades estiveram relacionadas à configuração de integrações e dependências entre APIs, comuns em ambientes SOC reais.

0.3cm
Esse encerramento evidencia a maturidade operacional alcançada ao longo do curso e reforça a importância da automação e da integração em centros de operações de segurança modernos.

% ===============================
% Fim da Parte VI
% ===============================

## Conclusão

A execução do fluxo automatizado entre Snort, Wazuh, MISP, TheHive e Cortex demonstrou, na prática, como a integração entre detecção, inteligência e resposta é essencial para a operação eficiente de um SOC. A capacidade de capturar alertas automaticamente, correlacioná-los, enriquecê-los com informações contextuais e transformá-los em casos estruturados reduz significativamente o tempo de resposta a incidentes e aumenta a assertividade das decisões tomadas.

O uso do Snort como sensor de rede permitiu identificar atividades suspeitas de forma proativa, enquanto o Wazuh atuou como elemento centralizador e correlacionador dos eventos. A integração com o TheHive viabilizou a transformação desses alertas em casos investigáveis, garantindo rastreabilidade e padronização do processo de resposta. O MISP, por sua vez, agregou valor ao fornecer inteligência de ameaças reutilizável, permitindo tanto o enriquecimento de casos quanto a retroalimentação das camadas de detecção. Por fim, o Cortex demonstrou o potencial da automação no enriquecimento técnico, acelerando análises que, de outra forma, exigiriam esforço manual significativo.

Apesar dos benefícios observados, o exercício também evidenciou desafios comuns em ambientes reais, como ajustes finos de integrações, dependência de formatos de logs e limitações de automação. Ainda assim, o fluxo apresentado reflete boas práticas amplamente adotadas em SOCs modernos e reforça a importância de arquiteturas integradas, escaláveis e orientadas à inteligência. Dessa forma, o trabalho cumpre seu papel ao consolidar o aprendizado prático e fornecer uma visão realista da operação de um SOC automatizado.

## Referências Bibliográficas

thebibliography99

wazuh
WAZUH.
*Wazuh Documentation*. 
Disponível em: https://documentation.wazuh.com. 
Acesso em: 17 dez. 2025.

misp
MISP PROJECT.
*MISP Threat Sharing Platform*. 
Disponível em: https://www.misp-project.org. 
Acesso em: 17 dez. 2025.

thehive
THEHIVE PROJECT.
*TheHive Documentation*. 
Disponível em: https://docs.thehive-project.org. 
Acesso em: 17 dez. 2025.

cortex
CORTEX PROJECT.
*Cortex: Analyzers and Responders*. 
Disponível em: https://docs.thehive-project.org/cortex. 
Acesso em: 17 dez. 2025.

mitre
MITRE.
*MITRE ATT\&CK Framework*. 
Disponível em: https://attack.mitre.org. 
Acesso em: 17 dez. 2025.

nist80061
NIST.
*Computer Security Incident Handling Guide*.
Special Publication 800-61 Revision 2.
Gaithersburg: National Institute of Standards and Technology, 2012.

behl2017
BEHL, Abhishek; BEHL, Kavita.
*Cyberwar: The Next Threat to National Security and What to Do About It*.
Oxford: Oxford University Press, 2017.

thebibliography
