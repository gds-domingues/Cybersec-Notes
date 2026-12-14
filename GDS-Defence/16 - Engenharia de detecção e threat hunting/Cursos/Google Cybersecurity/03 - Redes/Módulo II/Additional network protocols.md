---
tipo: curso
notion_id: 1c3b843c69aa81d2a9dbe7e6e9b44c48
fonte_url: https://app.notion.com/p/1c3b843c69aa81d2a9dbe7e6e9b44c48
titulo_original: Additional network protocols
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
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 02 - Redes e telecomunicações
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 03 - Redes · Módulo II
areas_relacionadas:
- area/redes-e-telecomunicacoes
---
# Additional network protocols

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#03 - Redes · Módulo II|Google Cybersecurity Certificate]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

Neste curso, você aprendeu como os protocolos de rede organizam o envio e recebimento de dados em uma rede. Você também aprendeu que os protocolos podem ser divididos em três categorias: protocolos de comunicação, protocolos de gerenciamento e protocolos de segurança.

Esta leitura introduzirá alguns conceitos e protocolos adicionais que serão frequentes em seu trabalho como analista de segurança. Alguns protocolos têm números de porta atribuídos pela Autoridade de Números Atribuídos da Internet (IANA). Esses números de porta estão incluídos na descrição de cada protocolo, se atribuídos.

Tradução:<br />Rede de Tradução de Endereços (NAT)<br />Os dispositivos em sua rede local residencial ou de escritório têm cada um um endereço IP privado que usam para se comunicar diretamente entre si. Para que os dispositivos com endereços IP privados possam se comunicar com a internet pública, eles precisam ter um endereço IP público. Caso contrário, as respostas não serão roteadas corretamente. Em vez de ter um endereço IP público dedicado para cada um dos dispositivos na rede local, o roteador pode substituir um endereço IP de origem privado por seu endereço IP público e realizar a operação reversa para as respostas. Esse processo é conhecido como Tradução de Endereços de Rede (NAT) e geralmente requer que um roteador ou firewall seja configurado especificamente para realizar o NAT. O NAT faz parte da camada 2 (camada de internet) e da camada 3 (camada de transporte) do modelo TCP/IP.

Endereços IP Privados

Endereços IP Públicos

Atribuídos por administradores de rede

Únicos apenas dentro da rede privada

Sem custo para usar

Faixas de endereços:

10.0.0.0-10.255.255.255

172.16.0.0-172.31.255.255

192.168.0.0-192.168.255.255

Atribuídos pelo ISP e IANA

Endereço único na internet global

Custos para alugar um endereço IP público

Faixas de endereços:

1.0.0.0-9.255.255.255

11.0.0.0-126.255.255.255

128.0.0.0-172.15.255.255

172.32.0.0-192.167.255.255

192.169.0.0-233.255.255.255

Protocolo de Configuração Dinâmica de Hosts (DHCP)<br />O Protocolo de Configuração Dinâmica de Hosts (DHCP) faz parte da família de protocolos de gerenciamento de rede. O DHCP é um protocolo da camada de aplicação usado em uma rede para configurar dispositivos. Ele atribui um endereço IP único e fornece os endereços do servidor DNS apropriado e do gateway padrão para cada dispositivo. Os servidores DHCP operam na porta UDP 67, enquanto os clientes DHCP operam na porta UDP 68.

Protocolo de Resolução de Endereços (ARP)<br />Neste ponto, você está familiarizado com os endereços IP e MAC. Você aprendeu que cada dispositivo em uma rede tem um endereço IP que o identifica na rede e um endereço MAC que é exclusivo para aquela interface de rede. O endereço IP de um dispositivo pode mudar ao longo do tempo, mas seu endereço MAC é permanente. O Protocolo de Resolução de Endereços (ARP) é principalmente um protocolo da camada de acesso à rede no modelo TCP/IP, usado para traduzir os endereços IP encontrados em pacotes de dados no endereço MAC do dispositivo de hardware.

Cada dispositivo na rede realiza o ARP e mantém o controle dos endereços IP e MAC correspondentes em um cache ARP. O ARP não possui um número de porta específico.

Telnet<br />Telnet é um protocolo da camada de aplicação que permite que um dispositivo se comunique com outro dispositivo ou servidor. O Telnet envia todas as informações em texto simples. Ele usa prompts de linha de comando para controlar outro dispositivo semelhante ao shell seguro (SSH), mas o Telnet não é tão seguro quanto o SSH. O Telnet pode ser usado para se conectar a dispositivos locais ou remotos e usa a porta TCP 23.

