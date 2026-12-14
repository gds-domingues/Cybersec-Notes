---
tipo: referência
notion_id: 1c3b843c69aa815ab67ae48b35cb5b3c
fonte_url: https://app.notion.com/p/1c3b843c69aa815ab67ae48b35cb5b3c
titulo_original: Dado um cenário, aplique técnicas comuns de segurança aos recursos computacionais.
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- 'CompTIA Security+ SY0-701 Cert Guide '
- Capítulos
tags_originais:
- Operações de Segurança
ultima_edicao_origem: '2025-03-27T17:39:22.953Z'
tags:
- area/fundamentos-de-seguranca
- tipo/referencia
- origem/gds-defence
- estudo/capitulo
- tema/principios-de-seguranca
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/CompTIA Security+ SY0-701 Cert Guide/Capítulos/Dado um cenário, aplique técnicas comuns de segura 1c3b843c69aa815ab67ae48b35cb5b3c.md
cobertura_conteudo: completa
responsavel: gds_area_01
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Validar tecnicamente conteúdo, exemplos e gabaritos com a fonte original; rever destino temático quando o conteúdo não for específico de hardware/firmware.
areas_de_origem:
- 25 - Hardware, firmware e sistemas embarcados
papel_estudo: capitulo
obra: CompTIA Security+ SY0-701 Cert Guide
capitulo: 14
areas_relacionadas:
- area/hardware-firmware-e-sistemas-embarcados
ordem_leitura: 28
---
# 14 - Dado um cenário, aplique técnicas comuns de segurança aos recursos computacionais

[[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/00 - Índice - CompTIA Security+ SY0-701 Cert Guide|CompTIA Security+ SY0-701 Cert Guide]]  ·  [[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/Questionários/14 - Questões de revisão|Prática]]  ·  [[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/13 - Compreendendo a Importância da Resiliência e Recuperação na Arquitetura de Segurança|← Anterior]]  ·  [[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/15 - Compreendendo a Importância dos Processos de Resposta a Incidentes|Próximo →]]

Parte: 4
Capítulo: 14
Status: Done
Tags: Operações de Segurança

**Introdução**

Este capítulo aborda o primeiro objetivo do Domínio 4.0, Operações de Segurança, do exame CompTIA Security+ 701, e ensinará você a fortalecer os recursos de computação contra ameaças cibernéticas persistentes.

As primeiras seções examinarão bases seguras, métodos de implantação e manutenção, e revisarão métodos para fortalecer nossos dispositivos de rede contra ataques. Também consideraremos o planejamento e a instalação de redes sem fio e a gestão de dispositivos móveis, incluindo diferentes modelos e métodos de segurança, além de explorar os processos de segurança eficaz de aplicativos, sandboxing e monitoramento.

Este capítulo fornecerá uma visão geral sobre como aplicar técnicas comuns de segurança aos recursos de computação. Isso permitirá que você responda a todas as perguntas do exame relacionadas ao objetivo do exame 4.1, "Dado um cenário, aplicar técnicas comuns de segurança aos recursos de computação" para o seu exame de certificação.

**Nota**

Uma análise completa do Objetivo do Exame 4.1 será fornecida no final do capítulo.

**Bases de Segurança**

À medida que a tecnologia continua a avançar, também avançam as táticas dos agentes maliciosos que buscam vulnerabilidades para explorar. Seja para proteger informações sensíveis, preservar a continuidade operacional ou manter a confiança do usuário, a aplicação de técnicas comuns de segurança aos recursos de computação é essencial.

Uma base de segurança é o conjunto fundamental de configurações e práticas de segurança que estabelecem um ponto inicial seguro para os recursos de computação. Elas fornecem uma estrutura padronizada para configurar e gerenciar esses recursos. As seções a seguir considerarão cada uma das três fases de uma base segura: estabelecer, implantar e manter.

**Estabelecer**

Uma base de segurança é um conjunto predefinido de configurações e melhores práticas, cuidadosamente projetado para criar uma base resiliente e segura para os recursos de computação. Bases seguras implementadas oferecem um ponto de partida confiável para reforçar alvos contra potenciais vulnerabilidades. Vamos examinar duas opções para criar bases seguras:

- **Benchmarks do Center for Internet Security (CIS):** Os benchmarks do CIS são guias abrangentes, orientados pela comunidade e meticulosamente elaborados para estabelecer configurações seguras para diversos recursos de computação. Profissionais de TI e organizações ao redor do mundo contribuem ativamente para a criação e aprimoramento desses benchmarks. Esse esforço colaborativo garante que os benchmarks permaneçam atualizados, adaptáveis a novas ameaças e aplicáveis a uma ampla variedade de tecnologias. Os benchmarks do CIS fornecem um roteiro detalhado para as organizações fortalecerem suas defesas implementando práticas recomendadas e reconhecidas pela indústria.
- **Guia de Implementação Técnica de Segurança (STIG):** STIG é um repositório abrangente de diretrizes e melhores práticas de cibersegurança, elaborado pelo Departamento de Defesa dos Estados Unidos (DoD). Sua missão principal é aprimorar a postura de segurança dos sistemas e redes de informação do DoD. Implementar as recomendações do STIG envolve uma abordagem sistemática, na qual as organizações avaliam seus sistemas e redes com base nas diretrizes, identificam vulnerabilidades ou áreas de não conformidade e tomam medidas corretivas para alinhar-se com as configurações de segurança prescritas. Esse processo iterativo não apenas fortalece as defesas, mas também garante monitoramento contínuo e adaptação às ameaças em evolução. Apesar de sua origem, o impacto do STIG também se estende muito além do setor de defesa, influenciando práticas de cibersegurança tanto no governo quanto nas indústrias privadas.

