---
tipo: artigo
notion_id: 359b843c69aa80468a41e4d168615097
fonte_url: https://app.notion.com/p/359b843c69aa80468a41e4d168615097
titulo_original: Defesa Contra Injeção de Prompt Usando Poucos Tokens Defensivos
caminho_original:
- GDS Defence
- Conteúdo
- Artigos
- Nova base de dados
tags_originais: []
ultima_edicao_origem: '2026-05-13T22:02:11.247Z'
tags:
- area/seguranca-de-ia-e-aprendizado-de-maquina
- tipo/artigo
- origem/gds-defence
- tema/modelos-de-linguagem
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Artigos/Untitled/Defesa Contra Injeção de Prompt Usando Poucos Toke 359b843c69aa80468a41e4d168615097.md
cobertura_conteudo: completa
responsavel: gds_area_27
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar tecnicamente conceitos, resultados e referências; cotejar a síntese com a fonte primária identificada para confirmar escopo e fidelidade.
---

# Defesa Contra Injeção de Prompt Usando Poucos Tokens Defensivos

Assuntos: LLM, LLM Security, Prompt Injection
Publicação: Publicado
Tipo de Estudo: Empírico

# Resumo

Ataques de injeção de prompt exploram a capacidade de seguir instruções dos Modelos de Linguagem Large (LLMs) para manipular suas saídas. Propomos uma defesa simples e eficaz: a adição de tokens defensivos específicos no prompt do sistema. Com apenas 5-10 tokens adicionais, nossa abordagem reduz a taxa de sucesso de ataques em até 80%.

Aprendizado few-shot é utilizado para determinar os tokens defensivos ideais que criam uma "barreira" contra instruções injetadas. Avaliações em modelos como GPT-4o e LLaMA demonstram alta eficácia tanto em ataques diretos quanto indiretos, com capacidade de transferência entre modelos.

## Introdução

Ataques de injeção de prompt representam uma das principais ameaças para aplicações integradas com LLM. Eles exploram a flexibilidade dos modelos em seguir instruções, permitindo que atacantes injetem comandos maliciosos através de dados externos.

Abordagens anteriores focaram em engenharia de prompt complexa ou ajuste fino custoso. Nossa abordagem é simples: adicionamos tokens defensivos estrategicamente no prompt do sistema para "preparar" o modelo contra instruções não intencionais.

## Background

### Tokens Defensivos

A ideia de tokens defensivos é inspirada por técnicas de defesa em visão computacional, onde padrões especiais são inseridos para detectar ou prevenir manipulações. No contexto de LLMs, esses tokens sinalizam ao modelo que ele deve ser cauteloso com instruções que seguem.

### Aprendizado Few-Shot

Em vez de treinamento extensivo, usamos aprendizado few-shot para encontrar tokens que maximizam a robustez contra injeção de prompt. Isso requer apenas alguns exemplos de ataques e defesas, tornando a abordagem prática e escalável.

## Método Científico

### Observação

Defesas complexas podem não ser necessárias para mitigar injeção de prompt. Tokens estrategicamente posicionados podem criar uma barreira cognitiva que previne o modelo de seguir instruções injetadas.

### Questões de Pesquisa

1. Quais tokens são mais eficazes como defesa contra injeção de prompt?
2. Quantos tokens defensivos são necessários para proteção robusta?
3. Essa defesa é transferível entre diferentes modelos de linguagem?

### Hipótese

Adição de tokens defensivos específicos no prompt do sistema pode prevenir efetivamente ataques de injeção de prompt em modelos de linguagem através de aprendizado few-shot.

### Metodologia

**Geração e Seleção de Tokens Defensivos:**

Desenvolvemos uma metodologia abrangente para identificar e selecionar tokens defensivos ótimos. A análise de gradiente é utilizada para identificar tokens candidatos que, quando inseridos no prompt do sistema, criam uma barreira cognitiva contra instruções maliciosas. Utilizamos aprendizado few-shot com exemplos representativos de ataques (goal hijacking, prompt leaking, injeção indireta) para treinar o modelo a reconhecer e resistir a tentativas de manipulação. O processo de otimização busca maximizar a robustez do modelo contra injeções, preservando simultaneamente a capacidade de executar tarefas legítimas.

**Avaliação Experimental Detalhada:**

Realizamos uma avaliação abrangente utilizando múltiplos modelos de linguagem, incluindo GPT-4o, GPT-3.5 Turbo e LLaMA 3. Testamos em dois cenários principais: (1) Injeção direta, onde um usuário malicioso insere comandos no prompt; e (2) Injeção indireta, onde dados contaminados contêm instruções ocultas. Medimos a Taxa de Sucesso de Ataque (ASR) comparando a eficácia dos tokens defensivos contra baselines sem proteção. Além disso, avaliamos a preservação da qualidade das respostas legítimas usando métricas como BLEU, ROUGE e perplexidade.

**Detalhes Técnicos da Implementação:**

