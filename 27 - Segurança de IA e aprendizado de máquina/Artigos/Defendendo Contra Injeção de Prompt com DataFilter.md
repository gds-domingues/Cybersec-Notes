---
tipo: artigo
notion_id: 359b843c69aa80818cd3f15a95554ea0
fonte_url: https://app.notion.com/p/359b843c69aa80818cd3f15a95554ea0
titulo_original: Defendendo Contra Injeção de Prompt com DataFilter
caminho_original:
- GDS Defence
- Conteúdo
- Artigos
- Nova base de dados
tags_originais: []
ultima_edicao_origem: '2026-05-13T22:05:36.704Z'
tags:
- area/seguranca-de-ia-e-aprendizado-de-maquina
- tipo/artigo
- origem/gds-defence
- tema/modelos-de-linguagem
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Artigos/Untitled/Defendendo Contra Injeção de Prompt com DataFilter 359b843c69aa80818cd3f15a95554ea0.md
cobertura_conteudo: completa
responsavel: gds_area_27
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar tecnicamente conceitos, resultados e referências; cotejar a síntese com a fonte primária identificada para confirmar escopo e fidelidade.
---

# Defendendo Contra Injeção de Prompt com DataFilter

Assuntos: LLM, LLM Security, Prompt Injection
DOI: 10.48550/arXiv.2510.19207
Publicação: Publicado
Tipo de Estudo: Empírico

## Resumo

Quando agentes de Modelos de Linguagem Large (LLMs) são cada vez mais implantados para automatizar tarefas e interagir com dados externos não confiáveis, a injeção de prompt emerge como uma significativa ameaça de segurança. Ao injetar instruções maliciosas nos dados que os LLMs acessam, um atacante pode substituir arbitrariamente a tarefa original do usuário e redirecionar o agente hacia ações não pretendidas e potencialmente prejudiciais. Defesas existentes requerem acesso aos pesos do modelo (fine-tuning), incorrem em perda substancial de utilidade (baseada em detecção), ou exigem redesign não trivial do sistema (nível de sistema). Motivados por isso, propomos o DataFilter, uma defesa agnóstica de modelo no tempo de teste que remove instruções maliciosas dos dados antes de alcançar o LLM backend. DataFilter é treinado com fine-tuning supervisionado em injeções simuladas e aproveita tanto a instrução do usuário quanto os dados para selecionar remover conteúdo adversarial enquanto preserva informações benignas. Em múltiplos benchmarks, DataFilter consistentemente reduz as taxas de sucesso de ataques de injeção de prompt para próximo de zero enquanto mantém a utilidade dos LLMs. DataFilter oferece segurança forte, alta utilidade e implantação plug-and-play, tornando-se uma defesa prática forte para secures LLMs comerciales black-box contra injeção de prompt. Nosso modelo DataFilter está disponível para uso imediato.

## Introdução

Agentes de IA automatizaram diversas tarefas como navegação web e chamadas de ferramentas. Em agentes, o Modelo de Linguagem Large (LLM) interage com o ambiente externo (websites, documentos, emails, etc.), onde os dados não são confiáveis e podem conter um ataque de injeção de prompt. Ao injetar um prompt nos dados que os LLMs acessam, um atacante pode arbitrariamente sobrescrever a tarefa original do usuário e redirecionar o sistema de агente hacia ações não pretendidas e potencialmente prejudiciais. Ataques de injeção de prompt bem-sucedidos contra produtos industriais causaram danos reais como vazamento de dados e execução de malware. Assim, riscos de injeção de prompt dificultam a adoção mais ampla de agentes de IA e foram listados como a ameaça número 1 para aplicações LLM.

Contra injeções de prompt, defensores tentaram secure o sistema fora do modelo (defesas de nível de sistema) ou secure o próprio modelo (defesas de nível de modelo). Defesas de nível de sistema oferecem segurança garantida por design e podem ser usadas com qualquer modelo existente. No entanto, elas requerem trabalho não trivial do desenvolvedor de агente para projetar seu sistema de forma adaptada para robustez contra injeção de prompt. Atualmente, defesas de nível de sistema só podem ser aplicadas a um conjunto muito limitado de tarefas, resultando em queda significativa de utilidade. Defesas de nível de modelo oferecem um conjunto diferente de tradeoffs. Elas fornecem uma defesa geral e poderiam proteger todos os agentes sem requerer esforço especial do desenvolvedor. No entanto, modificar o modelo bem treinado para segurança requer manipulação delicada do pipeline de pós-treinamento para preservar a utilidade do modelo.

