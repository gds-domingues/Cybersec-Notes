---
tipo: curso
notion_id: 1c3b843c69aa81c9ac95f3f0dfc3d92c
fonte_url: https://app.notion.com/p/1c3b843c69aa81c9ac95f3f0dfc3d92c
titulo_original: The OSI model
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- 'Connect and Protect: Networks and Network Security III'
- Module I
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:44:46.646Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- tema/protocolos-de-rede
- estudo/aula
estado_importacao: parcial
cobertura_conteudo: a_revisar
responsavel: gds_area_16
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- A fonte está marcada como rascunho/importação incompleta; confirmar a versão de origem e a cobertura antes de fechar.
areas_de_origem:
- 02 - Redes e telecomunicações
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 03 - Redes · Módulo I
areas_relacionadas:
- area/redes-e-telecomunicacoes
---
# The OSI model

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#03 - Redes · Módulo I|Google Cybersecurity Certificate]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

Até agora, nesta seção do curso, você aprendeu sobre os componentes de uma rede, dispositivos de rede e como a comunicação de rede ocorre através de uma rede.

Toda comunicação em uma rede é organizada usando protocolos de rede. Anteriormente, você aprendeu sobre o Protocolo de Controle de Transmissão (TCP), que estabelece conexões entre dois dispositivos, e o Protocolo de Internet (IP), usado para roteamento e endereçamento de pacotes de dados enquanto viajam entre dispositivos em uma rede. Esta leitura continuará explorando as sete camadas do Modelo de Interconexão de Sistemas Abertos (OSI) e os processos que ocorrem em cada camada. Vamos trabalhar de trás para frente, da camada sete para a camada um, passando dos processos que envolvem o usuário comum da rede para aqueles que envolvem os componentes mais básicos de rede, como cabos de rede e switches. Esta leitura também revisará as principais diferenças entre os modelos TCP/IP e OSI.

### <b>O Modelo TCP/IP versus o Modelo OSI</b>

O modelo TCP/IP é uma estrutura usada para visualizar como os dados são organizados e transmitidos por uma rede. Esse modelo ajuda engenheiros de rede e analistas de segurança de rede a projetar a rede de dados e conceituar processos na rede e comunicar onde ocorrem interrupções ou ameaças de segurança.

O modelo TCP/IP tem quatro camadas: camada de acesso à rede, camada da Internet, camada de transporte e camada de aplicação. Ao analisar eventos de rede, profissionais de segurança podem determinar em qual camada ou camadas ocorreu um ataque com base nos processos envolvidos no incidente.

O modelo OSI é um conceito padronizado que descreve as sete camadas que os computadores usam para se comunicar e enviar dados pela rede. Profissionais de redes e segurança frequentemente usam este modelo para se comunicar sobre potenciais fontes de problemas ou ameaças de segurança quando ocorrem.


### <b>As Sete Camadas do Modelo OSI Rotuladas como Aplicação, Apresentação, Sessão, Transporte, Rede, Link de Dados e Física</b>

Algumas organizações dependem fortemente do modelo TCP/IP, enquanto outras preferem usar o modelo OSI. Como analista de segurança, é importante estar familiarizado com ambos os modelos. Ambos os modelos TCP/IP e OSI são úteis para entender como as redes funcionam.

### <b>Camada 7: Camada de Aplicação</b>

A camada de aplicação inclui processos que envolvem diretamente o usuário comum. Esta camada inclui todos os protocolos de rede que aplicativos de software usam para conectar um usuário à internet. Esta é a característica identificadora da camada de aplicação - conexão do usuário à rede por meio de aplicativos e solicitações.

Um exemplo de um tipo de comunicação que ocorre na camada de aplicação é o uso de um navegador da web. O navegador da web usa HTTP ou HTTPS para enviar e receber informações do servidor do site. O aplicativo de e-mail usa o protocolo de transferência simples de correio (SMTP) para enviar e receber informações de e-mail. Além disso, os navegadores da web usam o protocolo do sistema de nome de domínio (DNS) para traduzir nomes de domínio de sites em endereços IP que identificam o servidor web que hospeda as informações do site.

### <b>Camada 6: Camada de Apresentação</b>

