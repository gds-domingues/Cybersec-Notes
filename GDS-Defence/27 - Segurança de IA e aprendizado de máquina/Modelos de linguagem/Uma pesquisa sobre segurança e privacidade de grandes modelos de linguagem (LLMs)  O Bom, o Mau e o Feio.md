---
tipo: artigo
notion_id: 359b843c69aa80dd9e3cf3518092e64e
fonte_url: https://app.notion.com/p/359b843c69aa80dd9e3cf3518092e64e
titulo_original: 'Uma pesquisa sobre segurança e privacidade de grandes modelos de linguagem (LLMs): O Bom, o Mau e o Feio'
caminho_original:
- GDS Defence
- Conteúdo
- Artigos
- Nova base de dados
tags_originais: []
ultima_edicao_origem: '2026-05-13T21:37:30.325Z'
tags:
- area/seguranca-de-ia-e-aprendizado-de-maquina
- tipo/artigo
- origem/gds-defence
- tema/privacidade
- tema/modelos-de-linguagem
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Artigos/Untitled/Uma pesquisa sobre segurança e privacidade de gran 359b843c69aa80dd9e3cf3518092e64e.md
cobertura_conteudo: completa
responsavel: gds_area_27
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar tecnicamente conceitos, resultados e referências; cotejar a síntese com a fonte primária identificada para confirmar escopo e fidelidade.
---

# Uma pesquisa sobre segurança e privacidade de grandes modelos de linguagem (LLMs)  O Bom, o Mau e o Feio

Assuntos: Agentes IA, LLM, Pesquisa, Privacidade
DOI: 10.1016/j.hcc.2024.100211
Publicação: Publicado
Tipo de Estudo: Survey

## Resumo

Modelos de Linguagem Grandes (LLMs), como ChatGPT e Bard, revolucionaram a compreensão e geração de linguagem natural. Eles possuem compreensão profunda de contexto linguístico, capacidade de gerar texto semelhante ao humano, consciência contextual e fortes habilidades de resolução de problemas. LLMs agora oferecem uma ampla gama de aplicações versáteis em vários domínios, desde mecanismos de busca até geração de código, saúde, finanças e educação.

Este artigo apresenta uma revisão abrangente de 281 artigos relacionados à interseção de LLMs com segurança e privacidade, categorizados em três grupos: "The Good" (aplicações beneficentes), "The Bad" (aplicações ofensivas) e "The Ugly" (vulnerabilidades em LLMs). A pesquisa revela que LLMs contribuem mais positivamente do que negativamente para segurança e privacidade, superando métodos tradicionais em muitos cenários.

## Introdução

Modelos de Linguagem Grandes (LLMs) representam uma evolução dos modelos de linguagem. Inicialmente, os modelos de linguagem eram estatísticos e lançaram as bases para a linguística computacional. O advento dos transformadores aumentou significativamente sua escala. Essa expansão, juntamente com o uso de extensos corpora de treinamento e técnicas avançadas de pré-treinamento, é fundamental em áreas como IA para ciência, raciocínio lógico e IA incorporada.

Existem vários LLMs desenvolvidos e lançados em 2023, ganhando popularidade significativa. Exemplos notáveis incluem ChatGPT da OpenAI, LLaMA da Meta AI e Dolly 2.0 da Databricks. O ChatGPT possui uma base de usuários de mais de 180 milhões. LLMs agora oferecem uma ampla gama de aplicações versáteis em vários domínios.

LLMs estão ganhando popularidade dentro da comunidade de segurança. Em fevereiro de 2023, um estudo de pesquisa relatou que o GPT-3 descobriu 213 vulnerabilidades de segurança em um repositório de código. Em contraste, uma das principais ferramentas comerciais no mercado detectou apenas 99 vulnerabilidades.

## Background

Modelos de Linguagem Grandes (LLMs) representam uma evolução dos modelos de linguagem. Esses modelos passam por treinamento extensivo em vastos conjuntos de dados para compreender e produzir texto que imita de perto a linguagem humana. Tipicamente, LLMs são dotados de centenas de bilhões de parâmetros, refinados através do processamento de massivos dados textuais.

Baseado no estudo de Yang, um LLM deve ter pelo menos quatro características principais:

1. Demonstrar compreensão profunda e interpretação de texto em linguagem natural
2. Capacidade de gerar texto semelhante ao humano quando solicitado
3. Exibir consciência contextual considerando fatores como experiência de domínio
4. Exceler em resolução de problemas e tomada de decisão

## Método Científico

### Observação

Modelos de Linguagem Grandes (LLMs), como ChatGPT e Bard, revolucionaram a compreensão e geração de linguagem natural. Eles possuem compreensão profunda de contexto, capacidade de gerar texto semelhante ao humano, consciência contextual e fortes habilidades de resolução de problemas. LLMs agora oferecem uma ampla gama de aplicações versáteis em vários domínios, desde mecanismos de busca até geração de código, saúde, finanças e educação.

