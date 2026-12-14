---
tipo: trabalho-academico
titulo_original: Threat Inteligence TP1
arquivo_origem: 99 - Anexos/Threat_Inteligence_TP1.zip
sha256_origem: 05693b63846080bd58e9ca369a8c0eb27e82def4899078c5b3c311c7d0066b65
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
- area/governanca-riscos-e-conformidade
tags:
- area/inteligencia-de-ameacas-e-osint
- tipo/trabalho-academico
- origem/anexo
- estudo/trabalho
- tema/inteligencia-de-ameacas
classificacao_revisada: true
cobertura_conteudo: completa
responsavel: gds_area_18
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Cotejar a conversão com o ZIP/PDF original e verificar se tabelas, figuras, código e entregáveis foram preservados.
id_pratica: gds-18-bb98140d25
titulo_pratica: Desenho de um programa de inteligência de ameaças
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/inteligencia-de-ameacas-e-osint
- area/blue-team-e-operacoes-de-seguranca
- area/resposta-a-incidentes
- area/governanca-riscos-e-conformidade
- tema/threat-intelligence
- tema/seguranca-web
competencias:
- Formular perguntas
- Avaliar fontes
pre_requisitos:
- Análise de risco
- Gestão de ativos
entrega_esperada: Plano de inteligência com pergunta prioritária, consumidor e fontes adequadas.
criterios_avaliacao:
- Conecta a pergunta a uma decisão defensiva concreta.
- Define como avaliar a atualidade e a confiança das informações.
papel_estudo: trabalho
disciplina: Inteligência de ameaças
etapa: TP1
temas_anteriores:
- tema/seguranca-web
areas_importadas:
- area/inteligencia-de-ameacas-e-osint
- area/blue-team-e-operacoes-de-seguranca
- area/resposta-a-incidentes
- area/governanca-riscos-e-conformidade
areas_de_origem:
- 22 - Governança, riscos e conformidade
area_principal: 18 - Inteligência de ameaças e OSINT
ordem_etapa: 10
---
# Inteligência de ameaças · TP1 - Desenho de um programa de inteligência de ameaças

[[00 - Início e mapas/Faculdade/Disciplina - Inteligência de ameaças|Inteligência de ameaças]]  ·  [[18 - Inteligência de ameaças e OSINT/Trabalhos acadêmicos/Inteligência de ameaças/Mapas/Mapa mental - TP1 - Desenho de um programa de inteligência de ameaças|Mapa mental]]

Pacote original: [[99 - Anexos/Threat_Inteligence_TP1.zip]]. Arquivos internos: 1. SHA-256: 05693b63846080bd58e9ca369a8c0eb27e82def4899078c5b3c311c7d0066b65.

## Mapas relacionados

