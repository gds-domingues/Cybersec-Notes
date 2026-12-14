---
tipo: trabalho-academico
titulo_original: IDS IPS —  TP1
arquivo_origem: 99 - Anexos/IDS_IPS___TP1.zip
sha256_origem: 080df68a78b716af09bc6c303bee3799153c32ae97b3327679afba60d8a2bc3e
estado_documento: material-importado
quantidade_arquivos: 1
areas_relacionadas:
- area/redes-e-telecomunicacoes
- area/engenharia-de-deteccao-e-threat-hunting
tags:
- area/blue-team-e-operacoes-de-seguranca
- tipo/trabalho-academico
- origem/anexo
- tecnologia/siem
- estudo/trabalho
- tema/ids-ips
classificacao_revisada: true
cobertura_conteudo: completa
responsavel: gds_area_15
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Cotejar a conversão com o ZIP/PDF original e verificar se tabelas, figuras, código e entregáveis foram preservados.
id_pratica: gds-15-b3354f242e
titulo_pratica: Escolha entre detecção e prevenção
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/blue-team-e-operacoes-de-seguranca
- area/engenharia-de-deteccao-e-threat-hunting
- area/purple-team-e-validacao-de-controles
- area/resposta-a-incidentes
- area/inteligencia-de-ameacas-e-osint
- tema/siem
- tema/ids-ips
- tema/seguranca-web
competencias:
- Comparar IDS e IPS
- Analisar disponibilidade
pre_requisitos:
- Redes TCP/IP
- Controle de tráfego
entrega_esperada: Parecer sobre o uso de alertas ou bloqueio em dois serviços de criticidade diferente.
criterios_avaliacao:
- Explica a diferença de impacto de uma decisão incorreta em cada serviço.
- Justifica a escolha por requisitos de disponibilidade e visibilidade.
papel_estudo: trabalho
disciplina: Planejamento e operação de IDS e IPS
etapa: TP1
temas_anteriores:
- tema/seguranca-web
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
ordem_etapa: 10
---
# Planejamento e operação de IDS e IPS · TP1 - Escolha entre detecção e prevenção

[[00 - Início e mapas/Faculdade/Disciplina - Planejamento e operação de IDS e IPS|Planejamento e operação de IDS e IPS]]  ·  [[15 - Blue Team e operações de segurança/Trabalhos acadêmicos/Planejamento e operação de IDS e IPS/Mapas/Mapa mental - TP1 - Escolha entre detecção e prevenção|Mapa mental]]

Pacote original: [[99 - Anexos/IDS_IPS___TP1.zip]]. Arquivos internos: 1. SHA-256: 080df68a78b716af09bc6c303bee3799153c32ae97b3327679afba60d8a2bc3e.

## Mapas relacionados

- Área principal · [[15 - Blue Team e operações de segurança/Mapa - Blue Team e operações de segurança|Blue Team e operações de segurança]]
- Conexões · [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]  ·  [[16 - Engenharia de detecção e threat hunting/Mapa - Engenharia de detecção e threat hunting|Engenharia de detecção e threat hunting]]

Os originais extraídos estão sob 99 - Anexos/Extraídos/IDS_IPS___TP1. Binários não foram executados.

## Arquivos

- main.tex → 99 - Anexos/Extraídos/IDS_IPS___TP1/main.tex (7273 bytes, SHA-256 82128903bcfaff2178bc9975bbbb6813b2bacded0580fa2d30e7dd302222e35c)

## main.tex

\titleGM % Título gerado pelo comando personalizado
 % Geração automática do índice

## Parte I

### O que é um IDS e um IPS

    
- **IDS (Intrusion Detection System):** Ferramenta voltada para a **detecção de ameaças**, monitorando tráfego de rede e sistemas em busca de padrões suspeitos. O IDS gera alertas, mas não atua diretamente na prevenção.
    
- **IPS (Intrusion Prevention System):** Evolução do IDS, capaz de não apenas identificar atividades maliciosas, mas também **bloquear ou mitigar** essas tentativas em tempo real, prevenindo a exploração de vulnerabilidades.

### Tipos mais comuns

    
- **NIDS (Network-based IDS):** Monitora todo o tráfego de rede em busca de comportamentos suspeitos.
    
- **HIDS (Host-based IDS):** Focado em hosts específicos, analisando arquivos de log, integridade de sistema e processos.
    
