---
tipo: trabalho-academico
status_documento: enunciado
origem: anexo-da-conversa
fonte_anexo: 99 - Anexos/Trabalhos acadêmicos/d216f62c - enunciado.txt
areas_relacionadas:
- area/redes-e-telecomunicacoes
- area/nuvem-e-plataformas
- area/resposta-a-incidentes
tags:
- area/forense-digital
- tipo/trabalho-academico
- origem/anexo
- tecnologia/wireshark
- tecnologia/kali-linux
- tecnologia/docker
- tecnologia/kubernetes
- tecnologia/wine
- estudo/trabalho
- tema/forense
- tema/forense-em-nuvem
- tema/analise-de-trafego
revisao_tecnica: pendente
revisado_em: null
pendencias:
- Cotejar a conversão com o ZIP/PDF original e verificar se tabelas, figuras, código e entregáveis foram preservados.
cobertura_conteudo: completa
responsavel: gds_area_20
estado_pendencia: em_revisao
id_pratica: gds-20-85543b4299
titulo_pratica: Investigação forense em cinco ambientes
origem_pratica: Proposta de estudo adaptada do material acadêmico. Consulte o enunciado original para os requisitos e critérios oficiais.
competencias_importadas:
- area/forense-digital
- area/redes-e-telecomunicacoes
- area/resposta-a-incidentes
- area/nuvem-e-plataformas
- area/sistemas-e-endpoints
- area/criptografia-e-confianca-digital
- tema/analise-de-trafego
- tema/wireless
- tema/dfir
- tema/sistemas-de-arquivos
- tema/forense-em-nuvem
- tema/voip
competencias:
- Correlacionar evidências
- Planejar preservação
pre_requisitos:
- Tráfego de rede
- Cadeia de custódia
entrega_esperada: Dossiê das cinco atividades com tráfego seguro, rede sem fio, multimídia, aquisição e nuvem.
criterios_avaliacao:
- Identifica uma fonte, uma limitação e um método de preservação por atividade.
- Harmoniza horários e separa evidências primárias das derivadas.
papel_estudo: trabalho
disciplina: Projeto de segurança e forense
etapa: TP4
temas_anteriores:
- tema/wireless
- tema/dfir
- tema/sistemas-de-arquivos
- tema/voip
areas_importadas:
- area/forense-digital
- area/redes-e-telecomunicacoes
- area/resposta-a-incidentes
- area/nuvem-e-plataformas
- area/sistemas-e-endpoints
- area/criptografia-e-confianca-digital
areas_de_origem:
- 02 - Redes e telecomunicações
- 09 - Nuvem e plataformas
- 19 - Resposta a incidentes
area_principal: 20 - Forense digital
ordem_etapa: 40
---
# Projeto de segurança e forense · TP4 - Investigação forense em cinco ambientes

[[00 - Início e mapas/Faculdade/Disciplina - Projeto de segurança e forense|Projeto de segurança e forense]]  ·  [[20 - Forense digital/Trabalhos acadêmicos/Projeto de segurança e forense/Mapas/Mapa mental - TP4 - Investigação forense em cinco ambientes|Mapa mental]]

> **Status:** este anexo contém o enunciado e as instruções, sem resultados ou evidências de execução. Mantido como trabalho planejado.

## Áreas relacionadas

- [[Mapa - Forense digital]]
- [[Mapa - Redes e telecomunicações]]
- [[Mapa - Resposta a incidentes]]
- [[Mapa - Nuvem e plataformas]]
- [[Mapa - Sistemas e endpoints]]
- [[Mapa - Criptografia e confiança digital]]

## Enunciado integral

Atividade 1 Captura e Análise de Tráfego HTTPS, TLS, HTTP/2, QUIC e DNS Seguro
Objetivo:

Realizar captura, filtragem, descriptografia e análise de tráfego HTTPS, TLS e HTTP/2, aplicando técnicas modernas de segurança, estatísticas avançadas e ferramentas especializadas de inspeção. Analisar tráfego QUIC e DNS seguro, aplicando filtragem, descriptografia, validação criptográfica e técnicas avançadas de inspeção para interpretar fluxos protegidos em diferentes cenários.

