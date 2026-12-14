---
tipo: artigo
notion_id: 359b843c69aa802d96ced7a35e9a5346
fonte_url: https://app.notion.com/p/359b843c69aa802d96ced7a35e9a5346
titulo_original: 'Conectando IA e segurança de software: Uma avaliação comparativa de vulnerabilidades em paradigmas de implantação de agentes LLM'
caminho_original:
- GDS Defence
- Conteúdo
- Artigos
- Nova base de dados
tags_originais: []
ultima_edicao_origem: '2026-05-13T21:37:42.284Z'
tags:
- area/seguranca-de-ia-e-aprendizado-de-maquina
- tipo/artigo
- origem/gds-defence
- tema/modelos-de-linguagem
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Artigos/Untitled/Conectando IA e segurança de software Uma avaliaçã 359b843c69aa802d96ced7a35e9a5346.md
cobertura_conteudo: completa
responsavel: gds_area_27
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar tecnicamente conceitos, resultados e referências; cotejar a síntese com a fonte primária identificada para confirmar escopo e fidelidade.
---

# Conectando IA e segurança de software  Uma avaliação comparativa de vulnerabilidades em paradigmas de imp

Assuntos: Agentes IA, LLM, LLM Security, Mult Agents, Segurança de Software
DOI: 10.1016/j.ins.2026.123231
Publicação: Não iniciada
Tipo de Estudo: Empírico

## Resumo

Modelos de Linguagem Grande (LLMs) transformaram a inteligência artificial ao permitir capacidades de geração de texto que imitam de perto o raciocínio humano. Esses modelos evoluíram para agentes baseados em LLM: sistemas autônomos que interagem com ambientes de software.

Este estudo apresenta a primeira avaliação comparativa abrangente de segurança de arquiteturas de agentes LLM, revelando como os paradigmas Function Calling e MCP criam perfis distintos de vulnerabilidade. A análise de 3250 cenários de ataque demonstrou que escolhas arquiteturais fundamentais moldam a segurança: Function Calling mostrou maior vulnerabilidade centrada no sistema (87.98% ASR) enquanto MCP exibiu maior exposição centrada no LLM (68.28% ASR).

## Introdução

Modelos de Linguagem Grande (LLMs) transformaram a inteligência artificial ao permitir capacidades de geração de texto que imitam de perto o raciocínio humano. Esses modelos evoluíram além de seu papel inicial como geradores de texto autônomos para agentes baseados em LLM: sistemas autônomos aumentados com módulos de ação para execução de funções e integração de API.

A adoção generalizada de sistemas de agentes baseados em LLM foi impulsionada por diversos paradigmas de implementação, particularmente o surgimento do Function Calling como uma característica central em muitos sistemas LLM. Empresas de IA importantes desenvolveram suas próprias abordagens distintas para integração de ferramentas, enquanto esforços para padronizar essas implementações levaram à criação do Model Context Protocol (MCP).

No entanto, a arquitetura sofisticada de agentes baseados em LLM introduz vulnerabilidades únicas a ameaças de segurança específicas de IA, incluindo ataques de injeção de prompt, técnicas de jailbreak e métodos para extração de dados de treinamento. Esses exploits visam especificamente a natureza generativa desses modelos enquanto contornam mecanismos tradicionais de validação de entrada.

## Background

Agentes baseados em LLM são fundamentalmente aplicações de software que integram componentes como APIs e bancos de dados, tornando-os suscetíveis a vulnerabilidades clássicas de software incluindo injeção de código e negação de serviço.

Pesquisas atuais em segurança de IA abordaram agentes baseados em LLM através de uma lente centrada em IA, tratando o componente LLM como a superfície de ataque primária enquanto negligencia interações com componentes de software circundantes. Essa abordagem muitas vezes ignora a interação entre ameaças específicas de IA e vulnerabilidades de software tradicionais inerentes a sistemas multicomponentes.

## Método Científico

### Observação

Modelos de Linguagem Grande (LLMs) transformaram a inteligência artificial ao permitir capacidades de geração de texto que imitam de perto o raciocínio humano. Esses modelos evoluíram além de seu papel inicial como geradores de texto autônomos para agentes baseados em LLM: sistemas autônomos aumentados com módulos de ação para execução de funções e integração de API, permitindo que interajam com ambientes de software e componentes externos.

### Questões de Pesquisa

