---
tipo: curso
notion_id: 1c3b843c69aa81d5bceddf6111805bb9
fonte_url: https://app.notion.com/p/1c3b843c69aa81d5bceddf6111805bb9
titulo_original: Cybersecurity incident detection methods
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- 'Sound the Alarm: Detection and Response VI'
- Module III
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:00.832Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/resposta-a-incidentes
estado_importacao: integral
trilha: investigacao-de-alertas
cobertura_conteudo: completa
responsavel: gds_area_16
revisao_tecnica: pendente
revisado_em: null
pendencias:
- Revisar limitações de SIEM e atualizar exemplos de detecção e hunting.
estado_pendencia: em_revisao
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 06 - Detecção e resposta · Módulo III
---
# Cybersecurity incident detection methods

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#06 - Detecção e resposta · Módulo III|Google Cybersecurity Certificate]]

### Analistas de Segurança e Métodos de Detecção

Os analistas de segurança usam ferramentas de detecção para ajudar a descobrir ameaças, mas há métodos adicionais que também podem ser utilizados.

### Métodos de Detecção

Na Fase de Detecção e Análise do ciclo de resposta a incidentes, as equipes de segurança são notificadas sobre um possível incidente e trabalham para investigar e verificar o incidente coletando e analisando dados. A detecção refere-se à descoberta rápida de eventos de segurança, enquanto a análise envolve a investigação e validação dos alertas.

Por exemplo, um sistema de detecção de intrusão (IDS) pode detectar possíveis intrusões e enviar alertas para que os analistas investiguem atividades suspeitas. Ferramentas de gerenciamento de informações e eventos de segurança (SIEM) também ajudam a detectar, coletar e analisar dados de segurança. No entanto, as ferramentas de detecção têm limitações e podem falhar se não forem configuradas corretamente, deixando os sistemas vulneráveis a ataques.

### Caça a Ameaças

As ameaças evoluem e os atacantes aprimoram suas técnicas. A detecção humana, como a <b>caça a ameaças</b> (threat hunting), combina tecnologia com a análise humana para descobrir ameaças ocultas. A caça a ameaças é a busca proativa de ameaças em uma rede e é usada para identificar atividades maliciosas que não foram detectadas por ferramentas automáticas. Por exemplo, o malware sem arquivo (fileless malware), que se esconde na memória em vez de usar arquivos, pode ser identificado pela caça a ameaças.

> Nota: Especialistas em caça a ameaças, conhecidos como caçadores de ameaças (threat hunters), realizam pesquisas sobre novas ameaças e ataques e avaliam a probabilidade de uma organização ser vulnerável a ataques específicos.

### Inteligência de Ameaças

As organizações podem aprimorar suas capacidades de detecção ao se manterem atualizadas sobre o cenário de ameaças e entenderem a relação entre seu ambiente e os atacantes. A <b>inteligência de ameaças</b> fornece informações baseadas em evidências sobre ameaças existentes ou emergentes. A inteligência pode vir de fontes públicas ou privadas, incluindo:

- <b>Relatórios do setor</b>: Descrevem as táticas, técnicas e procedimentos (TTP) dos atacantes.
- <b>Alertas governamentais</b>: Fornecem detalhes sobre TTPs.
- <b>Feeds de dados de ameaças</b>: Oferecem listas de indicadores como IPs, domínios e hashes de arquivos, especialmente úteis contra ameaças avançadas persistentes (APTs).

Para gerenciar grandes volumes de inteligência de ameaças, organizações podem usar uma plataforma de inteligência de ameaças (TIP), que centraliza e analisa informações de diferentes fontes.

> Nota: Feeds de inteligência de ameaças são melhores para fornecer contexto a detecções e devem ser avaliados antes de serem aplicados.

### Decepção Cibernética

A <b>decepção cibernética</b> usa técnicas que enganam os invasores para melhorar a detecção e as estratégias de defesa. <b>Honeypots</b> são sistemas de defesa ativos que usam tecnologia de engano, como arquivos falsos para atrair intrusos. Por exemplo, um arquivo falso rotulado como "Informações de Cartão de Crédito de Clientes - 2022" pode alertar a equipe de segurança se for acessado por um invasor.

### Principais Conclusões

Diferentes métodos de detecção ajudam a identificar e localizar eventos de segurança. Para se protegerem contra ameaças em constante evolução, as organizações devem adotar uma variedade de métodos, ferramentas e tecnologias de detecção.

<b>Recursos Adicionais</b>

Para saber mais sobre caça a ameaças e inteligência de ameaças, consulte:

- O repositório do <b>The ThreatHunting Project</b> sobre caça a ameaças.
- Pesquisa do <b>Threat Analysis Group (TAG)</b> sobre hackers patrocinados pelo estado.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81d5bceddf6111805bb9)

## Conexões com a trilha de investigação de alertas

- [[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/06 - Detecção e resposta/Módulo IV/Search methods with SIEM tools|Investigar no SIEM]]
