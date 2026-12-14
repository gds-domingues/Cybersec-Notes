---
tipo: curso
notion_id: 1c3b843c69aa8163af8dc088fb15904e
fonte_url: https://app.notion.com/p/1c3b843c69aa8163af8dc088fb15904e
titulo_original: Overview of SIEM technology
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- 'Sound the Alarm: Detection and Response VI'
- Module I
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:00.845Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- tema/telemetria
- tema/operacoes-de-soc
- tecnologia/siem
- estudo/aula
estado_importacao: integral
trilha: investigacao-de-alertas
cobertura_conteudo: completa
responsavel: gds_area_16
revisao_tecnica: pendente
revisado_em: null
pendencias:
- Revisar precisão técnica e manter os exemplos de coleta e correlação atualizados.
estado_pendencia: em_revisao
areas_de_origem:
- 15 - Blue Team e operações de segurança
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 06 - Detecção e resposta · Módulo I
areas_relacionadas:
- area/blue-team-e-operacoes-de-seguranca
---
# Overview of SIEM technology

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#06 - Detecção e resposta · Módulo I|Google Cybersecurity Certificate]]  ·  [[15 - Blue Team e operações de segurança/Mapa - Blue Team e operações de segurança|Blue Team e operações de segurança]]

<b>SIEM (Security Information and Event Management): Processo e Vantagens</b>

### Vantagens das Ferramentas SIEM

As ferramentas de SIEM coletam e gerenciam dados relevantes para segurança, proporcionando uma visão detalhada sobre as atividades em uma rede. Suas vantagens incluem:

- <b>Acesso a dados de eventos</b>: Fornecem acesso a dados de atividades em tempo real e logs históricos de uma ampla variedade de dispositivos e sistemas.
- <b>Monitoramento, detecção e alertas</b>: Monitoram continuamente redes e sistemas e aplicam regras para identificar atividades suspeitas, gerando alertas quando uma ameaça é detectada.
- <b>Armazenamento de logs</b>: Atuam como sistema de retenção de dados, possibilitando a análise de dados históricos conforme a necessidade organizacional.

### Processo SIEM

O processo de SIEM é composto por três etapas principais:

1. <b>Coleta e agregação de dados</b>
2. <b>Normalização dos dados</b>
3. <b>Análise dos dados</b>

Essas etapas permitem que as organizações coletem, organizem e analisem dados de eventos de segurança de diferentes fontes para identificar e mitigar ameaças.

### Coleta e Agregação de Dados

A primeira etapa envolve a coleta de dados de diversas fontes (como firewalls, servidores e roteadores), que são então agregados em um local centralizado no SIEM, eliminando a necessidade de revisão manual de cada fonte de dados. Durante a coleta, os dados podem passar pelo <b>parsing</b>, que organiza os campos de dados e seus valores para fácil interpretação. Por exemplo, o log:

```sql
sql
Copy code
April 3 11:01:21 server sshd[1088]: Failed password for user nuhara from 218.124.14.105 port 5023

```

pode ser interpretado em um formato mais claro:

- <b>host</b> = server
- <b>processo</b> = sshd
- <b>usuário de origem</b> = nuhara
- <b>IP de origem</b> = 218.124.14.105
- <b>porta de origem</b> = 5023

### Normalização de Dados

Cada fonte de dados tem formatos distintos. A normalização transforma esses dados em um formato único e estruturado, facilitando a busca e análise dentro do SIEM. Esse processo converte dados brutos em um padrão comum, permitindo uma interpretação uniforme.

### Análise de Dados

Após a coleta e normalização, o SIEM utiliza lógica de detecção (como regras e condições) para analisar os dados. Caso alguma atividade corresponda a uma regra, alertas são enviados às equipes de segurança. Parte da análise inclui <b>correlação</b>, que compara múltiplos eventos de log para identificar padrões comuns que podem indicar ameaças de segurança.

### Ferramentas SIEM Comuns

Algumas ferramentas populares de SIEM incluem:

- <b>AlienVault® OSSIM™</b>
- <b>Chronicle</b>
- <b>Elastic</b>
- <b>Exabeam</b>
- <b>IBM QRadar®</b>
- <b>LogRhythm</b>
- <b>Splunk</b>

### Principais Conclusões

As ferramentas de SIEM ajudam equipes de segurança a analisar grandes volumes de dados e criar insights significativos. Compreender o funcionamento e o processo das ferramentas de SIEM permite que analistas de segurança identifiquem ameaças e contribuam na resposta a incidentes de forma eficaz, melhorando a postura de segurança e protegendo ativos valiosos contra ameaças.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa8163af8dc088fb15904e)

## Conexões com a trilha de investigação de alertas

- [[15 - Blue Team e operações de segurança/Trabalhos acadêmicos/Gestão de vulnerabilidades com HIDS e SIEM/TP2 - Classificação de alertas com Wazuh e Shuffle|Exercício de triagem]]
- [[15 - Blue Team e operações de segurança/Trabalhos acadêmicos/Gestão de vulnerabilidades com HIDS e SIEM/AT - Planejamento de um SIEM|Exercício de planejamento]]
