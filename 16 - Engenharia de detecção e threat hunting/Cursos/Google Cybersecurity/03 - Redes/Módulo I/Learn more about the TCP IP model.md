---
tipo: curso
notion_id: 1c3b843c69aa81a3b37efc5d290dca8c
fonte_url: https://app.notion.com/p/1c3b843c69aa81a3b37efc5d290dca8c
titulo_original: Learn more about the TCP/IP model
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- 'Connect and Protect: Networks and Network Security III'
- Module I
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:44:46.647Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- tema/protocolos-de-rede
- tecnologia/tcp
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
# Learn more about the TCP IP model

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#03 - Redes · Módulo I|Google Cybersecurity Certificate]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

Nesta leitura, você vai expandir o que aprendeu sobre o Modelo de Controle de Transmissão/Protocolo de Internet (TCP/IP), considerar as diferenças entre o Modelo de Interconexão de Sistemas Abertos (OSI) e o modelo TCP/IP, e aprender como eles estão relacionados. Em seguida, você revisará cada camada do modelo TCP/IP e examinará os protocolos comuns usados em cada camada.

Como profissional de segurança, é importante entender o modelo TCP/IP, pois toda a comunicação em uma rede é organizada usando protocolos de rede. Protocolos de rede são uma linguagem que os sistemas usam para se comunicar entre si. Para que dois sistemas de rede se comuniquem com sucesso, eles precisam usar o mesmo protocolo. Os dois modelos mais comuns disponíveis são o TCP/IP e o modelo OSI. Estes modelos são um guia representativo de como as comunicações de rede funcionam juntas e se movem pela rede e pelo host. Os exemplos fornecidos neste curso seguirão o modelo TCP/IP.

### <b>O Modelo TCP/IP</b>

O modelo TCP/IP é uma estrutura usada para visualizar como os dados são organizados e transmitidos por uma rede. Esse modelo ajuda engenheiros de rede e analistas de segurança de rede a conceituar processos na rede e a comunicar onde ocorrem interrupções ou ameaças de segurança.

O modelo TCP/IP tem quatro camadas: camada de acesso à rede, camada da Internet, camada de transporte e camada de aplicação. Ao solucionar problemas na rede, profissionais de segurança podem analisar e deduzir em qual camada ou camadas ocorreu um ataque com base nos processos envolvidos em um incidente.


### Camada de Acesso à Rede

A camada de acesso à rede, às vezes chamada de camada de link de dados, lida com a criação de pacotes de dados e sua transmissão por uma rede. Essa camada corresponde ao hardware físico envolvido na transmissão de rede. Hubs, modems, cabos e fiação são todos considerados parte dessa camada. O Protocolo de Resolução de Endereço (ARP) faz parte da camada de acesso à rede. O ARP auxilia o IP ao direcionar pacotes de dados na mesma rede física, fazendo o mapeamento de endereços IP para endereços MAC na mesma rede física.

### Camada da Internet

A camada da Internet, às vezes chamada de camada de rede, é responsável por garantir a entrega ao host de destino, que pode residir em uma rede diferente. Garante que os endereços IP estejam anexados aos pacotes de dados para indicar a localização do remetente e do destinatário. A camada da Internet também determina qual protocolo é responsável pela entrega dos pacotes de dados e assegura a entrega ao host de destino. Aqui estão alguns dos protocolos comuns que operam na camada da Internet:

- Protocolo de Internet (IP): Envía os pacotes de dados para o destino correto e depende do Protocolo de Controle de Transmissão/Protocolo de Datagrama do Usuário (TCP/UDP) para entregá-los ao serviço correspondente.
- Protocolo de Controle de Mensagem da Internet (ICMP): Compartilha informações de erro e atualizações de status dos pacotes de dados. Isso é útil para detectar e solucionar problemas de rede.

### Camada de Transporte

A camada de transporte é responsável por fornecer dados entre dois sistemas ou redes e inclui protocolos para controlar o fluxo de tráfego em uma rede. TCP e UDP são os dois protocolos de transporte que ocorrem nesta camada.

- <b>Protocolo de Controle de Transmissão (TCP):</b> Permite que dois dispositivos estabeleçam uma conexão e transmitam dados. Garante que os dados sejam transmitidos com confiabilidade ao serviço de destino.
- <b>Protocolo de Datagrama do Usuário (UDP):</b> É um protocolo sem conexão que não estabelece uma conexão entre dispositivos antes das transmissões. É usado por aplicativos que não se preocupam com a confiabilidade da transmissão.

### Camada de Aplicação

A camada de aplicação no modelo TCP/IP é semelhante às camadas de aplicação, apresentação e sessão no modelo OSI. É responsável por fazer solicitações de rede ou responder a solicitações. Esta camada define quais serviços e aplicativos da Internet qualquer usuário pode acessar. Alguns protocolos comuns usados nesta camada são:

- <b>Protocolo de Transferência de Hipertexto (HTTP):</b> Usado para transferir dados na web.
- <b>Protocolo de Transferência Simples de Correio (SMTP):</b> Usado para enviar e-mails.
- <b>Secure Shell (SSH):</b> Fornece uma maneira segura de acessar a linha de comando em sistemas remotos.
- <b>Protocolo de Transferência de Arquivos (FTP):</b> Usado para transferir arquivos entre sistemas.
- <b>Sistema de Nome de Domínio (DNS):</b> Converte nomes de domínio em endereços IP.

Os protocolos da camada de aplicação dependem das camadas subjacentes para transferir dados pela rede.

### <b>Modelo TCP/IP versus Modelo OSI</b>


O Modelo OSI organiza visualmente os protocolos de rede em diferentes camadas. Profissionais de redes frequentemente usam esse modelo para se comunicar sobre possíveis fontes de problemas ou ameaças de segurança quando ocorrem.

O modelo TCP/IP combina múltiplas camadas do modelo OSI. Existem muitas semelhanças entre os dois modelos. Ambos definem padrões para redes e dividem o processo de comunicação de rede em diferentes camadas. O modelo TCP/IP é uma versão simplificada do modelo OSI.

### <b>Principais Conclusões</b>

Tanto o modelo TCP/IP quanto o modelo OSI são modelos conceituais que ajudam profissionais de redes a visualizar processos e protocolos de rede em relação à transmissão de dados entre dois ou mais sistemas. O modelo TCP/IP contém quatro camadas, enquanto o modelo OSI contém sete camadas.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81a3b37efc5d290dca8c)

## Anexos da exportação GDS Defense

![[ 99 - Anexos/GDS Defence/attachments/065acf01-d188-4e75-87c1-062278602d6d/Untitled.png]]
![[ 99 - Anexos/GDS Defence/attachments/2cec52af-ee9d-46a9-a4f7-b83b5a6dd4c4/Untitled.png]]
