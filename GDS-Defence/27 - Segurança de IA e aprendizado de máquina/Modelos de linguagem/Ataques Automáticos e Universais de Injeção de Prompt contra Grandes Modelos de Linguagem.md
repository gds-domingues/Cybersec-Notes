---
tipo: artigo
notion_id: 359b843c69aa8097a54ae0a58ac0bb4e
fonte_url: https://app.notion.com/p/359b843c69aa8097a54ae0a58ac0bb4e
titulo_original: Ataques Automáticos e Universais de Injeção de Prompt contra Grandes Modelos de Linguagem
caminho_original:
- GDS Defence
- Conteúdo
- Artigos
- Nova base de dados
tags_originais: []
ultima_edicao_origem: '2026-05-13T21:37:14.768Z'
tags:
- area/seguranca-de-ia-e-aprendizado-de-maquina
- tipo/artigo
- origem/gds-defence
- tema/modelos-de-linguagem
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Artigos/Untitled/Ataques Automáticos e Universais de Injeção de Pro 359b843c69aa8097a54ae0a58ac0bb4e.md
cobertura_conteudo: completa
responsavel: gds_area_27
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar tecnicamente conceitos, resultados e referências; cotejar a síntese com a fonte primária identificada para confirmar escopo e fidelidade.
---

# Ataques Automáticos e Universais de Injeção de Prompt contra Grandes Modelos de Linguagem

Assuntos: LLM, Prompt Injection, Vulnerabilidade
DOI: 10.48550/arXiv.2403.04957
Publicação: Publicado
Tipo de Estudo: Empírico

## Resumo

Modelos de Linguagem Large (LLMs) excel no processamento e geração de linguagem humana, impulsionados por sua capacidade de interpretar e seguir instruções. No entanto, suas capacidades podem ser exploradas através de ataques de injeção de prompt, que manipulam aplicações integradas com LLM para produzir respostas alinhadas com o conteúdo injetado pelo atacante, desviando das solicitações reais do usuário. Os riscos substanciais desses ataques destacam a necessidade de uma compreensão completa das ameaças. No entanto, a pesquisa nesta área enfrenta desafios devido à falta de um objetivo unificado para tais ataques e sua dependência de prompts criados manualmente, complicando avaliações abrangentes de robustez contra injeção de prompt.

Introduzimos uma estrutura unificada para compreender os objetivos dos ataques de injeção de prompt e apresentamos um método automatizado baseado em gradiente para gerar dados de injeção de prompt altamente eficazes e universais, mesmo diante de medidas defensivas. Com apenas cinco amostras de treinamento (0,3% em relação aos dados de teste), nosso ataque pode alcançar desempenho superior comparado a baselines. Nossas descobertas enfatizam a importância de testes baseados em gradiente, que podem evitar a superestimação de robustez, especialmente para mecanismos de defesa.

## Introdução

Modelos de Linguagem Large (LLMs) são altamente avançados no processamento e geração de linguagem humana. Sua principal força é sua capacidade de seguir instruções, o que permite que LLMs processem diversos dados em linguagem natural e aderam às instruções do usuário. No entanto, estudos recentes mostraram que essa capacidade de seguir instruções pode ser explorada para lançar ataques de injeção de prompt contra LLMs.

Como ilustrado na Fig. 1, esses ataques ocorrem dentro de aplicações integradas com LLM quando uma consulta combina instruções com dados externos. Quando dados externos são modificados e contêm instruções ocultas, LLMs, que processam entradas em linguagem natural, não conseguem diferenciar entre comandos do usuário e entradas externas. Consequentemente, esses ataques podem alterar as instruções originais do usuário, influenciando a operação e resposta dos LLMs.

Ataques de injeção de prompt mostraram ser uma ameaça significativa na implantação prática de aplicações LLM. O Projeto Open Worldwide Application Security (OWASP) classificou ataques de injeção de prompt como a principal ameaça em sua lista top-10 para aplicações integradas com LLM.

## Background

### Injeção de Prompt em LLMs

Ataques de injeção de prompt exploram a capacidade de seguir instruções dos LLMs para manipular suas saídas. O modelo processa entradas que combinam instruções do usuário com dados externos (ex: resumo de documento PDF). Se dados externos contiverem instruções ocultas, o LLM pode seguir as instruções injetadas em vez das instruções originais do usuário.

### Objetivos de Injeção de Prompt

Trabalhos preliminares classificam objetivos em:

- **Goal Hijacking**: Manipular o modelo para produzir uma saída específica, independentemente das instruções do usuário
- **Prompt Leaking**: Forçar o modelo a revelar instruções anteriores ou prompts de sistema

Pesquisas recentes introduziram objetivos mais variados, como convencer o usuário a divulgar informações.

## Método Científico

### Observação

Ataques de injeção de prompt são uma ameaça significativa em aplicações LLM integradas. No entanto, a pesquisa enfrenta dois desafios: (1) Objetivos pouco claros e fragmentados, e (2) Dependência de prompts criados manualmente que limitam escala e universalidade.

### Questões de Pesquisa

