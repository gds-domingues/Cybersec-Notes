---
tipo: mapa
tags:
- area/inicio-e-mapas
- tipo/mapa
- estudo/inicio
- grafo/entrada
cobertura_conteudo: completa
responsavel: gds_area_00
estado_pendencia: sem_pendencias_identificadas
pendencias: []
visao_grafo: entrada
papel_estudo: inicio
---
# GDS Defence · Segurança da Informação

[[00 - Início e mapas/Navegação por áreas.canvas|Mapa visual]]  ·  [[00 - Início e mapas/Mapa geral|28 áreas]]  ·  [[00 - Início e mapas/Trilhas de estudo|Trilhas]]  ·  [[00 - Início e mapas/Projetos|Projetos]]  ·  [[00 - Início e mapas/Atlas de mapas mentais|Atlas]]  ·  [[00 - Início e mapas/Mapa de tags|Tags]]  ·  [[00 - Início e mapas/Glossário|Glossário]]

## Comece por aqui

| Quero | Onde começar |
|---|---|
| Ler um livro | [[00 - Início e mapas/Biblioteca\|14 livros em ordem de leitura]] |
| Acompanhar um curso | [[00 - Início e mapas/Cursos\|19 percursos por módulo]] |
| Consultar a faculdade | [[00 - Início e mapas/Faculdade\|70 trabalhos de 21 disciplinas]] |
| Encontrar um material | [[00 - Início e mapas/Acervo de estudo.base\|Acervo de estudo]]  ·  [[00 - Início e mapas/Base de segurança da informação.base\|Base geral]] |
| Retomar meus estudos | [[00 - Início e mapas/Painel de estudo\|Diário e revisões]] |
| Investigar um alerta | [[#Trilha de investigação de alertas\|Abrir a trilha]] |
| Entender o gráfico | [[90 - Manutenção/Guia de organização\|Filtros e manutenção]] |

### GDS Labs e portfólio

[Laboratórios](https://gds-defence-labs.booships.chatgpt.site/) · [Biblioteca de práticas](https://gds-defence-labs.booships.chatgpt.site/#biblioteca) · [Trilhas e habilidades](https://gds-defence-labs.booships.chatgpt.site/#trilhas) · [Portfólio privado](https://gds-defence-labs.booships.chatgpt.site/#portfolio)

Comece pelo [caso de login da VPN](https://gds-defence-labs.booships.chatgpt.site/#lab/vpn). Compare a decisão com a [variante em que a titular confirma o acesso](https://gds-defence-labs.booships.chatgpt.site/#lab/vpn/variante). O portal avalia três escolhas com até 6 pontos no total. Para avaliar o raciocínio por escrito, use a rubrica de 12 pontos da [[#Trilha de investigação de alertas|trilha deste vault]].

Baixe o relatório individual em Markdown e salve-o em uma pasta do vault. A [[00 - Início e mapas/Portfólio GDS.base|Base do portfólio]] lê os metadados do arquivo. Ela começa vazia. O [[90 - Manutenção/Catálogo de prática|guia de prática]] explica como guardar exercícios e incorporar novos trabalhos.

<!-- github-gds -->
### Projetos do GitHub

[[00 - Início e mapas/Projetos|Mapa dos projetos]] · [[00 - Início e mapas/Projetos do GitHub.base|Explorar os 25 repositórios]] · [[00 - Início e mapas/Projetos do GitHub.base#Forks e origens|Forks e origens]]

Para praticar a investigação de alertas, abra [[16 - Engenharia de detecção e threat hunting/Telemetria e logs/Log Analysis|Log-Analyzer]]. Para estudar integridade de arquivos, consulte [[16 - Engenharia de detecção e threat hunting/Projetos/File Integrity Monitor|File_Integrity_Verifier]]. Use [[00 - Início e mapas/Projetos/Ferramentas de Cibersegurança|Cybersec-Tools]] para encontrar as versões reunidas na coleção de ferramentas.
<!-- fim-github-gds -->

### Estrutura visual do vault

Abra a [[00 - Início e mapas/Arquitetura visual do vault|nota da arquitetura visual]] para interpretar os agrupamentos e conexões.

### Rotas de aprendizagem

- **Investigar um alerta** — percorra a trilha abaixo, examine os logs do exercício e registre evidências e decisão.
- **Estudar uma área** — selecione uma pergunta no [[00 - Início e mapas/Mapa geral|Mapa geral]] e siga o percurso sugerido no mapa da área.
- **Revisar o acervo** — abra a [[00 - Início e mapas/Base de segurança da informação.base|Base geral]] e use as visualizações de revisão técnica e pendências.

## Trilha de investigação de alertas

**Objetivo:** analisar um alerta, reunir evidências, explicar a hipótese e registrar a decisão de resposta.

1. **Pré-requisito — defina o que está sendo investigado** — diferencie evento, incidente, vulnerabilidade e risco em [[01 - Fundamentos de segurança/Princípios de segurança/UFSCar - glo-evento-incidente-vulnerabilidade-e-risco]]. Essa conexão fornece vocabulário comum para descrever o alerta sem antecipar a conclusão.
2. **Aplica-se — entenda a fonte dos dados** — leia [[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/06 - Detecção e resposta/Módulo I/Overview of SIEM technology|Overview of SIEM technology]]. Isso ajuda a identificar quais sistemas originaram os eventos e quais campos podem ser correlacionados.
3. **Aplica-se — reconstrua a sequência** — use [[16 - Engenharia de detecção e threat hunting/Telemetria e logs/Log Analysis]] e [[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/06 - Detecção e resposta/Módulo III/Indicators of compromise|Indicators of compromise]]. A primeira ensina a ler registros; a segunda ajuda a avaliar indicadores sem tratá-los isoladamente como prova. Relação: `pré-requisito` para a etapa de teste de hipótese.
4. **Exercita — teste a hipótese do alerta** — consulte [[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/06 - Detecção e resposta/Módulo III/Cybersecurity incident detection methods|Cybersecurity incident detection methods]] e [[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/06 - Detecção e resposta/Módulo IV/Search methods with SIEM tools|Search methods with SIEM tools]]. A detecção define o padrão observado e a busca amplia ou refuta a hipótese em outras fontes.
5. **Aplica-se — escolha uma resposta proporcional** — conecte [[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/02 - Gestão de riscos/Módulo IV/Playbooks, SIEM tools, and SOAR tools|o playbook de SIEM e SOAR]] com [[19 - Resposta a incidentes/Resposta a incidentes/UFSCar - gov-seguranca-triagem-de-incidentes]] e [[19 - Resposta a incidentes/Mapa - Resposta a incidentes]]. O playbook transforma a triagem em ações, enquanto a área de resposta orienta escalonamento, contenção e registro.
6. **Entrega — registre uma conclusão reproduzível** — inclua horários e fuso, ativo, conta, fontes, identificadores de correlação, fatos, hipóteses, confiança, lacunas, prioridade e ação recomendada. Consulte também [[19 - Resposta a incidentes/Resposta a incidentes/UFSCar - gov-escalonamento]] para explicitar quando envolver outra equipe.

### Legenda das relações

- **pré-requisito**: conhecimento recomendado antes da etapa.
- **aplica-se**: conceito ou procedimento usado para executar a etapa.
- **exercita**: atividade que permite praticar a competência.
- **tem gabarito**: exercício com resposta de referência em nota separada.

## Caso prático guiado

Investigue a sequência fictícia de falhas de login seguida de acesso aceito. A nota contém logs, modelo de resposta e ligação para o gabarito: [[16 - Engenharia de detecção e threat hunting/Exercícios práticos/Caso prático - Falhas de login e acesso bem-sucedido]].

### Cobertura das notas da trilha

A cobertura descreve se o material necessário está disponível nesta cópia local. Ela é diferente da revisão técnica, que registra validação ainda pendente. Consulte nas Bases as propriedades `cobertura_conteudo`, `revisao_tecnica` e `pendencias`.

A Base abaixo lista cada nota vinculada à trilha, a cobertura, o responsável e a pendência técnica. Use **completa** quando o conteúdo local atende à finalidade da etapa e **parcial** quando a nota tem lacuna explícita. A revisão técnica pode continuar pendente mesmo com cobertura completa.

![[00 - Início e mapas/Cobertura da trilha de alertas.base]]

Abra também a [[00 - Início e mapas/Base de segurança da informação.base|Base geral]] ou as Bases das áreas 15, 16 e 19.

### Variante do caso

Repita a análise considerando a titular confirmando ou negando o acesso em [[16 - Engenharia de detecção e threat hunting/Exercícios práticos/Variante - Confirmação da titular]]. Compare com o [[16 - Engenharia de detecção e threat hunting/Exercícios práticos/Gabarito - Variante confirmação da titular|gabarito da variante]].

### Exercícios com trabalhos da faculdade

- [[15 - Blue Team e operações de segurança/Trabalhos acadêmicos/Gestão de vulnerabilidades com HIDS e SIEM/TP2 - Classificação de alertas com Wazuh e Shuffle|SIEM TP2]] — formule uma consulta de detecção e registre evidências, hipótese e decisão de escalonamento.
- [[15 - Blue Team e operações de segurança/Trabalhos acadêmicos/Gestão de vulnerabilidades com HIDS e SIEM/AT - Planejamento de um SIEM|Planejamento SIEM]] — proponha fontes de log, caso de uso, critérios de alerta, responsáveis e resposta.
- [[19 - Resposta a incidentes/Trabalhos acadêmicos/Resposta a incidentes com SOAR/TP2 - Resposta a incidentes com apoio de SOAR|Resposta a Incidentes SOAR TP2]] — converta a conclusão em etapas de triagem, contenção, comunicação e registro.
- [[20 - Forense digital/Trabalhos acadêmicos/Projeto de segurança e forense/TP4 - Investigação forense em cinco ambientes|Trabalhos de Segurança e Forense - TP4]] — use linha do tempo e evidências para justificar a preservação e correlação de artefatos.

Compare as evidências com [[19 - Resposta a incidentes/Resposta a incidentes/UFSCar - gov-escalonamento]] e registre dúvidas e pré-requisitos que faltaram. Relações: os trabalhos **exercitam** análise de logs e resposta; o caso guiado **tem gabarito** na nota separada indicada na própria atividade.

## Bases e materiais

- **Trabalhos acadêmicos** — explore as 70 notas pela visão **O que posso praticar?** na [[00 - Início e mapas/Base de segurança da informação.base|Base geral]] e consulte o [[90 - Manutenção/Catálogo de prática|guia do catálogo de prática]], o [[90 - Manutenção/Catálogo de trabalhos extraídos|catálogo de trabalhos]] e o [[90 - Manutenção/Relatório de importação|relatório de importação]].
- **PDFs** — notas convertidas e categorizadas no [[90 - Manutenção/Catálogo de PDFs convertidos|catálogo de PDFs]].
- **Fontes UFSCar** — consulte [[90 - Manutenção/Fontes UFSCar de segurança higienizadas]] e [[90 - Manutenção/Auditoria de higienização UFSCar]].
- **GDS Defence do Notion** — veja [[90 - Manutenção/Relatório de convergência GDS Defense]] para a convergência de páginas e anexos.

## Curadoria e agentes

Use [[90 - Manutenção/Diretório de agentes|Diretório de agentes]] para localizar o orquestrador, o especialista de tags e os agentes por área. Consulte [[90 - Manutenção/Grupos de curadoria por área|os grupos operacionais por pasta]] e [[90 - Manutenção/Revisão dos 48 destinos candidatos|a revisão dos links]]. Consulte as [instruções do projeto](<AGENTS.md>), a [[90 - Manutenção/Revisão do vault|revisão geral]] e a [[90 - Manutenção/Auditoria de links Obsidian|auditoria de links]].

## Navegação complementar

[[Mapa de tags]] · [[90 - Manutenção/Ferramenta de tags|Ferramenta de tags]] · [[Catálogo por tipo]] · [[90 - Manutenção/Convenções da base|Convenções da base]] · [[90 - Manutenção/Modelo de nota didática|Modelo de nota didática]]


## Revisão e manutenção do acervo

A cobertura foi padronizada em todas as áreas didáticas. Consulte [[90 - Manutenção/Cobertura por área]] para comparar estados, localizar notas parciais ou em revisão e encaminhar pendências aos responsáveis.

- [[90 - Manutenção/Triagem de cobertura - áreas 11, 14 e 16|Triagem das áreas prioritárias]]
- [[90 - Manutenção/Cobertura de áreas com acervo enxuto|Áreas com acervo enxuto]]
- [[90 - Manutenção/Auditoria de links Obsidian|Auditoria de links e anexos]] · [[90 - Manutenção/Auditoria de duplicatas|Auditoria de duplicatas]] · [[90 - Manutenção/Relatório de remoção de páginas curtas|Páginas curtas removidas]]
