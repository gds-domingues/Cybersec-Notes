---
tipo: curso
notion_id: 1c3b843c69aa81179fb0d40e5112c416
fonte_url: https://app.notion.com/p/1c3b843c69aa81179fb0d40e5112c416
titulo_original: Use SIEM tools to protect organizations
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- 'Play It Safe: Manage Security Risks II'
- Module III
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.925Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- tema/telemetria
- tema/operacoes-de-soc
- tecnologia/siem
- estudo/aula
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_16
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica e cotejar a unidade com a fonte original, atualizando versões de ferramentas, frameworks ou normas quando aplicável.
areas_de_origem:
- 15 - Blue Team e operações de segurança
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 02 - Gestão de riscos · Módulo III
areas_relacionadas:
- area/blue-team-e-operacoes-de-seguranca
---
# Use SIEM tools to protect organizations

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#02 - Gestão de riscos · Módulo III|Google Cybersecurity Certificate]]  ·  [[15 - Blue Team e operações de segurança/Mapa - Blue Team e operações de segurança|Blue Team e operações de segurança]]

Anteriormente, você foi apresentado às ferramentas de gerenciamento de informações e eventos de segurança (SIEM) e a alguns painéis SIEM. Você também aprendeu sobre diferentes ameaças, riscos e vulnerabilidades que uma organização pode enfrentar. Nesta leitura, você aprenderá mais sobre os dados dos painéis SIEM e como os profissionais de cibersegurança usam esses dados para identificar uma ameaça potencial, risco ou vulnerabilidade.

Splunk<br />O Splunk oferece diferentes opções de ferramentas SIEM: Splunk® Enterprise e Splunk® Cloud. Ambos permitem que você analise os dados de uma organização em painéis. Isso ajuda os profissionais de segurança a gerenciar a infraestrutura interna de uma organização, coletando, pesquisando, monitorando e analisando dados de log de várias fontes para obter uma visão completa das operações diárias de uma organização.

Revise os seguintes painéis do Splunk e seus propósitos:

Painel de postura de segurança<br />O painel de postura de segurança é projetado para centros de operações de segurança (SOCs). Ele exibe as últimas 24 horas de eventos de segurança notáveis de uma organização e tendências, permitindo que os profissionais de segurança determinem se a infraestrutura de segurança e as políticas estão funcionando conforme o planejado. Os analistas de segurança podem usar este painel para monitorar e investigar ameaças em tempo real, como atividade de rede suspeita originada de um endereço IP específico.

Painel de resumo executivo<br />O painel de resumo executivo analisa e monitora a saúde geral da organização ao longo do tempo. Isso ajuda as equipes de segurança a melhorar as medidas de segurança que reduzem o risco. Os analistas de segurança podem usar este painel para fornecer insights de alto nível às partes interessadas, como gerar um resumo de incidentes de segurança e tendências em um período específico.

Painel de revisão de incidentes<br />O painel de revisão de incidentes permite que os analistas identifiquem padrões suspeitos que podem ocorrer em caso de incidente. Ele ajuda a destacar itens de alto risco que precisam de revisão imediata por um analista. Este painel pode ser muito útil, pois fornece uma linha do tempo visual dos eventos que antecederam um incidente.

Painel de análise de risco<br />O painel de análise de risco ajuda os analistas a identificar o risco para cada objeto de risco (por exemplo, um usuário específico, um computador ou um endereço IP). Ele mostra as mudanças na atividade ou comportamento relacionado ao risco, como um usuário fazendo login fora do horário de trabalho normal ou tráfego de rede anormalmente alto de um computador específico. Um analista de segurança pode usar este painel para analisar o impacto potencial de vulnerabilidades em ativos críticos, o que ajuda os analistas a priorizar seus esforços de mitigação de risco.

Chronicle<br />O Chronicle é uma ferramenta SIEM nativa na nuvem da Google que mantém, analisa e pesquisa dados de log para identificar ameaças potenciais, riscos e vulnerabilidades de segurança. O Chronicle permite que você colete e analise dados de log de acordo com:

