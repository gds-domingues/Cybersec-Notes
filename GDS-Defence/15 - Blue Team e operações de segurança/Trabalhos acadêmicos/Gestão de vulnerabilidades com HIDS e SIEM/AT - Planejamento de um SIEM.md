---
tipo: trabalho-academico
titulo_original: Planejamento SIEM
arquivo_origem: 99 - Anexos/Planejamento_SIEM.zip
sha256_origem: 5b80cc50ebd93438cdd5cd2b361a8225799bef547bfb9f2ff884e08bcd6a31fc
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
- area/engenharia-de-deteccao-e-threat-hunting
tags:
- area/blue-team-e-operacoes-de-seguranca
- tipo/trabalho-academico
- origem/anexo
- tecnologia/siem
- tecnologia/wazuh
- estudo/trabalho
- tema/telemetria
- tema/operacoes-de-soc
classificacao_revisada: true
revisao_tecnica: pendente
revisado_em: null
pendencias:
- Cotejar a conversão com o ZIP/PDF original e verificar se tabelas, figuras, código e entregáveis foram preservados.
cobertura_conteudo: completa
responsavel: gds_area_15
estado_pendencia: em_revisao
id_pratica: gds-15-4ba5bb9a33
titulo_pratica: Planejamento de um SIEM
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/blue-team-e-operacoes-de-seguranca
- area/engenharia-de-deteccao-e-threat-hunting
- area/purple-team-e-validacao-de-controles
- area/resposta-a-incidentes
- area/inteligencia-de-ameacas-e-osint
- tema/siem
- tema/seguranca-web
- tema/telemetria
- tema/operacoes-de-soc
competencias:
- Projetar monitoramento
- Correlacionar eventos
pre_requisitos:
- Fontes de log
- Operações de SOC
entrega_esperada: Plano das sete entregas, da correlação de eventos à interpretação dos relatórios de conformidade.
criterios_avaliacao:
- Liga cada objetivo a uma fonte, um indicador e uma evidência de aceite.
- Distingue o que pode ser automatizado do que exige validação humana.
papel_estudo: trabalho
disciplina: Gestão de vulnerabilidades com HIDS e SIEM
etapa: AT
temas_anteriores:
- tema/seguranca-web
areas_importadas:
- area/blue-team-e-operacoes-de-seguranca
- area/engenharia-de-deteccao-e-threat-hunting
- area/purple-team-e-validacao-de-controles
- area/resposta-a-incidentes
- area/inteligencia-de-ameacas-e-osint
- area/blue-team
areas_de_origem:
- 16 - Engenharia de detecção e threat hunting
area_principal: 15 - Blue Team e operações de segurança
ordem_etapa: 90
---
# Gestão de vulnerabilidades com HIDS e SIEM · AT - Planejamento de um SIEM

[[00 - Início e mapas/Faculdade/Disciplina - Gestão de vulnerabilidades com HIDS e SIEM|Gestão de vulnerabilidades com HIDS e SIEM]]  ·  [[15 - Blue Team e operações de segurança/Trabalhos acadêmicos/Gestão de vulnerabilidades com HIDS e SIEM/Mapas/Mapa mental - AT - Planejamento de um SIEM|Mapa mental]]

Pacote original: [[99 - Anexos/Planejamento_SIEM.zip]]. Arquivos internos: 1. SHA-256: 5b80cc50ebd93438cdd5cd2b361a8225799bef547bfb9f2ff884e08bcd6a31fc.

## Mapas relacionados