Etapas obrigatórias:
1. Configurar variável de ambiente SSLKEYLOGFILE no navegador para captura de chaves TLS. Documentar procedimento em sslkeylog_config.txt.
2. Capturar tráfego HTTPS de sessão navegação controlada no laboratório. Salvar captura em captura_https.pcap.
3. Descriptografar o tráfego TLS capturado no Wireshark utilizando o arquivo de chaves gerado. Documentar procedimento e resultado em tls_descriptografia.txt.
4. Identificar e analisar fluxos HTTP/2 na captura: frames, streams, headers e dados. Registrar em http2_analise.txt.
5. Capturar e filtrar tráfego QUIC no laboratório. Documentar características do protocolo identificadas em quic_analise.txt.
6. Capturar tráfego DNS seguro (DoH ou DoT) e aplicar técnicas de inspeção para identificar consultas. Registrar em dns_seguro_analise.txt.
7. Aplicar estatísticas avançadas do Wireshark (IO Graphs, Flow Graph, Conversations) para caracterizar os fluxos capturados. Documentar em estatisticas_wireshark.txt.
8. Criar o arquivo flag_atividade1.txt contendo a frase exata: Tráfego HTTPS TLS HTTP2 QUIC e DNS seguro capturado e analisado
Entrega parcial — Atividade 1:
1. sslkeylog_config.txt
2. captura_https.pcap
3. tls_descriptografia.txt
4. http2_analise.txt
5. quic_analise.txt
6. dns_seguro_analise.txt
7. estatisticas_wireshark.txt
8. flag_atividade1.txt
Atividade 2 Kali Linux em Bare Metal, VM e Live Boot, e Forense Wireless
Objetivo:

Instalar e configurar o Kali Linux em bare metal, VM e live boot, ajustando o ambiente e ferramentas necessárias para investigações forenses avançadas. Executar captura e análise de tráfego wireless, configurando canais, topologias, criptografia 802.11 e radiotap, utilizando ferramentas nativas e Wireshark para inspeções detalhadas.

Etapas obrigatórias:
1. Documentar as diferenças entre instalação bare metal, VM e live boot do Kali Linux para uso forense, incluindo vantagens, limitações e casos de uso. Registrar em kali_modalidades.txt.
2. Ajustar configurações do ambiente Kali para investigações forenses: desabilitar swap, configurar montagem somente leitura, validar integridade do sistema. Documentar em kali_config_forense.txt.
3. Colocar adaptador wireless em modo monitor. Registrar procedimento e interface resultante em modo_monitor.txt.
4. Realizar captura de tráfego 802.11 com airodump-ng ou Wireshark em canal específico. Salvar captura em captura_wireless.pcap.
5. Analisar cabeçalhos radiotap na captura: potência de sinal, canal, taxa de dados e flags. Documentar em radiotap_analise.txt.
6. Identificar redes, clientes e topologia wireless no ambiente capturado. Registrar em topologia_wireless.txt.
7. Identificar e documentar mecanismos de criptografia presentes nas redes capturadas (WPA2, WPA3, Open). Registrar em criptografia_80211.txt.
8. Analisar handshake WPA2 capturado e documentar estrutura dos frames EAPOL. Registrar em eapol_handshake.txt.
9. Criar o arquivo flag_atividade2.txt contendo a frase exata: Kali configurado e tráfego wireless capturado e analisado
Entrega parcial — Atividade 2:
1. kali_modalidades.txt
2. kali_config_forense.txt
3. modo_monitor.txt
4. captura_wireless.pcap
5. radiotap_analise.txt
6. topologia_wireless.txt
7. criptografia_80211.txt
8. eapol_handshake.txt
9. flag_atividade2.txt
Atividade 3 Wine no Kali, Sistemas de Arquivos e Protocolos Multimídia
Objetivo:

Configurar o Wine no Kali Linux para executar ferramentas forenses Windows-based, analisando sistemas de arquivos FAT, NTFS e ext4, incluindo MFT, inodes e partições. Analisar protocolos multimídia e fluxos de streaming, identificando transporte, codificação, comportamento em tempo real e avaliando RTP, SRTP e SIP/TLS com técnicas forenses avançadas.

Etapas obrigatórias:
1. Instalar e configurar Wine no Kali Linux. Registrar versão e configuração em wine_config.txt.
2. Executar ferramenta forense Windows-based via Wine (ex: FTK Imager Lite, WinHex portable ou equivalente autorizado). Documentar execução e limitações em wine_ferramenta_forense.txt.
3. Analisar estrutura de sistema de arquivos FAT em imagem de disco fornecida: boot sector, FAT table, entradas de diretório. Registrar em fat_analise.txt.
4. Analisar estrutura NTFS na imagem de disco: MFT, atributos de arquivo, ADS (Alternate Data Streams) e metadados. Registrar em ntfs_mft_analise.txt.
5. Analisar sistema de arquivos ext4: superbloco, grupos de blocos, inodes e journal. Documentar em ext4_inodes_analise.txt.
6. Capturar tráfego multimídia RTP em sessão VoIP simulada no laboratório. Salvar captura em captura_rtp.pcap.
7. Analisar fluxo RTP e SRTP identificando codec, sequenciamento, jitter e perda de pacotes. Documentar em rtp_srtp_analise.txt.
8. Analisar sinalização SIP/TLS identificando setup, negociação de mídia e teardown da sessão. Registrar em sip_tls_analise.txt.
9. Criar o arquivo flag_atividade3.txt contendo a frase exata: Wine configurado sistemas de arquivos e protocolos multimídia analisados
Entrega parcial — Atividade 3:
1. wine_config.txt
2. wine_ferramenta_forense.txt
3. fat_analise.txt
4. ntfs_mft_analise.txt
5. ext4_inodes_analise.txt
6. captura_rtp.pcap
7. rtp_srtp_analise.txt
8. sip_tls_analise.txt
9. flag_atividade3.txt
Atividade 4 DFIR: Resposta a Incidentes e Aquisição Forense
Objetivo:

