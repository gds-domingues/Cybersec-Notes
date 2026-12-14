---
tipo: artigo
notion_id: 359b843c69aa80fbadb5e08c1d011e05
fonte_url: https://app.notion.com/p/359b843c69aa80fbadb5e08c1d011e05
titulo_original: Fortalecendo a Segurança de Senhas com Honeywords e LLMs
caminho_original:
- GDS Defence
- Conteúdo
- Artigos
- Nova base de dados
tags_originais: []
ultima_edicao_origem: '2026-10-30T13:41:06.000Z'
tags:
- area/seguranca-de-ia-e-aprendizado-de-maquina
- tipo/artigo
- origem/gds-defence
- tema/modelos-de-linguagem
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Artigos/Untitled/Fortalecendo a Segurança de Senhas com Honeywords  359b843c69aa80fbadb5e08c1d011e05.md
cobertura_conteudo: completa
responsavel: gds_area_27
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar tecnicamente conceitos, resultados e referências; cotejar a síntese com a fonte primária identificada para confirmar escopo e fidelidade.
---

# Fortalecendo a Segurança de Senhas com Honeywords e LLMs

Assuntos: Criptografia, LLM, LLM Security, Pesquisa, Privacidade, Segurança de Software
DOI: 10.1016/j.jisa.2025.104129
Publicação: Publicado
Tipo de Estudo: Empírico

## Resumo

O aumento da sofisticação de ameaças cibernéticas ampliou a necessidade de soluções inovadoras para proteger sistemas de autenticação. Honeywords, senhas isca inseridas em bancos de dados de credenciais, oferecem detecção precoce de vazamentos, mas métodos tradicionais de geração são ineficazes contra adversários sofisticados.

Este estudo investiga o uso de Large Language Models (LLMs) para gerar senhas seguras e honeywords realistas. Resultados mostram que LLMs produzem senhas tão seguras quanto métodos tradicionais, mas mais memoráveis, além de honeywords que reduzem falsos positivos e negativos mesmo com credenciais parciais do usuário em outras plataformas.

## Introdução

A frequência crescente de vazamentos de credenciais representa uma ameaça crítica à segurança digital. O exemplo mais recente é o "10 billion Rockyou2024 Password Compilation", vazado em 4 de julho de 2024, contendo quase 10 bilhões de senhas em texto plano. Vazamentos de credenciais são responsáveis por uma parcela significativa das tomadas de conta de contas.

Gerenciadores de senhas auxiliam usuários no armazenamento seguro e preenchimento automático de credenciais, mas carecem de detecção proativa de ameaças. Honeywords, introduzidas por Juels e Rivest, incorporam iscas em bancos de dados de credenciais, fornecendo alertas precoces de vazamentos e permitindo ação rápida.

Métodos tradicionais de geração de honeywords são cada vez mais ineficazes contra adversários sofisticados. No entanto, avanços em inteligência artificial (IA), particularmente LLMs, estão revolucionando a geração de honeywords. Usando grandes conjuntos de dados, LLMs criam decoys altamente realistas, tornando muito mais difícil para atacantes distinguir credenciais genuínas de falsas.

## Background

## Método Científico

### Observação

O aumento da sofisticação de ameaças cibernéticas, especialmente vazamentos de bancos de dados de credenciais (como o RockYou2024 com 10 bilhões de senhas em texto plano), exige soluções inovadoras para sistemas de autenticação. Honeywords (senhas isca inseridas em bancos de dados) são uma defesa promissora, mas métodos tradicionais de geração são ineficazes contra atacantes sofisticados.

## Material e Métodos

Esta seção fornece uma visão geral detalhada das estratégias propostas para analisar composições de senhas, gerar e avaliar senhas, e produzir honeywords. Também descreve as metodologias utilizadas, a lógica por trás das abordagens e os conjuntos de dados utilizados para suportar a pesquisa.

**Conjuntos de Dados**:

- RockYou2024 (10 bilhões de senhas vazadas)
- Outros conjuntos de dados públicos de vazamentos de senhas

**Arquitetura Técnica**:

- Modelo duplo: LLMs fine-tunados + técnicas de ciber-engano
- Integração de OpenAI para geração de texto e revisão
- Revisão manual completa de todo o conteúdo gerado por IA

### Questões de Pesquisa

1. LLMs podem gerar senhas seguras que mimetizam padrões de criação humana, mantendo usabilidade?
2. LLMs podem produzir honeywords altamente realistas que reduzem falsos positivos e negativos, mesmo quando atacantes possuem credenciais parciais do usuário?
3. Como equilibrar segurança, usabilidade e capacidade de engano em sistemas de senhas usando LLMs?

### Hipótese

LLMs, com sua capacidade de processamento de linguagem natural e geração de conteúdo, podem revolucionar a geração de senhas e honeywords, produzindo credenciais seguras e memoráveis, além de iscas realistas que dificultam a distinção por atacantes, mesmo com conhecimento parcial de credenciais do usuário.

### Metodologia

**Abordagem de Modelo Duplo**:

