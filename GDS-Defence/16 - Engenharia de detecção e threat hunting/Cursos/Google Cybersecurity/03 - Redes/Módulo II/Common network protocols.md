---
tipo: curso
notion_id: 1c3b843c69aa81e6ac11e0fad9693e0f
fonte_url: https://app.notion.com/p/1c3b843c69aa81e6ac11e0fad9693e0f
titulo_original: Common network protocols
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- 'Connect and Protect: Networks and Network Security III'
- Module II
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:44:46.645Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/redes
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
modulo: 03 - Redes · Módulo II
areas_relacionadas:
- area/redes-e-telecomunicacoes
---
# Common network protocols

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#03 - Redes · Módulo II|Google Cybersecurity Certificate]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

Nesta seção do curso, você aprendeu sobre protocolos de rede e como eles organizam a comunicação em uma rede. Esta leitura discutirá os protocolos de rede com mais profundidade e revisará alguns protocolos básicos que você aprendeu anteriormente. Você também aprenderá novos protocolos e discutirá algumas das maneiras pelas quais os protocolos estão envolvidos na segurança de redes.

Visão geral dos protocolos de rede<br />Um protocolo de rede é um conjunto de regras usado por dois ou mais dispositivos em uma rede para descrever a ordem de entrega e a estrutura dos dados. Os protocolos de rede servem como instruções que acompanham as informações no pacote de dados. Essas instruções dizem ao dispositivo receptor o que fazer com os dados. Os protocolos são como uma linguagem comum que permite que dispositivos em todo o mundo se comuniquem e se entendam.

Embora os protocolos de rede desempenhem uma função essencial na comunicação em rede, os analistas de segurança ainda devem entender suas implicações de segurança associadas. Alguns protocolos têm vulnerabilidades que atores maliciosos exploram. Por exemplo, um ator malicioso poderia usar o protocolo do Sistema de Nomes de Domínio (DNS), que resolve endereços da web para endereços IP, para desviar o tráfego de um site legítimo para um site malicioso contendo malware. Você aprenderá mais sobre esse tópico nos materiais do curso que virão.

Três categorias de protocolos de rede<br />Os protocolos de rede podem ser divididos em três categorias principais: protocolos de comunicação, protocolos de gerenciamento e protocolos de segurança. Existem dezenas de protocolos de rede diferentes, mas você não precisa memorizar todos eles para uma função de analista de segurança de nível inicial. No entanto, é importante que você conheça aqueles listados nesta leitura.

Protocolos de Comunicação<br />Os protocolos de comunicação regem a troca de informações na transmissão de rede. Eles ditam como os dados são transmitidos entre dispositivos e o timing da comunicação. Eles também incluem métodos para recuperar dados perdidos durante a transmissão. Aqui estão alguns deles.

- Transmission Control Protocol (TCP) é um protocolo de comunicação da internet que permite a dois dispositivos estabelecer uma conexão e transmitir dados. TCP usa um processo de três vias para aperto de mão. Primeiro, o dispositivo envia uma solicitação de sincronização (SYN) para um servidor. Em seguida, o servidor responde com um pacote SYN/ACK para confirmar o recebimento da solicitação do dispositivo. Uma vez que o servidor recebe o último pacote ACK do dispositivo, uma conexão TCP é estabelecida. No modelo TCP/IP, o TCP ocorre na camada de transporte.
- User Datagram Protocol (UDP) é um protocolo sem conexão que não estabelece uma conexão entre dispositivos antes de uma transmissão. Isso o torna menos confiável que o TCP. Mas também significa que funciona bem para transmissões que precisam chegar rapidamente ao destino. Por exemplo, um uso do UDP é para transmissões de jogos na internet. No modelo TCP/IP, o UDP ocorre na camada de transporte.
- Hypertext Transfer Protocol (HTTP) é um protocolo da camada de aplicação que fornece um método de comunicação entre clientes e servidores de sites. O HTTP usa a porta 80. O HTTP é considerado inseguro, então está sendo substituído na maioria dos sites por uma versão segura chamada HTTPS. No entanto, ainda existem muitos sites que usam o protocolo inseguro HTTP. No modelo TCP/IP, o HTTP ocorre na camada de aplicação.
- Domain Name System (DNS) é um protocolo que traduz nomes de domínio da internet em endereços IP. Quando um computador cliente deseja acessar um domínio de site usando seu navegador de internet, uma consulta é enviada a um servidor DNS dedicado. O servidor DNS então procura o endereço IP que corresponde ao domínio do site. O DNS normalmente usa o UDP na porta 53. No entanto, se a resposta do DNS a uma solicitação for grande, ele mudará para o uso do protocolo TCP. No modelo TCP/IP, o DNS ocorre na camada de aplicação.

Protocolos de Gerenciamento<br />A próxima categoria de protocolos de rede é a de protocolos de gerenciamento. Esses protocolos são usados para monitorar e gerenciar a atividade em uma rede. Eles incluem protocolos para relatórios de erro e otimização de desempenho na rede.

- Simple Network Management Protocol (SNMP) é um protocolo de rede usado para monitorar e gerenciar dispositivos em uma rede. SNMP pode redefinir uma senha em um dispositivo de rede ou alterar sua configuração de linha de base. Ele também pode enviar solicitações a dispositivos de rede para um relatório sobre quanto da largura de banda da rede está sendo utilizada. No modelo TCP/IP, o SNMP ocorre na camada de aplicação.
- Internet Control Message Protocol (ICMP) é um protocolo de internet usado por dispositivos para informar uns aos outros sobre erros de transmissão de dados pela rede. ICMP é usado por um dispositivo receptor para enviar um relatório ao dispositivo de envio sobre a transmissão de dados. O ICMP é comumente usado como uma maneira rápida de solucionar problemas de conectividade e latência de rede emitindo o comando "ping" em um sistema operacional Linux. No modelo TCP/IP, o ICMP ocorre na camada de internet.

Protocolos de Segurança<br />Os protocolos de segurança são protocolos de rede que garantem que os dados sejam enviados e recebidos de forma segura em uma rede. Os protocolos de segurança usam algoritmos de criptografia para proteger dados em trânsito. Abaixo estão alguns protocolos de segurança comuns.

- Hypertext Transfer Protocol Secure (HTTPS) é um protocolo de rede que fornece um método seguro de comunicação entre clientes e servidores de sites. HTTPS é uma versão segura do HTTP que usa criptografia de camada segura/segurança de camada de transporte (SSL/TLS) em todas as transmissões para que atores maliciosos não possam ler as informações contidas. HTTPS usa a porta 443. No modelo TCP/IP, o HTTPS ocorre na camada de aplicação.
- Secure File Transfer Protocol (SFTP) é um protocolo seguro usado para transferir arquivos de um dispositivo para outro em uma rede. SFTP usa o protocolo secure shell (SSH), geralmente através da porta TCP 22. SSH usa o Advanced Encryption Standard (AES) e outros

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81e6ac11e0fad9693e0f)