Aplicar frameworks de resposta a incidentes e metodologias DFIR, estruturando aquisição, triagem, documentação e cópias forenses bit a bit com ferramentas dedicadas e validação por hashes.

Etapas obrigatórias:
1. Documentar as fases do framework DFIR: preparação, identificação, contenção, erradicação, recuperação e lições aprendidas. Registrar em dfir_framework.txt.
2. Elaborar plano de resposta a incidente para cenário simulado fornecido pelo professor. Salvar como plano_resposta_incidente.txt.
3. Realizar aquisição forense bit a bit de imagem de disco usando dd ou dcfldd. Salvar imagem como imagem_forense.dd e registrar comando em aquisicao_forense.txt.
4. Validar integridade da imagem adquirida com sha256sum e md5sum. Registrar hashes em hashes_validacao.txt.
5. Realizar triagem forense da imagem adquirida identificando arquivos de interesse, logs e artefatos relevantes. Documentar em triagem_forense.txt.
6. Documentar cadeia de custódia completa da evidência adquirida. Registrar em cadeia_custodia_tp4.txt.
7. Criar linha do tempo do incidente simulado correlacionando artefatos coletados. Documentar em timeline_incidente_tp4.txt.
8. Criar o arquivo flag_atividade4.txt contendo a frase exata: Aquisição forense DFIR executada e validada
Entrega parcial — Atividade 4:
1. dfir_framework.txt
2. plano_resposta_incidente.txt
3. imagem_forense.dd
4. aquisicao_forense.txt
5. hashes_validacao.txt
6. triagem_forense.txt
7. cadeia_custodia_tp4.txt
8. timeline_incidente_tp4.txt
9. flag_atividade4.txt
Atividade 5 Forense em Ambientes Virtualizados e Cloud
Objetivo:

Avaliar ambientes virtualizados e cloud, implementando captura e análise de tráfego em AWS, GCP, Docker e Kubernetes, utilizando técnicas específicas de observabilidade e instrumentação forense.

Etapas obrigatórias:
1. Documentar as diferenças entre forense tradicional e forense em ambientes cloud e containerizados. Registrar em forense_cloud_vs_tradicional.txt.
2. Configurar captura de tráfego em ambiente Docker no laboratório utilizando tcpdump na interface do container. Salvar captura em captura_docker.pcap e procedimento em docker_captura_config.txt.
3. Configurar captura de tráfego em cluster Kubernetes local (minikube ou equivalente). Documentar procedimento em kubernetes_captura_config.txt.
4. Documentar metodologia de captura de tráfego em AWS (VPC Flow Logs, Traffic Mirroring) e GCP (Packet Mirroring). Registrar em cloud_captura_metodologia.txt.
5. Analisar logs de observabilidade de container (stdout, stderr, logs de runtime) para identificar atividade suspeita simulada. Documentar em container_logs_analise.txt.
6. Identificar artefatos forenses específicos de ambientes virtualizados: snapshots de VM, logs de hipervisor, metadados de instância. Registrar em artefatos_virtualizados.txt.
7. Produzir relatório forense final consolidando todas as atividades do TP4. Salvar como relatorio_forense_tp4.pdf.
8. Criar o arquivo flag_atividade5.txt contendo a frase exata: Forense em ambientes virtualizados e cloud executada
Entrega parcial — Atividade 5:
1. forense_cloud_vs_tradicional.txt
2. captura_docker.pcap
3. docker_captura_config.txt
4. kubernetes_captura_config.txt
5. cloud_captura_metodologia.txt
6. container_logs_analise.txt
7. artefatos_virtualizados.txt
8. relatorio_forense_tp4.pdf
9. flag_atividade5.txt

## Registro de execução

Anexe resultados observados, ferramenta e versão, ambiente, horário e hash das evidências quando disponíveis. Não represente resultados simulados como evidências reais.

## Conexões com a trilha de investigação de alertas

- [[20 - Forense digital/Mapa - Forense digital|Mapa da área]]
- [[19 - Resposta a incidentes/Mapa - Resposta a incidentes|Resposta a incidentes]]
