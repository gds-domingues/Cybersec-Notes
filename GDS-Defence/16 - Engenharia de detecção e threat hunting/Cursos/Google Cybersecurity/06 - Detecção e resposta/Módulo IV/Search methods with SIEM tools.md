---
tipo: curso
notion_id: 1c3b843c69aa8113bacdd49bb029e27c
fonte_url: https://app.notion.com/p/1c3b843c69aa8113bacdd49bb029e27c
titulo_original: Search methods with SIEM tools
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
- Revisar exemplos de SPL e UDM e indicar diferenças de sintaxe entre versões das ferramentas.
estado_pendencia: em_revisao
areas_de_origem:
- 15 - Blue Team e operações de segurança
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 06 - Detecção e resposta · Módulo IV
areas_relacionadas:
- area/blue-team-e-operacoes-de-seguranca
---
# Search methods with SIEM tools

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#06 - Detecção e resposta · Módulo IV|Google Cybersecurity Certificate]]  ·  [[15 - Blue Team e operações de segurança/Mapa - Blue Team e operações de segurança|Blue Team e operações de segurança]]

### Ferramentas e Técnicas de Pesquisa em SIEM

Até agora, você aprendeu como usar ferramentas de gerenciamento de informações e eventos de segurança (SIEM) para procurar eventos de segurança, como tentativas de login fracassadas. Lembre-se de que o SIEM é uma aplicação que coleta e analisa dados de logs para monitorar atividades críticas em uma organização. Nesta leitura, você examinará como ferramentas SIEM como Splunk e Chronicle usam diferentes métodos de pesquisa para encontrar, filtrar e transformar resultados de pesquisa.

Nem todas as organizações usam a mesma ferramenta SIEM para centralizar seus dados de segurança. Como analista de segurança, você precisará estar pronto para aprender a usar diferentes ferramentas SIEM. É importante entender os diferentes tipos de pesquisas que você pode realizar usando ferramentas SIEM para encontrar dados relevantes que apoiem suas investigações de segurança.

### Pesquisas no Splunk

Como você aprendeu, o Splunk possui sua própria linguagem de consulta chamada Linguagem de Processamento de Pesquisa (SPL). A SPL é usada para buscar e recuperar eventos de índices no aplicativo de Pesquisa e Relatórios do Splunk. Uma busca em SPL pode conter diversos comandos e argumentos. Por exemplo, você pode usar comandos para transformar seus resultados em formato de gráfico ou filtrar resultados para obter informações específicas.

<b>Exemplo de pesquisa básica em SPL:</b> <code>index=main fail</code>

- <b>index=main:</b> Início do comando de pesquisa que indica ao Splunk para recuperar eventos de um índice chamado "main".
- <b>fail:</b> Termo de pesquisa que instrui o Splunk a retornar qualquer evento que contenha o termo "fail".

<b>Pipes:</b> SPL usa o caractere pipe <code>|</code> para separar comandos individuais na pesquisa e encadear comandos. Por exemplo:

<code>index=main fail | chart count by host</code>

- <b>chart count by host:</b> Comando que instrui o Splunk a transformar os resultados criando um gráfico de acordo com a contagem de eventos por host.

<b>Wildcard:</b> Um caractere especial, geralmente representado por <code>*</code>, que pode ser substituído por outros caracteres para expandir os resultados da pesquisa. Por exemplo:

<code>index=main fail*</code>

Aqui, <code>fail*</code> procura todos os finais possíveis contendo "fail", como “failed” ou “failure”.

<b>Dica:</b> Use aspas duplas para especificar uma pesquisa exata. Por exemplo, <code>"login failure"</code> procura eventos que contenham exatamente essa frase.

### Pesquisas no Chronicle

No Chronicle, você pode procurar eventos usando o campo de Pesquisa. Também pode aplicar filtros com o Procedural Filtering para refinar os resultados. Existem dois tipos de pesquisa no Chronicle: <b>Pesquisa no Modelo de Dados Unificado (UDM)</b> e <b>Pesquisa em Log Bruto</b>.

### Pesquisa no Modelo de Dados Unificado (UDM)

A UDM é o tipo de pesquisa padrão no Chronicle, recuperando resultados de dados normalizados e estruturados no modelo UDM, o que torna a busca mais rápida. A pesquisa UDM contém campos como:

- <b>Entidades:</b> Informações sobre o dispositivo, usuário ou processo envolvido.
- <b>Metadados do evento:</b> Descrição básica de um evento, incluindo tipo, timestamps e mais.
- <b>Metadados de rede:</b> Informações sobre eventos e detalhes do protocolo de rede.
- <b>Resultados de segurança:</b> Exemplo de resultado de segurança: "vírus detectado e em quarentena".

<b>Exemplo de pesquisa UDM:</b> <code>metadata.event_type = "USER_LOGIN"</code>

Aqui, <code>metadata.event_type = "USER_LOGIN"</code> busca eventos relacionados a logins de usuários.

### Pesquisa em Log Bruto

Se a pesquisa em dados normalizados não encontrar o que você procura, a <b>Pesquisa em Log Bruto</b> busca nos logs brutos e não processados, mas demora mais tempo. Você pode especificar informações como nomes de usuários, arquivos, hashes, entre outros.

<b>Dica:</b> A Pesquisa em Log Bruto suporta expressões regulares, ajudando a refinar a busca para padrões específicos.

### Conclusões Principais

Ferramentas SIEM como Splunk e Chronicle possuem métodos próprios para pesquisar e recuperar dados de eventos. Como analista de segurança, entender como aproveitar essas ferramentas permitirá encontrar rapidamente as informações necessárias para detectar ameaças e responder a incidentes de segurança.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa8113bacdd49bb029e27c)

## Conexões com a trilha de investigação de alertas

- [[16 - Engenharia de detecção e threat hunting/Telemetria e logs/Log Analysis|Analisar registros]]