As funções na camada de apresentação envolvem tradução e criptografia de dados para a rede. Esta camada adiciona e substitui dados com formatos que podem ser compreendidos por aplicativos (camada 7) em sistemas de envio e recebimento. Os formatos no final do usuário podem ser diferentes daqueles do sistema receptor. Processos na camada de apresentação requerem o uso de um formato padronizado.

Algumas funções de formatação que ocorrem na camada 6 incluem criptografia, compressão e confirmação de que o conjunto de códigos de caracteres pode ser interpretado no sistema receptor. Um exemplo de criptografia que ocorre nesta camada é o SSL, que criptografa dados entre servidores da web e navegadores como parte de sites com HTTPS.

### <b>Camada 5: Camada de Sessão</b>

Uma sessão descreve quando uma conexão é estabelecida entre dois dispositivos. Uma sessão aberta permite que os dispositivos se comuniquem entre si. Protocolos da camada de sessão ocorrem para manter a sessão aberta enquanto os dados estão sendo transferidos e encerrar a sessão assim que a transmissão estiver completa.

A camada de sessão também é responsável por atividades como autenticação, reconexão e configuração de checkpoints durante uma transferência de dados. Se uma sessão for interrompida, checkpoints garantem que a transmissão seja retomada no último checkpoint da sessão quando a conexão for restabelecida. As sessões incluem uma solicitação e resposta entre aplicativos. As funções na camada de sessão respondem às solicitações de serviço dos processos na camada de apresentação (camada 6) e enviam solicitações de serviços para a camada de transporte (camada 4).

### <b>Camada 4: Camada de Transporte</b>

A camada de transporte é responsável por entregar dados entre dispositivos. Esta camada também lida com a velocidade de transferência de dados, o fluxo da transferência e a divisão dos dados em segmentos menores para facilitar o transporte. A segmentação é o processo de dividir uma grande transmissão de dados em pedaços menores que podem ser processados pelo sistema receptor. Esses segmentos precisam ser reagrupados em seu destino para que possam ser processados na camada de sessão (camada 5). A velocidade e a taxa da transmissão também precisam corresponder à velocidade de conexão do sistema de destino. TCP e UDP são protocolos da camada de transporte.

### <b>Camada 3: Camada de Rede</b>

A camada de rede supervisiona o recebimento dos frames da camada de link de dados (camada 2) e os entrega ao destino pretendido. O destino pretendido pode ser encontrado com base no endereço que reside no frame dos pacotes de dados. Pacotes de dados permitem a comunicação entre duas redes. Esses pacotes incluem endereços IP que dizem aos roteadores para onde enviá-los. Eles são roteados da rede de envio para a rede de recebimento.

### <b>Camada 2: Camada de Link de Dados</b>

A camada de link de dados organiza o envio e o recebimento de pacotes de dados dentro de uma única rede. A camada de link de dados abriga switches na rede local e placas de interface de rede em dispositivos locais.

Protocolos como protocolo de controle de rede (NCP), controle de link de dados de alto nível (HDLC) e protocolo de controle de link de dados síncrono (SDLC) são usados na camada de link de dados.

### <b>Camada 1: Camada Física</b>

Como o nome sugere, a camada física corresponde ao hardware físico envolvido na transmissão de rede. Hubs, modems e os cabos e fiações que os conectam são todos considerados parte da camada física. Para viajar por um cabo Ethernet ou coaxial, um pacote de dados precisa ser traduzido em uma sequência de 0s e 1s. A sequência de 0s e 1s é enviada através das fiações e cabos físicos, recebida e depois encaminhada para níveis mais altos do modelo OSI.

### <b>Principais Conclusões</b>

Tanto os modelos TCP/IP quanto OSI são modelos conceituais que ajudam profissionais de rede a projetar processos e protocolos de rede em relação à transmissão de dados entre dois ou mais sistemas. O modelo OSI contém sete camadas. Profissionais de redes e segurança usam o modelo OSI para se comunicar sobre potenciais fontes de problemas ou ameaças de segurança quando ocorrem. Engenheiros de rede e analistas de segurança de rede usam os modelos TCP/IP e OSI para conceituar processos de rede e comunicar a localização de interrupções ou ameaças.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81c9ac95f3f0dfc3d92c)

## Anexos da exportação GDS Defense

![[ 99 - Anexos/GDS Defence/attachments/115d72f6-df4a-4a47-9ffd-0c8a913afaf3/Untitled.png]]
