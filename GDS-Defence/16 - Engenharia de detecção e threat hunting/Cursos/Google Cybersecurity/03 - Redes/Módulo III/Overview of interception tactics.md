---
tipo: curso
notion_id: 1c3b843c69aa814e8d6ec36c427f8490
fonte_url: https://app.notion.com/p/1c3b843c69aa814e8d6ec36c427f8490
titulo_original: Overview of interception tactics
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
- estudo/aula
- tema/seguranca-de-redes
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
# Overview of interception tactics

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#03 - Redes · Módulo III|Google Cybersecurity Certificate]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

Nas seções anteriores do curso, você aprendeu como o "packet sniffing" (captura de pacotes) e o IP spoofing são utilizados em ataques de rede. Porque esses ataques interceptam os pacotes de dados enquanto viajam pela rede, eles são chamados de ataques de interceptação.

Esta leitura irá introduzir alguns ataques específicos que utilizam "packet sniffing" e IP spoofing. Você aprenderá como os hackers usam essas táticas e como os analistas de segurança podem combater a ameaça de ataques de interceptação.

Uma revisão mais detalhada do "packet sniffing"

Como aprendido em um vídeo anterior, "packet sniffing" é a prática de capturar e inspecionar pacotes de dados em uma rede. Em uma rede privada, os pacotes de dados são direcionados para o dispositivo de destino correspondente na rede.

A Placa de Interface de Rede (NIC) do dispositivo é um componente de hardware que o conecta à rede. A NIC lê a transmissão de dados e, se contiver o endereço MAC do dispositivo, ela aceita o pacote e o envia para o dispositivo para processar as informações com base no protocolo. Isso ocorre em todas as operações padrão de rede. No entanto, uma NIC pode ser configurada para o modo promíscuo, o que significa que ela aceita todo o tráfego na rede, mesmo os pacotes que não são destinados ao dispositivo da NIC. Você aprenderá mais sobre NICs posteriormente no programa. Atacantes maliciosos podem usar software como o Wireshark para capturar dados em uma rede privada e armazená-los para uso posterior. Eles podem então usar as informações pessoais em benefício próprio. Alternativamente, eles podem usar os endereços IP e MAC de usuários autorizados na rede privada para realizar o IP spoofing.

Uma revisão mais detalhada do IP spoofing

Depois que um ator malicioso capturou pacotes na rede, eles podem se passar pelos endereços IP e MAC de dispositivos autorizados para realizar um ataque de IP spoofing. Firewalls podem prevenir ataques de IP spoofing configurando-os para recusar pacotes IP não autorizados e tráfego suspeito. Em seguida, você examinará alguns ataques comuns de IP spoofing que são importantes conhecer como analista de segurança.

Ataque de interceptação<br />Um ataque de interceptação ocorre quando um hacker intercepta a comunicação entre dois dispositivos ou servidores que têm um relacionamento confiável. A transmissão entre esses dois dispositivos de rede confiáveis pode conter informações valiosas, como nomes de usuário e senhas, que o ator malicioso pode coletar. Um ataque de interceptação é às vezes chamado de ataque de "man-in-the-middle" porque o hacker está escondido no meio das comunicações entre duas partes confiáveis.

Ou pode ser que a transmissão interceptada contenha uma busca de sistema DNS. Você se lembrará de um vídeo anterior que um servidor DNS traduz nomes de domínio de sites em endereços IP. Se um ator malicioso intercepta uma transmissão contendo uma busca DNS, eles podem falsificar a resposta DNS do servidor e redirecionar um nome de domínio para um endereço IP diferente, talvez um que contenha código malicioso ou outras ameaças. A maneira mais importante de se proteger contra um ataque de interceptação é criptografar seus dados em trânsito, por exemplo, usando TLS.

Ataque Smurf<br />Um ataque Smurf é um ataque de rede que ocorre quando um atacante fareja o endereço IP de um usuário autorizado e o inunda com pacotes. Uma vez que o pacote falsificado atinge o endereço de broadcast, ele é enviado para todos os dispositivos e servidores na rede.

Em um ataque Smurf, o IP spoofing é combinado com outra técnica de negação de serviço (DoS) para inundar a rede com tráfego indesejado. Por exemplo, o pacote falsificado pode incluir um ping do Protocolo de Mensagem de Controle da Internet (ICMP). Como aprendido anteriormente, o ICMP é usado para solucionar problemas em uma rede. Mas se muitas mensagens ICMP forem transmitidas, as respostas de eco do ICMP sobrecarregam os servidores na rede e eles se desligam. Isso cria uma negação de serviço e pode parar as operações de uma organização.

Uma maneira importante de se proteger contra um ataque Smurf é usar um firewall avançado que possa monitorar qualquer tráfego incomum na rede. A maioria dos firewalls de próxima geração (NGFW) inclui recursos que detectam anomalias de rede para garantir que transmissões excessivamente grandes sejam detectadas antes que tenham a chance de derrubar a rede.

Ataque DoS<br />Como você aprendeu, uma vez que o ator malicioso farejou o tráfego da rede, eles podem se passar por um usuário autorizado. Um ataque de Negação de Serviço é uma classe de ataques em que o invasor impede que o sistema comprometido execute atividades legítimas ou responda ao tráfego legítimo. Ao contrário do IP spoofing, no entanto, o invasor não receberá uma resposta do host de destino. Tudo sobre o pacote de dados é autorizado, incluindo o endereço IP no cabeçalho do pacote. Em ataques de IP spoofing, o ator malicioso usa pacotes IP contendo endereços IP falsos. Os atacantes continuam a enviar pacotes IP contendo endereços IP falsos até que o servidor de rede falhe.

Dica Profissional: Lembre-se do princípio de defesa em profundidade. Não há uma estratégia perfeita para parar cada tipo de ataque. Você pode reforçar sua defesa usando várias estratégias. Neste caso, o uso de criptografia padrão da indústria fortalecerá sua segurança e ajudará a defender contra ataques de Negação de Serviço em mais de um nível.

Principais pontos a serem lembrados<br />Esta leitura abordou vários tipos comuns de ataques de IP spoofing. Você aprendeu como o "packet sniffing" é realizado e como reunir informações interceptando transmissões de dados pode oferecer oportunidades para ataques de IP spoofing. Seja um ataque de interceptação, ataque de IP spoofing ou ataque Smurf, os analistas precisam garantir que estratégias de mitigação estejam em vigor para limitar a ameaça e evitar violações de segurança.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa814e8d6ec36c427f8490)