- **NIPS (Network-based IPS):** Atua de forma inline na rede, bloqueando tráfego malicioso.
    
- **HIPS (Host-based IPS):** Instalado em endpoints, impede a execução de exploits e códigos maliciosos localmente.

### Tecnologias e Estratégias Utilizadas

    
- **Assinaturas (Signature-based):** Identificação de ataques conhecidos com base em padrões previamente catalogados.
    
- **Detecção baseada em Anomalias:** Uso de inteligência artificial ou estatísticas para identificar desvios do comportamento normal da rede ou sistema.
    
- **Heurísticas e Machine Learning:** Aplicação de modelos para prever ataques inéditos.
    
- **Integração com SIEM:** Consolidação de logs e alertas para correlação avançada.

### Métricas para Avaliação de IDS/IPS
tabular|m5cm|m9cm|
\hline
**Métrica** & **Descrição** 
 \hline
Taxa de Falsos Positivos (False Positives Rate) & Mede quantos alertas são gerados incorretamente, indicando tráfego legítimo como malicioso. Quanto menor, melhor a eficácia. 
 \hline
Taxa de Detecção (Detection Rate) & Avalia a capacidade do IDS/IPS em identificar ameaças reais, demonstrando a eficiência do sistema. Quanto maior, mais confiável é a solução. 
 \hline
tabular

### Conclusão
IDS e IPS são componentes indispensáveis de uma arquitetura de defesa cibernética. Enquanto o IDS é essencial para visibilidade e monitoramento, o IPS complementa com ações preventivas. A adoção de técnicas modernas como *machine learning* e integração com SIEM aumenta a eficiência desses sistemas, reduzindo riscos e fortalecendo a postura de segurança.

## Parte II

### Quando surgiu
O Snort foi lançado em **1998** por *Martin Roesch* como um projeto de código aberto. Ele rapidamente se tornou uma das ferramentas mais populares de **IDS (Intrusion Detection System)** devido à sua leveza, flexibilidade e grande comunidade de usuários.

### Evolução das versões

    
- **Versão 1.x (1998–2001):** 
    

        
- IDS simples baseado em regras.
        
- Monitoramento em tempo real de tráfego de rede.
        
- Capacidade básica de detecção de ataques conhecidos.
    

    
- **Versão 2.x (2002–2014):** 
    

        
- Introdução de um **motor de análise mais eficiente**.
        
- Suporte a **multi-threading**, permitindo maior escalabilidade.
        
- Regras mais sofisticadas e flexíveis.
        
- Melhor integração com bancos de dados e ferramentas de análise.
    

    
- **Versão 3.x (2014–presente):** 
    

        
- Reescrita em **C++**, com arquitetura modular.
        
- Melhor suporte a ambientes de alta performance.
        
- Integração nativa com **IPS**, permitindo bloqueio ativo de tráfego.
        
- Possibilidade de personalização e extensibilidade através de módulos.
    

### Principais recursos das versões
tabular|m3cm|m5cm|m6cm|
\hline
**Versão** & **Características Principais** & **Impacto** 
 \hline
1.x & Detecção básica baseada em regras. & Tornou o Snort acessível e amplamente utilizado na comunidade. 
 \hline
2.x & Motor de análise otimizado, suporte a multi-threading e regras avançadas. & Permitiu uso em redes maiores e aumentou a eficácia na detecção de ameaças. 
 \hline
3.x & Arquitetura modular em C++, integração com IPS e personalização via módulos. & Adaptou o Snort a ambientes corporativos modernos e de alta demanda. 
 \hline
tabular

### Importância das mudanças
A evolução do Snort foi essencial para acompanhar a **complexidade crescente das ameaças cibernéticas**.  

    
- A **versão 1.x** provou a viabilidade de um IDS de código aberto.
    
- A **versão 2.x** trouxe escalabilidade e desempenho para uso em ambientes maiores e críticos.
    
- A **versão 3.x** adaptou o Snort ao cenário atual, integrando funcionalidades de IPS e arquitetura modular, o que facilita atualizações e personalizações.

Essas mudanças foram importantes porque garantiram que o Snort permanecesse competitivo frente às soluções comerciais, mantendo sua relevância como um dos IDS/IPS mais utilizados no mundo.

## Parte III

https://drive.google.com/file/d/1OygC3uo9vJLK5nOehHNe6LGSGJXV52eb/view?usp=drive_link
