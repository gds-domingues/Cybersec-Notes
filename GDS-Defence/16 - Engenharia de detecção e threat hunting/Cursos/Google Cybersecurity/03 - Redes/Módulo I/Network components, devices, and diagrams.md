---
tipo: curso
notion_id: 1c3b843c69aa8145a6e2c0ec72e09bbe
fonte_url: https://app.notion.com/p/1c3b843c69aa8145a6e2c0ec72e09bbe
titulo_original: Network components, devices, and diagrams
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
- estudo/aula
- tema/redes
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
# Network components, devices, and diagrams

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#03 - Redes · Módulo I|Google Cybersecurity Certificate]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

Nesta seção do curso, você aprenderá sobre a arquitetura de redes.

Após adquirir uma compreensão fundamental da arquitetura de redes, às vezes referida como design de redes, você aprenderá sobre as vulnerabilidades de segurança inerentes a todas as redes e como atores maliciosos tentam explorá-las. Nesta leitura, você revisará dispositivos e conexões de rede e investigará um diagrama de rede simples semelhante aos utilizados diariamente por profissionais de segurança de rede. Tarefas essenciais de um analista de segurança incluem configurar as ferramentas, dispositivos e protocolos usados para observar e garantir o tráfego de rede.

Dispositivos em uma rede<br />Dispositivos de rede são aqueles que mantêm informações e serviços para os usuários de uma rede. Esses dispositivos se conectam por meio de conexões com fio e sem fio. Após estabelecer uma conexão com a rede, os dispositivos enviam pacotes de dados. Os pacotes de dados fornecem informações sobre a origem e o destino dos dados.


Um diagrama de rede exibindo como diferentes dispositivos estão conectados a uma rede interna<br />Dispositivos e computadores de mesa<br />A maioria dos usuários da Internet está familiarizada com dispositivos cotidianos, como computadores pessoais, laptops, telefones celulares e tablets. Cada dispositivo e computador de mesa possui um endereço MAC e um endereço IP exclusivos, que os identificam na rede, e uma interface de rede que envia e recebe pacotes de dados. Esses dispositivos podem se conectar à rede por meio de um cabo ou de uma conexão sem fio.

Firewalls<br />Um firewall é um dispositivo de segurança de rede que monitora o tráfego para ou a partir de sua rede. Os firewalls também podem restringir tráfego específico de entrada e saída na rede. A organização configura as regras de segurança. Firewalls frequentemente ficam entre a rede interna segura e controlada e os recursos de rede não confiáveis fora da organização, como a Internet.

Servidores<br />Servidores fornecem serviços para outros dispositivos na rede. Os dispositivos que se conectam a um servidor são chamados clientes. O gráfico a seguir destaca esse modelo, chamado de modelo cliente-servidor. Neste modelo, os clientes enviam solicitações ao servidor para obter informações e serviços. O servidor executa as solicitações para os clientes. Exemplos comuns incluem servidores DNS que realizam consultas de nomes de domínio para sites na Internet, servidores de arquivos que armazenam e recuperam arquivos de um banco de dados, e servidores de e-mail corporativos que organizam e-mails para uma empresa.


Um modelo cliente-servidor mostrando três dispositivos clientes enviando solicitações e recebendo respostas de um servidor de banco de dados.<br />Hubs e switches<br />Hubs e switches direcionam o tráfego em uma rede local. Um hub é um dispositivo que fornece um ponto comum de conexão para todos os dispositivos diretamente conectados a ele. Hubs repetem todas as informações para todas as portas. Do ponto de vista da segurança, isso torna os hubs vulneráveis a espionagem. Por esse motivo, hubs não são usados com tanta frequência em redes modernas; a maioria das organizações usa switches.

Um switch encaminha pacotes entre dispositivos diretamente conectados a ele. Ele mantém uma tabela de endereços MAC que corresponde aos endereços MAC dos dispositivos na rede a números de porta no switch e encaminha pacotes de dados de entrada de acordo com o endereço MAC de destino.

