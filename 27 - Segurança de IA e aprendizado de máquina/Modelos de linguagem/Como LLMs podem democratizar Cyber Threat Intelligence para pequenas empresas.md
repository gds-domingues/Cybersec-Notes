---
tipo: artigo
notion_id: 359b843c69aa8051aa1fd4b3823d0c96
fonte_url: https://app.notion.com/p/359b843c69aa8051aa1fd4b3823d0c96
titulo_original: Como LLMs podem democratizar Cyber Threat Intelligence para pequenas empresas
caminho_original:
- GDS Defence
- Conteúdo
- Artigos
- Nova base de dados
tags_originais: []
ultima_edicao_origem: '2026-05-14T05:29:27.347Z'
tags:
- area/seguranca-de-ia-e-aprendizado-de-maquina
- tipo/artigo
- origem/gds-defence
- tema/modelos-de-linguagem
- tema/inteligencia-de-ameacas
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_27
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar tecnicamente conceitos, resultados e referências; cotejar a síntese com a fonte primária identificada para confirmar escopo e fidelidade.
---
# Como LLMs podem democratizar Cyber Threat Intelligence para pequenas empresas

## Resumo

Cyber Threat Intelligence (CTI) é crucial para operações de segurança cibernética, mas sua construção manual é custosa e demorada. Este trabalho investiga se LLMs podem automatizar a extração de CTI de relatórios não estruturados em formato padronizado STIX 2.1.

O método eLLM-CTI (Enhanced-LLM) combina LLM para processamento textual, Large Multimodal Model para imagens e Retrieval Augmented Generation (RAG) para melhorar distinção de ameaças. Resultados mostram que LLMs podem produzir bundles STIX válidos, democratizando acesso a CTI para pequenas empresas.

## Introdução

O mercado global de CTI foi estimado em 5.8 bilhões USD em 2024, esperado alcançar 24.05 bilhões até 2032. No entanto, acessar CTI de alta qualidade requer centenas de dólares por ano, limitando adoção por pequenas e médias empresas (SMEs).

LLMs revolucionaram processamento de linguagem natural, mas sua eficácia em categorizar informações CTI seguindo padrões como STIX ainda não foi estudada adequuadamente. Este trabalho preenche essa lacuna com eLLM-CTI.

## Background

<b>Structured Threat Information Expression (STIX) 2.1</b>:

- Padrão para representação machine-readable de inteligência de ameaças
- Define objetos (indicators, Threat Actors, TTPs - Tactics, Techniques, Procedures)
- Permite automatização de detecção, compartilhamento e resposta a incidentes

<b>Retrieval Augmented Generation (RAG)</b>:

- Integra fontes externas de conhecimento para fornecer informações atualizadas
- Resolve limitação de "knowledge cut-off" de LLMs
- Usa retriever para buscar dados e generator para incorporar informações

## Método Científico

### Observação

O avanço de tecnologias digitais como IA, IA Generativa e poder de processamento levou a ataques cibernéticos mais sofisticados. Cyber Threat Intelligence (CTI) é parte integral de operações de segurança cibernética, mas sua construção requer recursos significativos e esforço manual intensivo.

### Questões de Pesquisa

1. LLMs podem automatizar a extração de informações CTI de relatórios não estruturados em formato padronizado (STIX 2.1)?
2. Como arquiteturas RAG (Retrieval Augmented Generation) e diferentes configurações de LLMs afetam o desempenho na extração de CTI?
3. LLMs podem ser aplicados para democratizar o acesso a CTI para pequenas e médias empresas (SMEs) e start-ups?

### Hipótese

LLMs podem revolucionar a segurança cibernética ao automatizar a transformação de relatórios em linguagem natural não estruturados em inteligência de ameaças padronizada (STIX 2.1), reduzindo custos operacionais e permitindo que organizações com orçamentos limitados acessem CTI de alta qualidade.

### Metodologia

<b>Abordagem eLLM-CTI</b>:

<b>Componentes Principais</b>:

- <b>LLM</b>: Processa informações textuais de relatórios de ameaças
- <b>Large Multimodal Model (LMM)</b>: Extrai informações de imagens em relatórios
- <b>Retrieval Augmented Generation (RAG)</b>: Melhora distinção de informações de ameaças

<b>Tarefas Avaliadas</b>:

