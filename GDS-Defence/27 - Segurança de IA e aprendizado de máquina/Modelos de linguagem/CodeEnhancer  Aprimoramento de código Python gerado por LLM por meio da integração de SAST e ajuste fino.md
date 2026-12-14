---
tipo: artigo
notion_id: 359b843c69aa805e94aded156e90a1eb
fonte_url: https://app.notion.com/p/359b843c69aa805e94aded156e90a1eb
titulo_original: 'CodeEnhancer: Aprimoramento de código Python gerado por LLM por meio da integração de SAST e ajuste fino (fine-tuning)'
caminho_original:
- GDS Defence
- Conteúdo
- Artigos
- Nova base de dados
tags_originais: []
ultima_edicao_origem: '2026-05-13T21:38:11.405Z'
tags:
- area/seguranca-de-ia-e-aprendizado-de-maquina
- tipo/artigo
- origem/gds-defence
- tecnologia/python
- tema/modelos-de-linguagem
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Artigos/Untitled/CodeEnhancer Aprimoramento de código Python gerado 359b843c69aa805e94aded156e90a1eb.md
cobertura_conteudo: completa
responsavel: gds_area_27
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar tecnicamente conceitos, resultados e referências; cotejar a síntese com a fonte primária identificada para confirmar escopo e fidelidade.
---

# CodeEnhancer  Aprimoramento de código Python gerado por LLM por meio da integração de SAST e ajuste fino

Assuntos: LLM, LLM Security, Segurança de Software, Vulnerabilidade
DOI: 10.1016/j.knosys.2026.115925
Publicação: Não iniciada
Tipo de Estudo: Empírico

## Resumo

Apesar da rápida adoção de Modelos de Linguagem Grande (LLMs) para geração automática de código, suas saídas frequentemente exibem erros de sintaxe, vulnerabilidades de segurança e inconsistências funcionais. Para abordar essas questões, este artigo apresenta um novo framework de duas fases chamado CodeEnhancer que melhora a segurança, correção e qualidade de código Python gerado por LLM.

O framework integra validação automatizada com melhoria direcionada de modelo através de fine-tuning. No Stage 1, o pipeline acopla geração de código LLM com ferramentas SAST (Pylint e Bandit), eliminando 82.8% das vulnerabilidades iniciais. No Stage 2, o fine-tuning com código refinado pelo framework supera modelos ajustados com código de especialistas (18.4% vs. 43.6% vs. 54.7% de snippets vulneráveis).

## Introdução

O rápido avanço de Modelos de Linguagem Grande (LLMs), como GPT-4, Code Llama e Codex, está revolucionando o desenvolvimento de software. Via ferramentas como GitHub Copilot, LLMs são integrados em fluxos de trabalho de programação diários, gerando código a partir de descrições em linguagem natural.

No entanto, esse potencial transformador é temperado por preocupações críticas sobre a qualidade e confiabilidade do código gerado por LLMs, particularmente com relação a vulnerabilidades de segurança. Estudos empíricos confirmam que código gerado frequentemente contém fraquezas listadas na MITRE Common Weakness Enumeration (CWE) Top 25.

Garantir que o código gerado implemente precisamente a funcionalidade especificada no prompt de linguagem natural permanece um obstáculo notável. Embora avaliações baseadas em execução possam verificar correção contra casos de teste predefinidos, elas podem negligenciar desvios sutis em prompts de forma livre.

## Background

O advento de LLMs é um marco significativo em inteligência artificial. Modelos como Mistral, GPT-4 e DeepSeek-R1 são treinados em vastos conjuntos de dados contendo bilhões de linhas de código e texto em linguagem natural.

Simultaneamente ao surgimento da geração de código orientada por IA, o Static Application Security Testing (SAST) tornou-se integral às práticas modernas de desenvolvimento de software seguro. Ferramentas SAST analisam código fonte, bytecode ou código binário sem executá-lo, visando detectar bugs potenciais, inconsistências de estilo e vulnerabilidades de segurança.

## Método Científico

### Observação

Apesar da rápida adoção de Modelos de Linguagem Grande (LLMs) para geração automática de código, suas saídas frequentemente exibem erros de sintaxe, vulnerabilidades de segurança e inconsistências funcionais. Estudos empíricos confirmam que código gerado por LLMs populares contém fraquezas listadas na MITRE Common Weakness Enumeration (CWE) Top 25, incluindo injeção de comando (CWE-78), injeção SQL (CWE-89), path traversal (CWE-22) e uso inseguro de criptografia (CWE-327).

### Questões de Pesquisa

