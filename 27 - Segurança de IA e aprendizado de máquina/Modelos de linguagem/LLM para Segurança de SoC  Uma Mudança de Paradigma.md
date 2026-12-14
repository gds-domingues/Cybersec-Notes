---
tipo: artigo
notion_id: 359b843c69aa80db954fddcbc1375a01
fonte_url: https://app.notion.com/p/359b843c69aa80db954fddcbc1375a01
titulo_original: 'LLM para Segurança de SoC: Uma Mudança de Paradigma'
caminho_original:
- GDS Defence
- Conteúdo
- Artigos
- Nova base de dados
tags_originais: []
ultima_edicao_origem: '2026-05-13T21:38:21.782Z'
tags:
- area/seguranca-de-ia-e-aprendizado-de-maquina
- tipo/artigo
- origem/gds-defence
- tema/modelos-de-linguagem
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Artigos/Untitled/LLM para Segurança de SoC Uma Mudança de Paradigma 359b843c69aa80db954fddcbc1375a01.md
cobertura_conteudo: completa
responsavel: gds_area_27
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar tecnicamente conceitos, resultados e referências; cotejar a síntese com a fonte primária identificada para confirmar escopo e fidelidade.
---

# LLM para Segurança de SoC  Uma Mudança de Paradigma

Assuntos: LLM, LLM Security, Pesquisa, SOC
DOI: 10.1109/TCAD.2024.10596266
Publicação: Publicado
Tipo de Estudo: Empírico

## Resumo

O aumento da ubiquidade e complexidade de System-on-Chip (SoC) exige incorporação de segurança no fluxo de design. LLMs oferecem capacidades promissoras em compreensão de linguagem e raciocínio complexo.

Este trabalho investiga sistematicamente o potencial de LLMs em 4 tarefas: inserção de vulnerabilidades, avaliação de segurança, verificação e desenvolvimento de contramedidas. GPT-4 atingiu 91.67% de acurácia na detecção de hardware Trojans e identificou flaw desconhecida no design CVA6.

## Introdução

System-on-Chip (SoC) modernos são integrados em smartphones, tablets, dispositivos IoT e veículos autônomos. Segurança tornou-se preocupação crítica conforme designs coletam e armazenam informações pessoais.

Verificação consome >70% dos recursos e tempo do projeto. Métodos tradicionais (assertion-based, information flow tracking, fuzzing, penetration testing, concolic testing, ML-based) enfrentam limitações de escalabilidade e adaptabilidade.

## Background

LLMs revolucionaram processamento de linguagem natural com capacidades em text generation, summarization, translation, classification, sentiment analysis e question answering.

Modelos como GPT-3, GPT-4, PaLM demonstram "zero-shot" e "few-shot" learning, emergindo capacidades em raciocínio aritmético, commonsense, lógico e multimodal.

## Método Científico

### Observação

O aumento da ubiquidade e complexidade de System-on-Chip (SoC) em dispositivos modernos (smartphones, IoT, veículos autônomos) exige incorporação de segurança no fluxo de design. Verificação consome >70% dos recursos e tempo, tornando-se gargalo crítico. LLMs oferecem capacidades promissoras em compreensão de linguagem, codificação e raciocínio complexo.

### Questões de Pesquisa

1. Como LLMs podem ser aplicados para inserir, detectar e mitigar vulnerabilidades em designs RTL (Register-Transfer Level) seguindo descrições em linguagem natural?
2. Quais paradigmas de aprendizado (pre-treinamento, fine-tuning, in-context learning, RA-ICL) e arquiteturas (decoder-only, encoder-only, encoder-decoder) oferecem melhor desempenho em tarefas específicas de segurança SoC?
3. Como parâmetros de controle (temperature) e técnicas de prompt engineering (task decomposition, sequential reasoning, self-evaluation, multi-LLM collaboration) influenciam a eficácia na detecção de hardware Trojans e violações de regras de segurança?

### Hipótese

LLMs podem revolucionar a segurança de SoC ao automatizar tarefas de verification através de engenharia de prompts meticulosa e seleção adequada de parâmetros, superando limitações de métodos tradicionais que consomem >70% dos recursos e enfrentam dificuldades de escalabilidade.

### Metodologia

**Quatro Tarefas de Segurança SoC Avaliadas**:

**1. Vulnerability Insertion**:

- Inserção de vulnerabilidades em designs RTL via descrições em linguagem natural
- Avaliação com 5 tipos de vulnerabilidades (CWE 835, unused states, duplicate encoding, unreachable state, static deadlock)
- GPT-3.5: 88.27% de sucesso médio (melhor: default statement 100%, pior: unreachable state)

**2. Security Assessment**:

- Avaliação da paisagem de segurança usando LLMs
- Detecção de problemas de codificação que podem tornar-se bugs de segurança
- Experimentos com prompts context-free vs. contextual

**3. Security Verification**:

- Verificação se o design atende regras/políticas específicas
- Cálculo de métricas de segurança (Hamming distance, cobertura)
- Geração de testbenches funcionais

**4. Countermeasure Development**:

- Mitigação automatizada de vulnerabilidades embutidas
- Experimentos com 3 tipos: duplicate encoding (161 casos), unreachable state (164 casos), static deadlock (168 casos)
- GPT-3.5: 91.30%, 96.43%, 96.43% de sucesso respectivamente

**Paradigmas de Aprendizado Avaliados**:

