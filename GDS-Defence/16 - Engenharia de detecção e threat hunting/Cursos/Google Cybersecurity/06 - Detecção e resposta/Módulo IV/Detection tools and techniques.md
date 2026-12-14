---
tipo: curso
notion_id: 1c3b843c69aa81cc8283e79d574ace5f
fonte_url: https://app.notion.com/p/1c3b843c69aa81cc8283e79d574ace5f
titulo_original: Detection tools and techniques
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- 'Sound the Alarm: Detection and Response VI'
- Module IV
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.918Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/resposta-a-incidentes
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Google Cybersecurity Certificate/Sound the Alarm Detection and Response VI/Module IV/Detection tools and techniques 1c3b843c69aa81cc8283e79d574ace5f.md
cobertura_conteudo: completa
responsavel: gds_area_16
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Validar tecnicamente HIDS, NIDS e as limitações de detecção por assinatura/anomalia; cotejar com a fonte original.
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 06 - Detecção e resposta · Módulo IV
---
# Detection tools and techniques

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#06 - Detecção e resposta · Módulo IV|Google Cybersecurity Certificate]]

### Ferramentas e Técnicas de Detecção

Nesta leitura, você examinará os diferentes tipos de tecnologias de sistema de detecção de intrusão (IDS) e os alertas que produzem. Também explorará as duas técnicas comuns de detecção usadas pelos sistemas de detecção. Entender as capacidades e limitações das tecnologias IDS e suas técnicas de detecção ajudará você a interpretar informações de segurança para identificar, analisar e responder a eventos de segurança.

Como você aprendeu, um sistema de detecção de intrusão (IDS) é uma aplicação que monitora a atividade do sistema e alerta sobre possíveis intrusões. As tecnologias IDS ajudam as organizações a monitorar a atividade que ocorre em seus sistemas e redes para identificar indicações de atividades maliciosas. Dependendo do local escolhido para configurar um IDS, ele pode ser baseado em host ou em rede.

### Sistema de Detecção de Intrusão Baseado em Host (HIDS)

Um sistema de detecção de intrusão baseado em host (HIDS) é uma aplicação que monitora a atividade do host em que está instalado. O HIDS é instalado como um agente em um host (ou endpoint), que pode ser qualquer dispositivo conectado à rede, como um computador ou servidor.

Tipicamente, agentes HIDS são instalados em todos os endpoints para monitorar e detectar ameaças de segurança. O HIDS monitora a atividade interna do host para identificar qualquer comportamento não autorizado ou anormal. Se algo incomum for detectado, como a instalação de uma aplicação não autorizada, o HIDS registra e envia um alerta.

Além de monitorar os fluxos de tráfego de entrada e saída, o HIDS pode ter capacidades adicionais, como monitorar sistemas de arquivos, uso de recursos do sistema, atividade do usuário e muito mais.

### Sistema de Detecção de Intrusão Baseado em Rede (NIDS)

Um sistema de detecção de intrusão baseado em rede (NIDS) é uma aplicação que coleta e monitora o tráfego e dados da rede. O software NIDS é instalado em dispositivos localizados em partes específicas da rede que se deseja monitorar. A aplicação NIDS inspeciona o tráfego da rede proveniente de diferentes dispositivos na rede. Se qualquer tráfego de rede malicioso for detectado, o NIDS registra e gera um alerta.

### Técnicas de Detecção

Os sistemas de detecção podem usar diferentes técnicas para detectar ameaças e ataques. As duas técnicas de detecção comumente usadas pelas tecnologias IDS são a análise baseada em assinatura e a análise baseada em anomalia.

### Análise Baseada em Assinatura

A análise por assinatura, ou análise baseada em assinatura, é um método de detecção usado para encontrar eventos de interesse. Uma assinatura é um padrão associado a atividades maliciosas, como uma sequência de números binários, bytes ou dados específicos como um endereço IP.

**Vantagens:**

- **Baixa taxa de falsos positivos:** A análise por assinatura é eficiente na detecção de ameaças conhecidas, pois compara a atividade com assinaturas existentes.

**Desvantagens:**

- **Assinaturas podem ser burladas:** Atacantes podem modificar seus comportamentos para evitar a detecção.
- **Necessidade de atualizações:** Novas assinaturas devem ser adicionadas à base de dados sempre que um novo ataque é descoberto.
- **Incapacidade de detectar ameaças desconhecidas:** A análise baseada em assinatura depende da detecção de ameaças conhecidas e não consegue identificar ameaças novas.

### Análise Baseada em Anomalia

A análise baseada em anomalia identifica comportamentos anormais. Existem duas fases nessa análise: uma fase de treinamento e uma fase de detecção. Na fase de treinamento, um padrão de comportamento normal é estabelecido. Na fase de detecção, a atividade atual do sistema é comparada com esse padrão. Qualquer atividade que desvie desse padrão é registrada e gera um alerta.

**Vantagens:**

- **Capacidade de detectar ameaças novas e em evolução:** A análise baseada em anomalias pode detectar ameaças desconhecidas.

**Desvantagens:**

- **Alta taxa de falsos positivos:** Qualquer comportamento que se desvie do padrão pode ser marcado como anormal, incluindo comportamentos não maliciosos.
- **Comprometimento pré-existente:** A presença de um invasor durante a fase de treinamento pode fazer com que comportamentos maliciosos sejam incluídos no padrão, resultando na possibilidade de não detectar o invasor.

### Conclusões Principais

As tecnologias IDS são ferramentas essenciais que você encontrará em sua jornada na segurança. Para resumir, um NIDS monitora toda a rede, enquanto um HIDS monitora endpoints individuais. As tecnologias IDS usam diferentes técnicas de detecção, como análise baseada em assinatura ou em anomalia, para identificar atividades maliciosas.