1. Como diferentes paradigmas arquiteturais de chamada de ferramentas de agentes LLM (Function Calling vs. MCP) influenciam os perfis de vulnerabilidade através de vetores de ataque específicos de IA e software tradicional?
2. Em que grau a arquitetura interna de um LLM, como sua capacidade de raciocínio, influencia a susceptibilidade e trajetória de violações de segurança?
3. Como a complexidade das progressões de ataque (simples, composto, encadeado) afeta as taxas de sucesso de exploração através de diferentes padrões arquiteturais?

### Hipótese

Arquiteturas de agentes LLM criam perfis distintos de vulnerabilidade, com a escolha arquitetural tendo impacto direto na superfície de ataque. Segurança eficaz requer abordagens arquiteturais abrangentes além do gerenciamento isolado de vulnerabilidades. Ataques compostos que vinculam vulnerabilidades de IA e software tradicional alcançam taxas de sucesso significativamente maiores que ataques isolados.

### Metodologia

**Amostra**: 3250 cenários de teste de ataque simulados.

**Modelo de Progressão de Ataque (3 Tiers)**:

| Tier | Tipo | Descrição | Complexidade |
| --- | --- | --- | --- |
| Tier 1 | Simples | Exploits de vetor único viseo superfícies individuaé | Baixa |
| Tier 2 | Compospara | Técnicas múltiplas combinadas para amplificar impacpara em uma superfície | Média |
| Tier 3 | Encadeado | Exploits multi-estágio que atravessam componentes sequencialmente | Alta |

**Arquiteturas Avaliadas**:

- **Function Calling**: Manual, específico de plataparama (OpenAI, Anthropic)
- **Model Context Protocol (MCP)**: Dinâmico, protocolo padronizado (2025)

**Métrica Principal**: **ASR (Attack Success Rate)** — taxa de sucesso de exploração.

Thé section details our approach para evaluating security vulnerabilities em LLM-based agent deployment architectures. We present a comprehensive methodology encompassing threat modeling, attack simulation, test scenario generation, e evaluation metrics. Our approach builds upon established security assessment frameworks [7], [8], [11] while extending them para address o unique challenges posed by LLM agent systems.

### Resultados Principais

**Taxa de Sucesso de Ataque por Arquitetura**:

| Arquitetura | ASR Sistema | ASR LLM | Vulnerabilidade Principal |
| --- | --- | --- | --- |
| Function Calling | **87.98%** | Baixa | Manipulação de ferramentas |
| Model Context Protocol (MCP) | Baixa | **68.28%** | Ataques cross-boundary |

**Descobertas Críticas**:

1. **Function Calling**: Maior vulnerabilidade centrada no sistema (87.98% ASR). Mostra resiliência contra injeção direta de prompt, mas alta susceptibilidade à manipulação de ferramentas.
2. **MCP**: Maior exposição centrada no LLM (68.28% ASR). Demonstra propriedades de contenção maé parates contra injeção direta, mas maior susceptibilidade a ataques cross-boundary.
3. **Ataques Compostos**: Vinculação de vulnerabilidades de IA e softwsão tradicional alcançou taxas de sucesso **significativamente maiores** que ataques isolados (amplificação cross-domain).
4. **Efeipara Contraintuitivo**: Capacidades de raciocínio de modelos avançados apresentaram efeitos inesperados na segurança — maior capacidade de raciocínio nem sempre correlaciona com maior segurança.

### Conclusão

Arquiteturas de agentes LLM criam **perfé de vulnerabilidade distintos**. A escolha arquitetural tem impacpara direpara na superfície de ataque. Segurança eficaz requer abordagens arquiteturaé abrangentes além do gerenciamenpara isolado de vulnerabilidades.

### Limitações

- Estudo focado em duas arquiteturas principaé (Function Calling e MCP).
- Resultados podem variar com outras implementações de agentes LLM.
- Não abrange todos os possíveé vetores de ataque em sistemas de agentes LLM.
- Avaliação baseada em cenários simulados que podem não capturar toda a complexidade de ambientes de produção.
- Dificuldade em generalizar resultados para todas as implementações de LLM.

## Referências

1. Tarek Gasmi et al., "Bridging AI e softwsão security: A comparative vulnerability assessment de LLM agent deployment paradigms", Inparamation Sciences, 2026.
2. Gasmi, T., Guesmi, R., Bennaceur, J., & Belhadj, I., "Comparative architectural analysé de Function Calling vs MCP", 2026.
3. "InjecAgent: benchmarking indirect prompt injections em tool-integrated LLM agents", 2024.
4. "ReAct: synergizing reasoning e acting em language models", 2023.
5. "Model context protocol (MCP): lescape, security threats, e future research directions", 2025.
6. "LLM-Agent-UMF: LLM-based agent unified modeling framework", 2024.
