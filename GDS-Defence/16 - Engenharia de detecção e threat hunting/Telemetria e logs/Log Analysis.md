---
tipo: projeto
notion_id: 1c3b843c69aa81cb809fd3b38b333a50
fonte_url: https://app.notion.com/p/1c3b843c69aa81cb809fd3b38b333a50
titulo_original: Log Analysis
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
tags_originais:
- Python tool
ultima_edicao_origem: '2025-03-27T17:38:26.283Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/projeto
- github/revisado
- github/codigo
- origem/github
- github/repositorio
- tema/triagem
- github/em-colecao
- origem/gds-defence
- tema/telemetria-e-logs
- tecnologia/python
- tema/telemetria
estado_importacao: integral
trilha: investigacao-de-alertas
cobertura_conteudo: parcial
responsavel: gds_area_16
revisao_tecnica: pendente
revisado_em: null
pendencias:
- Substituir ou documentar como esquemáticas as funções parse_system_log_entry, parse_web_server_log_entry e analyze_logs; completar variáveis e fluxo da análise e remover o literal 'pythonCopy code'.
estado_pendencia: aberta
github_id: '756368342'
github_repositorio: Log-Analyzer
github_conta: gds-domingues
github_url: https://github.com/gds-domingues/Log-Analyzer
github_fork: false
github_visibilidade: publico
github_branch: main
github_commit: 22dc4c5167356447bb8c7825c09624fa5deae4ec
github_data_commit: '2024-08-19'
github_consulta: '2026-12-13'
github_licenca: MIT
github_linguagem: Python
github_vinculo: versao_distinta
github_tema: Detecção
github_recuperado: false
github_colecoes:
- Cybersec-Tools
- Cybersec-Notes
aliases:
- Log-Analyzer
codigo_github_projeto: Log-Analyzer
codigo_github_arquivos:
- log-analyzer.py
codigo_github_estado: integral
codigo_github_revisao: 22dc4c5167356447bb8c7825c09624fa5deae4ec
codigo_github_data: '2026-12-13'
github_codigo: importado
github_verificado_em: '2026-12-13'
github_associacao_revisada: true
---
# Log Analysis

<!-- github-gds -->
## Projeto no GitHub

O repositório trata da leitura de registros de sistemas e serviços web para identificar anomalias, como falhas de login. Esta nota também participa da trilha de investigação de alertas.

