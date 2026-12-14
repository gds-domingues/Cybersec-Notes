---
tipo: curso
notion_id: 1c3b843c69aa813f8528d05abfca14e2
fonte_url: https://app.notion.com/p/1c3b843c69aa813f8528d05abfca14e2
titulo_original: 'VPN protocols: Wireguard and IPSec'
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- 'Connect and Protect: Networks and Network Security III'
- Module II
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:44:46.644Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/protocolos-de-rede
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
# VPN protocols Wireguard and IPSec

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#03 - Redes · Módulo II|Google Cybersecurity Certificate]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

Uma VPN, ou rede privada virtual, é um serviço de segurança de rede que altera seu endereço IP público e oculta sua localização virtual, permitindo manter seus dados privados ao usar uma rede pública, como a internet. As VPNs fornecem um servidor que atua como um gateway entre um computador e a internet. Esse servidor cria um caminho semelhante a um túnel virtual que oculta o endereço IP do computador e criptografa os dados em trânsito para a internet. O principal objetivo de uma VPN é criar uma conexão segura entre um computador e uma rede. Além disso, uma VPN permite que conexões confiáveis sejam estabelecidas em redes não confiáveis. Os protocolos VPN determinam como o túnel de rede seguro é formado, e diferentes provedores de VPN oferecem diferentes protocolos VPN.

Esta leitura abordará as diferenças entre VPNs de acesso remoto e de site a site, e dois protocolos de VPN: WireGuard VPN e IPSec VPN. Um protocolo VPN é semelhante a um protocolo de rede: é um conjunto de regras ou instruções que determinarão como os dados se movem entre os pontos finais. Um ponto final é qualquer dispositivo conectado a uma rede, como computadores, dispositivos móveis e servidores.

<b>VPNs de Acesso Remoto e de Site a Site</b>

Os usuários individuais usam VPNs de acesso remoto para estabelecer uma conexão entre um dispositivo pessoal e um servidor VPN. As VPNs de acesso remoto criptografam dados enviados ou recebidos por meio de um dispositivo pessoal. A conexão entre o usuário e a VPN de acesso remoto é estabelecida pela internet.

Empresas usam VPNs de site a site principalmente para estender sua rede a outras redes e localidades. Isso é particularmente útil para organizações que têm muitos escritórios em todo o mundo. O IPSec é comumente usado em VPNs de site a site para criar um túnel criptografado entre a rede principal e a rede remota. Uma desvantagem das VPNs de site a site é a complexidade que pode ter para configurar e gerenciar em comparação com as VPNs remotas.

<b>WireGuard VPN vs. IPSec VPN</b>

WireGuard e IPSec são dois protocolos diferentes de VPN usados para criptografar o tráfego por meio de um túnel de rede seguro. A maioria dos provedores de VPN oferece uma variedade de opções para protocolos VPN, como WireGuard ou IPSec. A escolha entre IPSec e WireGuard depende de muitos fatores, incluindo velocidades de conexão, compatibilidade com a infraestrutura de rede existente e necessidades comerciais ou individuais.

<b>WireGuard VPN</b>

WireGuard é um protocolo VPN de alta velocidade, com criptografia avançada, para proteger os usuários ao acessarem a internet. É projetado para ser simples de configurar e manter. O WireGuard pode ser usado tanto para conexões de site a site quanto para conexões cliente-servidor. O WireGuard é relativamente mais recente que o IPSec e é usado por muitas pessoas devido ao fato de que sua velocidade de download é aprimorada pelo uso de menos linhas de código. O WireGuard também é de código aberto, o que facilita a implantação e depuração pelos usuários. Este protocolo é útil para processos que exigem velocidades de download mais rápidas, como streaming de conteúdo de vídeo ou download de arquivos grandes.

<b>IPSec VPN</b>

O IPSec é outro protocolo VPN que pode ser usado para configurar VPNs. A maioria dos provedores de VPN usa o IPSec para criptografar e autenticar pacotes de dados para estabelecer conexões seguras e criptografadas. Como o IPSec é um dos protocolos VPN mais antigos, muitos sistemas operacionais o suportam a partir dos provedores de VPN.

Embora IPSec e WireGuard sejam ambos protocolos VPN, o IPSec é mais antigo e mais complexo que o WireGuard. Alguns clientes podem preferir o IPSec devido à sua história mais longa de uso, extensos testes de segurança e adoção generalizada. No entanto, outros podem preferir o WireGuard por seu potencial de melhor desempenho e configuração mais simples.

<b>Principais Conclusões</b>

Um protocolo VPN é semelhante a um protocolo de rede: é um conjunto de regras ou instruções que determinarão como os dados se movem entre os pontos finais. Existem dois tipos de VPNs: acesso remoto e site a site. VPNs de acesso remoto estabelecem uma conexão entre um dispositivo pessoal e um servidor VPN e criptografam ou descriptografam dados trocados com um dispositivo pessoal. Empresas usam VPNs de site a site principalmente para estender sua rede para diferentes locais e redes. O IPSec pode ser usado para criar conexões de site a site e o WireGuard pode ser usado tanto para conexões de site a site quanto para acesso remoto.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa813f8528d05abfca14e2)
