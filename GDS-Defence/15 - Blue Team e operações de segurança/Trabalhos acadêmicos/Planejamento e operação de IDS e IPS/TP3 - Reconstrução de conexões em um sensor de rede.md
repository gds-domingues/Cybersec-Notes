---
tipo: trabalho-academico
titulo_original: IDS IPS TP3
arquivo_origem: 99 - Anexos/IDS_IPS_TP3.zip
sha256_origem: a14f2ac0b1bd35f2a1e4ea4161665180f0845b2ca8eaf0a7399d6a95e20467f3
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
- area/redes-e-telecomunicacoes
- area/engenharia-de-deteccao-e-threat-hunting
tags:
- area/blue-team-e-operacoes-de-seguranca
- tipo/trabalho-academico
- origem/anexo
- estudo/trabalho
- tema/analise-de-trafego
- tema/ids-ips
classificacao_revisada: true
cobertura_conteudo: completa
responsavel: gds_area_15
estado_pendencia: sem_pendencias_identificadas
pendencias: []
id_pratica: gds-15-c2b82a31f1
titulo_pratica: Reconstrução de conexões em um sensor de rede
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/blue-team-e-operacoes-de-seguranca
- area/engenharia-de-deteccao-e-threat-hunting
- area/purple-team-e-validacao-de-controles
- area/resposta-a-incidentes
- area/inteligencia-de-ameacas-e-osint
- tema/ids-ips
competencias:
- Reconstituir sessões
- Interpretar reputação
pre_requisitos:
- Conexões TCP
- HTTP
entrega_esperada: Cronologia de conexões HTTP e RPC em uma captura didática.
criterios_avaliacao:
- Relaciona cada evento ao fluxo correspondente.
- Explica por que a reputação de um endereço exige confirmação independente.
papel_estudo: trabalho
disciplina: Planejamento e operação de IDS e IPS
etapa: TP3
areas_importadas:
- area/blue-team-e-operacoes-de-seguranca
- area/engenharia-de-deteccao-e-threat-hunting
- area/purple-team-e-validacao-de-controles
- area/resposta-a-incidentes
- area/inteligencia-de-ameacas-e-osint
- area/blue-team
areas_de_origem:
- 02 - Redes e telecomunicações
- 16 - Engenharia de detecção e threat hunting
area_principal: 15 - Blue Team e operações de segurança
ordem_etapa: 30
---
# Planejamento e operação de IDS e IPS · TP3 - Reconstrução de conexões em um sensor de rede

[[00 - Início e mapas/Faculdade/Disciplina - Planejamento e operação de IDS e IPS|Planejamento e operação de IDS e IPS]]  ·  [[15 - Blue Team e operações de segurança/Trabalhos acadêmicos/Planejamento e operação de IDS e IPS/Mapas/Mapa mental - TP3 - Reconstrução de conexões em um sensor de rede|Mapa mental]]

Pacote original: [[99 - Anexos/IDS_IPS_TP3.zip]]. Arquivos internos: 1. SHA-256: a14f2ac0b1bd35f2a1e4ea4161665180f0845b2ca8eaf0a7399d6a95e20467f3.

## Mapas relacionados

- Área principal · [[15 - Blue Team e operações de segurança/Mapa - Blue Team e operações de segurança|Blue Team e operações de segurança]]
- Conexões · [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]  ·  [[16 - Engenharia de detecção e threat hunting/Mapa - Engenharia de detecção e threat hunting|Engenharia de detecção e threat hunting]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/IDS_IPS_TP3. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/IDS_IPS_TP3/main.tex (4841 bytes, SHA-256 3afb7e07a0604a2b403e7106b0a9c6209bacadbb048dee50be00468012c73098)

## main.tex

\titleGM % Título gerado pelo comando personalizado
 % Geração automática do índice

## Desafio
O exercício teve como objetivo aprofundar a análise do tráfego capturado pelo Snort. Para isso, foram reconstruídas conexões completas, avaliadas requisições HTTP e detectadas possíveis atividades maliciosas, como ataques via DCE/RPC ou comunicações com IPs de má reputação.

## Conexão com o Exercício Anterior
Com base na configuração previamente realizada no Snort por meio do arquivo .lua, na qual foram capturados pacotes e gerados alertas simples, este relatório descreve a análise detalhada dos fluxos e protocolos monitorados.

## Objetivos de Aprendizagem
O exercício permitiu que o estudante:

    
- Compreendesse como o Snort reconstrói conexões, observando o fluxo completo dos dados.
    
- Realizasse a análise de tráfego HTTP e identificasse padrões suspeitos.
    
- Detectasse possíveis ataques em protocolos como DCE/RPC.
    
- Classificasse IPs como confiáveis ou suspeitos com base em listas de reputação.

## Parte 1 – Reconstrução de Conexões
No laboratório, foi verificado se a opção de reconstrução de fluxo estava habilitada no Snort.  
Em seguida, foi gerado tráfego de teste, tanto por meio do acesso a sites legítimos quanto por simulações de ataques controlados.  
Nos registros do Snort, observou-se a reconstrução das sessões TCP, incluindo o início, o meio e o fim das conversas.

## Parte 2 – Análise de Tráfego HTTP
O Snort foi configurado para capturar tráfego HTTP.  
Durante os testes, ao acessar sites específicos, foram gerados registros referentes a requisições e respostas HTTP.  
Na análise, foi possível identificar indícios de comportamentos suspeitos, como:

    
- URLs com comprimento excessivo.
    
- Comandos incomuns nos parâmetros das requisições.
    
- Códigos de resposta anormais (ex.: 500 e 403).

## Parte 3 – Detectando DCE/RPC
Foi confirmado que o módulo DCE/RPC estava habilitado no Snort.  
Após simulação de tráfego contendo esse protocolo, observou-se como o Snort tratou as requisições.  
Nos registros, verificou-se a geração de alertas relacionados a atividades suspeitas de DCE/RPC.

## Parte 4 – Classificação por Reputação de IP
O Snort foi configurado para utilizar listas de reputação, com apoio de uma lista estática local.  
Na etapa seguinte, inseriu-se um IP malicioso conhecido no tráfego de teste.  
O Snort classificou corretamente esse IP como suspeito, demonstrando a eficácia da integração com listas de reputação.

## Conclusão
O exercício demonstrou que a análise de fluxos no Snort vai além da simples captura de pacotes.  
Foi possível observar a reconstrução de sessões TCP, a identificação de anomalias em tráfego HTTP, a detecção de tráfego DCE/RPC e a utilização de listas de reputação para a classificação de IPs.  
Esses procedimentos mostraram-se fundamentais para a identificação de atividades anômalas em ambientes corporativos, reforçando a importância da análise aprofundada na segurança de redes.