- Área principal · [[18 - Inteligência de ameaças e OSINT/Mapa - Inteligência de ameaças e OSINT|Inteligência de ameaças e OSINT]]
- Conexões · [[22 - Governança, riscos e conformidade/Mapa - Governança, riscos e conformidade|Governança, riscos e conformidade]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/Threat_Inteligence_TP1. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/Threat_Inteligence_TP1/main.tex (8563 bytes, SHA-256 8f5c5b897091b0c8107a6053b949528129e64377154da4bfdbc7d31add1da894)

## main.tex

\titleGM % Título gerado pelo comando personalizado
 % Geração automática do índice

## Conceitos Fundamentais de Threat Intelligence

Antes da instalação do MISP, é essencial compreender os conceitos que fundamentam um programa de *Threat Intelligence*, bem como sua relação com operações de segurança e resposta a incidentes.

### O que é um Programa de Threat Intelligence

Um programa de *Threat Intelligence* é um conjunto estruturado de processos, pessoas e tecnologias voltado à coleta, análise, contextualização e disseminação de informações sobre ameaças cibernéticas. Seu objetivo principal é transformar dados técnicos e observações isoladas em inteligência acionável, capaz de apoiar decisões estratégicas, táticas e operacionais de segurança da informação.

Diferentemente de listas estáticas de indicadores, um programa maduro de Threat Intelligence busca entender o comportamento do adversário, seus objetivos, capacidades e métodos, permitindo antecipação e mitigação de riscos.

### Objetivos e Benefícios da Threat Intelligence

Os principais objetivos de um programa de Threat Intelligence incluem:

    
- Antecipar e prevenir ataques cibernéticos;
    
- Apoiar a detecção de atividades maliciosas;
    
- Priorizar riscos com base em contexto e relevância;
    
- Reduzir o tempo de resposta a incidentes;
    
- Apoiar decisões estratégicas de segurança.

Como benefícios diretos, destacam-se:

    
- Redução de falsos positivos;
    
- Melhor uso de recursos do SOC;
    
- Aumento da visibilidade sobre ameaças ativas;
    
- Melhoria contínua da postura defensiva;
    
- Compartilhamento colaborativo de informações.

### Tipos de Dados Utilizados em Threat Intelligence

Um programa de Threat Intelligence utiliza diversos tipos de dados, entre eles:

    
- **IOCs (Indicators of Compromise):** endereços IP, domínios, URLs, hashes de arquivos;
    
- **TTPs (Tactics, Techniques and Procedures):** formas de atuação do adversário;
    
- **Hashes:** identificadores únicos de arquivos maliciosos (MD5, SHA1, SHA256);
    
- **Domínios e URLs:** infraestrutura utilizada para phishing, C2 ou distribuição de malware;
    
- **Artefatos de rede e host:** portas, protocolos, processos e padrões de comportamento.

Esses dados podem ser obtidos por meio de fontes internas, feeds públicos, parceiros confiáveis ou investigações próprias.

### Principais Padrões e Frameworks Utilizados

A Threat Intelligence moderna se apoia em padrões e frameworks amplamente adotados:

    
- **STIX (Structured Threat Information eXpression):** padrão para modelagem e troca de informações de ameaças;
    
- **TAXII (Trusted Automated eXchange of Intelligence Information):** protocolo para transporte de inteligência;
    
- **MITRE ATT\&CK:** base de conhecimento que descreve táticas e técnicas de adversários;
    
- **TLP (Traffic Light Protocol):** modelo para controle de compartilhamento da informação.

Esses padrões garantem interoperabilidade, consistência e segurança no compartilhamento de dados.

### Relação entre Threat Intelligence e Resposta a Incidentes

Threat Intelligence e resposta a incidentes são disciplinas complementares. Enquanto a Threat Intelligence fornece contexto, antecipação e priorização, a resposta a incidentes atua na contenção, erradicação e recuperação.

A inteligência permite:

    
- Detecção mais rápida de incidentes;
    
- Classificação adequada da gravidade;
    
- Escolha de medidas de contenção mais eficazes;
    
- Aprendizado contínuo a partir de incidentes passados.

Da mesma forma, incidentes reais retroalimentam o programa de Threat Intelligence, enriquecendo a base de conhecimento.

% ==============================
% Parte 2 – Instalação do MISP
% ==============================

## Parte 2 – Instalação do MISP

Esta seção descreve de forma resumida os passos seguidos para a instalação do MISP em ambiente de laboratório, conforme orientações do professor.

### Preparação do Ambiente

Antes da instalação, foram realizadas as seguintes ações:

    
- Utilização de máquina virtual limpa;
    
- Verificação de permissões de *root* ou *sudo*;
    
- Atualização completa do sistema operacional.

#### Atualização do Sistema

```bash
apt update && apt upgrade -y
```
### Instalação dos Componentes Necessários

O MISP depende de diversos serviços para funcionamento adequado, incluindo:

    
- Servidor web (Apache ou Nginx);
    
- Banco de dados (MariaDB);
    
- PHP e extensões;
    
- Redis;
    
- Ferramentas auxiliares e bibliotecas.

Esses componentes foram instalados automaticamente por meio do script oficial.

### Instalação do MISP

A instalação do MISP foi realizada utilizando o script automatizado oficial recomendado:

    
- Download do script de instalação;
    
- Execução com privilégios elevados;
    
- Acompanhamento das etapas e resolução de dependências.

```bash
bash INSTALL.sh
```
### Validação da Instalação

Após a instalação, foram realizadas as seguintes verificações:

    
- Verificação do status dos serviços;
    
- Acesso à interface web via navegador;
    
- Confirmação da exibição da tela de login do MISP;
    
- Análise de logs em caso de mensagens de erro.

0.5cm
**Espaço reservado para imagem ilustrativa (tela de login do MISP):**
figure[H]
    \centering
    % login_misp.png
    Tela de login do MISP após instalação
figure

### Observações Importantes

Durante o processo, foram observados os seguintes pontos:

    
- A instalação automatizada reduz erros manuais;
    
- Ajustes podem ser necessários conforme a distribuição Linux;
    
- A validação final é essencial antes de iniciar configurações avançadas.

### Entrega

Como entrega desta etapa, foi produzido:

    
- Vídeo demonstrando o terminal com os principais passos da instalação;
    
- Acesso à interface web do MISP com tela de login visível;
    
- Confirmação de que o ambiente está pronto para configuração;
    
- Relatório contendo conceitos fundamentais, resumo da instalação e comandos utilizados.