Shell Seguro<br />O protocolo de shell seguro (SSH) é usado para criar uma conexão segura com um sistema remoto. Este protocolo da camada de aplicação fornece uma alternativa para autenticação segura e comunicação criptografada. O SSH opera na porta TCP 22 e é uma substituição para protocolos menos seguros, como o Telnet.

Protocolo de Post Office<br />O Protocolo de Post Office (POP) é um protocolo da camada de aplicação (camada 4 do modelo TCP/IP) usado para gerenciar e recuperar e-mails de um servidor de e-mails. Muitas organizações têm um servidor de e-mails dedicado na rede que lida com e-mails de entrada e saída para usuários na rede. Dispositivos de usuários enviarão solicitações ao servidor de e-mails remoto e baixarão mensagens de e-mail localmente. Se você já atualizou seu aplicativo de e-mail e teve novos e-mails aparecendo em sua caixa de entrada, está experimentando o POP e o protocolo de acesso a mensagens da internet (IMAP) em ação. A autenticação em texto simples não criptografada usa a porta TCP/UDP 110 e e-mails criptografados usam Camada de Segurança de Soquetes/Segurança de Camada de Transporte (SSL/TLS) sobre a porta TCP/UDP 995. Ao usar o POP, o e-mail precisa terminar de baixar em um dispositivo local antes de poder ser lido e não permite que um usuário sincronize e-mails.

Protocolo de Acesso a Mensagens da Internet (IMAP)<br />O IMAP é usado para e-mails de entrada. Ele baixa os cabeçalhos dos e-mails, mas não o conteúdo. O conteúdo permanece no servidor de e-mails, o que permite que os usuários acessem seus e-mails de vários dispositivos. O IMAP usa a porta TCP 143 para e-mails não criptografados e a porta TCP 993 sobre o protocolo TLS. Usar o IMAP permite que os usuários leiam parcialmente os e-mails antes de terminar de baixar e sincronizem os e-mails. No entanto, o IMAP é mais lento que o POP3.

Protocolo Simples de Transferência de E-mails (SMTP)<br />O Protocolo Simples de Transferência de E-mails (SMTP) é usado para transmitir e encaminhar e-mails do remetente para o endereço do destinatário. O SMTP funciona com software de Agente de Transferência de Mensagens (MTA), que procura servidores DNS para resolver endereços de e-mails para endereços IP, para garantir que os e-mails alcancem seu destino pretendido. O SMTP usa as portas TCP/UDP 25 para e-mails não criptografados e TCP/UDP 587 usando TLS para e-mails criptografados. A porta TCP 25 é frequentemente usada por spam em grande volume. O SMTP ajuda a filtrar o spam regulando quantos e-mails uma fonte pode enviar de uma vez.

Protocolos e números de porta<br />Lembre-se de que os números de porta são usados por dispositivos de rede para determinar o que deve ser feito com as informações contidas em cada pacote de dados quando eles atingem seu destino. Firewalls podem filtrar tráfego indesejado com base nos números de porta. Por exemplo, uma organização pode configurar um firewall para permitir apenas o acesso à porta TCP 995 (POP3) por endereços IP pertencentes à organização.

Como analista de segurança, você precisará conhecer muitos dos protocolos e números de porta mencionados neste curso. Eles podem ser usados para avaliar seu conhecimento técnico em entrevistas, então é uma boa ideia memorizá-los. Você também aprenderá sobre novos protocolos no trabalho em uma posição de segurança.

Principais pontos<br />Como analista de segurança cibernética, você encontrará vários protocolos comuns em seu trabalho diário. Os protocolos abordados nesta leitura incluem NAT, DHCP, ARP, Telnet, SSH, POP3, IMAP e SMTP. É igualmente importante entender onde cada protocolo está estruturado no modelo TCP/IP e quais portas eles ocupam.

Protocolo

Porta

DHCP

Porta UDP 67 (servidores)

Porta UDP 68 (clientes)

ARP

nenhuma

Telnet

Porta TCP 23

SSH

Porta TCP 22

POP3

Porta TCP/UDP 110 (não criptografado)

Porta TCP/UDP 995 (criptografado, SSL/TLS)

IMAP

Porta TCP 143 (não criptografado)

Porta TCP 993 (criptografado, SSL/TLS)

SMTP

Porta TCP/UDP 587 (criptografado, TLS)

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81d2a9dbe7e6e9b44c48)