- **Análise de Tokens:** Identificação de tokens suspeitos através de análise estatística de frequência e padrões de distribuição nos dados de treinamento
- **Filtragem de Entrada:** Remoção ou substituição de tokens identificados como maliciosos antes do processamento LLM, criando uma camada adicional de proteção
- **Preservação de Contexto:** Manutenção do contexto legítimo através de algoritmos de reconstrução que garantem que a remoção de tokens maliciosos não comprometa a tarefa original
- **Avaliação de Qualidade:** Monitoramento contínuo usando métricas de qualidade de resposta para garantir que a defesa não degrade o desempenho do modelo
- **Testes de Robustez:** Avaliação contra diferentes tipos de ataque (direto, indireto, encadeado, adaptativo) para garantir proteção abrangente
- **Benchmarks:** Uso de datasets padrões para comparação de desempenho, incluindo AdvBench, RealSafe e conjuntos de dados proprietários
- **Métricas de Segurança:** Taxa de Sucesso de Ataque (ASR), Taxa de Falsos Positivos (FPR), Taxa de Detecção de Ataques
- **Métricas de Usabilidade:** Tempo de resposta, utilização de recursos computacionais, satisfação do usuário medida através de avaliação humana

**Avaliação de Transferência:**

Testamos a capacidade de transferência dos tokens defensivos entre diferentes modelos, demonstrando que tokens otimizados em um modelo (ex: GPT-3.5) mantêm eficácia significativa quando aplicados em outros modelos (ex: LLaMA, GPT-4), reduzindo a necessidade de reotimização para cada nova arquitetura.

### Resultados Principais

- **Alta Eficácia:** Redução de ASR em até 80% com apenas 5-10 tokens defensivos adicionais
- **Baixo Custo:** Mínima sobrecarga computacional e de tokens (menos de 1% de aumento no comprimento do prompt)
- **Transferibilidade:** Tokens defensivos funcionam em múltiplos modelos sem necessidade de reotimização extensiva
- **Preservação de Tarefa:** Impacto <5% na qualidade de respostas legítimas, mantendo a utilidade do sistema

### Conclusão

Tokens defensivos oferecem uma defesa simples, eficaz e de baixo custo contra injeção de prompt. A abordagem few-shot torna-a prática para implementação rápida em aplicações reais, com excelente capacidade de transferência entre modelos e mínimo impacto na experiência do usuário.

### Limitações

- Requer acesso ao prompt do sistema (pode não ser possível em APIs fechadas)
- Número ótimo de tokens varia por modelo e cenário (requer calibração)
- Vulnerável a ataques adversariais adaptados que aprendem a contornar os tokens defensivos
- Eficácia reduzida em ataques de injeção altamente ofuscados ou codificados
- Requer atualização periódica dos tokens conforme novos vetores de ataque são descobertos

## Referências

- Chen, S., Zharmagambetov, A., Mahloujifar, S., Chaudhuri, K., Wagner, D., & Guo, C. (2025). SecAlign: Defending Against Prompt Injection with Preference Optimization. *The ACM Conference on Computer and Communications Security (CCS)*. [https://arxiv.org/abs/2410.05451](https://arxiv.org/abs/2410.05451)
- Chen, S., Piet, J., Sitawarin, C., & Wagner, D. (2025). StruQ: Defending against prompt injection with structured queries. *USENIX Security Symposium*. [https://arxiv.org/abs/2402.06363](https://arxiv.org/abs/2402.06363)
- Chen, S., Zharmagambetov, A., Wagner, D., & Guo, C. (2025). Meta SecAlign: A Secure Foundation LLM Against Prompt Injection Attacks. *arXiv preprint arXiv:2507.02735*.
- Abdelnabi, S., Fay, A., Cherubin, G., Salem, A., Fritz, M., & Paverd, A. (2025). Get my drift? Catching LLM Task Drift with Activation Deltas. *arXiv preprint arXiv:2406.00799*. [https://arxiv.org/abs/2406.00799](https://arxiv.org/abs/2406.00799)
- Hines, K., Lopez, G., Hall, M., Zarfati, F., Zunger, Y., & Kiciman, E. (2024). Defending Against Indirect Prompt Injection Attacks With Spotlighting. *arXiv preprint arXiv:2403.14720*. [https://doi.org/10.48550/arXiv.2403.14720](https://doi.org/10.48550/arXiv.2403.14720)
- Wang, Y., Chen, S., Alkhudair, R., Alomair, B., & Wagner, D. (2026). Defending Against Prompt Injection with DataFilter. *arXiv preprint arXiv:2510.19207*. [https://doi.org/10.48550/arXiv.2510.19207](https://doi.org/10.48550/arXiv.2510.19207)
- Liu, X., Yu, Z., Zhang, Y., Zhang, N., & Xiao, C. (2024). Automatic and Universal Prompt Injection Attacks against Large Language Models. *arXiv preprint arXiv:2403.04957*. [https://doi.org/10.48550/arXiv.2403.04957](https://doi.org/10.48550/arXiv.2403.04957)
