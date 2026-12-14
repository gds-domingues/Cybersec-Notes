---
tipo: curso
notion_id: 1c3b843c69aa81899ddeed37f53b962f
fonte_url: https://app.notion.com/p/1c3b843c69aa81899ddeed37f53b962f
titulo_original: Best practices for log collection and management
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- 'Sound the Alarm: Detection and Response VI'
- Module IV
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.917Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/resposta-a-incidentes
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_16
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 22 - Governança, riscos e conformidade
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 06 - Detecção e resposta · Módulo IV
areas_relacionadas:
- area/governanca-riscos-e-conformidade
---
# Log collection and management

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#06 - Detecção e resposta · Módulo IV|Google Cybersecurity Certificate]]  ·  [[22 - Governança, riscos e conformidade/Mapa - Governança, riscos e conformidade|Governança, riscos e conformidade]]

### Visão Geral de Gerenciamento, Armazenamento e Proteção de Logs

O gerenciamento e a proteção eficazes de logs são essenciais nas operações de segurança para rastrear, identificar e resolver incidentes. Logs são registros de eventos que ocorrem nos sistemas de uma organização e podem fornecer insights que vão além da solução de problemas. As equipes de segurança geralmente acessam esses logs por meio de ferramentas SIEM para armazenamento centralizado e análise, permitindo uma visão abrangente da atividade de rede e sistemas.

### Tipos de Logs

As organizações utilizam vários tipos de logs para obter diferentes insights:

- <b>Logs de Rede</b>: Gerados por dispositivos como firewalls e roteadores.
- <b>Logs de Sistema</b>: Produzidos por sistemas operacionais, como Windows ou Linux.
- <b>Logs de Aplicação</b>: Criados por aplicações, detalhando eventos dentro dos aplicativos.
- <b>Logs de Segurança</b>: Capturam eventos relacionados à segurança de dispositivos como IDS ou software antivírus.
- <b>Logs de Autenticação</b>: Documentam tentativas de login e eventos de controle de acesso.

### Detalhes Importantes nos Logs

Os logs geralmente contêm data, hora, local, ação e o ator envolvido em um evento. Logs com detalhamento verboso fornecem informações adicionais, mas podem aumentar o volume de dados e a complexidade.

### Elementos Essenciais do Gerenciamento de Logs

<b>Escolhendo o que Registrar</b>: As organizações precisam priorizar quais logs coletar com base na relevância para eventos de segurança. Evitar detalhes desnecessários pode reduzir requisitos de armazenamento e melhorar a eficiência, ao mesmo tempo em que minimiza o manuseio de dados pessoais (PII), que podem estar sujeitos a regulamentações.

<b>Evitando o Excesso de Registro</b>: Embora registrar extensivamente pareça benéfico, frequentemente leva a custos excessivos de armazenamento, problemas de desempenho e dificuldade em localizar informações críticas. É importante encontrar um equilíbrio para evitar sobrecarregar a infraestrutura de logs e retardar a análise de incidentes.

<b>Retenção de Logs</b>: Diferentes setores possuem requisitos regulatórios para a retenção de logs, como:

- <b>Setor Público</b>: Conformidade com FISMA.
- <b>Saúde</b>: Requisitos do HIPAA.
- <b>Serviços Financeiros</b>: PCI DSS, GLBA e SOX.

### Proteção dos Logs

Os logs precisam ser protegidos para manter sua integridade. Centralizar logs em um servidor dedicado ajuda a evitar manipulações, pois essa configuração cria uma barreira entre os invasores e os dados de log, dificultando o acesso não autorizado.

### Principais Conclusões

O gerenciamento adequado de logs envolve a coleta cuidadosa, o armazenamento e a proteção dos logs, permitindo que as organizações usem os logs com eficiência nas investigações de incidentes, otimizando recursos ao mesmo tempo.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81899ddeed37f53b962f)