Um ativo específico

Um nome de domínio

Um usuário

Um endereço IP

O Chronicle fornece vários painéis que ajudam os analistas a monitorar os logs de uma organização, criar filtros e alertas e rastrear nomes de domínio suspeitos.

Revise os seguintes painéis do Chronicle e seus propósitos:

Painel de insights empresariais<br />O painel de insights empresariais destaca alertas recentes. Ele identifica nomes de domínio suspeitos nos logs, conhecidos como indicadores de comprometimento (IOCs). Cada resultado é rotulado com uma pontuação de confiança para indicar a probabilidade de uma ameaça. Ele também fornece um nível de gravidade que indica a importância de cada ameaça para a organização. Um analista de segurança pode usar este painel para monitorar tentativas de login ou acesso a dados relacionados a um ativo crítico, como um aplicativo ou sistema, de locais ou dispositivos incomuns.

Painel de ingestão de dados e saúde<br />O painel de ingestão de dados e saúde mostra o número de registros de eventos, fontes de logs e taxas de sucesso de dados processados no Chronicle. Um analista de segurança pode usar este painel para garantir que as fontes de log estejam configuradas corretamente e que os logs sejam recebidos sem erros. Isso ajuda a garantir que problemas relacionados a logs sejam abordados para que a equipe de segurança tenha acesso aos dados de log necessários.

Painel de correspondências de IOCs<br />O painel de correspondências de IOCs indica as principais ameaças, riscos e vulnerabilidades para a organização. Os profissionais de segurança usam este painel para observar nomes de domínio, endereços IP e IOCs de dispositivos ao longo do tempo, a fim de identificar tendências. Essas informações são usadas para direcionar o foco da equipe de segurança para as ameaças de maior prioridade. Por exemplo, os analistas de segurança podem usar este painel para procurar atividades adicionais associadas a um alerta, como um login de usuário suspeito de um local geográfico incomum.

Painel principal<br />O painel principal exibe um resumo de alto nível das informações relacionadas à ingestão de dados da organização, alertas e atividade de eventos ao longo do tempo. Os profissionais de segurança podem usar este painel para acessar uma linha do tempo de eventos de segurança, como um aumento nas tentativas de login malsucedidas, a fim de identificar tendências de ameaças em fontes de log, dispositivos, endereços IP e locais físicos.

Painel de detecções de regras<br />O painel de detecções de regras fornece estatísticas relacionadas a incidentes com ocorrências, gravidades e detecções mais frequentes ao longo do tempo. Os analistas de segurança podem usar este painel para acessar uma lista de todos os alertas acionados por uma regra de detecção específica, como uma regra projetada para alertar sempre que um usuário abre um anexo malicioso conhecido em um email. Os analistas usam essas estatísticas para ajudar a gerenciar incidentes recorrentes e estabelecer táticas de mitigação para reduzir o nível de risco de uma organização.

Painel de visão geral de entrada de usuário<br />O painel de visão geral de entrada de usuário fornece informações sobre o comportamento de acesso do usuário em toda a organização. Os analistas de segurança podem usar este painel para acessar uma lista de todos os eventos de entrada de usuário a fim de identificar atividades incomuns de usuários, como um usuário fazendo login de vários locais ao mesmo tempo. Essas informações são usadas para ajudar a mitigar ameaças, riscos e vulnerabilidades nas contas de usuário e aplicativos da organização.

Principais conclusões<br />As ferramentas SIEM fornecem painéis que ajudam os profissionais de segurança a organizar e focar seus esforços de segurança. Isso é importante porque permite que os analistas reduzam o risco, identificando, analisando e remediando os itens de maior prioridade de maneira oportuna. Mais tarde no programa, você terá a oportunidade de praticar o uso de várias características das ferramentas SIEM e comandos para consultas de pesquisa.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81179fb0d40e5112c416)