1. <b>Extração de CTI</b>: Converter relatórios não estruturados em formato STIX 2.1
2. <b>Categorização</b>: Identificar entidades de ameaças, atribuir tipos STIX, inferir relacionamentos semânticos
3. <b>Avaliação com Dados Reais</b>: Feeds públicos de CTI

<b>Métricas</b>:

- <b>STIX Accuracy</b>: Avalia quão precisos e completos são os bundles STIX gerados
- <b>Configurações Testadas</b>: Variação de temperature (0 a 1), diferentes LLMs (GPT-3.5, GPT-4)

<b>Aplicação em Indústria 4.0</b>:

- Integração de Operational Technology (OT) e Information Technology (IT)
- Proteção de sistemas Industrial Internet of Things (IIoT)
- Avaliação em cenários de manufatura inteligente

### Resultados Principais

<b>Desempenho na Extração de CTI</b>:

- <b>eLLM-CTI</b>: Produz bundles STIX 2.1 <b>válidos e completos</b> a partir de relatórios em texto plano
- <b>RAG</b>: Melhora distinção de informações de ameaças, reduzindo falsos positivos
- <b>Modelos Menores</b>: Demonstram capacidade em tarefas complexas de CTI (contrariando noção de que apenas modelos enormes funcionam)

<b>Avaliação de Parâmetros</b>:

- <b>Temperature Baixa</b>: Melhor para padronização estrita (mais determinístico)
- <b>Temperature Alta</b>: Melhor para diversidade de detecção (mais criativo)

<b>Aplicação Prática</b>:

- <b>Indústria 4.0</b>: Demonstrou potencial para democratização de CTI
- <b>SMEs e Start-ups</b>: Redução de custos de acesso (de \~5.8 bilhões USD global em 2024 para alcance mais acessível)
- <b>Configuração Local</b>: Evita compartilhamento de dados sensíveis com modelos terceirizados (GPT-4 via API vs. modelos locales)

### Conclusão

LLMs podem automatizar eficazmente a extração de CTI de relatórios não estruturados, gerando bundles STIX 2.1 válidos. A abordagem eLLM-CTI, combinada com RAG, oferece solução promissora para democratizar acesso a CTI de alta qualidade.

O trabalho destaca que modelos menores podem ser eficazes em tarefas complexas, reduzindo dependência de modelos massivos e caros. Aplicações em Indústria 4.0 demonstram viabilidade em protejer sistemas críticos.

### Limitações

- <b>Benchmarks Limitados</b>: Poucos relatórios públicos disponíveis para avaliação abrangente
- <b>Limite de Contexto</b>: LLMs enfrentam restrições de tokens para análise de documentos extensos
- <b>Knowledge Cut-off</b>: Fine-tuning enfrenta obsolecência frente a novas ameaças sem re-treinamento contínuo
- <b>Escassez de Dados</b>: Falta datasets abrangentes em segurança de hardware para generalização
- <b>Custo Computacional</b>: RAG e fine-tuning são recursivos intensivos
- <b>Generalização</b>: Modelos pré-treinados raramente incluem códigos HDL em seus corpora, limitando aplicação em hardware

## Referências

1. "Enhanced-LLM extraction of CTI from unstructured threat reports", Future Generation Computer Systems, 2026.
2. "LLM in the Middle: A systematic review of threats and mitigations", Computer Science Review, 2026.
3. "Security of LLM-based agents: A comprehensive survey", Information Fusion, 2025.
4. Horizon Europe Programme: SYNAPSE (Grant 101120853), CUSTODES (101120684), iSOCaaS (101190388).
5. "MAD-CTI: Cyber threat intelligence analysis using multi-agent framework", IEEE Access, 2025.
6. "BRIDGE: Bridging the gap between CTI production and consumption", 2024.
7. "CTINexus: Automatic cyber threat intelligence knowledge graph construction", 2024.
8. "STIXnet: Novel approach for extracting STIX objects in CTI reports", 2024.

## Propriedades no Notion

- **Assuntos** — ["Segurança de Software", "LLM Security", "Pesquisa", "LLM", "CTI"]
- **DOI** — 10.1016/j.future.2026.108514
- **Nome** — <b>Como LLMs podem democratizar Cyber Threat Intelligence para pequenas empresas</b>
- **Publicação** — Publicado
- **Tipo de Estudo** — Empírico

Área: [[Mapa - Segurança de IA e aprendizado de máquina]]. [Original no Notion](https://app.notion.com/p/359b843c69aa8051aa1fd4b3823d0c96)