- LLMs fine-tunados em datasets de senhas vazadas (incluindo RockYou2024)
- Integração de técnicas de ciber-engano para geração de honeywords
- Uso de OpenAI para geração de texto, honeywords, revisão e edição, com revisão manual completa pelos autores

**Avaliações Realizadas**:

1. **Composição de Senhas**: Análise de padrões de senhas geradas por LLMs vs. senhas criadas por humanos
2. **Força de Senhas**: Testes de resistência a ataques online e offline
3. **Eficácia de Honeywords**: Avaliação de probabilidade de falsos negativos (atacante identifica honeyword como real) e falsos positivos (sistema sinaliza honeyword como ataque quando é legítimo)
4. **Cenários de Ataque**: Testes com atacantes que possuem credenciais parciais do usuário em outras plataformas

**Métricas**:

- Nível de segurança das senhas (comparado a métodos tradicionais)
- Taxa de reuso de senhas entre plataformas
- Realismo das honeywords (capacidade de enganar atacantes)
- Usabilidade (facilidade de memorização para usuários)

## Resultados e Descobertas

Esta seção apresenta descobertas da análise de composição de senhas, resultados de testes de geração de senhas (focando em similaridade e força) e avaliação da eficácia de honeywords.

**Desempenho de Senhas**:

- Senhas geradas por LLMs mimetizam padrões humanos (leet speak, posicionamento de caracteres especiais)
- Nível de segurança comparável a métodos tradicionais
- Maior facilidade de memorização para usuários finais

**Desempenho de Honeywords**:

- Redução significativa de falsos negativos e falsos positivos
- Eficácia mantida mesmo com credenciais parciais do usuário em outras plataformas
- Realismo suficiente para enganar atacantes sofisticados

### Resultados Principais

**Geração de Senhas**:

- LLMs geram senhas com substituições leet (ex: "E" por "3") e posicionamento previsível de números e caracteres especiais, mimetizando padrões humanos
- Senhas geradas por LLMs têm nível de segurança comparável a métodos tradicionais, mas são mais memoráveis
- Modificações estruturais otimizam desempenho contra ataques online e offline

**Eficácia de Honeywords**:

- Modelo proposto reduz significativamente falsos negativos e falsos positivos
- Mesmo quando atacantes possuem credenciais parciais do usuário em outras plataformas, as honeywords mantêm capacidade de engano
- Arquitetura de modelo duplo resolve tensão entre realismo (para enganar atacantes) e usabilidade (para usuários)

**Uso de IA Generativa**:

- OpenAI auxiliou na geração de texto, honeywords, revisão e edição
- Autores revisaram e editaram todo o conteúdo, assumindo responsabilidade total pela publicação final

### Conclusão

LLMs têm potencial transformador para melhorar a geração de senhas e honeywords, equilibrando segurança, usabilidade e capacidade de engano. O estudo demonstra que LLMs podem produzir senhas seguras e memoráveis, além de honeywords realistas que protegem contra acessos não autorizados e ataques baseados em credenciais.

A abordagem de modelo duplo combina capacidades linguísticas de LLMs com técnicas estratégicas de geração de iscas, oferecendo solução robusta para sistemas de autenticação modernos.

### Limitações

- Reuso de senhas entre plataformas ainda pode contornar defesas de honeywords
- Métodos tradicionais de geração de honeywords são ineficazes contra adversários sofisticados
- Necessidade de atualização contínua de datasets de treinamento para acompanhar novos vazamentos de senhas
- LLMs enfrentam limitações de contexto para processar grandes volumes de dados de vazamentos
- Generalização limitada se datasets de treinamento não forem abrangentes

## Discussão

Um desafio persistente em sistemas de honeywords é equilibrar a necessidade de decoys altamente realistas (realismo) com as demandas práticas de sistemas de senhas amigáveis ao usuário (usabilidade). Métodos tradicionais frequentemente sacrificam um pelo outro.

A abordagem proposta resolve essa tensão através de uma arquitetura de modelo duplo que combina LLMs fine-tunados com técnicas de ciber-engano, alcançando equilíbrio entre segurança, usabilidade e capacidade de engano.

## Referências

1. RockYou2024: 10 bilhões de senhas vazadas na maior compilação de todos os tempos – CyberNews.
2. Verizon 2022 Data Breach Investigations Report.
3. Shape Threat Research - Credential Spill Report, 2018.
4. Juels A, Rivest RL. Honeywords: Making password-cracking detectable.
5. Dionysiou A, Vassiliades V, Athanasopoulos E. HoneyGen: Generating Honeywords using representation learning.
6. Sladić M, Valeros V, Catania C, Garcia S. LLM in the Shell: Generative honeypots. IEEE European Symposium on Security, 2024.
7. Umejiaku AP, Dhakal P, Sheng VS. Balancing password security and user convenience: Exploring the potential of prompt engineering.
8. NIST SP 800-63B: Digital Identity Guidelines: Authentication and Lifecycle Management, 2017.
9. Castelluccia C, Dürmuth M, Perito D. Adaptive password strength meters from markov models. NDSS, 2012.
10. MoPHoney: An adaptive honeyword generation system based on Mixture-of-prompts. Journal of Systems Architecture, 2026.