**Implantação**

Após criar uma base segura, é necessário um método para implantá-la. Duas ferramentas poderosas para implementar essas bases são o Microsoft Group Policy e o Puppet Forge. Utilizar essas soluções pode melhorar consideravelmente a postura de cibersegurança de uma organização, conforme descrito a seguir:

- **Microsoft Group Policy:** O Microsoft Group Policy é uma ferramenta indispensável para organizações que dependem predominantemente de sistemas operacionais Windows. Ela permite que os administradores definam e imponham configurações de segurança em uma rede de dispositivos Windows. Com o Group Policy, é possível criar um conjunto de bases de segurança predefinidas e aplicá-las uniformemente em todos os sistemas Windows de uma organização.
    
    O Group Policy garante que as configurações de segurança sejam aplicadas consistentemente em toda a rede, reduzindo o risco de divergência de configuração e vulnerabilidades. Além disso, concede aos administradores controle centralizado sobre as políticas de segurança, simplificando a gestão e aplicação, além de oferecer controle detalhado sobre as configurações de segurança, permitindo que os administradores adaptem as políticas às necessidades específicas. Uma visão geral do Microsoft Group Policy pode ser encontrada no URL: [https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/hh831791(v=ws.11)](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/hh831791(v=ws.11)).
    
- **Puppet Forge:** O Puppet Forge é uma solução versátil e agnóstica em relação à plataforma. Ele fornece um repositório de módulos pré-construídos e configurações que podem ser utilizados para implantar bases de segurança em diversos sistemas operacionais, incluindo Windows, Linux e macOS. A flexibilidade do Puppet Forge o torna uma escolha popular para ambientes heterogêneos. Ele aproveita a experiência de uma comunidade de código aberto, garantindo atualizações e melhorias constantes. Você pode encontrar um catálogo de módulos criados pelo Puppet no link: [https://forge.puppet.com](https://forge.puppet.com/).

**Manutenção**

Manter bases atualizadas é um requisito obrigatório de uma estratégia de cibersegurança, e a integração de ferramentas como SCAP e CIS-CAT é fundamental para garantir a segurança e a conformidade contínuas dos recursos de computação. Cada uma dessas ferramentas é descrita a seguir:

- **SCAP Compliance Checker:** O Security Content Automation Protocol (SCAP) é uma estrutura padronizada para manter a segurança do sistema. O SCAP Compliance Checker opera comparando as configurações de segurança de um sistema com uma lista predefinida de requisitos de segurança. Se forem encontradas discrepâncias, ele gera relatórios destacando áreas de não conformidade, permitindo que as organizações tomem medidas corretivas rapidamente. Uma vantagem do SCAP Compliance Checker é que ele avalia sistemas com base em uma ampla gama de benchmarks de segurança, incluindo os publicados pelo Instituto Nacional de Padrões e Tecnologia (NIST) e outros padrões específicos da indústria.
- **CIS Configuration Assessment Tool (CIS-CAT):** CIS-CAT é uma ferramenta de avaliação de configuração projetada para avaliar sistemas e aplicativos com base nos benchmarks do CIS, que são curados pelo Center for Internet Security (CIS). Esses benchmarks representam um padrão de excelência para configurações seguras e práticas recomendadas em várias tecnologias, desde sistemas operacionais até navegadores da web. Entre os benefícios do CIS-CAT estão sua flexibilidade, que permite às organizações adaptar as avaliações às suas necessidades e requisitos específicos, e a varredura automatizada, que aumenta a eficiência do processo e reduz o risco de erro humano.

**Fortalecimento de Alvos**

O fortalecimento de alvos é uma abordagem proativa de cibersegurança que reduz vulnerabilidades, mitiga riscos e melhora a postura de segurança geral de uma organização. Ao reforçar a segurança de dispositivos e sistemas, as organizações podem se proteger contra potenciais ameaças e manter a continuidade operacional. Todo novo dispositivo deve ter suas configurações padrão alteradas antes de ser colocado na rede. Implemente benchmarks do CIS para garantir a segurança do dispositivo e utilize firewalls de rede complementados por sistemas de prevenção e detecção de intrusões.

A seguir, revisaremos vários desses alvos possíveis e a abordagem mais eficaz para fortalecê-los:

- **Dispositivos móveis:** Para aprimorar a segurança de dispositivos móveis, as organizações devem adotar políticas de segurança, como senhas fortes ou autenticação biométrica, ativar a criptografia para dados do dispositivo e manter atualizações em dia para sistemas operacionais móveis e aplicativos.
- **Estações de trabalho:** Para proteger estações de trabalho, as organizações podem adotar táticas como implementar firewalls, implantar softwares antivírus e aplicar políticas de segurança que restrinjam privilégios desnecessários para os usuários.
- **Switches:** Para garantir a segurança de um switch, comece substituindo as credenciais de login padrão por senhas fortes para evitar acesso não autorizado e ative a segurança de portas para limitar conexões a dispositivos confiáveis. Outras medidas de segurança incluem a implementação de VLANs para segmentar a rede e reduzir a superfície de ataque, uso de SSH para gestão remota segura e a desativação de portas não utilizadas para impedir o acesso físico não autorizado, medidas de segurança SNMP para proteger protocolos de gerenciamento e listas de controle de acesso (ACLs) para controlar o tráfego e proteger contra acessos não autorizados. Além disso, é recomendável atualizar regularmente o firmware do switch para corrigir vulnerabilidades e monitorar o tráfego de rede em busca de atividades suspeitas.

**Roteadores:** Para garantir a segurança dos roteadores, é fundamental alterar as senhas padrão, habilitar firewalls, desativar o gerenciamento remoto (ou, se necessário, usá-lo apenas com SSH para acesso remoto seguro). É importante manter o firmware atualizado para corrigir vulnerabilidades conhecidas e proteger fisicamente os roteadores em racks de rede. Além disso, é recomendável implementar uma Lista de Controle de Acesso (ACL), utilizar medidas de segurança SNMP e habilitar o registro de logs para auditoria de segurança.

**Infraestrutura em nuvem:** Utilize controles de acesso, criptografia e avaliações de segurança regulares para proteger os recursos baseados em nuvem. Isso inclui a aplicação de configurações de segurança robustas e a definição de permissões estritas para proteger dados sensíveis na nuvem.

**Servidores:** Para o fortalecimento de servidores, é necessário reduzir potenciais vulnerabilidades, aplicar patches de segurança prontamente e implementar o princípio do privilégio mínimo por meio de controles de acesso robustos e logs de auditoria abrangentes. Essas práticas garantem que apenas usuários autorizados possam acessar e modificar os dados e as configurações do servidor.

**Sistemas de Controle Industrial (ICS) e Supervisão de Aquisição de Dados (SCADA):** A segurança de ICS e SCADA envolve práticas como segmentação de rede, reforço de medidas de segurança física e aplicação regular de atualizações de segurança para proteger infraestruturas críticas contra ataques. Devido à sua natureza crítica, esses sistemas requerem proteção rigorosa para evitar interrupções nos processos industriais.

**Sistemas embarcados:** Sistemas embarcados em diversos dispositivos necessitam de métodos de fortalecimento especializados, como minimizar serviços desnecessários e garantir práticas de codificação segura durante o desenvolvimento. Isso é particularmente importante para dispositivos que funcionam em ambientes críticos e com pouca possibilidade de intervenção manual.

**Sistemas Operacionais em Tempo Real (RTOS):** Usados em aplicações de missão crítica, os RTOS precisam de medidas como criptografia, inicialização segura (secure boot) e avaliações frequentes de segurança. É essencial que as configurações padrão, como senhas, sejam alteradas para cada aplicação, garantindo assim maior proteção.

**Dispositivos IoT:** Muitas vezes, dispositivos IoT vêm com configurações padrão, como senhas. Portanto, é importante alterar essas configurações para aumentar a segurança. A ampla superfície de ataque dos dispositivos IoT exige medidas de fortalecimento, incluindo autenticação robusta dos dispositivos, atualizações regulares de firmware e o uso de segmentação de rede para isolar o tráfego IoT. A gestão de dispositivos móveis pode ajudar a proteger os dispositivos móveis, garantindo que todos os softwares estejam atualizados.

**Ponto de Acesso Sem Fio (WAP):** Para melhorar a segurança de um ponto de acesso sem fio, algumas medidas são fundamentais. Primeiramente, altere a senha padrão, que é de conhecimento público e amplamente divulgada. Da mesma forma, modifique o Identificador de Conjunto de Serviço (SSID), conhecido como o nome da rede, removendo a configuração padrão. É recomendável desativar a transmissão de SSID e implementar a filtragem de endereços MAC, adicionando MACs específicos ao ponto de acesso para restringir conexões apenas a dispositivos autorizados. Por fim, utilize criptografia WPA3 para melhorar a proteção dos dados transmitidos.

**Dispositivos Sem Fio**

Dispositivos sem fio transformaram a maneira como nos conectamos e comunicamos, facilitando o acesso a redes de forma mais móvel, mas também trazendo desafios de segurança. A implementação eficaz e otimizada exige uma consideração cuidadosa de fatores de instalação, pesquisas de campo para identificar e corrigir problemas, e mapas de calor para visualizar o desempenho da rede. Ao implantar uma rede sem fio, considere as seguintes informações:

- **Pesquisa de Local:** Conduzir pesquisas de local é um passo essencial para otimizar o desempenho da rede sem fio. Essas pesquisas envolvem uma análise abrangente do ambiente, incluindo a identificação de fontes de interferência, como paredes estruturais, telefones sem fio, micro-ondas, elevadores, estruturas metálicas, portas metálicas e ondas de rádio. A pesquisa de local ajudará a determinar os melhores locais para instalar os pontos de acesso sem fio com os quais os usuários se conectarão.
- **Mapas de Calor:** Um mapa de calor é uma ferramenta valiosa nas mãos de um administrador de rede ao tratar de reclamações sobre cobertura inadequada. Ao identificar visualmente áreas com cobertura deficiente no mapa, os administradores podem identificar de forma eficiente possíveis problemas, incluindo pontos de acesso sem fio defeituosos, que podem ser a causa do problema. Um exemplo desse tipo de mapa de cobertura pode ser visto na Figura 14.1:

![[99 - Anexos/GDS Defence/attachments/f6b817d3-6a18-4e79-8253-04517fe03dff/image.png]]

**Figura 14.1:** Exemplo de mapa de calor de uma rede sem fio

*Visualizando a Figura 14.1, note que as áreas vermelhas e laranjas indicam boa cobertura, enquanto as áreas azuis indicam cobertura fraca ou inexistente, como na seção azul escura no canto superior esquerdo do mapa. Em uma imagem em escala de cinza, áreas em tons mais escuros mostram uma boa conexão, enquanto áreas mais claras indicam conectividade fraca.*

**Soluções Móveis**

No mundo interconectado de hoje, os dispositivos móveis tornaram-se onipresentes, desempenhando um papel crucial tanto na esfera pessoal quanto na profissional. Com o aumento da dependência de soluções móveis, a necessidade de medidas robustas de segurança para proteger dados e recursos sensíveis é maior do que nunca. As seções a seguir exploram técnicas de segurança comuns que podem ser aplicadas a soluções móveis, começando pela gestão de dispositivos móveis.

**Gestão de Dispositivos Móveis (MDM)**

Uma solução de Gestão de Dispositivos Móveis (MDM) oferece controle e manutenção centralizados de dispositivos móveis para garantir a estrita adesão aos protocolos de segurança estabelecidos por uma organização, permitindo que administradores de TI supervisionem, configurem e protejam dispositivos móveis remotamente.

Entre suas principais responsabilidades, o MDM é configurado pela equipe de TI para impor diretrizes de segurança, como criptografia, requisitos de senha e listas de permissões de aplicativos. Essas medidas garantem que todos os dispositivos utilizados dentro da organização estejam em conformidade com os padrões de segurança, reduzindo a probabilidade de vazamento de dados. Além disso, em caso de perda ou roubo de um dispositivo, o MDM pode realizar uma limpeza remota para apagar todos os dados e restaurar o dispositivo para as configurações de fábrica, prevenindo qualquer possível roubo de dados.

**Modelos de Implantação**

Existem três modelos de implantação para soluções móveis, cada um com seus próprios requisitos de segurança:

- **Traga Seu Próprio Dispositivo (BYOD):** As políticas de BYOD permitem que os funcionários usem seus dispositivos pessoais para tarefas relacionadas ao trabalho. Embora isso possa aumentar a produtividade, também apresenta um risco de segurança, pois a natureza dessas políticas significa que os dados e o acesso da empresa são carregados em um dispositivo frequentemente removido das instalações da empresa e usado para fins pessoais. Para mitigar esses riscos, as organizações devem implementar técnicas de containerização para separar dados de trabalho e pessoais e impor políticas de segurança rigorosas na parte relacionada ao trabalho do dispositivo. O dispositivo deve estar em conformidade com as políticas de segurança da empresa, e o proprietário não pode utilizá-lo para fins pessoais durante o expediente, permitindo a instalação de aplicativos da empresa.
- **Escolha Seu Próprio Dispositivo (CYOD):** CYOD é uma política em que a empresa oferece aos funcionários uma seleção de dispositivos aprovados para escolher. Esses dispositivos são de propriedade e gerenciados pela organização. Esse modelo permite flexibilidade ao usar dispositivos da empresa, mas ainda mantém o controle de segurança.
- **Propriedade Corporativa, Uso Pessoal Permitido (COPE):** Neste modelo, as organizações fornecem aos funcionários dispositivos corporativos que podem ser usados tanto para fins comerciais quanto pessoais, mas devem estar em conformidade com as políticas da empresa. Esses dispositivos terão criptografia completa para evitar o roubo de dados caso sejam deixados sem supervisão. É importante que os dispositivos móveis tenham senhas fortes e bloqueios de tela para proteger os dados armazenados.

**Métodos de Conexão**

O dispositivo móvel padrão é equipado com várias formas de se conectar a diferentes redes ou serviços, dependendo da função, como localização, acesso à internet ou conexão com outro dispositivo. Nesta seção, analisaremos cinco principais métodos de conexão: sem fio, Bluetooth, celular, Serviço de Posicionamento Global (GPS) e Comunicação de Campo Próximo (NFC).

- **Rede Sem Fio:** Dispositivos sem fio geralmente se conectam a uma rede por meio de um ponto de acesso sem fio (WAP). Em um ambiente doméstico, isso é chamado de roteador sem fio. A infraestrutura em uma rede sem fio se refere a uma configuração de WAP. Uma conexão entre dois dispositivos sem fio, feita sem um WAP, é chamada de rede ad hoc.
    
    Um exemplo desse tipo de rede é o Wi-Fi Direct, no qual dois dispositivos habilitados para Wi-Fi estabelecem uma conexão direta entre si usando o Wi-Fi Protected Setup (WPS), geralmente com o simples pressionar de um botão. O Wi-Fi Direct dispensa a necessidade de um WAP, sendo eficiente para comunicação direta entre dispositivos, mas não é adequado para compartilhamento de internet.
    

A lista a seguir aborda alguns conceitos-chave relacionados a redes sem fio:

- **Portal Cativo:** Um portal cativo pode ser usado para controlar o acesso a um WAP. Por exemplo, quando você se conecta à rede sem fio de um aeroporto, você se conecta ao Wi-Fi gratuito, mas não consegue acessar a internet imediatamente. Em vez disso, você é redirecionado para um portal cativo, onde pode precisar fornecer informações adicionais, como endereço de e-mail ou dados de conta do Facebook ou Google. Você também pode ser solicitado a concordar com a Política de Uso Aceitável (AUP) ou optar por uma assinatura premium, que oferece uma conexão mais rápida.
- **WPS:** O WPS permite conectar-se a uma rede sem fio simplesmente pressionando um botão, eliminando a necessidade de inserir uma senha toda vez.
- **Chave Pré-Compartilhada (PSK):** PSK refere-se a uma senha ou chave secreta pré-compartilhada usada para autenticar e proteger o acesso a uma rede sem fio. Quando você pede a senha do Wi-Fi em um restaurante, a senha fornecida é o PSK.
- **Ataque Gêmeo Maligno (Evil Twin Attack):** Em um ataque gêmeo maligno, o invasor usa um SSID idêntico ou semelhante ao da vítima. Os sinais desse ataque incluem uma conexão de internet mais lenta e a impossibilidade de acessar dados corporativos, pois você está, na verdade, na rede errada, criada pelo invasor.

**Nota**

A segurança sem fio, incluindo protocolos de criptografia e autenticação, será abordada nos protocolos criptográficos mais adiante no capítulo.

**Bluetooth** é uma tecnologia sem fio de curto alcance comumente utilizada para conectar periféricos, como fones de ouvido e teclados. Para melhorar a segurança, recomenda-se desativar conexões Bluetooth desnecessárias, utilizar o Bluetooth Low Energy (BLE) que usa geração aleatória para transferências de dados, sempre que possível, e manter os dispositivos em modo não-descoberto quando não estiverem em uso, para evitar conexões não autorizadas. Outras características adicionais do Bluetooth incluem:

- **Autenticação:** Dispositivos Bluetooth normalmente autenticam-se ou “pareiam” entre si usando uma chave de acesso ou PIN. É crucial alterar essa chave de acesso, que geralmente vem configurada como um valor padrão, como “0000”. Usar uma chave de acesso segura e exclusiva melhora significativamente a segurança das conexões Bluetooth. Além disso, é recomendável revisar e gerenciar regularmente a lista de dispositivos pareados para garantir que apenas dispositivos confiáveis tenham acesso à rede.
- **Bluetooth de Baixa Energia (BLE):** O BLE prioriza a eficiência energética e utiliza endereços de dispositivos gerados aleatoriamente para impedir rastreamento e identificação, sendo a primeira escolha para uma ampla gama de aplicações em que a conservação da bateria é crítica. O BLE é comumente encontrado em dispositivos vestíveis, aparelhos de saúde, sensores de IoT e gadgets para automação residencial. Dispositivos que utilizam BLE podem funcionar por longos períodos (às vezes anos) com baterias de pequenas dimensões, como as de moeda, sem precisar de substituições frequentes.
- **Ataques de Bluetooth:** **Bluejacking** é um tipo de ataque no qual indivíduos enviam mensagens ou cartões de visita não solicitados para dispositivos habilitados para Bluetooth nas proximidades, como smartphones ou laptops. Ele explora o modo “descoberto” do dispositivo alvo, permitindo que o remetente interaja com o destinatário sem emparelhamento prévio. Por outro lado, **Bluesnarfing** é uma ação maliciosa que envolve o acesso não autorizado aos dados de um dispositivo habilitado para Bluetooth (como contatos, mensagens ou arquivos) sem o conhecimento ou consentimento do proprietário.

**Redes Celulares** (cujas versões mais recentes são 4G e 5G) são responsáveis por fornecer serviços móveis de voz e dados em grandes áreas geográficas. Elas dependem de uma rede de torres de celular e satélites para conectar dispositivos móveis à internet e entre si. Em geral, as redes celulares são consideradas seguras devido aos seus protocolos de criptografia. No entanto, vulnerabilidades, como clonagem de cartões SIM e interceptação, ainda existem, tornando essencial manter dispositivos e configurações de rede atualizados para mitigar esses riscos.

**Comunicação de Campo Próximo (NFC)** é outra tecnologia que aproveita as conexões celulares. O NFC permite que dispositivos se comuniquem quando estão próximos, geralmente a poucos centímetros de distância. Essa tecnologia é a base dos sistemas de pagamento sem contato, como Apple Pay e Google Wallet, permitindo transações seguras ao aproximar smartphones ou cartões de crédito de um terminal compatível. Recomenda-se armazenar cartões habilitados para NFC dentro de uma bolsa ou carteira de alumínio para evitar que alguém muito próximo consiga clonar informações do cartão.

**Serviços de Posicionamento Global (GPS)**, mais conhecidos como GPS, é uma tecnologia baseada em satélites que fornece informações precisas de localização por meio da triangulação de sinais de múltiplos satélites, processo conhecido como geolocalização. O GPS é usado por sistemas de navegação veicular para guiar até um destino, e o rastreamento via GPS utiliza esses sinais para determinar as coordenadas geográficas exatas de um dispositivo. Embora o GPS dependa de satélites, o dispositivo que recebe os sinais pode transmitir dados de localização por meio de uma rede celular para serem acessados remotamente ou utilizados em diversas aplicações.

### Soluções Móveis – Outros Fatores

Além dos conceitos definidos nas seções anteriores, outros fatores importantes relacionados a soluções móveis incluem:

- **Identificação por Radiofrequência (RFID):** O RFID utiliza frequências de rádio para identificar campos eletromagnéticos em uma etiqueta RFID e rastrear ativos. É amplamente usado em lojas, com etiquetas anexadas a produtos de alto valor para evitar furtos. Quando um item deixa a loja, um alarme é ativado. A tecnologia também é aplicada em cartões de proximidade, que são cartões com circuito integrado utilizados, por exemplo, como passes de acesso a edifícios.
- **Geolocalização:** Geolocalização é um termo amplo que abrange o processo de determinar a localização física de um dispositivo utilizando vários métodos. Embora o GPS seja uma das tecnologias comuns para geolocalização, ele não é o único. A geolocalização também pode utilizar redes Wi-Fi, torres de celular, beacons Bluetooth e outras tecnologias baseadas em localização para estimar a posição de um dispositivo.
- **Tethering:** Tethering é um método de conexão para dispositivos móveis que serve como uma ponte entre um smartphone habilitado para GPS e outros dispositivos (como laptops), fornecendo acesso à internet.

### Configurações de Segurança Sem Fio

No mundo corporativo, a tecnologia sem fio é uma parte essencial das operações diárias, usada com frequência devido à necessidade de flexibilidade e mobilidade, permitindo que os funcionários trabalhem de diversos locais, tanto no escritório quanto remotamente. Essa versatilidade aumenta a produtividade e a colaboração.

No entanto, com a conveniência da tecnologia sem fio também vêm os riscos de segurança. Ameaças cibernéticas, como acesso não autorizado e interceptação de dados, representam perigos significativos para redes corporativas. Consequentemente, a importância de medidas de segurança robustas para redes sem fio não pode ser subestimada.

Nas seções seguintes, revisaremos quatro conceitos-chave relacionados a configurações de segurança sem fio, começando com o Wi-Fi Protected Access 3 (WPA3).

**Wi-Fi Protected Access 3 (WPA3)**

O WPA3 foi lançado em 2018 para resolver as fraquezas do WPA2. Ele depende principalmente da Autenticação Simultânea de Iguais (SAE) para o estabelecimento e criptografia de chaves, diferindo da criptografia de 128 bits do WPA2. A seguir, alguns recursos principais do WPA3:

- **Quadros de Gerenciamento Protegidos (PMF):** Permitem transmissão multicast e protegem pacotes sem fio contra ataques de vetor de inicialização (IV), nos quais o invasor tenta capturar as chaves de criptografia.
- **WPA3-Enterprise:** Em contraste com os 128 bits suportados pelo WPA2, o WPA3 possui uma versão empresarial que o torna adequado para departamentos governamentais e financeiros. O WPA3-Enterprise utiliza o algoritmo Elliptic-Curve Diffie Hellman Ephemeral (ECDHE) para o handshake inicial.
- **SAE (Simultaneous Authentication of Equals):** SAE substitui o WPA2-PSK. SAE usa um handshake muito seguro do tipo Diffie Hellman, chamado Dragonfly, e protege contra ataques de força bruta, utilizando a Perfect Forward Secrecy (PFS), garantindo que suas chaves de sessão não possam ser comprometidas.
- **Wi-Fi Easy Connect:** Facilita a conexão de dispositivos IoT, como smartphones, simplesmente por meio de um código QR.
- **Wi-Fi Enhanced Open:** É uma melhoria da autenticação aberta do WPA2 que usa criptografia. Pode ser utilizado em áreas públicas, como hotéis, cafés e aeroportos, onde não há necessidade de senha, e também previne espionagem usando PMF.

**AAA/Remote Authentication Dial-In User Service (RADIUS)**

RADIUS é um protocolo de rede e uma arquitetura cliente-servidor amplamente utilizada para centralizar as funções de autenticação, autorização e contabilidade (AAA) em redes corporativas. Suas principais características incluem:

- **Autenticação:** Verificação da identidade do usuário, geralmente através de métodos como senha ou PIN.
- **Autorização:** Determinação do nível de acesso concedido a um usuário autenticado.
- **Contabilidade:** RADIUS registra detalhes das atividades dos usuários, o que ajuda na detecção de incidentes de segurança, análise pós-incidente e conformidade.
- **Clientes RADIUS:** Não se referem a dispositivos de desktop, mas sim a servidores com funcionalidades específicas. Exemplos incluem VPNs, WAPs e switches autenticados via 802.1x, que exigem certificação do ponto de extremidade.
- **Segredo Compartilhado:** Um “segredo compartilhado” (ou senha compartilhada) é utilizado pelo cliente RADIUS para se comunicar com o servidor RADIUS para autenticação e autorização.

### Protocolos Criptográficos

Uma rede sem fio deve ser configurada com parâmetros de segurança. Sem criptografia, qualquer pessoa dentro do alcance pode interceptar e ler pacotes que trafegam pela rede. Os padrões de segurança determinam quais protocolos criptográficos são suportados, como as chaves de criptografia são geradas e os métodos disponíveis para autenticar dispositivos que tentam se conectar à rede. Esses protocolos incluem os seguintes:

- **Wired Equivalent Privacy (WEP):** O WEP foi um protocolo de segurança desatualizado e problemático devido à sua segurança insuficiente. Ele usava uma chave de criptografia de apenas 64 bits com o cifrador de fluxo RC4, o que o tornava vulnerável a ataques. O WEP utilizava um vetor de inicialização (IV) de 24 bits para ajudar a criptografar pacotes de dados, mas, devido à reutilização dos IVs, os atacantes conseguiam prever e quebrar facilmente as chaves de criptografia.
- **Wi-Fi Protected Access (WPA):** O WPA foi projetado para corrigir vulnerabilidades críticas do WEP. Ele ainda utilizava o cifrador RC4, mas também introduziu o Protocolo de Integridade de Chave Temporal (TKIP), que aumentava a segurança do Wi-Fi, alterando dinamicamente as chaves de criptografia.
- **Wi-Fi Protected Access 2 (WPA2):** O WPA2 é atualmente o protocolo mais comumente usado. Ele utiliza o Advanced Encryption Standard com Protocolo de Autenticação de Mensagem em Modo de Contador (WPA2 CCMP) com uma chave de criptografia de 128 bits e criptografia AES, oferecendo proteção robusta para redes sem fio.
- **Wi-Fi Protected Access 3 (WPA3):** O WPA3 depende principalmente da SAE para o estabelecimento de chaves e criptografia, tornando-o mais seguro do que o WPA2-CCMP.

### Protocolos de Autenticação

Protocolos de autenticação são um conjunto de regras pelos quais as partes envolvidas devem provar suas identidades. Eles desempenham um papel crucial nas redes corporativas, garantindo acesso seguro, possibilitando o monitoramento eficaz de usuários e a aplicação de políticas, fortalecendo a responsabilidade corporativa e protegendo ativos digitais. Esses protocolos incluem:

- **Protected Extensible Authentication Protocol (PEAP):** PEAP é uma versão do Extensible Authentication Protocol (EAP) que encapsula e criptografa os dados EAP usando um certificado armazenado no servidor, tornando-o mais seguro para Redes Locais Sem Fio (WLANs).
- **802.1x:** Este é um padrão abrangente de controle de acesso. O 802.1x permite o acesso apenas a usuários ou dispositivos autenticados e, portanto, é usado por switches gerenciados para autenticação baseada em porta. Necessita de um certificado instalado no ponto de extremidade (cliente ou dispositivo) para autenticação. Para autenticação sem fio, o switch precisa utilizar um servidor RADIUS para redes empresariais.
- **EAP-TLS:** EAP-TLS é uma versão específica e segura de autenticação sem fio que exige um certificado armazenado no ponto de extremidade (cliente ou dispositivo) para verificar a identidade e autorização.
- **EAP-TTLS:** O EAP-TTLS usa duas fases: a primeira configura uma sessão segura com o servidor, criando um túnel usando certificados armazenados no servidor e visíveis para o cliente. A segunda autentica as credenciais do cliente.
- **EAP-FAST:** Desenvolvido pela Cisco, o EAP-FAST é usado em redes sem fio e conexões ponto a ponto para realizar autenticação de sessão. É o único desses protocolos de autenticação que não usa certificado.

### Segurança de Aplicações

Além de redes e dispositivos, é importante garantir que as aplicações sejam seguras. O software em que confiamos pode ser vulnerável a invasões, colocando dados sensíveis em risco. A seguir estão alguns aspectos fundamentais da segurança de aplicações:

- **Validação de Entrada:** A validação de entrada garante que todos os dados, seja inseridos por meio de uma página da web ou de um assistente, estejam em conformidade com regras predefinidas, formatos e intervalos permitidos. A validação de entrada protege contra ataques como injeção de SQL, estouro de buffer e ataques de estouro de número inteiro, assegurando que dados maliciosos sejam rejeitados.
- **Cookies Seguros:** Cookies são pequenos pacotes de dados fundamentais para a navegação na web, que preservam sessões de usuário, preferências e tokens de autenticação. No entanto, cookies podem representar riscos de privacidade e vulnerabilidades de segurança se não forem gerenciados adequadamente.
- **Análise de Código Estático:** No processo de análise de código estático, desenvolvedores inspecionam o código-fonte do software para identificar e eliminar possíveis falhas de segurança, como estouro de buffer ou injeção de número inteiro. Essa verificação ocorre sem que o código seja executado.
- **Assinatura de Código:** A assinatura de código é um mecanismo digital que funciona como um selo criptográfico, garantindo a autenticidade e confiabilidade do software, verificando que o código não foi adulterado e que vem de uma fonte confiável.
- **Práticas de Codificação Segura:** As práticas de codificação segura são diretrizes e princípios que os desenvolvedores de software seguem para escrever código de maneira que priorize a segurança e reduza o risco de vulnerabilidades ou fraquezas exploráveis por atacantes. Essas práticas são essenciais para criar software seguro e resiliente.

### Sandboxing

O sandboxing de uma aplicação envolve isolá-la da rede para testes, aplicação de patches ou inspeção completa de malware. Podemos criar uma máquina virtual isolada usando contêineres, como Docker, ou uma ferramenta de terceiros, como o Cuckoo, que é o principal sandbox de código aberto para inspeção automatizada de malware. A maioria dos navegadores modernos, como Google Chrome, Mozilla Firefox e Microsoft Edge, utiliza sandboxes para isolar abas ou processos individuais. Se uma aba ou website contiver código malicioso, ele fica confinado ao sandbox, sem afetar o navegador ou o computador.

### Monitoramento

A codificação segura estende seu papel para a detecção e resposta por meio de monitoramento aprimorado. Utilizando sistemas de registro e alerta, é possível detectar ameaças e atividades maliciosas. O monitoramento avançado permite que analistas de segurança ajam rapidamente com base nas informações detalhadas fornecidas. Soluções comerciais, como SolarWinds Security Event Manager e Splunk, oferecem monitoramento e alerta robustos para ajudar empresas a detectar e responder a ameaças potenciais.

O Splunk, em particular, realiza várias tarefas importantes como parte dessa solução. Essas etapas são descritas na Tabela 14.1:

| Passo | Descrição |
| --- | --- |
| Coleta de Dados | Reúne dados de várias fontes de TI (logs, rede) |
| Agregação de Dados | Centraliza e organiza os dados coletados |
| Análise em Tempo Real | Analisa dados continuamente em busca de ameaças |
| Alerta | Dispara alertas quando ameaças potenciais são detectadas |
| Informações Detalhadas | Fornece detalhes específicos sobre o evento de segurança |
| Resposta Rápida | Analistas de segurança investigam e respondem rapidamente |
| Resolução de Incidentes | Ações para mitigar a ameaça |
| Relatório | Gera relatórios e logs para análise e conformidade |
| Soluções Comerciais | Utiliza ferramentas como Splunk ou SolarWinds para monitoramento |

**Nota:**

Mais informações sobre o SolarWinds Security Event Manager podem ser encontradas em [https://www.solarwinds.com/security-event-manager](https://www.solarwinds.com/security-event-manager), e o site da OWASP contém informações sobre codificação segura.

**Resumo**

Este capítulo abordou os conceitos de segurança de base e sua importância para a proteção de dispositivos. A discussão incluiu métodos de implantação e manutenção, além dos aspectos de reforço de dispositivos de rede para protegê-los contra ataques. Seções posteriores abordaram o planejamento e a manutenção de redes sem fio, a gestão de dispositivos móveis considerando diversos modelos e métodos de segurança, e uma revisão de segurança de aplicações, práticas de sandboxing e metodologias de monitoramento.

O conhecimento adquirido neste capítulo prepara você para responder a quaisquer questões relacionadas ao Objetivo 4.1 do exame CompTIA Security+.

O próximo capítulo do livro é o Capítulo 15, que explica as implicações de segurança de um gerenciamento adequado de hardware, software e dados.

**Objetivos do Exame 4.1**

**Dado um cenário, aplicar técnicas de segurança comuns aos recursos de computação.**

- **Bases seguras**: Padrões fundamentais de configuração de segurança:
    - **Estabelecer**: Definir medidas de segurança
    - **Implantar**: Implementar medidas de segurança
    - **Manter**: Sustentar e atualizar medidas de segurança
- **Reforço de alvos**: Tornando os alvos mais seguros:
    - Dispositivos móveis: Proteção para smartphones e tablets
    - Estações de trabalho: Aprimoramento da segurança em computadores de mesa
    - Switches: Segurança para switches de rede
    - Roteadores: Fortalecimento de segurança em roteadores de rede
    - Infraestrutura de nuvem: Proteção de recursos baseados em nuvem
    - Servidores: Melhoria da segurança em sistemas de servidores
    - ICS/SCADA: Proteção para sistemas de controle industrial e SCADA
    - Sistemas embarcados: Reforço da segurança para dispositivos embarcados
    - RTOS: Segurança para sistemas operacionais em tempo real
    - Dispositivos IoT: Reforço da segurança para dispositivos de Internet das Coisas
- **Dispositivos sem fio**: Equipamentos móveis e de tecnologia sem fio:
    - Considerações de instalação: Fatores para uma configuração bem-sucedida
    - Pesquisas de site: Avaliação do local para cobertura sem fio ideal
    - Mapas de calor: Visualização de intensidade do sinal e áreas de cobertura
- **Soluções móveis**: Soluções para gestão de dispositivos móveis
    - **Gestão de Dispositivos Móveis (MDM)**: Controle e segurança de dispositivos móveis:
        - **Modelos de implantação**: Abordagens para implantar soluções móveis
        - **BYOD (Traga Seu Próprio Dispositivo)**: Funcionários usam dispositivos pessoais
        - **COPE (Dispositivo Corporativo, Uso Pessoal)**: Dispositivos da empresa com uso pessoal permitido
        - **CYOD (Escolha Seu Próprio Dispositivo)**: Funcionário seleciona dispositivo aprovado pela empresa
- **Métodos de conexão**: Formas de acessar dados e serviços:
    - **Celular**: Conectividade de rede móvel
    - **Wi-Fi**: Conectividade de rede sem fio
    - **Bluetooth**: Tecnologia de comunicação sem fio de curto alcance
- **Configurações de segurança de rede sem fio**: Manter sua rede sem fio segura:
    - **WPA3**: Protocolo de segurança Wi-Fi avançado
    - **RADIUS**: Autenticação e autorização centralizadas
    - **Protocolos criptográficos**: Métodos seguros de transmissão de dados
    - **Protocolos de autenticação**: Verificação da identidade do usuário
- **Segurança de Aplicações**: Garantindo que as aplicações que usamos sejam seguras:
    - **Validação de entrada**: Garantir a integridade dos dados
    - **Cookies seguros**: Proteção de dados de sessão do usuário
    - **Análise de código estático**: Verificação de vulnerabilidades no código
    - **Assinatura de código**: Verificação da autenticidade do código
    - **Sandboxing**: Isolamento de aplicações para testes de segurança
- **Monitoramento**: Observação contínua para potenciais problemas
