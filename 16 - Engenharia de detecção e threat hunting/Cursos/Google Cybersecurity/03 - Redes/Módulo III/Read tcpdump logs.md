---
tipo: curso
notion_id: 1c3b843c69aa818095f9d6a182e48ba7
fonte_url: https://app.notion.com/p/1c3b843c69aa818095f9d6a182e48ba7
titulo_original: Read tcpdump logs
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- 'Connect and Protect: Networks and Network Security III'
- Module III
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:44:46.647Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- tema/telemetria
- estudo/aula
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_16
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 02 - Redes e telecomunicações
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 03 - Redes · Módulo III
areas_relacionadas:
- area/redes-e-telecomunicacoes
---
# Read tcpdump logs

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#03 - Redes · Módulo III|Google Cybersecurity Certificate]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

Um analisador de protocolo de rede, às vezes chamado de "packet sniffer" ou "packet analyzer", é uma ferramenta projetada para capturar e analisar o tráfego de dados dentro de uma rede. Geralmente, essas ferramentas são usadas como instrumentos de investigação para monitorar redes e identificar atividades suspeitas. Existem diversos analisadores de protocolo de rede disponíveis, sendo alguns dos mais comuns:

- <b>SolarWinds NetFlow Traffic Analyzer</b>
- <b>ManageEngine OpManager</b>
- <b>Azure Network Watcher</b>
- <b>Wireshark</b>
- <b>tcpdump</b>

Neste texto, focaremos exclusivamente no tcpdump, embora você possa aplicar o que aprender aqui a muitos outros analisadores de protocolo de rede que serão úteis como analista de cibersegurança para se defender contra intrusões na rede. Em uma atividade futura, você revisará um log de tráfego de dados tcpdump e identificará um ataque de negação de serviço (DoS) para praticar essas habilidades.

### <b>Tcpdump</b>

O tcpdump é um analisador de protocolo de rede de linha de comando. É popular, leve - o que significa que consome pouca memória e tem baixo uso da CPU - e utiliza a biblioteca de código aberto libpcap. O tcpdump é baseado em texto, o que significa que todos os comandos no tcpdump são executados no terminal. Ele também pode ser instalado em outros sistemas operacionais baseados em Unix, como o macOS®. O tcpdump já está pré-instalado em muitas distribuições Linux.

O tcpdump fornece uma análise concisa dos pacotes e converte informações-chave sobre o tráfego de rede em formatos facilmente legíveis por humanos. Ele imprime informações sobre cada pacote diretamente no seu terminal, exibindo também os endereços IP de origem e destino, além dos números das portas usadas nas comunicações.

### <b>Interpretando a Saída</b>

O tcpdump imprime a saída do comando como os pacotes capturados na linha de comando e, opcionalmente, em um arquivo de log, após a execução do comando. A saída de uma captura de pacotes contém muitas informações importantes sobre o tráfego de rede.

Alguns itens presentes em uma captura de pacotes tcpdump incluem:

- <b>Timestamp (Carimbo de Tempo):</b> A saída começa com o carimbo de tempo, formatado como horas, minutos, segundos e frações de segundo.
- <b>Source IP (IP de Origem):</b> O endereço IP de origem do pacote.
- <b>Source port (Porta de Origem):</b> O número da porta de origem do pacote.
- <b>Destination IP (IP de Destino):</b> O endereço IP de destino para onde o pacote está sendo transmitido.
- <b>Destination port (Porta de Destino):</b> O número da porta de destino para onde o pacote está sendo transmitido.

<i>Observação:</i> Por padrão, o tcpdump tentará resolver os endereços de host para nomes de host. Ele também substituirá os números de porta por serviços comumente associados a essas portas.

### <b>Usos Comuns</b>

O tcpdump e outros analisadores de protocolo de rede são comumente usados para capturar e visualizar comunicações de rede e coletar estatísticas sobre a rede, como solucionar problemas de desempenho da rede. Eles também podem ser usados para:

- Estabelecer uma linha de ba

[Original no Notion](https://app.notion.com/p/1c3b843c69aa818095f9d6a182e48ba7)
