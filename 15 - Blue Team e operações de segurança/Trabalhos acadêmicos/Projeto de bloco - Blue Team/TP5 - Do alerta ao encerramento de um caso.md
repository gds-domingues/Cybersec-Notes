---
tipo: trabalho-academico
titulo_original: Projeto de Bloco Blue Team TP5
arquivo_origem: 99 - Anexos/Projeto_de_Bloco_Blue_Team_TP5.zip
sha256_origem: 8423ac6b92a0a072ec50c58d2fdc141a5b92b0f0bd5a31366f280a07e0632c59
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
id_pratica: gds-15-02aac5642e
titulo_pratica: Do alerta ao encerramento de um caso
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/blue-team-e-operacoes-de-seguranca
- area/engenharia-de-deteccao-e-threat-hunting
- area/purple-team-e-validacao-de-controles
- area/resposta-a-incidentes
- area/inteligencia-de-ameacas-e-osint
- tema/threat-intelligence
- tema/seguranca-web
- tema/operacoes-de-soc
competencias:
- Gerenciar casos
- Avaliar automação
pre_requisitos:
- Triagem de alertas
- Gestão de incidentes
entrega_esperada: Registro de um caso simulado com abertura, enriquecimento, decisão e encerramento.
criterios_avaliacao:
- Preserva o vínculo entre o alerta original e as ações tomadas.
- Justifica o encerramento e registra uma condição para reabrir.
papel_estudo: trabalho
disciplina: Projeto de bloco - Blue Team
etapa: TP5
temas_anteriores:
- tema/inteligencia-de-ameacas
- tema/seguranca-web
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
ordem_etapa: 50
---
# Projeto de bloco - Blue Team · TP5 - Do alerta ao encerramento de um caso

[[00 - Início e mapas/Faculdade/Disciplina - Projeto de bloco - Blue Team|Projeto de bloco - Blue Team]]  ·  [[15 - Blue Team e operações de segurança/Trabalhos acadêmicos/Projeto de bloco - Blue Team/Mapas/Mapa mental - TP5 - Do alerta ao encerramento de um caso|Mapa mental]]

Pacote original: [[99 - Anexos/Projeto_de_Bloco_Blue_Team_TP5.zip]]. Arquivos internos: 1. SHA-256: 8423ac6b92a0a072ec50c58d2fdc141a5b92b0f0bd5a31366f280a07e0632c59.

## Mapas relacionados

- Área principal · [[15 - Blue Team e operações de segurança/Mapa - Blue Team e operações de segurança|Blue Team e operações de segurança]]
- Conexões · [[16 - Engenharia de detecção e threat hunting/Mapa - Engenharia de detecção e threat hunting|Engenharia de detecção e threat hunting]]  ·  [[19 - Resposta a incidentes/Mapa - Resposta a incidentes|Resposta a incidentes]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Projeto_de_Bloco_Blue_Team_TP5. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Projeto_de_Bloco_Blue_Team_TP5/main.tex (8450 bytes, SHA-256 9a79cc975ad88c474e0743befe91f955d371d01c5805503b2a9667a96b3a689e)

## main.tex

\titleGM % Título gerado pelo comando personalizado
 % Geração automática do índice

## Fluxo Completo de SOC: Integração Automatizada entre Snort, Wazuh, MISP, TheHive e Cortex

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