### Questões de Pesquisa

1. Como os LLMs causam um impacto positivo na segurança e privacidade em diversos domínios, e que vantagens eles oferecem à comunidade de segurança?
2. Quais riscos e ameaças potenciais surgem do uso de LLMs no contexto de segurança cibernética?
3. Quais vulnerabilidades e fraquezas existem nos LLMs, e como essas vulnerabilidades representam uma ameaça à segurança e privacidade?

### Hipótese

LLMs têm um impacto predominantemente positivo na comunidade de segurança. Especificamente, os LLMs contribuíram tanto para a segurança de código quanto para a segurança e privacidade de dados. A maioria dos pesquisadores concorda que métodos baseados em LLMs superam abordagens tradicionais quando empregados para proteger código ou dados.

### Metodologia

Os autores realizaram uma revisão meticulosa da literatura e reuniram uma coleção de 281 artigos relacionados à interseção de LLMs com segurança e privacidade. Os artigos foram categorizados em três grupos distintos:

1. **The Good**: Artigos destacando aplicações beneficentes à segurança (83 artigos). LLMs foram usados para todo o ciclo de vida do código (codificação segura, geração de casos de teste, detecção de código vulnerável, detecção de código malicioso e correção de código). Em segurança de dados, LLMs foram aplicados para garantir integridade de dados, confidencialidade de dados, confiabilidade de dados e rastreabilidade de dados.
2. **The Bad**: Artigos explorando aplicações que poderiam exercer impactos adversos na segurança (54 artigos). Ataques categorizados em: ataques de nível de hardware (ex: side-channel), ataques de nível de SO (ex: análise de informações de sistemas operacionais), ataques de nível de software (ex: criação de malware), ataques de nível de rede (ex: phishing de rede) e ataques de nível de usuário (ex: desinformação, engenharia social, má conduta científica).
3. **The Ugly**: Artigos focados em vulnerabilidades e defesas em LLMs (144 artigos). Vulnerabilidades categorizadas em: Vulnerabilidades Inerentes ao Modelo de IA (ex: envenenamento de dados, ataques de backdoor, extração de dados de treinamento) e Vulnerabilidades Inerentes a Modelos Não-IA (ex: execução remota de código, injeção de prompt, canais laterais).

### Resultados Principais

- **Impacto Positivo**: LLMs demonstraram desempenho superior a ferramentas comerciais líderes na detecção de vulnerabilidades de segurança. GPT-3 identificou 213 vulnerabilidades (apenas 4 falsos positivos) em um repositório de código, enquanto uma ferramenta comercial líder detectou apenas 99.
- **Impacto Negativo**: Ataques de nível de usuário são os mais prevalentes (32 artigos), devido às habilidades de raciocínio semelhante ao humano dos LLMs. Ataques ameaçam tanto segurança (ex: ataques de malware) quanto privacidade (ex: engenharia social).
- **Vulnerabilidades em LLMs**: Ataques de extração de modelo, extração de parâmetros e similares receberam atenção limitada de pesquisa, permanecendo principalmente teóricos. A vasta escala de parâmetros de LLMs torna abordagens tradicionais menos eficazes.
- **Defesas**: Divididas em estratégias colocadas na arquitetura, aplicadas durante as fases de treinamento (limpeza de corpora, métodos de otimização) e inferência (pré-processamento de instruções, detecção de malícias, pós-processamento de geração).

### Conclusão

O estudo revela que LLMs contribuem mais positivamente do que negativamente para segurança e privacidade. A maioria dos pesquisadores concorda que LLMs superam métodos estado-da-arte quando empregados para proteger código ou dados. Ataques de nível de usuário são os mais prevalentes, em grande parte devido às habilidades de raciocínio semelhante ao humano exibidas pelos LLMs. O trabalho é pioneiro ao resumir o papel de LLMs em segurança e privacidade, cobrindo aspectos de aplicações benéficas, ofensivas, vulnerabilidades e mecanismos de defesa.

### Limitações

- Ataques de extração de modelo e parâmetros receberam atenção limitada de pesquisa, permanecendo principalmente teóricos com exploração prática mínima.
- A vasta escala de parâmetros de LLMs torna abordagens tradicionais menos eficazes.
- A confidencialidade de LLMs poderosos protege-os ainda mais de ataques convencionais.
- Censura estrita de saídas de LLMs desafia até mesmo ataques de caixa-preta de ML.
- Pesquisas sobre o impacto da arquitetura do modelo na segurança de LLMs são escassas, em parte devido aos altos custos computacionais.
- Ajuste fino de instruções seguras, um desenvolvimento recente, requer investigação adicional.
