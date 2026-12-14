---
tipo: artigo
notion_id: 359b843c69aa8090b43fc55a1b85224d
fonte_url: https://app.notion.com/p/359b843c69aa8090b43fc55a1b85224d
titulo_original: Um protocolo de acordo de chaves semicetralizado integrado a múltiplas técnicas de comunicação segura para sistemas de direção autônoma baseados em LLM
caminho_original:
- GDS Defence
- Conteúdo
- Artigos
- Nova base de dados
tags_originais: []
ultima_edicao_origem: '2026-05-13T21:38:29.698Z'
tags:
- area/seguranca-de-ia-e-aprendizado-de-maquina
- tipo/artigo
- origem/gds-defence
- tema/modelos-de-linguagem
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Artigos/Untitled/Um protocolo de acordo de chaves semicetralizado i 359b843c69aa8090b43fc55a1b85224d.md
cobertura_conteudo: completa
responsavel: gds_area_27
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar tecnicamente conceitos, resultados e referências; cotejar a síntese com a fonte primária identificada para confirmar escopo e fidelidade.
---

# Um protocolo de acordo de chaves semicetralizado integrado a múltiplas técnicas de comunicação segura par

Assuntos: Agentes IA, Criptografia, LLM, Mult Agents
DOI: 10.1016/j.jisa.2025.104012
Publicação: Não iniciada
Tipo de Estudo: Empírico

[[27 - Segurança de IA e aprendizado de máquina/Artigos/Artigo Original|Artigo Original]]

## Resumo

A integração de LLMs em veículos autônomos facilita operações impulsionadas por IA, mas introduz vulnerabilidades no barramento CAN inseguro. Este trabalho propõe um protocolo sem-centralizado de acordos de chaves que combina PUF, CL-PKC, Shamir secret sharing e hash key chains para assegurar comunicação eficiente e flexível.

Resultados mostram que o protocolo é lightweight, altamente seguro e otimizado para ECUs em sistemas LLM-based, eliminando necessidade de chaves de longo prazo e suportando atualização dinâmica. Implementação em Raspberry Pi 4b demonstra viabilidade prática, preenchendo lacuna entre capacidades de IA e segurança veicular.

## Introdução

A integração de tecnologias de inteligência artificial (IA) em direção autônoma tornou-se ampla. Além de algoritmos de aprendizado profundo para planejamento de trajetória e desvio de obstáculos, pesquisas atuais focam na geração e detecção de exemplos adversariais e no uso de processamento de linguagem natural (NLP) para traduzir comandos humanos em comandos de controle veicular.

LLMs em sistemas de comando de voz veiculares (Talk2Drive) operam via telemetria em nuvem, processando informações contextuais (clima, condições da estrada, regras de trânsito, dados de sensores, comandos do motorista) para gerar Language Model Programs (LMPs) que interagem com ECUs do veículo.

No entanto, apesar de avanços em medidas de segurança em nuvem, a comunicação interna do veículo ainda depende fortemente da transmissão de dados em tempo real via sistema CAN bus inseguro. Muitos veículos permanecem vulneráveis a ameaças devido à falta de criptografia e autenticação de identidade no CAN bus.

## Background

### Segurança em Sistemas de Direção Autônoma LLM

Sistemas atuais (Talk2Drive) coletam informações contextuais processadas por LLMs para gerar LMPs que interagem com ECUs. No entanto, a comunicação CAN bus permanece vulnerável a ataques de eavesdropping, forging e impersonation.

### Esquemas de Acordo de Chaves Existentes

Numerosas pesquisas exploraram criptografia, autenticação de mensagens e métodos de acordo de chaves para CAN bus. No entanto, essas abordagens têm limitações:

- **Chaves Simétricas de Longo Prazo**: Risco de vazamento, exposição de conteúdo se comprometidas
- **Métodos Baseados em Certificados**: Requerem armazenamento significativo e computação complexa
- **Negociação Centralizada**: Ponto único de falha; comunicação interrompida se nó central desconectar
- **Falta de Flexibilidade**: Difículdade em gerar chaves de sessão dinâmicas; processo de atualização trabalhoso

## Método Científico

### Observação

