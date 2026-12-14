---
tipo: curso
notion_id: 1c3b843c69aa81398855f3a97ce9935c
fonte_url: https://app.notion.com/p/1c3b843c69aa81398855f3a97ce9935c
titulo_original: Virtual networks and privacy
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
- tema/privacidade
- estudo/aula
estado_importacao: integral
cobertura_conteudo: a_revisar
responsavel: gds_area_16
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Cotejar com a fonte, validar o escopo de VPNs e protocolos e avaliar ligação complementar à área de Redes.
areas_de_origem:
- 11 - Segurança de dados e privacidade
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 03 - Redes · Módulo II
areas_relacionadas:
- area/seguranca-de-dados-e-privacidade
---
# Virtual networks and privacy

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#03 - Redes · Módulo II|Google Cybersecurity Certificate]]  ·  [[11 - Segurança de dados e privacidade/Mapa - Segurança de dados e privacidade|Segurança de dados e privacidade]]

Esta seção do curso abrangeu muitas informações sobre operações de rede. Você revisou os fundamentos da arquitetura e comunicação de rede e agora pode usar esse conhecimento ao aprender como proteger redes. A segurança de uma rede privada requer a manutenção da confidencialidade dos seus dados e a restrição do acesso a usuários autorizados.

Nesta leitura, você revisará vários tópicos de segurança de rede abordados anteriormente no curso, incluindo redes privadas virtuais (VPNs), servidores proxy, firewalls e zonas de segurança. Você continuará a aprender mais sobre esses conceitos e como eles se relacionam entre si à medida que avança no curso.

<b>Protocolos de Rede Comuns</b>

Os protocolos de rede são usados para direcionar o tráfego para o dispositivo e serviço corretos, dependendo do tipo de comunicação realizada pelos dispositivos na rede. Os protocolos são as regras usadas por todos os dispositivos de rede que fornecem uma base mutuamente acordada para a transferência de dados em uma rede.

Existem três categorias principais de protocolos de rede: protocolos de comunicação, protocolos de gerenciamento e protocolos de segurança.

- <b>Protocolos de Comunicação:</b> Usados para estabelecer conexões entre servidores. Exemplos incluem TCP, UDP e Simple Mail Transfer Protocol (SMTP), que fornece uma estrutura para comunicação por e-mail.
- <b>Protocolos de Gerenciamento:</b> Usados para solucionar problemas na rede. Um exemplo é o Internet Control Message Protocol (ICMP).
- <b>Protocolos de Segurança:</b> Fornecem criptografia para dados em trânsito. Exemplos incluem IPSec e SSL/TLS.

Alguns outros protocolos comumente usados são:

- <b>HyperText Transfer Protocol (HTTP):</b> Um protocolo de comunicação de camada de aplicação que permite a comunicação entre o navegador e o servidor web.
- <b>Domain Name System (DNS):</b> Um protocolo de camada de aplicação que traduz, ou mapeia, nomes de host para endereços IP.
- <b>Address Resolution Protocol (ARP):</b> Um protocolo de comunicação de camada de rede que mapeia endereços IP para máquinas físicas ou um endereço MAC reconhecido na rede local.

<b>Wi-Fi</b>

Esta seção do curso também introduziu vários protocolos de segurança sem fio, incluindo WEP, WPA, WPA2 e WPA3. O WPA3 criptografa o tráfego com o cifrador Advanced Encryption Standard (AES) enquanto viaja do seu dispositivo para o ponto de acesso sem fio. O WPA2 e o WPA3 oferecem dois modos: pessoal e empresarial. O modo pessoal é mais adequado para redes domésticas, enquanto o modo empresarial é geralmente utilizado para redes e aplicativos empresariais.

<b>Ferramentas e Práticas de Segurança de Rede</b>

<b>Firewalls</b>

Anteriormente, você aprendeu que firewalls são dispositivos virtuais ou físicos que inspecionam e podem filtrar o tráfego de rede antes que seja permitido entrar na rede privada. Existem duas categorias principais de firewalls.

- <b>Stateless:</b> Uma classe de firewall que opera com base em regras predefinidas e não mantém informações de pacotes de dados.
- <b>Stateful:</b> Uma classe de firewall que mantém informações que passam por ele e filtra proativamente ameaças. Ao contrário dos firewalls stateless, que exigem regras configuradas em duas direções, um firewall stateful só requer uma regra em uma direção, pois usa uma "tabela de estado" para rastrear conexões.

Os firewalls de próxima geração (NGFWs) oferecem a proteção mais avançada. Eles incluem inspeção profunda de pacotes e recursos de prevenção de intrusões que detectam ameaças de segurança e notificam os administradores do firewall. NGFWs podem inspecionar o tráfego no nível de aplicação do modelo TCP/IP e são tipicamente conscientes de aplicativos. Ao contrário dos firewalls tradicionais que bloqueiam o tráfego com base em endereços IP e portas, as regras dos NGFWs podem ser configuradas para bloquear ou permitir tráfego com base no aplicativo. Alguns NGFWs têm recursos adicionais como Malware Sandboxing, Antivírus de Rede e Filtragem de URL e DNS.

<b>Servidores Proxy</b>

Um servidor proxy é outra maneira de adicionar segurança à sua rede privada. Servidores proxy utilizam tradução de endereço de rede (NAT) para servir como uma barreira entre clientes na rede e ameaças externas. Proxies avançados podem ser configurados com regras, semelhantes a um firewall. Por exemplo, você pode criar filtros para bloquear sites identificados como contendo malware.

<b>Redes Privadas Virtuais (VPNs)</b>

Uma VPN é um serviço que criptografa dados em trânsito e disfarça seu endereço IP. As VPNs usam um processo chamado encapsulamento. O encapsulamento envolve seus dados criptografados em um pacote de dados não criptografado, permitindo que seus dados sejam enviados pela rede pública permanecendo anônimos. Empresas e outras organizações usam VPNs para ajudar a proteger as comunicações dos dispositivos dos usuários para os recursos corporativos. Algumas dessas recursos incluem servidores ou máquinas virtuais que hospedam aplicativos de negócios. Indivíduos também usam VPNs para aumentar a privacidade pessoal. VPNs protegem a privacidade do usuário ocultando informações pessoais, incluindo endereços IP, dos servidores externos. Uma VPN respeitável também minimiza seu próprio acesso à atividade na internet do usuário usando criptografia forte e outras medidas de segurança. As organizações estão cada vez mais usando uma combinação de VPN e capacidades SD-WAN para garantir a segurança de suas redes. Uma rede definida por software de área ampla (SD-WAN) é um serviço de WAN virtual que permite que organizações conectem usuários a aplicativos em várias localizações e em grandes distâncias geográficas de maneira segura.

<b>Principais pontos</b>

Existem três categorias principais de protocolos de rede: comunicação, gerenciamento e protocolos de segurança. Nesta leitura, você aprendeu os fundamentos de firewalls, servidores proxy e VPNs. Mais organizações estão implementando uma abordagem baseada em nuvem para a segurança de rede, incorporando uma combinação de VPN e capacidades SD-WAN como serviço.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81398855f3a97ce9935c)