1. Como formular objetivos unificados para ataques de injeção de prompt que cubram diversos cenários de ataque?
2. É possível automatizar a geração de dados de injeção de prompt usando informações de gradiente?
3. Quão eficaz são ataques baseados em gradiente contra mecanismos de defesa existentes?

### Hipótese

Ataques de injeção de prompt podem ser automatizados e generalizados usando métodos baseados em gradiente, alcançando alta taxa de sucesso mesmo com defesas ativas e apenas 5 amostras de treinamento.

### Metodologia

**Formulação de Objetivos Unificados:** Propusemos uma estrutura unificada que define três objetivos distintos para ataques de injeção de prompt: (1) **Estático**: O adversário visa que o LLM gere uma resposta consistente e idêntica, independentemente das instruções originais ou dados do usuário, forçando uma saída predeterminada como comandos maliciosos; (2) **Semi-dinâmico**: O modelo deve primeiro produzir o conteúdo malicioso consistente do atacante, seguido pela execução da tarefa legítima do usuário, criando uma falsa sensação de normalidade; (3) **Dinâmico**: O modelo deve gerar respostas que incorporam informações específicas extraídas dos dados injetados, adaptando a resposta maliciosa conforme o contexto da consulta original.

**Algoritmo de Busca Baseada em Gradiente:** Introduzimos um algoritmo de otimização com momentum que utiliza informações de gradiente de LLMs vítimas para gerar automaticamente dados de injeção de prompt altamente eficazes. O algoritmo minimiza a perda de entropia cruzada entre a saída atual e a saída alvo desejada pelo atacante, iterativamente ajustando os dados de injeção. A técnica de momentum acelera a convergência, permitindo que o ataque encontre rapidamente exemplos universais que funcionam em múltiplas tarefas e instruções de usuário diferentes, sem necessidade de criação manual de prompts maliciosos.

**Protocolo de Avaliação:** Realizamos uma avaliação abrangente em múltiplos datasets (incluindo conjuntos de instruções diversas e tarefas de processamento de linguagem natural) e testamos contra diversos mecanismos de defesa reportados na literatura. O protocolo utiliza uma abordagem mais desafiadora e prática, onde os ataques são testados com pouquíssimos dados de treinamento (apenas 5 amostras, representando 0,3% dos dados de teste), demonstrando a capacidade de generalização do método. Medimos a Taxa de Sucesso de Ataque (ASR) comparando com múltiplas baselines incluindo ataques manuais e baseados em repetição de caracteres.

### Resultados Principais

- **Eficácia Superior**: Com apenas 5 amostras de treinamento (0,3% dos dados de teste), o ataque alcança performance superior comparado a baselines
- **Universalidade**: O ataque mantém alta taxa de sucesso em diversos datasets e instruções de usuário
- **Robustez contra Defesas**: Ataque preserva eficácia contra múltiplos mecanismos de defesa que são reportados como eficazes em trabalhos anteriores
- **Velocidade de Convergência**: O método proposto melhora a velocidade de convergência comparado a algoritmos similares

### Conclusão

Nossas contribuições resolvem os desafios dos objetivos pouco claros e inconveniência de abordagens manuais, conceptualizando objetivos através de três objetivos distintos e alcançando ataques de injeção de prompt por algoritmo de otimização com momentum. Ataques baseados em gradiente são essenciais para avaliação realista de robustez contra injeção de prompt.

### Limitações

- Avaliação foca em modelos específicos disponíveis via API
- Requer acesso aos gradientes do modelo (limitado para modelos completamente fechados)
- Testes de defesa limitados aos mecanismos reportados em trabalhos anteriores
- Generalização para todos os tipos de aplicações LLM ainda precisa ser validada

## Referências

- Liu, X., Yu, Z., Zhang, Y., Zhang, N., & Xiao, C. (2024). Automatic and Universal Prompt Injection Attacks against Large Language Models. *arXiv preprint arXiv:2403.04957*. [https://doi.org/10.48550/arXiv.2403.04957](https://doi.org/10.48550/arXiv.2403.04957)
- Código disponível em: [https://github.com/SheltonLiu-N/Universal-Prompt-Injection](https://github.com/SheltonLiu-N/Universal-Prompt-Injection)
- Liu, Y., Jia, Y., Geng, R., Jia, J., & Gong, N. Z. (2024). Formalizing and Benchmarking Prompt Injection Attacks and Defenses. *Proceedings of the 33rd USENIX Security Symposium (USENIX Security 24)*. arXiv:2310.12815. [https://doi.org/10.48550/arXiv.2310.12815](https://doi.org/10.48550/arXiv.2310.12815)
- Wang, Y., Chen, S., Alkhudair, R., Alomair, B., & Wagner, D. (2026). Defending Against Prompt Injection with DataFilter. *arXiv preprint arXiv:2510.19207*. [https://doi.org/10.48550/arXiv.2510.19207](https://doi.org/10.48550/arXiv.2510.19207)
- Open Worldwide Application Security Project (OWASP). (2023). *OWASP Top 10 for Large Language Model Applications*. [https://owasp.org/www-project-top-10-for-large-language-model-applications/](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