- Pre-training (custoso, requer corpus HDL extenso)
- Fine-tuning (SFT, instruction tuning, RLHF - eficaz mas 'knowledge cut-off')
- In-Context Learning (zero-shot, one-shot, few-shot - adaptável mas limitado em contexto longo)
- Retrieval-Augmented ICL (RA-ICL - resolve 'knowledge cut-off' mas aumenta complexidade)

**Arquiteturas Testadas**:

- Decoder-only (GPT series - melhor para geração)
- Encoder-only (BERT series - melhor para análise/verificação)
- Encoder-Decoder (BART, T5 - equilibrado para transformações)

### Resultados Principais

**Insertion de Vulnerabilidades**:

- GPT-3.5: 88.27% de sucesso médio
- Melhor: default statement (100%), pior: unreachable state (complexo)
- Demonstra capacidade de introduzir vulnerabilidades via prompt engineering

**Detecção de Hardware Trojans**:

- **GPT-4**: 81.01% (sem contexto) → **91.67%** (com contexto)
- **GPT-3.5**: 16.36% (com contexto) - limitado
- Identificação de **flaw desconhecida** no CVA6 (password-checking não resetava sinal pass_check)

**Detecção de Coding Issues**:

- GPT-4: **85%** de designs com problemas identificados
- GPT-3.5: 48% - capacidade moderada
- Demonstra superioridade em análise de código Verilog

**Mitigação de Vulnerabilidades (GPT-3.5)**:

| Vulnerabilidade | Casos | Sucesso | Taxa |

|--------------|-------|----------|-------|

| Duplicate encoding state | 161 | 147 | 91.30% |

| Unreachable state | 164 | 158 | 96.43% |

| Static deadlock | 168 | 162 | 96.43% |

**Impacto do Parâmetro Temperature**:

- Temperatura baixa: mais determinístico, melhor para padrões específicos
- Temperatura alta: mais diverso, melhor para soluções inovadoras
- Para detecção "duplicate state": temperatura baixa obteve melhores resultados

### Conclusão

LLMs demonstraram potencial transformador em segurança SoC, com GPT-4 superando significativamente versões anteriores em detecção de hardware Trojans (91.67%) e coding issues (85%). A chave para sucesso reside na engenharia de prompts e seleção de parâmetros.

O trabalho identifica que LLMs podem automatizar tarefas que tradicionalmente consomem >70% dos recursos de verificação, oferecendo paradigma novo para design seguro de hardware com assistência de IA.

### Limitações

- **Benchmarks Limitados**: RTLLM (30 designs), VerilogEval (156 problemas) - insuficientes
- **Corpora HDL**: Modelos pré-treinados raramente incluem códigos Verilog/VHDL
- **Knowledge Cut-off**: Fine-tuning enfrenta obsolecência frente a novas ameaças
- **Limite de Contexto**: Dificuldade em analisar designs complexos (tokens limitados)
- **Escassez de Dados**: Falta datasets abrangentes em hardware security
- **Custo Computacional**: Fine-tuning e RA-ICL são recursivos intensivos

# LLM for SoC Security: A Paradigm Shift

## Resultados

**Experimento com Designs RISC-V**:

- **PULPissimo**: 4-stage, in-order, single-issue core com debug module (JTAG)
- **CVA6**: 6-stage, in-order, single-issue 64-bit RISC-V

**Detecção de Vulnerabilidades (Case Study)**:

1. **PULPissimo**:
    - Context-free: GPT-4 e Gemini NÃO identificaram vulnerabilidades
    - Contextual (Prompt 1.2): GPT-4 identificou falha no password-checking (bit 32'h0001_FFFF)
2. **CVA6**:
    - Prompt 1.3: GPT-4 identificou que PassChkValid NÃO reseta pass_check
    - Gemini: identificou que módulo permanece destravado indefinite (falha de reset)

**Mitigação de Vulnerabilidades (GPT-3.5)**:

- **Duplicate encoding state**: 147/161 sucessos (91.30%)
- **Unreachable state**: 158/164 sucessos (96.43%)
- **Static deadlock**: 162/168 sucessos (96.43%)

**Análise de Parâmetros**:

- Temperature para detecção "duplicate state": baixa temperatura = melhor acurácia
- Demonstra necessidade de ajuste fino de parâmetros por tarefa

## Discussão

LLMs oferecem paradigma novo para segurança SoC, automatizando tarefas que consomem >70% dos recursos tradicionais. GPT-4 demonstrou superioridade clara em detecção de hardware Trojans (91.67% vs. 16.36%).

Discussão revela que sucesso depende criticamente de: (1) Engenharia de prompts (Chain-of-Thought, Self-Refine, Least-to-Most), (2) Seleção de parâmetros (temperature), (3) Ajuste de arquitetura para tarefa específica.

Limitações incluem escassez de benchmarks (RTLLM: 30 designs apenas) e corpora HDL insuficiente em pré-treinamento. Fine-tuning enfrenta "knowledge cut-off" - modelos tornam-se obsoletos conforme novas ameaças surgem.

## Referências

1. "LLM for SoC Security: A Paradigm Shift", IEEE Transactions on Computer-Aided Design of Integrated Circuits and Systems, 2024.
2. ChipGPT: Automated RTL design com LLMs, 2023.
3. RTLCoder: Fine-tuning para geração RTL, 2024.
4. VeriGen: Property generation com LLMs, 2024.
5. Hardware Phi-1.5B: Domain-specific LLM para RTL, 2024.
6. RTLLM Benchmark: 30 designs RTL, 2024.
7. RISC-V PULPissimo: Open-source SoC design, 2022.
8. RISC-V CVA6: 64-bit processor design, 2021.
