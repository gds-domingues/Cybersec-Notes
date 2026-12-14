---
tipo: trabalho-academico
titulo_original: IDS IPS —  TP2
arquivo_origem: 99 - Anexos/IDS_IPS___TP2.zip
sha256_origem: 15bd1c84ad639c2b46b45c21962ecfb2ed14009132285a9dbc750de442429304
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
id_pratica: gds-15-a2c321b9f6
titulo_pratica: Leitura de pacotes e registros do Snort
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/blue-team-e-operacoes-de-seguranca
- area/engenharia-de-deteccao-e-threat-hunting
- area/purple-team-e-validacao-de-controles
- area/resposta-a-incidentes
- area/inteligencia-de-ameacas-e-osint
- tema/ids-ips
competencias:
- Interpretar protocolos
- Comparar fontes
pre_requisitos:
- Camadas de rede
- Noções de IDS
entrega_esperada: Tabela que relaciona pacotes de exemplo, campos decodificados e registros do sensor.
criterios_avaliacao:
- Identifica protocolo e direção da comunicação em cada linha.
- Documenta as diferenças entre o pacote observado e o registro gerado.
papel_estudo: trabalho
disciplina: Planejamento e operação de IDS e IPS
etapa: TP2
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
ordem_etapa: 20
---
# Planejamento e operação de IDS e IPS · TP2 - Leitura de pacotes e registros do Snort

[[00 - Início e mapas/Faculdade/Disciplina - Planejamento e operação de IDS e IPS|Planejamento e operação de IDS e IPS]]  ·  [[15 - Blue Team e operações de segurança/Trabalhos acadêmicos/Planejamento e operação de IDS e IPS/Mapas/Mapa mental - TP2 - Leitura de pacotes e registros do Snort|Mapa mental]]

Pacote original: [[99 - Anexos/IDS_IPS___TP2.zip]]. Arquivos internos: 1. SHA-256: 15bd1c84ad639c2b46b45c21962ecfb2ed14009132285a9dbc750de442429304.

## Mapas relacionados

- Área principal · [[15 - Blue Team e operações de segurança/Mapa - Blue Team e operações de segurança|Blue Team e operações de segurança]]
- Conexões · [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]  ·  [[16 - Engenharia de detecção e threat hunting/Mapa - Engenharia de detecção e threat hunting|Engenharia de detecção e threat hunting]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/IDS_IPS___TP2. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/IDS_IPS___TP2/main.tex (4757 bytes, SHA-256 837691e84efdfd7ed7e6567b34fa1d48abc3a6763d1e4ebc98f15c53bc467546)

## main.tex

\titleGM % Título gerado pelo comando personalizado
 % Geração automática do índice

Parte 1 – Configuração básica com .lua

**Arquivo editado:** /usr/local/etc/snort/snort.lua 

**Configurações realizadas:**

    
- **Interface de rede monitorada:** enp0s3
    
- **Diretório de regras:** /usr/local/etc/snort/rules/ (mesmo sem regras customizadas)
    
- **Política de logs:** logs armazenados em /var/log/snort/, com alerta básico para pacotes suspeitos

**Comando utilizado para iniciar o Snort:**
lstlisting[language=bash]
sudo /usr/local/snort/bin/snort -c /usr/local/etc/snort/snort.lua -i enp0s3
lstlisting

## Parte 2 – Captura de pacotes

    
- O modo de captura foi ativado utilizando a camada **DAQ** (afpacket em modo inline).  
    
- Observação da captura: Snort começou a registrar pacotes de rede em tempo real.  
    
- Duração da captura: 30 segundos.  
    
- Logs gerados: arquivos de alerta e registros básicos em /var/log/snort/.  

## Parte 3 – Decodificação e análise

**Observações realizadas a partir dos logs:**

    
- **Cabeçalhos analisados:**
    

        
- **Ethernet:** endereços MAC de origem e destino, tipo de protocolo.
        
- **IP:** endereços IP de origem e destino, protocolo IP (TCP/UDP).
        
- **TCP/UDP:** portas de origem e destino, flags TCP, tamanho dos pacotes.
    

    
- **Separação entre camadas de rede:** foi possível identificar claramente a camada de enlace (Ethernet), rede (IP) e transporte (TCP/UDP).  
    
- **Exemplo de pacote analisado:** um pacote TCP de conexão HTTP entre a máquina local e um servidor da rede foi completamente decodificado, mostrando endereço MAC, IP, portas e flags TCP (SYN/ACK).  

## Parte 4 – Inspeção de protocolos

    
- Protocolos reconhecidos durante a captura: HTTP, DNS, ARP
    
- Observações:
    

        
- Snort consegue identificar nomes de protocolos mesmo sem inspeção profunda dos dados.
        
- Dados de protocolos como HTTP apareceram nos logs indicando solicitações GET e POST.
        
- DNS mostrou consultas e respostas para resolução de nomes na rede.
    

    
- Descrição simples da inspeção: Snort monitora o tráfego em tempo real, identifica protocolos de rede e transporte, e registra eventos que possam indicar atividade suspeita.

## Conclusão

    
- O Snort foi configurado com sucesso para monitorar a interface de rede enp0s3.  
    
- A captura de pacotes demonstrou a capacidade de identificar cabeçalhos, separar camadas de rede e registrar logs.  
    
- A inspeção de protocolos permitiu observar interações básicas de HTTP, DNS e ARP.  
    
- Este laboratório forneceu uma visão prática de como o Snort atua como IDS (Intrusion Detection System) em tempo real.
