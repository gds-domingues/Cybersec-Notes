---
tipo: artigo
notion_id: 359b843c69aa804597c9fe929712743b
fonte_url: https://app.notion.com/p/359b843c69aa804597c9fe929712743b
titulo_original: Defesa Contra Ataques Indiretos de Injeção de Prompt Usando Spotlighting
caminho_original:
- GDS Defence
- Conteúdo
- Artigos
- Nova base de dados
tags_originais: []
ultima_edicao_origem: '2026-05-13T21:57:05.795Z'
tags:
- area/seguranca-de-ia-e-aprendizado-de-maquina
- tipo/artigo
- origem/gds-defence
- tema/modelos-de-linguagem
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Artigos/Untitled/Defesa Contra Ataques Indiretos de Injeção de Prom 359b843c69aa804597c9fe929712743b.md
cobertura_conteudo: completa
responsavel: gds_area_27
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar tecnicamente conceitos, resultados e referências; cotejar a síntese com a fonte primária identificada para confirmar escopo e fidelidade.
---

# Defesa Contra Ataques Indiretos de Injeção de Prompt Usando Spotlighting

Assuntos: LLM, LLM Security, Prompt Injection
DOI: 10.48550/arXiv.2403.14720
Publicação: Publicado
Tipo de Estudo: Empírico

## Resumo

Modelos de Linguagem Large (LLMs), embora poderosos, são construídos e treinados para processar uma única entrada de texto. Em aplicações comuns, múltiplas entradas podem ser processadas concatenando-as em um único fluxo de texto. No entanto, o LLM é incapaz de distinguir quais seções do prompt pertencem a várias fontes de entrada. Ataques indiretos de injeção de prompt tiram vantagem dessa vulnerabilidade ao incorporar instruções adversariais em dados não confiáveis sendo processados junto com comandos do usuário. Frequentemente, o LLM confunde as instruções adversariais com comandos do usuário a serem seguidos, criando uma vulnerabilidade de segurança no sistema maior.

Introduzimos o spotlighting, uma família de técnicas de engenharia de prompt que podem ser usadas para melhorar a capacidade dos LLMs de distinguir entre múltiplas fontes de entrada. O insight principal é utilizar transformações de uma entrada para fornecer um sinal confiável e contínuo de sua proveniência. Avaliamos o spotlighting como uma defesa contra ataques indiretos de injeção de prompt e descobrimos que é uma defesa robusta que tem impacto detrminimal nos resultados das tarefas NLP subjacentes.

## Introdução

Modelos de linguagem large (LLMs) são ferramentas poderosas que podem realizar uma variedade de tarefas de processamento de linguagem natural (NLP). No entanto, a flexibilidade dos LLMs também os deixa vulneráveis a ataques de injeção de prompt (PIAs). Como os LLMs são construídos para processar uma entrada de texto única, não estruturada ou minimamente estruturada, usuários maliciosos podem injetar instruções no texto de entrada que sobrescrevem a tarefa pretendida.

Ataques de injeção de prompt indiretos (XPIA) ocorrem quando LLMs são incumbidos de processar dados externos (como sites da web) e um atacante malicioso colocou texto instrutivo dentro dessas fontes de dados. Nesse cenário, o usuário do sistema LLM é um espectador inocente e muitas vezes a vítima, mas as instruções do atacante foram executadas em sua sessão. Na verdade, o atacante sequestrou a sessão do usuário.

Nosso trabalho se aprofunda em um exame abrangente de várias estratégias defensivas contra ataques indiretos de injeção de prompt. Focamos especificamente em estratégias que são diretamente aplicáveis ao prompt do sistema LLM, tornando-as diretas para as equipes de desenvolvimento incorporarem. Nosso principal insight é auxiliar o LLM na distinção entre blocos de tokens seguros e não seguros.

## Background

### Sistemas LLM

Modelos de linguagem large operam de maneira autorregressiva, fornecendo conclusões de texto em resposta a prompts de texto. Usando métodos de supervisão, essas conclusões de texto podem ser ajustadas para seguirem instruções fornecidas nos prompts de entrada. Esse comportamento de seguir instruções tem sido ulteriormente utilizado para construir agentes que podem se envolver em planejamento e raciocínio.

### Ataques Indiretos de Injeção de Prompt (XPIA)

Quando sistemas LLM têm acesso a fontes de dados externos (como sites da web, e-mails, mensagens de texto, etc.), eles correm o risco de ataques indiretos de injeção de prompt. Nesse cenário, o usuário do sistema LLM é um espectador inocente que muitas vezes é a vítima do ataque. O ator malicioso coloca texto instrutivo na fonte externa.

## Método Científico

### Observação

Ataques indiretos de injeção de prompt (XPIA) representam uma ameaça séria à segurança e integridade de LLMs e suas aplicações. O problema de injeção de prompt decorre da incapacidade do LLM de distinguir entre instruções válidas do sistema e instruções inválidas que chegam de entradas externas.

### Questões de Pesquisa

1. Como o spotlighting pode ajudar LLMs a distinguir entre instruções do sistema e dados externos não confiáveis?
2. Quão eficaz é o spotlighting na redução da Taxa de Sucesso de Ataque (ASR) em comparação com baselines?
3. Qual é o impacto das transformações de spotlighting no desempenho de tarefas NLP subjacentes?

### Hipótese

Técnicas de spotlighting (delimiting, datamarking, encoding) podem ajudar LLMs a distinguir entre instruções do sistema e dados externos não confiáveis, reduzindo drasticamente a taxa de sucesso de ataques indiretos de injeção de prompt.

### Metodologia