[gds-domingues/Log-Analyzer](https://github.com/gds-domingues/Log-Analyzer) · [Documentação da revisão](https://github.com/gds-domingues/Log-Analyzer/blob/22dc4c5167356447bb8c7825c09624fa5deae4ec/README.md) · [Revisão 22dc4c51](https://github.com/gds-domingues/Log-Analyzer/commit/22dc4c5167356447bb8c7825c09624fa5deae4ec)

Ramo **main** · Commit de **19/08/2024** · Linguagem principal **Python** · Licença **MIT**.

**Revisão da associação em 13/12/2026** · A versão do GitHub contém as três funções da análise. Os oito fragmentos anteriores servem de material didático. O roteiro parcial do Notion mantém a pendência de revisão técnica. [[90 - Manutenção/Sincronização GitHub e Obsidian|Ver critérios da comparação]].

Também aparece em [[00 - Início e mapas/Projetos/Ferramentas de Cibersegurança|Cybersec-Tools]] em `Log-Analyzer` e [[00 - Início e mapas/Projetos/Notas da Faculdade de Segurança da Informação|Cybersec-Notes]] em `Projetos/Log-Analyzer`. A comparação entre coleções considera os identificadores dos arquivos de código na data da consulta.

### Prática sugerida

Use os horários fictícios do caso da VPN. Conte os eventos que pertencem à janela, identifique os registros vinculados à mesma sessão e separe fato de hipótese.

**Entrega** · Uma linha do tempo com o intervalo usado, os identificadores correlacionados e uma decisão justificada de encaminhamento.

### Conexões para estudar

- **Leitura** · [[16 - Engenharia de detecção e threat hunting/Exercícios práticos/Caso prático - Falhas de login e acesso bem-sucedido|Caso prático - Falhas de login e acesso bem-sucedido]]
- **Complemento** · [[15 - Blue Team e operações de segurança/Trabalhos acadêmicos/Projeto de bloco - Blue Team/TP5 - Do alerta ao encerramento de um caso|Do alerta ao encerramento de um caso]]
- **Projetos relacionados** · [[16 - Engenharia de detecção e threat hunting/Detecção e hunting/SSH Honeypot|GDS-Honeypot]] · [[16 - Engenharia de detecção e threat hunting/Projetos/File Integrity Monitor|File_Integrity_Verifier]]
- **Simulação fictícia** · [Dois segundos fora da janela](https://gds-defence-labs.booships.chatgpt.site/#lab/vpn)

[[00 - Início e mapas/Projetos|Índice de projetos]] · [[00 - Início e mapas/Projetos do GitHub.base|Base do GitHub]] · [[16 - Engenharia de detecção e threat hunting/Mapa - Engenharia de detecção e threat hunting|Mapa da área]] · [[16 - Engenharia de detecção e threat hunting/Telemetria e logs/Mapa mental - Telemetria e logs|Mapa da pasta]]
<!-- fim-github-gds -->

<!-- gds-git:fontes -->
## Código do GitHub

### log-analyzer.py

[`log-analyzer.py`](https://github.com/gds-domingues/Log-Analyzer/blob/22dc4c5167356447bb8c7825c09624fa5deae4ec/log-analyzer.py) · `44db5bc58615`

```python
import re
import datetime
import numpy as np
from scipy.stats import zscore

# Sample system log data
system_log_entries = [
    '[2024-02-12 10:25:12] [ERROR] Failed login attempt for user "john".',
    '[2024-02-12 10:28:20] [ERROR] Failed login attempt for user "admin".',
    '[2024-02-12 10:30:45] [INFO] User "admin" logged in successfully.',
    '[2024-02-12 10:35:55] [ERROR] Failed login attempt for user "root".',
]

# Sample web server log data
web_server_log_entries = [
    '192.168.1.100 - - [12/Feb/2024:10:25:12 +0000] "GET /index.html HTTP/1.1" 200 5420',
    '192.168.1.101 - - [12/Feb/2024:10:28:20 +0000] "POST /login.php HTTP/1.1" 404 124',
    '192.168.1.102 - - [12/Feb/2024:10:30:45 +0000] "GET /index.html HTTP/1.1" 200 5420',
    '192.168.1.103 - - [12/Feb/2024:10:35:55 +0000] "GET /admin.php HTTP/1.1" 403 342',
]

# Regular expression patterns for parsing log entries
system_log_pattern = r'\[(.*?)\] \[(.*?)\] (.*)'
web_server_log_pattern = r'^(\S+) (\S+) (\S+) \[([\w:/]+\s[+\-]\d{4})\] "(.*) (\S+) (\S+)" (\d{3}) (\d+)$'

def parse_system_log_entry(log_entry):
    """
    Parse a system log entry into its components: timestamp, log level, and message.
    """
    match = re.match(system_log_pattern, log_entry)
    if match:
        timestamp_str, log_level, message = match.groups()
        timestamp = datetime.datetime.strptime(timestamp_str, '%Y-%m-%d %H:%M:%S')
        return timestamp, log_level, message
    else:
        return None

def parse_web_server_log_entry(log_entry):
    """
    Parse a web server log entry into its components: IP address, timestamp, request method, status code, etc.
    """
    match = re.match(web_server_log_pattern, log_entry)
    if match:
        ip_address, _, _, timestamp_str, _, _, _, status_code, _ = match.groups()
        timestamp = datetime.datetime.strptime(timestamp_str, '%d/%b/%Y:%H:%M:%S %z')
        return ip_address, timestamp, status_code
    else:
        return None

def analyze_logs(system_logs, web_server_logs):
    """
    Analyze system logs and web server logs to detect security incidents or anomalies.
    """
    security_incidents = []

    # Failed login attempt analysis
    for log_entry in system_logs:
        timestamp, log_level, message = parse_system_log_entry(log_entry)
        if log_level == 'ERROR' and 'failed login' in message.lower():
            security_incidents.append((timestamp, 'Failed login attempt', message))

    # Unusual status code analysis
    for log_entry in web_server_logs:
        ip_address, timestamp, status_code = parse_web_server_log_entry(log_entry)
        if status_code in ['404', '403']:
            security_incidents.append((timestamp, 'Unusual status code', f'IP: {ip_address}, Status code: {status_code}'))

    # Outlier detection based on request count per IP address
    ip_addresses = [parse_web_server_log_entry(entry)[0] for entry in web_server_logs]
    unique_ip_addresses, request_counts = np.unique(ip_addresses, return_counts=True)
    z_scores = zscore(request_counts)
    outlier_indices = np.where(np.abs(z_scores) > 2)[0]  # Threshold Z-score of 2 for outliers
    for idx in outlier_indices:
        security_incidents.append((datetime.datetime.now(), 'Outlier IP Activity', f'IP: {unique_ip_addresses[idx]}, Requests: {request_counts[idx]}'))

    # Behavioral analysis (placeholder - needs more sophisticated implementation)
    # Here, we could analyze patterns of activity over time and detect deviations from normal behavior

    return security_incidents

# Analyze logs
security_incidents = analyze_logs(system_log_entries, web_server_log_entries)

# Print detected security incidents
print("Detected Security Incidents:")
for incident in security_incidents:
    print("Timestamp:", incident[0])
    print("Type:", incident[1])
    print("Message:", incident[2])
    print()
```

^gh-6ad67423635582

### Material anterior da nota
<!-- fim-gds-git:fontes -->


### <b>Importing Necessary Libraries</b>

```py
import re
import datetime
import numpy as np
from scipy.stats import zscore
```

- This section imports required libraries:
  - <b><code>re</code></b>: Regular expression library for parsing log entries.
  - <b><code>datetime</code></b>: Library for handling dates and times.
  - <b><code>numpy</code></b>: Library for numerical computing.
  - <b><code>scipy.stats</code></b>: Library for statistical functions, including <b><code>zscore</code></b> for calculating Z-scores.

### <b>Sample Log Data</b>

```py
# Sample system log data
system_log_entries = [
    '[2024-02-12 10:25:12] [ERROR] Failed login attempt for user "john".',
    '[2024-02-12 10:28:20] [ERROR] Failed login attempt for user "admin".',
    '[2024-02-12 10:30:45] [INFO] User "admin" logged in successfully.',
    '[2024-02-12 10:35:55] [ERROR] Failed login attempt for user "root".',
]

# Sample web server log data
web_server_log_entries = [
    '192.168.1.100 - - [12/Feb/2024:10:25:12 +0000] "GET /index.html HTTP/1.1" 200 5420',
    '192.168.1.101 - - [12/Feb/2024:10:28:20 +0000] "POST /login.php HTTP/1.1" 404 124',
    '192.168.1.102 - - [12/Feb/2024:10:30:45 +0000] "GET /index.html HTTP/1.1" 200 5420',
    '192.168.1.103 - - [12/Feb/2024:10:35:55 +0000] "GET /admin.php HTTP/1.1" 403 342',
]
```

- This section defines sample log entries for system logs and web server logs for demonstration purposes.

### <b>Regular Expression Patterns</b>

```py
# Regular expression patterns for parsing log entries
system_log_pattern = r'\[(.*?)\] \[(.*?)\] (.*)'
web_server_log_pattern = r'^(\S+) (\S+) (\S+) \[([\w:/]+\s[+\-]\d{4})\] "(.*) (\S+) (\S+)" (\d{3}) (\d+)$'
```

- These regular expression patterns define the structure of log entries for system logs and web server logs. They are used to extract relevant information from log entries.

### <b>Parsing Functions</b>

```py
def parse_system_log_entry(log_entry):
    """
    Parse a system log entry into its components: timestamp, log level, and message.
    """
    # Code for parsing system log entries
```

- This function <b><code>parse_system_log_entry</code></b> parses a system log entry into its components: timestamp, log level, and message.

```py
def parse_web_server_log_entry(log_entry):
    """
    Parse a web server log entry into its components: IP address, timestamp, request method, status code, etc.
    """
    # Code for parsing web server log entries
```

- This function <b><code>parse_web_server_log_entry</code></b> parses a web server log entry into its components: IP address, timestamp, request method, status code, etc.

### <b>Analysis Function</b>

```py
def analyze_logs(system_logs, web_server_logs):
    """
    Analyze system logs and web server logs to detect security incidents or anomalies.
    """
    # Code for analyzing logs and detecting security incidents/anomalies
```

- This function <b><code>analyze_logs</code></b> analyzes system logs and web server logs to detect security incidents or anomalies.

### <b>Outlier Detection</b>

```py
    # Outlier detection based on request count per IP address
    ip_addresses = [parse_web_server_log_entry(entry)[0] for entry in web_server_logs]
    unique_ip_addresses, request_counts = np.unique(ip_addresses, return_counts=True)
    z_scores = zscore(request_counts)
    outlier_indices = np.where(np.abs(z_scores) > 2)[0]  # Threshold Z-score of 2 for outliers
    for idx in outlier_indices:
        security_incidents.append((datetime.datetime.now(), 'Outlier IP Activity', f'IP: {unique_ip_addresses[idx]}, Requests: {request_counts[idx]}'))
```

- This section calculates the Z-scores for the request counts per IP address in the web server logs and flags entries with Z-scores above a certain threshold as outliers.

### <b>Security Incidents</b>

```py
pythonCopy code
# Print detected security incidents
print("Detected Security Incidents:")
for incident in security_incidents:
    print("Timestamp:", incident[0])
    print("Type:", incident[1])
    print("Message:", incident[2])
    print()
```

- This section prints the detected security incidents.

## Propriedades no Notion

- **Tags** — ["Python tool"]

Área: [[Mapa - Engenharia de detecção e threat hunting]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa81cb809fd3b38b333a50)

## Conexões com a trilha de investigação de alertas

- [[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/06 - Detecção e resposta/Módulo I/Overview of SIEM technology|Contexto SIEM]]
- [[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/06 - Detecção e resposta/Módulo III/Indicators of compromise|Correlacionar indicadores]]
