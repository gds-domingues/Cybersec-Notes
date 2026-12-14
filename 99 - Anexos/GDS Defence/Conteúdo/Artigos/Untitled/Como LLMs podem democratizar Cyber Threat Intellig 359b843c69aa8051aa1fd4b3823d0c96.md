# Como LLMs podem democratizar Cyber Threat Intelligence para pequenas empresas

Assuntos: CTI, LLM, LLM Security, Pesquisa, Segurança de Software
DOI: 10.1016/j.future.2026.108514
Publicação: Publicado
Tipo de Estudo: Empírico

## Resumo

Cyber Threat Intelligence (CTI) é crucial para operações de segurança cibernética, mas sua construção manual é custosa e demorada. Este trabalho investiga se LLMs podem automatizar a extração de CTI de relatórios não estruturados em formato padronizado STIX 2.1.

O método eLLM-CTI (Enhanced-LLM) combina LLM para processamento textual, Large Multimodal Model para imagens e Retrieval Augmented Generation (RAG) para melhorar distinção de ameaças. Resultados mostram que LLMs podem produzir bundles STIX válidos, democratizando acesso a CTI para pequenas empresas.

## Introdução

O mercado global de CTI foi estimado em 5.8 bilhões USD em 2024, esperado alcançar 24.05 bilhões até 2032. No entanto, acessar CTI de alta qualidade requer centenas de dólares por ano, limitando adoção por pequenas e médias empresas (SMEs).

LLMs revolucionaram processamento de linguagem natural, mas sua eficácia em categorizar informações CTI seguindo padrões como STIX ainda não foi estudada adequuadamente. Este trabalho preenche essa lacuna com eLLM-CTI.

## Background

**Structured Threat Information Expression (STIX) 2.1**:

- Padrão para representação machine-readable de inteligência de ameaças
- Define objetos (indicators, Threat Actors, TTPs - Tactics, Techniques, Procedures)
- Permite automatização de detecção, compartilhamento e resposta a incidentes

**Retrieval Augmented Generation (RAG)**:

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

**Abordagem eLLM-CTI**:

**Componentes Principais**:

- **LLM**: Processa informações textuais de relatórios de ameaças
- **Large Multimodal Model (LMM)**: Extrai informações de imagens em relatórios
- **Retrieval Augmented Generation (RAG)**: Melhora distinção de informações de ameaças

**Tarefas Avaliadas**:

1. **Extração de CTI**: Converter relatórios não estruturados em formato STIX 2.1
2. **Categorização**: Identificar entidades de ameaças, atribuir tipos STIX, inferir relacionamentos semânticos
3. **Avaliação com Dados Reais**: Feeds públicos de CTI

**Métricas**:

- **STIX Accuracy**: Avalia quão precisos e completos são os bundles STIX gerados
- **Configurações Testadas**: Variação de temperature (0 a 1), diferentes LLMs (GPT-3.5, GPT-4)

**Aplicação em Indústria 4.0**:

- Integração de Operational Technology (OT) e Information Technology (IT)
- Proteção de sistemas Industrial Internet of Things (IIoT)
- Avaliação em cenários de manufatura inteligente

### Resultados Principais

**Desempenho na Extração de CTI**:

- **eLLM-CTI**: Produz bundles STIX 2.1 **válidos e completos** a partir de relatórios em texto plano
- **RAG**: Melhora distinção de informações de ameaças, reduzindo falsos positivos
- **Modelos Menores**: Demonstram capacidade em tarefas complexas de CTI (contrariando noção de que apenas modelos enormes funcionam)

**Avaliação de Parâmetros**:

- **Temperature Baixa**: Melhor para padronização estrita (mais determinístico)
- **Temperature Alta**: Melhor para diversidade de detecção (mais criativo)

**Aplicação Prática**:

- **Indústria 4.0**: Demonstrou potencial para democratização de CTI
- **SMEs e Start-ups**: Redução de custos de acesso (de ~5.8 bilhões USD global em 2024 para alcance mais acessível)
- **Configuração Local**: Evita compartilhamento de dados sensíveis com modelos terceirizados (GPT-4 via API vs. modelos locales)

### Conclusão

LLMs podem automatizar eficazmente a extração de CTI de relatórios não estruturados, gerando bundles STIX 2.1 válidos. A abordagem eLLM-CTI, combinada com RAG, oferece solução promissora para democratizar acesso a CTI de alta qualidade.

O trabalho destaca que modelos menores podem ser eficazes em tarefas complexas, reduzindo dependência de modelos massivos e caros. Aplicações em Indústria 4.0 demonstram viabilidade em protejer sistemas críticos.

### Limitações

- **Benchmarks Limitados**: Poucos relatórios públicos disponíveis para avaliação abrangente
- **Limite de Contexto**: LLMs enfrentam restrições de tokens para análise de documentos extensos
- **Knowledge Cut-off**: Fine-tuning enfrenta obsolecência frente a novas ameaças sem re-treinamento contínuo
- **Escassez de Dados**: Falta datasets abrangentes em segurança de hardware para generalização
- **Custo Computacional**: RAG e fine-tuning são recursivos intensivos
- **Generalização**: Modelos pré-treinados raramente incluem códigos HDL em seus corpora, limitando aplicação em hardware

## Referências

1. "Enhanced-LLM extraction of CTI from unstructured threat reports", Future Generation Computer Systems, 2026.
2. "LLM in the Middle: A systematic review of threats and mitigations", Computer Science Review, 2026.
3. "Security of LLM-based agents: A comprehensive survey", Information Fusion, 2025.
4. Horizon Europe Programme: SYNAPSE (Grant 101120853), CUSTODES (101120684), iSOCaaS (101190388).
5. "MAD-CTI: Cyber threat intelligence analysis using multi-agent framework", IEEE Access, 2025.
6. "BRIDGE: Bridging the gap between CTI production and consumption", 2024.
7. "CTINexus: Automatic cyber threat intelligence knowledge graph construction", 2024.
8. "STIXnet: Novel approach for extracting STIX objects in CTI reports", 2024.