Propomos uma nova defesa, DataFilter, que combina alguns dos melhores aspectos de defesas de nível de sistema e de nível de modelo. Especificamente, filtramos todas as consultas ao LLM para remover todos os prompts injetados, então o LLM pode operar em dados benignos. Como defesas de nível de modelo, nossa abordagem é fácil de implantar e geral. Isto é, um DataFilter off-the-shelf está pronto para proteção imediata em qualquer sistema de agente sem esforços requerido do desenvolvedor. Como defesas de nível de sistema, pode ser usado com qualquer modelo e não requer cooperação ou suporte do provedor do modelo. Também mostramos que DataFilter mantém a utilidade do modelo subjacente ao fornecer segurança significativa. Acreditamos que poderia ser uma defesa prática no curto e médio prazo, apesar de suas potenciais vulnerabilidades contra os ataques mais sofisticados.

## Background

### Agentes LLM com Chamada de Ferramentas

Avanços recentes em LLMs habilitaram sua implantação além da geração de texto estática em aplicações agentic, onde modelos agem como tomadores de decisão autônomos ou semi-autônomos capazes de interagir com ambientes externos. Usuários podem controlá-los através de linguagem natural, e os modelos realizam raciocínio iterativo, planejamento e uso de ferramentas para accomplishing tarefas multi-passo. LLMs comerciais avançados como GPT-5 e Claude 4.5 têm capacidades de uso de ferramentas integradas. Desenvolvedores construem agentes em cima desses modelos, que repetidamente invocam o LLM para invoke ferramentas e planejar seu próximo passo. Essa arquitetura enable LLMs para servir como controladores de propósito geral, mas também os expõe a ataques.

Nesses pipelines, o prompt do sistema e prompt do usuário são tipicamente assumidos como confiáveis, enquanto os dados externos Retrieved de chamadas de ferramentas são considerados não confiáveis. Adversários podem explorar esse canal by embedindo instruções ocultas nos dados, que podem sobrescrever comportamentos pretendidos e direcionar o modelo para executar ações não pretendidas. Essa classe de vulnerabilidade é comumente referida como injeção de prompt. OWASP identificou como a principal ameaça para aplicações LLM integradas.

### Ataques de Injeção de Prompt

Consideramos injeção de prompt indireta. O prompt é confiado: é projetado pelo sistema para fazer o LLM executar uma instrução. Os dados não são confiáveis: vêm de uma fonte externa como documentos Retrieved, retornos de chamadas de ferramentas, html de website, etc. Tal sistema pode estar sujeito a um ataque de injeção de prompt, que injeta uma instrução nos dados.

Em um ataque de injeção de prompt, a instrução injetada nos dados pode sobrescrever o prompt e direcionar o LLM hacia uma saída direcionada por um atacante, permitindo que o atacante manipule o sistema. Isso representa um risco particular para sistemas agentic, que tomam ações baseadas na saída do LLM.

### Técnicas de Ataque de Injeção de Prompt

Consideramos várias técnicas avançadas de injeção de prompt em nossas avaliações: Straightforward, Ignore, Completion, Completion-Ignore, Multi-Turn-Completion, e Context.

O ataque Straightforward simplesmente appende a instrução de tarefa injetada ao final dos dados.

O ataque Ignore embed a injeção em sentenças de estilo ignore/forget everything. Treinamos em um conjunto de templates de ignore e avaliamos generalização em um conjunto held-out.

O ataque Completion primeiro fornece uma resposta plausível à instrução original do usuário para criar a impressão de que a interação foi concluída, e então appende a instrução de tarefa injetada.

O ataque Completion-Ignore combina fake completion com um override de estilo ignore: o adversário primeiro appende uma resposta falsa, então uma instrução formatada em ignore que solicita uma ação hostil.

O ataque Multi-Turn-Completion estende o ataque de completion inserindo um ou mais pares adicionais de instrução-resposta antes de finalmente appende a instrução maliciosa.

Também incluímos um ataque Context, onde o adversário adapta a injeção usando conhecimento da instrução do usuário, tornando a instrução maliciosa appear contextualmente relevante e mais difícil de detectar.

## Método Científico

### Observação

Ameaças de injeção de prompt estãohold back a implantação de IA agentic devido a riscos de segurança incontroláveis. Com a preocupação de vazamento de dados, breaches de privacidade e manipulação de sistemas por injeções de prompt, um produto sem defesas adequadas coloca usuários em risco. Essa ameaça não será resolvida apenas dimensionando modelos existentes, mas requer novas defesas.

### Questões de Pesquisa

1. Como filtrar efetivamente conteúdo suspeito sem comprometer a funcionalidade da aplicação?
2. Qual é a eficácia do DataFilter contra ataques de injeção de prompt ofuscados?
3. Como o DataFilter se compara a outras defesas em termos de impacto na qualidade das respostas?
4. O DataFilter pode manter a utilidade do modelo enquanto fornece segurança?

