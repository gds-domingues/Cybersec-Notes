---
tipo: trabalho-academico
titulo_original: Projeto de Bloco Blue Team TP3
arquivo_origem: 99 - Anexos/Projeto_de_Bloco_Blue_Team_TP3.zip
sha256_origem: c642cfd9da22afc070a14167ff3ff79a0ba9808c28dbfb0d1a93b4ea8976e42b
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
- area/engenharia-de-deteccao-e-threat-hunting
- area/inteligencia-de-ameacas-e-osint
tags:
- area/blue-team-e-operacoes-de-seguranca
- tipo/trabalho-academico
- origem/anexo
- tecnologia/wazuh
- estudo/trabalho
- tema/inteligencia-de-ameacas
- tema/investigacao-de-alertas
classificacao_revisada: true
cobertura_conteudo: completa
responsavel: gds_area_15
estado_pendencia: sem_pendencias_identificadas
pendencias: []
id_pratica: gds-15-1e804a2bfa
titulo_pratica: Enriquecimento de alertas com inteligência
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/blue-team-e-operacoes-de-seguranca
- area/engenharia-de-deteccao-e-threat-hunting
- area/purple-team-e-validacao-de-controles
- area/resposta-a-incidentes
- area/inteligencia-de-ameacas-e-osint
- tema/threat-intelligence
- tema/operacoes-de-soc
competencias:
- Correlacionar alertas
- Interpretar indicadores
pre_requisitos:
- SIEM
- Indicadores de ameaça
entrega_esperada: Ficha de correlação entre registros do Snort, Wazuh e um evento de inteligência fictício.
criterios_avaliacao:
- Explicita quais atributos permitem a correlação entre as fontes.
- Considera validade e origem do indicador antes da decisão.
papel_estudo: trabalho
disciplina: Projeto de bloco - Blue Team
etapa: TP3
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
- 18 - Inteligência de ameaças e OSINT
area_principal: 15 - Blue Team e operações de segurança
ordem_etapa: 30
---
# Projeto de bloco - Blue Team · TP3 - Enriquecimento de alertas com inteligência

[[00 - Início e mapas/Faculdade/Disciplina - Projeto de bloco - Blue Team|Projeto de bloco - Blue Team]]  ·  [[15 - Blue Team e operações de segurança/Trabalhos acadêmicos/Projeto de bloco - Blue Team/Mapas/Mapa mental - TP3 - Enriquecimento de alertas com inteligência|Mapa mental]]

Pacote original: [[99 - Anexos/Projeto_de_Bloco_Blue_Team_TP3.zip]]. Arquivos internos: 1. SHA-256: c642cfd9da22afc070a14167ff3ff79a0ba9808c28dbfb0d1a93b4ea8976e42b.

## Mapas relacionados

- Área principal · [[15 - Blue Team e operações de segurança/Mapa - Blue Team e operações de segurança|Blue Team e operações de segurança]]
- Conexões · [[16 - Engenharia de detecção e threat hunting/Mapa - Engenharia de detecção e threat hunting|Engenharia de detecção e threat hunting]]  ·  [[18 - Inteligência de ameaças e OSINT/Mapa - Inteligência de ameaças e OSINT|Inteligência de ameaças e OSINT]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Projeto_de_Bloco_Blue_Team_TP3. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Projeto_de_Bloco_Blue_Team_TP3/main.tex (7214 bytes, SHA-256 471e933c0fa544daf912724bcefc3b4cc1e435008bca675e7e4a71bce5355114)

## main.tex

\titleGM % Título gerado pelo comando personalizado
 % Geração automática do índice

## Integração de Alertas com MISP e Planejamento de Automação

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
