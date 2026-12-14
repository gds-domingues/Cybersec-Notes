---
tipo: curso
notion_id: 1c3b843c69aa81c4b741c78e387aae5a
fonte_url: https://app.notion.com/p/1c3b843c69aa81c4b741c78e387aae5a
titulo_original: Subnetting and CIDR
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
- tema/segmentacao-e-roteamento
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
modulo: 03 - Redes · Módulo II
areas_relacionadas:
- area/redes-e-telecomunicacoes
---
# Subnetting and CIDR

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#03 - Redes · Módulo II|Google Cybersecurity Certificate]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

Anteriormente neste curso, você aprendeu sobre segmentação de rede, uma técnica de segurança que divide as redes em seções. Uma rede privada pode ser segmentada para proteger partes da rede da Internet, que é uma rede global não segura.

Por exemplo, você aprendeu sobre a zona não controlada, a zona controlada, a zona desmilitarizada e a zona restrita. Sinta-se à vontade para revisar o vídeo sobre zonas de segurança para relembrar como a segmentação de rede pode ser usada para adicionar uma camada de segurança às operações de rede da sua organização. A criação de zonas de segurança é um exemplo de uma estratégia de rede chamada subnetting.

Visão geral do subnetting<br />Subnetting é a subdivisão de uma rede em grupos lógicos chamados sub-redes. Funciona como uma rede dentro de uma rede. O subnetting divide um intervalo de endereços de rede em sub-redes menores dentro da rede. Essas sub-redes menores são formadas com base nos endereços IP e na máscara de rede dos dispositivos na rede. O subnetting cria uma rede de dispositivos para funcionar como sua própria rede. Isso torna a rede mais eficiente e também pode ser usado para criar zonas de segurança. Se dispositivos na mesma sub-rede se comunicarem entre si, o switch altera as transmissões para permanecer na mesma sub-rede, melhorando a velocidade e eficiência das comunicações.

Duas sub-redes para duas redes conectadas a um roteador.<br />Notação CIDR para subnetting<br />CIDR (Classless Inter-Domain Routing) é um método de atribuição de máscaras de sub-rede a endereços IP para criar uma sub-rede. A abordagem de endereçamento sem classe substituiu o endereçamento em classes usado nos anos 1980, que agrupava os endereços IP em classes (Classe A a Classe E). Cada classe incluía um número limitado de endereços IP, que se esgotaram à medida que o número de dispositivos conectados à Internet ultrapassou o alcance das classes na década de 1990. O endereçamento CIDR expandiu o número de endereços IPv4 disponíveis.

CIDR permite que profissionais de cibersegurança segmentem redes em pedaços menores. Os endereços IP CIDR são formatados como endereços IPv4, mas incluem uma barra ("/") seguida de um número no final do endereço. Este número adicional é chamado de prefixo de rede IP. Por exemplo, um endereço IPv4 regular usa o formato 198.51.100.0, enquanto um endereço IP CIDR incluiria o prefixo de rede IP no final do endereço, 198.51.100.0/24. Este endereço CIDR abrange todos os endereços IP entre 198.51.100.0 e 198.51.100.255. O sistema de endereçamento CIDR reduz o número de entradas nas tabelas de roteamento e fornece mais endereços IP disponíveis dentro das redes. Você pode tentar converter CIDR para endereços IPv4 e vice-versa através de uma ferramenta de conversão online, como IPAddressGuide, para praticar e entender melhor esse conceito.

Nota: Você pode aprender mais sobre CIDR durante sua carreira, mas não será abordado com mais profundidade neste programa de certificação. Por enquanto, você só precisa de uma compreensão básica desse conceito.

Benefícios de segurança do subnetting<br />O subnetting permite que profissionais de rede e analistas criem uma rede dentro de sua própria rede sem solicitar outro endereço IP de rede ao provedor de serviços de Internet. Esse processo usa a largura de banda da rede de maneira mais eficiente e melhora o desempenho da rede. O subnetting é um componente da criação de sub-redes isoladas por meio de isolamento físico, configuração de roteamento e firewalls.

Principais pontos<br />O subnetting é uma estratégia de segurança comum usada por organizações. Ele permite que as organizações criem redes menores dentro de sua rede privada, melhorando a eficiência da rede e podendo ser usado para criar zonas de segurança.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81c4b741c78e387aae5a)
