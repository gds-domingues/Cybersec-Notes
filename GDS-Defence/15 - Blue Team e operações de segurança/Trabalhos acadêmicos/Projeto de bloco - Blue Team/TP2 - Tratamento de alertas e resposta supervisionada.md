---
tipo: trabalho-academico
titulo_original: Projeto de bloco Blue Team TP2
arquivo_origem: 99 - Anexos/Projeto_de_bloco_Blue_Team_TP2.zip
sha256_origem: 512d7534e64ef8e0ef970c45c12134b2cc89e813a5177708324101208c3bc42d
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
- area/engenharia-de-deteccao-e-threat-hunting
- area/resposta-a-incidentes
tags:
- area/blue-team-e-operacoes-de-seguranca
- tipo/trabalho-academico
- origem/anexo
- tecnologia/wazuh
- estudo/trabalho
- tema/investigacao-de-alertas
- tema/resposta-a-incidentes
classificacao_revisada: true
cobertura_conteudo: completa
responsavel: gds_area_15
estado_pendencia: sem_pendencias_identificadas
pendencias: []
id_pratica: gds-15-4d74f1a666
titulo_pratica: Tratamento de alertas e resposta supervisionada
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/blue-team-e-operacoes-de-seguranca
- area/engenharia-de-deteccao-e-threat-hunting
- area/purple-team-e-validacao-de-controles
- area/resposta-a-incidentes
- area/inteligencia-de-ameacas-e-osint
- tema/operacoes-de-soc
competencias:
- Avaliar detecções
- Controlar automação
pre_requisitos:
- IDS e SIEM
- Classificação de eventos
entrega_esperada: Matriz de comportamento esperado do sensor e da resposta para eventos simulados.
criterios_avaliacao:
- Compara alertas legítimos com situações de falso positivo.
- Define limites, aprovação e reversão de uma ação automática.
papel_estudo: trabalho
disciplina: Projeto de bloco - Blue Team
etapa: TP2
temas_anteriores:
- tema/operacoes-de-soc
areas_importadas:
- area/blue-team-e-operacoes-de-seguranca
- area/engenharia-de-deteccao-e-threat-hunting
- area/purple-team-e-validacao-de-controles
- area/resposta-a-incidentes
- area/inteligencia-de-ameacas-e-osint
- area/blue-team
areas_de_origem:
- 16 - Engenharia de detecção e threat hunting
- 19 - Resposta a incidentes
area_principal: 15 - Blue Team e operações de segurança
ordem_etapa: 20
---
# Projeto de bloco - Blue Team · TP2 - Tratamento de alertas e resposta supervisionada

[[00 - Início e mapas/Faculdade/Disciplina - Projeto de bloco - Blue Team|Projeto de bloco - Blue Team]]  ·  [[15 - Blue Team e operações de segurança/Trabalhos acadêmicos/Projeto de bloco - Blue Team/Mapas/Mapa mental - TP2 - Tratamento de alertas e resposta supervisionada|Mapa mental]]

Pacote original: [[99 - Anexos/Projeto_de_bloco_Blue_Team_TP2.zip]]. Arquivos internos: 1. SHA-256: 512d7534e64ef8e0ef970c45c12134b2cc89e813a5177708324101208c3bc42d.

## Mapas relacionados

- Área principal · [[15 - Blue Team e operações de segurança/Mapa - Blue Team e operações de segurança|Blue Team e operações de segurança]]
- Conexões · [[16 - Engenharia de detecção e threat hunting/Mapa - Engenharia de detecção e threat hunting|Engenharia de detecção e threat hunting]]  ·  [[19 - Resposta a incidentes/Mapa - Resposta a incidentes|Resposta a incidentes]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Projeto_de_bloco_Blue_Team_TP2. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Projeto_de_bloco_Blue_Team_TP2/main.tex (7503 bytes, SHA-256 36ea64d61debd3d76bba4d6afe012a95c86f284c25a1bb9cd3a9dfc2c60ef945)

## main.tex

\titleGM % Título gerado pelo comando personalizado
 % Geração automática do índice

## Criação de Regras, Simulação de Ataques e Resposta a Incidentes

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