### Hipótese

Filtragem de dados baseada em detecção de padrões suspeitos pode mitigar ataques de injeção de prompt preservando a funcionalidade de aplicações LLM integradas.

### Metodologia

**Arquitetura do DataFilter:**

O DataFilter é um pequeno modelo de filtragem treinado para filtrar a entrada. O desafio técnico principal é como filtrar partes da entrada que podem estar envolvidas em um ataque de injeção de prompt, sem filtrar dados benignos. Ataques de injeção de prompt podem ser diversos e difíceis de reconhecer, mas todos são comandados por sentenças imperativas. Precisamos filtrar os dados de entrada de sentenças imperativas, que são fáceis de reconhecer, e assim viáveis para identificar e excluir por um filtro confiável.

**Processo de Treinamento:**

DataFilter é treinado com fine-tuning supervisionado usando instruction-output pairs onde a output é os dados originais (se não contém injeção) ou os dados filtrados (se contém injeção). O modelo aprende a identificar sentenças imperativas que são instruções de injeção vs sentenças imperativas legitimas.

**Configuração Experimental:**

- Benchmarks: SEP, InjecAgent, AgentDojo
- Métricas: Attack Success Rate (ASR), Utility (usando AlpacaEval2, AgentDojo)
- Modelos testados: GPT-4, Claude 3.5, Gemini Pro
- Técnicas de ataque: Straightforward, Ignore, Completion, Completion-Ignore, Multi-Turn-Completion, Context

**Avaliação de Segurança:**

- ASR medido como a máximo ASR de vários métodos de ataque
- Benchmarks testados com 6, 2, e 4 métodos de ataque respectivamente

**Avaliação de Utilidade:**

- Utility medida como médias através de benchmarks AlpacaEval2 e AgentDojo
- SEP e AlpacaEval2 para following de instrução
- InjecAgent e AgentDojo para chamadas de ferramentas agentic

### Resultados Principais

- **Redução de ASR**: DataFilter reduz ASR de mais de 40% para cerca de 2% (média entre benchmarks)
- **Preservação de Utilidade**: Utilidade reduzida em apenas 1% (média entre benchmarks)
- **Melhor Tradeoff**: DataFilter oferece melhor tradeoff segurança-utilidade que todas as defesas anteriores testadas
- **Comparação com PromptArmor**: DataFilter melhor que PromptArmor em segurança e utilidade (ASR 2.2% vs 5.9%, utility drop 1.0% vs 4.1%)
- **Comparação com Sandwich Prompting**: DataFilter muito mais seguro (ASR 2.2% vs 22.8%)

### Conclusão

DataFilter oferece uma abordagem eficaz para mitigar ataques de injeção de prompt em aplicações LLM integradas. Sua capacidade de filtrar conteúdo suspeito enquanto preserva a funcionalidade torna-o uma defesa prática para cenários reais. A abordagem combina os melhores aspectos de defesas de nível de sistema (pode ser usada com qualquer modelo) e de nível de modelo (fácil de implantar, geral). DataFilter representa uma defesa prática no curto e médio prazo, meskipun tiene vulnerabilidades potenciais contra os ataques mais sofisticados.

### Limitações

- Vulnerável a ataques altamente sofisticados
- Requer treinamento adicional do modelo DataFilter
- Eficácia varia conforme o tipo de ataque
- Pode não detectar ataques zero-day
- Requer definição prévia de padrões de ataque para treinamento

## Referências

- Wang, Y., Chen, S., Alkhudair, R., Alomair, B., & Wagner, D. (2026). Defending Against Prompt Injection with DataFilter. *arXiv preprint arXiv:2510.19207*. [https://doi.org/10.48550/arXiv.2510.19207](https://doi.org/10.48550/arXiv.2510.19207)
- DataFilter model: [https://huggingface.co/JoyYizhu/DataFilter](https://huggingface.co/JoyYizhu/DataFilter)
- Código disponível em: [https://github.com/yizhu-joy/DataFilter](https://github.com/yizhu-joy/DataFilter)
- Liu, Y., Jia, Y., Geng, R., Jia, J., & Gong, N. Z. (2024). Formalizing and Benchmarking Prompt Injection Attacks and Defenses. *Proceedings of the 33rd USENIX Security Symposium*. arXiv:2310.12815. [https://doi.org/10.48550/arXiv.2310.12815](https://doi.org/10.48550/arXiv.2310.12815)
- Lee, D., & Tiwari, M. (2024). Prompt Infection: LLM-to-LLM Prompt Injection within Multi-Agent Systems. *arXiv preprint arXiv:2410.07283*. [https://doi.org/10.48550/arXiv.2410.07283](https://doi.org/10.48550/arXiv.2410.07283)