- Área principal · [[15 - Blue Team e operações de segurança/Mapa - Blue Team e operações de segurança|Blue Team e operações de segurança]]
- Conexões · [[16 - Engenharia de detecção e threat hunting/Mapa - Engenharia de detecção e threat hunting|Engenharia de detecção e threat hunting]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Planejamento_SIEM. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Planejamento_SIEM/main.tex (12589 bytes, SHA-256 beaeb0ae7a8cbb811fc86e6e4fe3173455324e315aeaa1d6d1d2b48f3f034ea5)

## main.tex

\titleGM % Título gerado pelo comando personalizado
 % Geração automática do índice

## Introdução

O presente relatório tem como objetivo apresentar o diagnóstico, a automação e a resposta estratégica a incidentes de segurança utilizando a plataforma **Wazuh**. O trabalho foi desenvolvido em um ambiente simulado, configurado com sensores, dashboards e automações integradas, visando demonstrar a aplicação prática das competências de um analista de segurança da informação em um *Security Operations Center* (SOC).

As atividades aqui descritas contemplam tanto a detecção quanto a resposta a incidentes, bem como o monitoramento contínuo e a avaliação de conformidade, abordando o uso de módulos nativos do Wazuh, como *Sysmon*, *File Integrity Monitoring (FIM)*, *Rootcheck*, *CDB list*, *Vulnerability Detector* e *CIS-CAT*. Todas as análises foram conduzidas com base em boas práticas de cibersegurança e no framework **MITRE ATT\&CK**.

## Ambiente Simulado

O ambiente de testes foi configurado de forma a representar uma infraestrutura corporativa típica com um servidor central Wazuh Manager e múltiplos agentes conectados. A arquitetura é composta pelos seguintes componentes:

    
- **Servidor Wazuh (Ubuntu 22.04)** – Gerenciamento central, API e dashboard Kibana.
    
- **Agente Windows 10** – Utilizado para captura de eventos do Sysmon e FIM.
    
- **Agente Linux (Ubuntu 20.04)** – Utilizado para testes de Rootcheck, CDB list e vulnerabilidades.
    
- **Integrações externas** – API do VirusTotal e webhook para automações de resposta.

O ambiente foi configurado em uma rede isolada (Host-Only) com o objetivo de simular ataques controlados, coleta de logs e resposta automatizada sem riscos ao ambiente real.

## Parte 1 – Entregas por Competência Principal

## Entrega 1: Configuração e Correlação de Mecanismos de Detecção

Nesta etapa, o analista configurou e validou os sensores de detecção disponíveis no Wazuh, incluindo:

    
- **Sysmon** – para captura de eventos de criação de processos e modificações de registro no agente Windows.
    
- **FIM (File Integrity Monitoring)** – para monitoramento de alterações em diretórios críticos do sistema Linux, como /etc/ e /usr/bin.
    
- **Rootcheck** – para verificação de indícios de rootkits e binários suspeitos.
    
- **CDB list** – para criação de listas customizadas de IPs e domínios bloqueados.

Durante a simulação, foram executadas atividades maliciosas controladas, incluindo:

    
- Execução de um script PowerShell para persistência;
    
- Escaneamento de rede via Nmap (nmap -p 22,80,443 192.168.0.0/24);
    
- Criação e exclusão não autorizada de arquivos sensíveis.

O Wazuh correlacionou múltiplos eventos, identificando o padrão “*network reconnaissance followed by remote execution*”. A análise indicou uma cadeia de ataque similar à técnica **T1046 – Network Service Scanning** e **T1059 – Command and Scripting Interpreter** do MITRE ATT\&CK.

Como melhoria, foram ajustados os limiares de ruído em regras relacionadas à varredura e configuradas exceções no FIM para diretórios temporários, garantindo maior precisão na detecção.

**Referências de vulnerabilidades associadas:**  
CVE-2023-23397 (Microsoft Outlook privilege escalation), CVE-2021-44228 (Log4Shell exploitation attempt detectado em logs).

## Entrega 2: Automação de Operações com Integração via API

Nesta etapa, foi desenvolvido um fluxo automatizado de resposta baseado em alertas recebidos do Wazuh.  
A automação foi implementada utilizando Python e a API RESTful do Wazuh, integrando-se à API do **VirusTotal** para enriquecimento de indicadores de comprometimento (IOCs).

lstlisting[language=Python, caption=Exemplo de integração automática de resposta]
import requests, json

alert = get_last_alert()
hash = alert['malware_hash']

response = requests.get(f"https://www.virustotal.com/api/v3/files/hash",
                        headers="x-apikey": "API_KEY")
result = response.json()

if result['data']['attributes']['last_analysis_stats']['malicious'] > 3:
    requests.post("https://wazuh/api/manager/files/quarantine",
                  json="agent_id": alert['agent_id'], "file": alert['file'])
lstlisting

O fluxo identificou arquivos suspeitos, validou reputação externa e executou respostas automáticas via API, incluindo:

    
- Execução de scripts de isolamento;
    
- Inserção de notas automáticas no dashboard;
    
- Envio de notificações ao time SOC via webhook.

**Resultados:** o tempo médio de resposta foi reduzido de 8 minutos para menos de 1 minuto por evento.  
**CVE relacionada:** CVE-2022-30190 (Follina), detectada em amostra testada via hash analisado.

## Entrega 3: Estratégia Proativa de Detecção e Resposta

O analista simulou um ataque avançado envolvendo persistência com cron, uso de binários legítimos para execução remota e movimentação lateral via SSH.

As detecções ocorreram nos seguintes módulos:

    
- **FIM:** Detecção de modificação não autorizada no arquivo /etc/crontab;
    
- **Osquery:** Identificação de processos anômalos e conexões SSH persistentes;
    
- **Sysmon:** Execução de binário legítimo com parâmetros suspeitos (rundll32.exe).

As táticas e técnicas mapeadas incluíram:

    
- T1053 – Scheduled Task/Job (Persistence);
    
- T1021 – Remote Services (Lateral Movement);
    
- T1218 – Signed Binary Proxy Execution (Defense Evasion).

**Resposta aplicada:**  
O agente comprometido foi isolado automaticamente e as chaves SSH comprometidas foram revogadas.  
A análise posterior confirmou atividade compatível com o malware “*CronRat*”.

## Parte 2 – Entregas por Subcompetências

## Entrega 4: Correlação com MITRE ATT\&CK e Mapeamento Tático

Foram correlacionados 10 alertas críticos do Wazuh com a matriz MITRE ATT\&CK. A seguir, um trecho do mapeamento tático:

center
tabular|l|l|l|
\hline
**Alerta Wazuh** & **Técnica MITRE** & **Tática**

\hline
Escaneamento de rede & T1046 & Discovery 

Execução PowerShell & T1059 & Execution 

Persistência via cron & T1053 & Persistence 

Modificação de registro & T1112 & Defense Evasion 

Transferência via SCP & T1021 & Lateral Movement 

\hline
tabular
center

A correlação reforçou a importância da visibilidade cruzada entre agentes e permitiu priorizar respostas baseadas em impacto e estágio da cadeia de ataque.

## Entrega 5: Detecção de Vulnerabilidades com o Módulo Vulnerability Detector

O módulo de vulnerabilidades foi habilitado e configurado com base nas feeds de vulnerabilidade da Canonical e Microsoft.  
Durante a varredura, foram detectadas as seguintes CVEs:

    
- CVE-2024-3094 – Falha crítica no pacote xz-utils (backdoor);
    
- CVE-2022-0847 – “Dirty Pipe” no kernel Linux;
    
- CVE-2023-23397 – Escalação de privilégios no Outlook.

Para cada vulnerabilidade, foi realizada a classificação de criticidade e proposta uma estratégia de mitigação, incluindo:

    
- **Correção imediata** para falhas críticas (patch e reboot);
    
- **Isolamento temporário** de hosts afetados;
    
- **Compensação** com firewall e controles adicionais para vulnerabilidades sem correção disponível.

## Entrega 6: Monitoramento Contínuo e Conformidade

O analista avaliou os módulos CIS-CAT, Rootcheck, Syscheck e Vulnerability Detector.  
Foram identificadas lacunas de monitoramento em agentes com sensores desativados e alertas recorrentes não tratados, como:

    
- Falhas de permissão em diretórios críticos;
    
- Políticas CIS desatualizadas;
    
- Regras de Rootcheck desabilitadas por erro de permissão.

Como resultado, foi proposta uma rotina de verificação semanal automatizada, além da integração de relatórios CIS-CAT com o painel Kibana para auditorias contínuas.

## Entrega 7: Interpretação de Relatórios de Conformidade

Relatórios de conformidade foram analisados com foco em portas abertas, serviços desnecessários e políticas de senha.  
Os principais achados incluem:

    
- Porta 22 exposta a todos os IPs – risco de brute force (**CVE-2020-14145**);
    
- Política de senha fraca – ausência de *password aging*;
    
- Serviço telnet habilitado em servidor legado.

As correções priorizadas envolveram:

    
- Restrição de acesso SSH a IPs específicos;
    
- Implementação de política PAM para senhas complexas;
    
- Desativação imediata do Telnet.

## Conclusão Técnica

A análise conduzida demonstrou a eficácia do Wazuh como plataforma de detecção, automação e resposta a incidentes.  
A integração com fontes externas, o mapeamento MITRE ATT\&CK e a análise de vulnerabilidades proporcionaram uma visão abrangente da postura de segurança do ambiente.

Com base nas simulações e nas respostas aplicadas, observou-se redução significativa no tempo de resposta e aumento na precisão da detecção, demonstrando a importância de processos bem definidos de automação no contexto de um SOC moderno.

**Palavras-chave:** Wazuh, SOC, MITRE ATT\&CK, Vulnerability Detector, FIM, Sysmon, Rootcheck, CDB list, Cibersegurança.

## Link para o Vídeo

https://drive.google.com/file/d/1Cy1SSj5cz4FJ_vHf_eJ2RHVrV9SmaJz8/view?usp=drive_linkLINK

## Referências

    
- MITRE ATT\&CK Framework – <https://attack.mitre.org>
    
- CVE-2024-3094 – Backdoor no XZ Utils.
    
- CVE-2022-0847 – Dirty Pipe Vulnerability.
    
- CVE-2023-23397 – Outlook Privilege Escalation.
    
- CVE-2022-30190 – Follina Remote Code Execution.
    
- CVE-2021-44228 – Log4Shell.
    
- Wazuh Documentation – <https://documentation.wazuh.com>

## Conexões com a trilha de investigação de alertas

- [[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/06 - Detecção e resposta/Módulo I/Overview of SIEM technology|Conceitos SIEM]]
- [[16 - Engenharia de detecção e threat hunting/Telemetria e logs/Log Analysis|Logs e telemetria]]