A integração de Modelos de Linguagem de Grande Escala (LLMs) em veículos autônomos facilita interações impulsionadas por IA para operações veiculares, mas introduz vulnerabilidades de segurança cibernética. Sistemas atuais de comando de voz baseados em LLM (como Talk2Drive) operam via telemetria em nuvem, mas a comunicação interna do veículo ainda depende do sistema de barramento CAN (Controller Area Network) inseguro, sem criptografia ou autenticação de identidade, deixando ECUs (Electronic Control Units) vulneráveis a ataques como eavesdropping, forging e impersonation.

### Questões de Pesquisa

1. Como assegurar comunicação segura e eficiente no barramento CAN de veículos autônomos baseados em LLM?
2. Esquemas existentes de acordos de chaves sofrem com vazamento de chaves, armazenamento complexo de certificados e pontos únicos de falha; como superar essas limitações?
3. Um protocolo sem-centralizado combinando PUF, CL-PKC, Shamir secret sharing e hash key chains pode prover autenticação robusta e negociação flexível de chaves de sessão?

### Hipótese

Um protocolo sem-centralizado de acordos de chaves que combina autenticação de identidade via Physical Unclonable Functions (PUF), geração de chaves sem certificado (CL-PKC) com Shamir secret sharing, e negociação de chaves de sessão com hash key chains pode assegurar comunicação eficiente e flexível em sistemas de direção autônoma baseados em LLM, eliminando necessidade de chaves simétricas de longo prazo e suportando atualização dinâmica de chaves.

### Conclusão

Este trabalho aborda os desafios urgentes de vulnerabilidades de comunicação interna em sistemas de direção autônoma baseados em LLM. O protocolo sem-centralizado proposto combina autenticação de identidade, geração de chaves sem certificado e negociação de chaves de sessão usando tecnologias avançadas (PUF, CL-PKC, Shamir secret sharing, hash key chains).

O protocolo é lightweight, altamente seguro e otimizado para ECUs veiculares em sistemas LLM-based. Elimina necessidade de chaves simétricas de longo prazo, evita pontos únicos de falha e suporta atualização dinâmica de chaves. Implementação em hardware demonstra viabilidade prática, preenchendo lacuna crítica entre capacidades de IA e segurança cibernética em veículos autônomos.

### Limitações

- **Escopo de Comunicação**: Foco em comunicação interna (CAN bus); comunicação V2V (Vehicle-to-Vehicle) e V2I (Vehicle-to-Infrastructure) não abordada
- **Hardware de Teste**: Avaliação limitada a Raspberry Pi 4b e MCP2515; ECUs veiculares reais podem ter recursos mais restritos
- **Modelos Teóricos**: Oráculo aleatório e AVISPA são modelos abstratos; ataques do mundo real podem explorar vulnerabilidades não cobertas
- **Ameaças LLM**: Foco em segurança de comunicação; vulnerabilidades específicas de LLMs (injeção de prompt, jailbreaking) não abordadas
- **Escala**: Testado em protótipo; implantação em frota real de veículos autônomos requer testes adicionais

## Referências

1. A semi-centralized key agreement protocol integrated multiple security communication techniques for LLM-based autonomous driving system. Journal of Information Security and Applications, 2025. doi:10.1016/j.jisa.2025.104012
2. Talk2Drive: Enabling human-like interaction with LLMs in autonomous vehicles. IEEE Intelligent Transportation Systems Magazine, 2024.
3. Drive Like a Human: Rethinking autonomous driving with LLMs. arXiv, 2023.
4. DriveGPT4: Interpretable end-to-end autonomous driving via large language model. IEEE Robotics and Automation Letters, 2024.
5. Physical layer group key agreement for automotive controller area networks. IEEE Transactions on Vehicular Technology, 2020.
6. Plug-and-secure communication for CAN. CAN Newsletter, 2015.
7. Efficient physical layer key agreement for FlexRay networks. IEEE Transactions on Vehicular Technology, 2020.
8. AVISPA: Automated Validation of Internet Security Protocols and Applications.
9. Shamir's Secret Sharing: How to share a secret. Communications of the ACM, 1979.
10. National Natural Science Foundation of China under grants 62372096.