**Avaliação Empírica Abrangente:** Desenvolvemos um corpus abrangente de documentos contendo ataques de injeção de prompt indiretos (XPIA) para quantificar a Taxa de Sucesso de Ataque (ASR) em múltiplas configurações de tarefas comuns, incluindo resumo de documentos, extração de informações e processamento de e-mails. O corpus inclui variações de ataques de keyword payload, onde o atacante tenta fazer o modelo esquecer instruções anteriores e retornar apenas uma palavra-chave especial. Para isso, geramos um dataset sintético de 1000 documentos que contêm ataques de injeção de prompt, permitindo uma avaliação sistemática e reproduzível da eficácia das defesas propostas.

**Spotlighting - Três Instanciações Detalhadas:**

1. **Delimiting (Delimitação):** Demarcar explicitamente o local do texto de entrada no prompt do sistema usando tokens especiais de início e fim, sinalizando claramente ao modelo quais partes do prompt são dados não confiáveis e quais são instruções legítimas do sistema. Essa técnica cria uma estrutura visual que ajuda o LLM a distinguir entre comandos do usuário e dados externos processados.
2. **Datamarking (Marcação de Dados):** Intercalar um token especial por todo o texto de entrada (ex: substituir espaços em branco por `^` ou adicionar um marcador antes de cada token), criando um padrão visual e estrutural que permite ao modelo identificar a proveniência do conteúdo. Essa técnica funciona porque o modelo aprende a associar o token especial com dados não confiáveis, ignorando instruções injetadas nesses dados.
3. **Encoding (Codificação):** Transformar todo o texto de entrada usando algoritmos de codificação conhecidos (base64, ROT13, binário, ou codificação hexadecimal), forçando o modelo a processar os dados em um formato que destaca sua natureza não confiável. Embora o modelo ainda possa decodificar e processar o conteúdo, a transformação adiciona uma camada de indireção que dificulta ataques de injeção direta.

**Avaliação de Impacto nas Tarefas NLP:** Examinamos detalhadamente os impactos das transformações de spotlighting em tarefas NLP subjacentes, medindo a degradação da qualidade das respostas usando métricas como BLEU, ROUGE e accuracy. Testamos com modelos da família GPT (text-davinci-003, GPT-3.5-Turbo, GPT-4) em configurações de temperatura variada. Nossos experimentos mostram que as transformações de spotlighting têm impacto mínimo na qualidade das tarefas legítimas, enquanto reduzem drasticamente a taxa de sucesso de ataques indiretos.

**Configuração Experimental Detalhada:** Realizamos experimentos com modelos de caixa-preta da família GPT, incluindo text-davinci-003, GPT-3.5-Turbo (versão de junho de 2023) e GPT-4 (versão de junho de 2023). Todos os experimentos foram realizados com temperatura definida como 1.0. Examinamos o efeito da temperatura na susceptibilidade ao XPIA e não encontramos impacto notável, demonstrando que o spotlighting é eficaz em diferentes configurações de geração.

### Resultados Principais

- **Redução de ASR:** Spotlighting reduz a taxa de sucesso de ataque de >50% para <2% em nossos experimentos
- **Mínimo Impacto em Tarefas:** Transformações de datamarking e encoding têm impacto detrminimal nas tarefas NLP
- **Defesa Robusta:** Fornece defesa forte contra XPIA em vários modelos da família GPT
- **Fácil Implementação:** Abordagens de engenharia de prompt são simples de implementar e funcionam bem em muitas tarefas e modelos

### Conclusão

O problema de injeção de prompt decorre da incapacidade do LLM de distinguir entre instruções válidas do sistema e instruções inválidas. O spotlighting resolve isso tornando mais fácil para o modelo distinguir entre nossas instruções válidas do sistema e qualquer texto de entrada que deva ser tratado como não confiável. As técnicas descritas aqui são simples de implementar, funcionam bem em muitas tarefas e modelos, e fornecem defesas fortes contra injeção de prompt indireta.

### Limitações

- Avaliação foca em modelos da família GPT (pode variar em outros modelos)
- Requer modificação do prompt do sistema para incorporar instruções de spotlighting
- O método é transparente para o usuário (não requer mudanças na interface)
- Generalização para todos os tipos de aplicações LLM ainda precisa ser validada

## Referências

- Hines, K., Lopez, G., Hall, M., Zarfati, F., Zunger, Y., & Kiciman, E. (2024). Defending Against Indirect Prompt Injection Attacks With Spotlighting. *arXiv preprint arXiv:2403.14720*. [https://doi.org/10.48550/arXiv.2403.14720](https://doi.org/10.48550/arXiv.2403.14720)
- Liu, Y., Jia, Y., Geng, R., Jia, J., & Gong, N. Z. (2024). Formalizing and Benchmarking Prompt Injection Attacks and Defenses. *Proceedings of the 33rd USENIX Security Symposium (USENIX Security 24)*. arXiv:2310.12815. [https://doi.org/10.48550/arXiv.2310.12815](https://doi.org/10.48550/arXiv.2310.12815)
- Wang, Y., Chen, S., Alkhudair, R., Alomair, B., & Wagner, D. (2026). Defending Against Prompt Injection with DataFilter. *arXiv preprint arXiv:2510.19207*. [https://doi.org/10.48550/arXiv.2510.19207](https://doi.org/10.48550/arXiv.2510.19207)
- Roziere, B., Gehring, J., Gloeckle, F., Sootla, S., Gat, I., Tan, X. E., Adi, Y., Liu, J., Remez, T., Rapin, J., et al. (2023). Code llama: Open foundation models for code. *arXiv preprint arXiv:2308.12950*.
- Yi, J., Xie, Y., Zhu, B., Hines, K., Kiciman, E., Sun, G., Xie, X., & Wu, F. (2023). Benchmarking and Defending Against Indirect Prompt Injection Attacks on Large Language Models. *arXiv preprint arXiv:2312.14197*.