Roteadores<br />Roteadores ficam entre redes e direcionam o tráfego com base no endereço IP da rede de destino. O endereço IP da rede de destino está contido no cabeçalho IP. O roteador lê as informações do cabeçalho e encaminha o pacote para o próximo roteador no caminho até o destino. Isso continua até que o pacote alcance a rede de destino. Roteadores também podem incluir uma função de firewall que permite ou bloqueia tráfego de entrada com base nas informações na transmissão. Isso impede que tráfego malicioso entre na rede privada e danifique a rede local.

Modems e pontos de acesso sem fio<br />Modems

Modems geralmente se conectam a um provedor de serviços de Internet (ISP). ISPs fornecem conectividade à Internet por meio de linhas telefônicas, cabos coaxiais, cabos de fibra óptica ou satélites. Modems recebem transmissões da Internet e as traduzem em sinais digitais que podem ser compreendidos pelos dispositivos na rede. Normalmente, modems se conectam a um roteador que pega as transmissões decodificadas e as envia para a rede local.

Nota: Redes empresariais usadas por grandes organizações para conectar seus usuários e dispositivos frequentemente utilizam outras tecnologias de banda larga para lidar com tráfego de alto volume, em vez de usar um modem.


Um modem convertendo dados da Internet, conectando-se a um roteador Wi-Fi<br />Ponto de acesso sem fio

Um ponto de acesso sem fio envia e recebe sinais digitais por meio de ondas de rádio, criando uma rede sem fio. Dispositivos com adaptadores sem fio se conectam ao ponto de acesso usando Wi-Fi. Wi-Fi refere-se a um conjunto de padrões usados por dispositivos de rede para se comunicar sem fio. Pontos de acesso sem fio e os dispositivos conectados a eles usam protocolos Wi-Fi para enviar dados por meio de ondas de rádio, que são enviados para roteadores e switches e direcionados ao longo do caminho até o destino final.


Um ponto de acesso sem fio conectado a dispositivos com fio e sem fio em uma rede<br />Usando diagramas de rede como analista de segurança<br />Diagramas de rede permitem que administradores de rede e pessoal de segurança visualizem a arquitetura e o design da rede privada de sua organização.

Diagramas de rede são mapas topográficos que mostram os dispositivos na rede e como eles se conectam. Diagramas de rede usam gráficos pequenos e representativos para retratar cada dispositivo de rede e linhas pontilhadas para mostrar como cada dispositivo se conecta aos outros. Analistas de segurança usam diagramas de rede para aprender sobre a arquitetura de rede e como projetar redes.


Um roteador conectando-se a dois firewalls e criando duas zonas de segurança separadas<br />Principais conclusões<br />No modelo cliente-servidor, o cliente solicita informações e serviços ao servidor, e o servidor executa as solicitações para os clientes. Dispositivos de rede incluem roteadores, estações de trabalho, servidores, hubs, switches e modems. Analistas de segurança usam diagramas de rede para visualizar a arquitetura de rede.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa8145a6e2c0ec72e09bbe)

## Anexos da exportação GDS Defense

![[ 99 - Anexos/GDS Defence/attachments/f98f669f-4d41-4571-9b36-da6472632249/Untitled.png]]
![[ 99 - Anexos/GDS Defence/attachments/0ea971ef-9a21-44f6-9e1a-c8cfaf812211/Untitled.png]]
![[ 99 - Anexos/GDS Defence/attachments/426f421e-2824-4f1a-b658-9a0f189e794d/Untitled.png]]
![[ 99 - Anexos/GDS Defence/attachments/0d5831af-9bf4-45bd-8a3a-a027e1de44f0/Untitled.png]]
![[ 99 - Anexos/GDS Defence/attachments/346933eb-be9b-4f01-b201-19412216feac/Untitled.png]]