1. Como integrar ferramentas de Static Application Security Testing (SAST) com LLMs para melhorar automaticamente a segurança e correção funcional de código Python gerado?
2. Modelos ajustados com código refinado pelo framework superam modelos ajustados com exemplos escritos por especialistas em termos de geração de código seguro?
3. O pipeline iterativo de validação acoplando LLMs com ferramentas SAST pode eliminar vulnerabilidades e problemas de correção funcional em código gerado?

### Hipótese

Modelos ajustados com dados refinados pelo framework (código corrigido por SAST+LLM) geram código mais seguro e funcionalmente correto do que modelos ajustados com código escrito por especialistas, criando um ciclo virtuoso de melhoria onde o LLM produz código inicial melhor, reduzindo a carga de trabalho do pipeline de validação.

### Metodologia

**Abordagem de Duas Fases**:

**Fase 1 - Pipeline Iterativo de Validação e Refinamento**:

- Acopla capacidades de geração de código do LLM (GPT-4o) com ferramentas SAST estabelecidas: Pylint (verificação de sintaxe) e Bandit (detecção de vulnerabilidades de segurança).
- Quando o LLM gera um snippet de código inicial baseado em um prompt de linguagem natural, essas ferramentas SAST são usadas para analisá-lo.
- Quaisquer problemas detectados disparam um mecanismo de feedback estruturado que fornece ao LLM detalhes específicos (tipo, localização, severidade), necessários para revisar o código.
- O loop gerar-validar-refinar itera, melhorando progressivamente o código até que passe em todas as verificações ou atinja um limite de iterações predefinido.

**Fase 2 - Metodologia de Fine-tuning Direcionado**:

- Adapta o LLM base (GPT-4o) usando conjuntos de dados especializados contendo exemplos de código seguro.
- Fine-tuning é feito com um de dois tipos: (1) dataset existente compreendendo amostras de código seguro escritas por especialistas; (2) dataset novo curado de saídas de código refinadas pelo framework.
- Explora se LLMs beneficiam mais ao aprender padrões seguros idealizados ou ao aprender o processo prático de transformar código potencialmente falho em código seguro e validado.

**Avaliação**:

- Datasets: LLMSecEval (para validar Fase 1 e avaliar modelos ajustados), SecurityEval
- Modelo Base: GPT-4o
- Ferramentas SAST: Pylint (sintaxe), Bandit (segurança)

### Resultados Principais

**Fase 1 (Pipeline de Validação)**:

- Eliminação de **82.8% das vulnerabilidades iniciais** detectadas
- Resolução de **todas as questões de correção funcional** quando testado no dataset LLMSecEval
- Loop iterativo alcança código que passa em todas as verificações após múltiplas iterações

**Fase 2 (Fine-tuning)**:

- Modelo ajustado pelo framework: apenas **18.4% de snippets vulneráveis** no LLMSecEval
- Modelo baseline (sem ajuste): **43.6% de snippets vulneráveis**
- Modelo ajustado por especialistas: **54.7% de snippets vulneráveis**
- **Conclusão**: Fine-tuning em código refinado pelo framework supera treinamento em código de especialistas em termos de desempenho do modelo e provou ser mais custo-efetivo

**Aprendizado**:

- Modelos frequentemente lutam para detectar ou corrigir falhas lógicas ou de segurança sutis em suas próprias saídas sem feedback externo estruturado
- Auto-correção sem orientação externa pode levar a overfitting em padrões sintáticos, limitando a capacidade do modelo de garantir correção funcional ou garantias de segurança

### Conclusão

O framework CodeEnhancer apresenta uma abordagem holística que combina forças de LLMs e ferramentas SAST sinergicamente. A sinergia entre as duas fases é crucial: o LLM ajustado produz código inicial melhor, reduzindo a carga de trabalho e o número de iterações requeridas no pipeline de validação. Simultaneamente, o pipeline de validação pode gerar exemplos de código melhores e mais refinados que poderiam ser usados para melhoria adicional do modelo.

### Limitações

- Processo computacionalmente intensivo quando depende apenas do pipeline iterativo de validação
- Pode enfrentar dificuldades com vulnerabilidades complexas que requerem compreensão profunda de segurança
- Inicialmente o LLM permanece reativo, dependendo inteiramente do feedback externo de ferramentas
- O fine-tuning não melhora inerentemente a capacidade do LLM de gerar código seguro de forma proativa
- Avaliado apenas em código Python (generalização para outras linguagens não testada)
- Métricas de similaridade de código (CodeBLEU, CodeBERTScore) não podem verificar equivalência comportamental ou garantir que o código cumpra os objetivos funcionais específicos do prompt
