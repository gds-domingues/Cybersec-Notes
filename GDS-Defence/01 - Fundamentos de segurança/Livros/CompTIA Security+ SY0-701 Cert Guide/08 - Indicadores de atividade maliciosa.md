---
tipo: referência
notion_id: 1c3b843c69aa81128405db74e6b411f4
fonte_url: https://app.notion.com/p/1c3b843c69aa81128405db74e6b411f4
titulo_original: Compreendendo Indicadores de Atividade Maliciosa
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- 'CompTIA Security+ SY0-701 Cert Guide '
- Capítulos
tags_originais:
- Ameaças Vulnerabilidades e Mitigações
ultima_edicao_origem: '2025-03-27T17:39:22.945Z'
tags:
- area/fundamentos-de-seguranca
- tipo/referencia
- origem/gds-defence
- estudo/capitulo
- tema/principios-de-seguranca
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/CompTIA Security+ SY0-701 Cert Guide/Capítulos/Compreendendo Indicadores de Atividade Maliciosa 1c3b843c69aa81128405db74e6b411f4.md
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
capitulo: 8
areas_relacionadas:
- area/hardware-firmware-e-sistemas-embarcados
ordem_leitura: 16
---
# 08 - Indicadores de atividade maliciosa

[[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/00 - Índice - CompTIA Security+ SY0-701 Cert Guide|CompTIA Security+ SY0-701 Cert Guide]]  ·  [[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/Questionários/08 - Questões de revisão|Prática]]  ·  [[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/07 - Tipos de vulnerabilidades|← Anterior]]  ·  [[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/09 - Compreendendo o Propósito das Técnicas de Mitigação Usadas para Proteger a Empresa|Próximo →]]

Parte: 2
Capítulo: 8
Status: Done
Tags: Ameaças Vulnerabilidades e Mitigações

Este capítulo aborda os seguintes tópicos relacionados ao Objetivo 2.4 (Dado um cenário, analisar indicadores de atividade maliciosa) do exame de certificação CompTIA Security+ SY0-701:

1. **Ataques de Malware**
2. **Ataques Físicos**
3. **Ataques de Rede**
4. **Ataques de Aplicação**
5. **Ataques Criptográficos**
6. **Ataques de Senha**
7. **Indicadores**

As ameaças e ataques podem assumir várias formas, cada uma requerendo uma abordagem distinta para detecção, prevenção e mitigação. Este capítulo explora uma ampla gama de tópicos, incluindo diferentes tipos de malware, como ransomware, Trojans, worms e spyware; várias metodologias de ataque, como ataques físicos, ataques de força bruta e clonagem de RFID; ataques diversos em rede e aplicações; ataques específicos relacionados à criptografia e senhas; e indicadores que sinalizam atividades maliciosas potenciais.

### Tópicos Fundamentais

### Ataques de Malware

**Software Malicioso**

Malware é software projetado para infiltrar um sistema de computador e possivelmente danificá-lo sem o conhecimento ou consentimento do usuário. Malware é um termo amplo usado por profissionais de TI para incluir vírus, worms, cavalos de Troia (Trojans), spyware, rootkits, adware e outros tipos de software indesejável.

Como profissional de segurança, você deve se esforçar para impedir que o malware infecte os sistemas. Para defendê-los, é necessário primeiro definir e categorizar o malware para, então, implementar medidas preventivas. Também é importante localizar e remover ou colocar em quarentena o malware em um sistema de computador caso ele se manifeste.

Para o exame Security+ SY0-701, você deve conhecer vários tipos de ataques de malware. O malware é projetado para infiltrar, danificar ou reunir informações de um sistema sem o consentimento do usuário. Nos últimos anos, houve uma mudança de ênfase de vírus para outros tipos de malware, como spyware e ransomware. Embora muitas pessoas estejam familiarizadas com os vírus e tenham algum tipo de software antivírus em execução, muitos ainda desconhecem os diversos outros tipos de malware, como ocorrem e como se proteger contra eles. Como resultado, profissionais de TI passam muito tempo solucionando problemas relacionados a malware que não são causados por vírus e treinando os usuários sobre como se proteger no futuro.

### Ransomware

Algumas pessoas de má índole usam um tipo particularmente astuto de malware conhecido como **ransomware**, que restringe o acesso a um sistema de computador e exige que um resgate seja pago. O ransomware informa ao usuário que, para descriptografar os arquivos ou desbloquear o computador e recuperar o acesso, é necessário fazer um pagamento por meio de um dos diversos serviços bancários, geralmente usando criptomoedas, como Bitcoin. Ele costuma se propagar como um Trojan ou worm, geralmente utilizando criptografia para tornar os arquivos do usuário inacessíveis. Esse uso de criptografia também é conhecido como extorsão cripto-viral. Exemplos de ransomware incluem WannaCry, NotPetya, Nyetya, SamSam e BadRabbit. Um dos métodos mais comuns de infecção por ransomware é através de ataques de phishing e spear-phishing. Você aprendeu sobre phishing e spear-phishing no Capítulo 6, “Compreendendo Atores de Ameaças Comuns e Superfícies de Ataque”.

A Figura 8-1 mostra uma mensagem exibida para a vítima de um ataque de ransomware. O ransomware ilustrado nessa figura é o conhecido WannaCry.

---

### Trojans

Os **cavalos de Troia** ou **Trojans** aparentam realizar funções desejáveis, mas na realidade executam funções maliciosas em segundo plano. Eles tecnicamente não são vírus e podem ser baixados facilmente sem serem notados. Também podem ser transferidos para um computador por meio de mídia removível, especialmente pendrives USB. Um exemplo de Trojan é um arquivo contido em um programa baixado, como um gerador de chaves (keygen) — usado com software pirata — ou outro executável. Se um usuário reclama de desempenho lento do sistema e alertas frequentes do antivírus, e recentemente instalou um programa suspeito da internet ou de um pendrive USB, o computador dele pode estar infectado por um Trojan.

---

### Worms

Um **worm** é muito parecido com um vírus, exceto que ele se auto-replica, enquanto um vírus não. Ele faz isso na tentativa de se espalhar para outros computadores. Os worms aproveitam vulnerabilidades de segurança em sistemas operacionais e aplicativos, incluindo backdoors. Eles buscam outros sistemas na rede ou na Internet que estejam executando as mesmas aplicações e replicam para esses sistemas. Com um worm, o usuário não precisa acessar e executar o malware. Um vírus, por outro lado, precisa de um portador para atingir a próxima vítima e precisa de instruções explícitas para ser executado, ou deve ser executado pelo usuário. Um worm não precisa de um portador ou de instruções explícitas para ser executado.

Um exemplo bem conhecido de worm é o Nimda (admin ao contrário), que se propagou automaticamente pela Internet em 22 minutos em 2001, causando danos generalizados. Ele se espalhou por compartilhamentos de rede, e-mails em massa e vulnerabilidades do sistema operacional.

Às vezes, um worm não possui um payload, ou seja, não contém código que possa prejudicar um computador. Ele pode ou não incluir outro malware, mas mesmo que não inclua, ele pode causar uma interrupção geral do tráfego de rede e das operações do computador devido à sua capacidade de auto-replicação.

No final dos anos 2010, diferentes tipos de ransomware (incluindo WannaCry) se propagaram como worms, escaneando e infectando sistemas vulneráveis ao explorar uma vulnerabilidade conhecida do SMB do Windows.

---

### Spyware

O **spyware** é um tipo de malware que monitora e coleta secretamente as atividades do usuário, incluindo pressionamentos de teclas, hábitos de navegação e informações pessoais. Indicadores de spyware podem incluir o seguinte:

- Comportamento inesperado do sistema, como desempenho lento
- Padrões de tráfego de rede incomuns, indicando que dados podem estar sendo enviados para servidores remotos
- Presença de software ou processos desconhecidos em execução no sistema

A mitigação contra spyware envolve o uso de ferramentas anti-malware, manter o software atualizado e praticar hábitos de navegação seguros.

---

### Bloatware

**Bloatware** é software que consome recursos excessivos do sistema e muitas vezes vem pré-instalado em dispositivos. Embora nem sempre seja mal-intencionado, o bloatware pode prejudicar o desempenho do sistema. Indicadores de bloatware incluem:

- Diminuição do desempenho do sistema ou inicialização lenta
- Presença de aplicativos desconhecidos que são difíceis de remover
- Consumo significativo de memória ou espaço em disco por aplicativos desconhecidos

A remoção de bloatware geralmente envolve o uso de ferramentas especializadas de desinstalação ou remoção manual por técnicos qualificados.

---

### Vírus

Um **vírus de computador** é um código que executa no computador sem o conhecimento do usuário; ele infecta o computador quando o código é acessado e executado. Para que os vírus façam seu trabalho sujo, eles precisam primeiro ser executados pelo usuário de alguma forma. Um vírus também possui a capacidade de se replicar e pode espalhar cópias de si mesmo por todo o computador após ser executado pela primeira vez — pelo usuário ou de outra forma. Ao infectar arquivos acessados por outros computadores, um vírus pode se espalhar para esses outros sistemas.

Um vírus pode se replicar modificando outros programas de computador e inserindo seu código.

Indicadores de um vírus incluem:

- Falhas incomuns do sistema ou erros
- Criação de arquivos desconhecidos ou modificação de arquivos existentes
- Alertas de software antivírus/anti-malware ou desativação de ferramentas de segurança

O combate aos vírus exige soluções robustas de antivírus/anti-malware, varreduras regulares do sistema e adesão a práticas de download e e-mail seguras.

### Keylogger

Um **keylogger** é um tipo de malware que captura cada pressionamento de tecla feito pelo usuário em um sistema, permitindo que o invasor roube dados sensíveis, como credenciais. Existem dois tipos principais de keyloggers: dispositivos de hardware e software. Um keylogger de hardware é um pequeno dispositivo que pode ser colocado entre o teclado do usuário e o sistema principal. Keyloggers de software são programas dedicados a rastrear e registrar as teclas digitadas pelo usuário.

**Dica:**

Em alguns países, keyloggers são legais e permitem que empregadores monitorem o uso de seus computadores. No entanto, regulamentações recentes, como o Regulamento Geral de Proteção de Dados (GDPR) na União Europeia, tornaram o uso de keyloggers um tema delicado e controverso. Atores mal-intencionados usam keyloggers para roubar senhas e outras informações confidenciais.

Existem várias categorias de keyloggers baseados em software:

- **Keylogger baseado em Kernel**: Um programa no nível do kernel obtém acesso root e intercepta pressionamentos de teclas que passam pelo kernel. Esse método é difícil de desenvolver e combater, pois keyloggers no nível do kernel são difíceis de detectar por aplicações de modo de usuário que não possuem acesso root. São frequentemente implementados como rootkits que subvertem o kernel para obter acesso não autorizado ao hardware.
- **Keylogger baseado em API**: Este tipo de keylogger compromete APIs dentro de uma aplicação em execução. Diferentes tipos de malware exploram APIs do Windows, como GetAsyncKeyState() e GetForegroundWindow(), para realizar atividades de keylogging.
- **Keylogger baseado em Hypervisor**: Este keylogger é eficaz em ambientes virtuais, onde um hypervisor pode ser comprometido para capturar informações confidenciais.
- **Keylogger de captura de formulários Web**: Rouba dados de submissões de formulários na Web, registrando eventos de navegação na função “submit”.
- **Keylogger baseado em JavaScript**: Tags JavaScript maliciosas podem ser injetadas em uma aplicação Web para capturar eventos de teclas (como a função onKeyUp() em JavaScript).
- **Keylogger de injeção na memória**: Esse tipo de keylogger interfere nas tabelas de memória associadas a um navegador e a outras funções do sistema.

---

### Não É Possível Salvar Todos os Computadores do Malware!

Infelizmente, às vezes os computadores ficam tão infectados por malware que não podem ser salvos. Nesse caso, os dados devem ser feitos backup (removendo o disco rígido e conectando-o a outro sistema, se necessário), e o sistema operacional e os aplicativos devem ser reinstalados. O UEFI/BIOS do computador também deve ser atualizado. Após a reinstalação, o sistema deve ser verificado para garantir que não restem efeitos residuais e que o disco rígido funcione adequadamente.

---

### Bomba Lógica

Uma **bomba lógica** é um código inserido em um software com o intuito de iniciar uma função maliciosa quando critérios específicos são atendidos. Bombas lógicas se misturam entre malware e sistemas de entrega de malware. Elas são software indesejado, mas têm a intenção de ativar vírus, worms ou Trojans em um horário específico. Trojans programados para ativação em uma data específica também são conhecidos como bombas de tempo. A bomba lógica fica “ticando” até que a hora, data ou outros parâmetros corretos sejam atingidos. Algumas das piores bombas não envolvem nenhuma explosão visível. Uma bomba lógica pode ser contida dentro de um vírus ou carregada separadamente.

Se você, como administrador de segurança, suspeitar que encontrou uma bomba lógica ou parte de um código suspeito, notifique imediatamente seu superior e consulte as políticas da organização para saber quais ações tomar. Isso pode incluir colocar processos de recuperação de desastres em standby, notificar o fornecedor do software e gerenciar o uso do software até que a ameaça seja mitigada.

**Curiosidade:**

Os **Easter eggs** (ovos de páscoa) historicamente eram extras benignos adicionados a um sistema operacional ou aplicativo como uma espécie de brincadeira. Frequentemente, passavam despercebidos pelo controle de qualidade e eram lançados pelo fabricante do software. Hoje, muitas empresas adotaram o conceito de computação confiável, que estabelece padrões rigorosos para o design, codificação e controle de qualidade do software, eliminando Easter eggs devido a preocupações de segurança.

---

### Rootkit

Um **rootkit** é um tipo de software projetado para obter controle de nível de administrador sobre um sistema sem ser detectado. O termo é uma combinação de “root” (referindo-se ao usuário root em sistemas UNIX/Linux ou administrador em sistemas Windows) e “kit” (referindo-se a um conjunto de ferramentas de software). O propósito de um rootkit geralmente é executar operações maliciosas no sistema em um momento posterior, sem o conhecimento dos administradores ou usuários.

O rootkit tenta se instalar nos níveis mais baixos do sistema operacional, como o UEFI/BIOS, o carregador de inicialização, o kernel e outros. Um exemplo é o ataque Evil Maid, que pode extrair as chaves de criptografia de um sistema de criptografia de disco completo. Outro exemplo mais recente é o rootkit Alureon, que afeta o registro mestre de inicialização (MBR) e drivers do sistema de baixo nível.

Rootkits são difíceis de detectar porque são ativados antes que o sistema operacional tenha sido totalmente carregado. Podem instalar arquivos ocultos, processos ocultos e contas de usuário ocultas. Como os rootkits podem ser instalados em hardware ou software, são capazes de interceptar dados de conexões de rede, teclados e outros dispositivos.

A melhor maneira de identificar um rootkit é usar mídia removível (um pendrive ou um disco de resgate) para inicializar o computador. Dessa forma, o sistema operacional não está em execução, tornando o rootkit mais fácil de ser detectado. Em alguns casos, os fabricantes recomendam reescrever o MBR ou usar a tabela de partição GUID (GPT), que pode desencorajar rootkits baseados em MBR.

### Ataques Físicos

Os **ataques físicos** focam nos componentes tangíveis dos sistemas de informação, incluindo dispositivos de hardware, mídias de armazenamento de dados ou até locais físicos inteiros. Esses ataques podem se manifestar através de danos visíveis ao hardware, acesso físico não autorizado a instalações seguras ou manipulação de cabos e conectores. A implementação de instalações seguras, monitoramento de vigilância e o controle rigoroso de acesso físico podem ajudar a dissuadir esses tipos de ataques.

---

### Ataques de Força Bruta

Em um **ataque de força bruta**, o invasor tenta sistematicamente todas as combinações possíveis de senhas ou chaves de criptografia para obter acesso não autorizado. Os ataques de força bruta offline ocorrem quando o invasor obtém um arquivo de senhas criptografadas e tenta quebrá-las usando ferramentas especializadas. Uma forte hash de senha, o uso de “salts” e o monitoramento de tentativas de acesso não autorizadas a arquivos confidenciais são medidas essenciais de defesa contra esses ataques. Já os ataques de força bruta online envolvem tentativas repetidas de login direto no sistema-alvo, com múltiplas tentativas de login falhas oriundas do mesmo endereço IP ou tentativas sucessivas rápidas de login.

Outro tipo de ataque físico é o **ataque de força bruta físico**, onde o invasor literalmente arromba uma porta ou força o acesso a uma área segura para obter acesso não autorizado. Instalações seguras, vigilância e o monitoramento contínuo de pontos de acesso físico podem funcionar como dissuasores contra esses tipos de ataques.

---

### Clonagem de Identificação por Radiofrequência (RFID)

A **clonagem de RFID** envolve a duplicação de informações de um chip RFID, como aqueles encontrados em cartões de acesso ou sistemas de pagamento. O acesso não autorizado a áreas habilitadas para RFID ou padrões incomuns em transações RFID podem ser indicativos desse tipo de ataque. O uso de comunicação RFID criptografada, métodos de autenticação secundários e o monitoramento rigoroso dos registros de acesso RFID podem proteger contra a clonagem de RFID.

---

### Ameaças Ambientais

As **ameaças ambientais** são interrupções naturais ou causadas pelo homem que afetam o ambiente físico onde os sistemas operam, como inundações, incêndios ou surtos de energia. Indicadores dessas ameaças incluem níveis anormais de temperatura ou umidade, ou alarmes de sistemas de monitoramento ambiental. Planos de recuperação de desastres, controles ambientais e inspeções regulares da infraestrutura física são práticas essenciais para mitigar ameaças ambientais.

---

### Ataques de Rede

Os **ataques de rede** visam os serviços de rede e a disponibilidade, integridade e confidencialidade dos dados. Esses ataques utilizam várias táticas, incluindo ataques de negação de serviço distribuído (DDoS), ataques ao Sistema de Nomes de Domínio (DNS), ataques sem fio, interceptação, replay de credenciais e código malicioso.

---

### Ataques de Negação de Serviço Distribuído (DDoS)

Um **ataque de negação de serviço distribuído (DDoS)** sobrecarrega um sistema-alvo com tráfego, tornando-o inoperante. Existem dois tipos especializados de ataques DDoS:

- **Ataques DDoS amplificados**: Utilizam protocolos de rede que respondem com mais dados do que recebem. O invasor pode inundar o sistema da vítima com grande quantidade de tráfego ao falsificar o endereço IP da vítima e enviar pequenas solicitações a servidores que respondem com respostas maiores.
- **Ataques DDoS refletidos**: Em um ataque DDoS refletido, o invasor envia solicitações a vários servidores, forjando o endereço IP da vítima como a origem. Os servidores, então, enviam a resposta para a vítima, resultando em um influxo de tráfego indesejado.

A mitigação contra ataques DDoS geralmente envolve filtragem de tráfego, limitação de taxa e coordenação com provedores de serviços de Internet.

---

### Ataques ao Sistema de Nomes de Domínio (DNS)

Um **ataque ao Sistema de Nomes de Domínio (DNS)** tem como alvo o sistema que traduz nomes de domínio legíveis para humanos em endereços IP. Ao interromper esse serviço, um invasor pode redirecionar usuários para sites maliciosos ou tornar sites legítimos indisponíveis. Para prevenir ataques DNS, é recomendada a implementação de DNSSEC (Extensões de Segurança do DNS) e o monitoramento regular das requisições e respostas DNS.

---

### Ataques Sem Fio

**Ataques sem fio** exploram vulnerabilidades em redes Wi-Fi. Entender os vários tipos de ataques sem fio ajuda na implementação de medidas eficazes de contramedida. Aqui estão alguns ataques específicos a serem considerados:

- **Captura de pacotes**: Invasores capturam e analisam o tráfego de rede para coletar informações ou encontrar vulnerabilidades. Contramedida: usar protocolos de criptografia fortes, como WPA3.
- **Pontos de acesso não autorizados**: Pontos de acesso Wi-Fi não autorizados são adicionados à rede, muitas vezes para contornar medidas de segurança. Contramedida: realizar auditorias regulares na rede para identificar dispositivos não autorizados.
- **Phishing de Wi-Fi e ponto de acesso falso (evil twin)**: Invasores imitam um ponto de acesso legítimo para enganar os usuários e roubar credenciais. Contramedida: utilizar autenticação de rede e orientar os usuários a se conectarem apenas a redes conhecidas.
- **Ataque de falsificação (spoofing)**: Um invasor se passa por outro dispositivo ao falsificar dados, geralmente para obter acesso não autorizado. Contramedida: implementar filtragem de endereços MAC e usar sempre autenticação forte.
- **Quebra de criptografia**: Um invasor decifra o tráfego seguro para espionar comunicações. Contramedida: usar os padrões de criptografia mais recentes e atualizar as chaves regularmente.
- **Ataque de interceptação**: Um invasor intercepta e possivelmente altera a comunicação entre duas partes sem o conhecimento delas. Contramedida: usar VPNs para comunicação segura.
- **Ataque de negação de serviço (DoS)**: Um invasor interrompe os serviços de rede ao sobrecarregá-los com tráfego. Contramedida: implementar limitação de taxa e filtragem de IP.
- **Interferência em Wi-Fi (jamming)**: Um invasor inunda a rede com tráfego excessivo para interromper o serviço. Contramedida: usar sistemas de detecção de intrusão para identificar e bloquear ataques de interferência.

O uso de criptografia robusta, protocolos de autenticação seguros e monitoramento contínuo da rede pode ajudar a combater essas ameaças.

### Ataques de Interceptação (On-Path Attacks)

Um **ataque de interceptação** ocorre quando um invasor intercepta e possivelmente altera a comunicação entre duas partes sem que elas tenham conhecimento disso. A implementação de criptografia de ponta a ponta, o uso de protocolos de comunicação seguros e a validação de certificados são defesas comuns contra ataques de interceptação.

---

### Replay de Credenciais

O **replay de credenciais** envolve a captura de credenciais de usuário válidas e a reutilização delas para obter acesso não autorizado. Mecanismos de autenticação fortes, como autenticação multifatorial e senhas temporárias baseadas em tempo, podem prevenir o replay de credenciais.

---

### Código Malicioso

**Código malicioso** refere-se ao software que executa ações não autorizadas em uma rede, como vírus, worms ou cavalos de Troia. Estratégias de detecção e prevenção incluem a implantação de ferramentas anti-malware, atualizações regulares de software e o uso de sistemas de detecção de intrusão na rede.

---

### Ataques de Aplicação

Um **ataque de aplicação** explora vulnerabilidades de software, o que pode levar ao acesso não autorizado, ao roubo de dados ou à interrupção do sistema. Compreender os diferentes tipos de ataques de aplicação é vital para a prevenção e resposta.

---

### Injeção

Um **ataque de injeção** ocorre quando dados maliciosos são inseridos em uma consulta ou comando, e a aplicação os executa por engano. Isso pode levar ao acesso não autorizado a dados, modificação de dados ou execução remota de comandos. Técnicas de prevenção incluem o uso de declarações preparadas, validação adequada de entrada e controles de segurança, como firewalls de aplicação Web (WAFs).

---

### Buffer Overflow

Um ataque de **buffer overflow** explora falhas no manuseio de memória de uma aplicação, especificamente quando mais dados são escritos em um buffer do que ele pode suportar. Isso pode fazer com que a aplicação falhe ou execute código arbitrário. Medidas de prevenção incluem o uso de linguagens de programação e compiladores que gerenciam a memória com segurança, proteções em tempo de execução e revisão regular de código para detectar vulnerabilidades potenciais.

---

### Replay

Ataques de **replay** envolvem a captura e retransmissão não autorizada de dados de autenticação válidos, como tokens ou credenciais. Restrições baseadas em tempo, criptografia e uso de tokens de autenticação únicos ou com expiração são estratégias comuns para mitigar ataques de replay.

---

### Escalonamento de Privilégios

O **escalonamento de privilégios** é o ato de explorar uma falha ou bug em uma aplicação para obter acesso elevado a recursos que geralmente são restritos. Isso pode ocorrer por meio da exploração de permissões de usuário ou vulnerabilidades do sistema. Aderir ao princípio do menor privilégio, aplicar patches regularmente e monitorar atividades de usuários são essenciais para prevenir o escalonamento de privilégios.

---

### Falsificação

Ataques de **falsificação**, como a falsificação de solicitação entre sites (CSRF), enganam os usuários para que executem ações que não pretendiam, geralmente sem seu conhecimento ou consentimento. O uso de tokens anti-falsificação, implementação de controles adequados de autenticação e políticas de mesma origem são estratégias para combater ataques de falsificação.

---

### Travessia de Diretório

A **travessia de diretório**, ou **path traversal**, permite que um invasor acesse arquivos e diretórios armazenados fora da estrutura de pastas pretendida pela aplicação. Isso pode levar à visualização, exclusão ou modificação não autorizada de arquivos. A implementação de controles de acesso adequados, a validação da entrada do usuário e o uso de métodos seguros de manipulação de arquivos são defesas críticas contra a travessia de diretórios.

---

### Ataques Criptográficos

Os atacantes podem lançar diferentes tipos de **ataques criptográficos**, que são ataques contra implementações fracas de criptografia. As seções a seguir descrevem três ataques criptográficos comuns: downgrade, colisão e ataques de aniversário.

---

### Downgrade

Um ataque de **downgrade** é um tipo de ataque criptográfico que força a substituição de um algoritmo forte por um algoritmo ou modo de operação mais antigo e fraco. Os atacantes exploram sistemas que possuem algoritmos criptográficos legados habilitados para compatibilidade com versões anteriores. Podem realizar um ataque de downgrade em combinação com um ataque de interceptação.

Ataques de downgrade podem assumir várias formas. Eles podem até mesmo visar o próprio algoritmo criptográfico (como fazer downgrade do AES para o DES ou RC4) ou a versão de um algoritmo (como reverter do TLS 1.3 para o TLS 1.0).

---

### Colisão

Uma **colisão** ocorre quando dois arquivos diferentes acabam usando o mesmo hash. O algoritmo Message Digest 5 (MD5) é um algoritmo de hashing legado que foi usado para tentar garantir a integridade dos dados. Verificar o hash de um arquivo baixado contra o hash original permite verificar a integridade do arquivo com certo nível de certeza. No entanto, hashes MD5 são vulneráveis a colisões e outros tipos de ataque. A melhor maneira de se proteger contra esses ataques é usar um algoritmo de hashing mais forte, como o SHA-2 ou superior.

**Nota:**

Para mais informações sobre algoritmos de hashing, consulte o Capítulo 4, “Compreendendo a Importância de Usar Soluções Criptográficas Apropriadas”.

---

### Ataque de Aniversário

Um **ataque de aniversário** é um ataque a um sistema de hashing que envolve a tentativa de enviar duas mensagens diferentes com a mesma função de hash, causando uma colisão. É baseado no problema do aniversário na teoria das probabilidades. Para se proteger contra um ataque de aniversário, é recomendado usar um meio de transmissão seguro, como o SSH, ou criptografar a mensagem inteira que foi submetida a hashing.

### Ataques de Senha

Um **ataque de senha** é um tipo de ataque focado em explorar senhas fracas. Existem várias maneiras de invasores roubarem, quebrarem ou realizarem outros ataques baseados em credenciais (baseados em senhas). A seguir, estão descritos os ataques de senha mais comuns.

---

### Pulverização de Senha

**Pulverização de senha** é um tipo de ataque em que um invasor tenta comprometer um sistema usando um grande número de nomes de usuário com algumas senhas comuns. Os ataques de força bruta tradicionais envolvem tentativas de adivinhar a senha de uma única conta por meio de múltiplas tentativas, mas essa técnica pode rapidamente bloquear a conta-alvo. No ataque de pulverização de senha (também conhecido como método "baixo e lento"), o invasor tenta uma senha comum (como "Senha123" ou "2023senha") em várias contas antes de passar para a próxima senha. Essa técnica permite que o invasor passe despercebido, evitando bloqueios rápidos de contas.

---

### Ataques de Força Bruta

Em um **ataque de força bruta**, o invasor utiliza combinações aleatórias de letras, números e caracteres para quebrar a senha de um usuário. Esse tipo de ataque pode levar de horas a anos, dependendo da complexidade e do comprimento da senha e da potência do processador utilizado. Um ataque de força bruta tenta todas as combinações possíveis de caracteres para adivinhar a senha.

**Dica:** Ferramentas como 0phtCrack, LCP, Cain and Abel e John the Ripper podem executar ataques de força bruta, híbridos e de dicionário para quebrar senhas.

---

### Indicadores

**Indicadores** de atividades maliciosas em potencial em um sistema ou rede servem como sinais ou alertas que algo pode estar errado. Esses indicadores abrangem uma ampla gama de comportamentos, padrões ou anomalias que, quando detectados, podem apontar para acesso não autorizado, infecção por malware ou outros tipos de ameaças cibernéticas. A observação e análise cuidadosa desses indicadores são uma parte essencial da postura de segurança de uma organização, permitindo a detecção precoce e a resposta rápida a ameaças emergentes. Ao entender os diferentes indicadores e sua importância, profissionais de segurança podem desenvolver mecanismos de defesa mais robustos e estar melhor preparados para agir quando algo se desvia das normas esperadas.

---

### Bloqueio de Conta

Um **bloqueio de conta** geralmente ocorre após repetidas tentativas de login fracassadas, impedindo o usuário de acessar o sistema por um período específico ou exigindo a intervenção de um administrador. Embora isso funcione como uma medida de segurança, o bloqueio de conta também pode indicar uma tentativa de força bruta para acessar uma conta. Monitorar bloqueios de contas e investigar suas causas pode revelar possíveis tentativas de acesso não autorizado.

---

### Uso Simultâneo de Sessão

**Uso simultâneo de sessão** refere-se à detecção de múltiplas sessões simultâneas de uma única conta de usuário, o que pode indicar acesso não autorizado ou compartilhamento de credenciais. Analisar a natureza e a origem das sessões simultâneas ajuda a determinar se a atividade do usuário é genuína ou representa um possível comprometimento de segurança.

---

### Conteúdo Bloqueado

**Conteúdo bloqueado** geralmente resulta de medidas de segurança que impedem o acesso a sites, arquivos ou e-mails maliciosos ou não autorizados. Um aumento de conteúdo bloqueado pode indicar uma ameaça ativa ou exposição a risco aumentada, exigindo investigação adicional.

---

### Viagem Impossível

**Viagem impossível** refere-se a tentativas de login a partir de locais geograficamente distantes em um período de tempo que torna o deslocamento físico impossível. Por exemplo, se o mesmo usuário faz login a partir de Nova York e Tóquio dentro de uma hora, é altamente improvável que essa viagem tenha ocorrido. Esse padrão de login é uma indicação forte de credenciais comprometidas.

---

### Consumo de Recursos

Um aumento anormal no **consumo de recursos**, como CPU, memória ou largura de banda de rede, pode sinalizar uma infecção por malware ou um ataque em andamento, como um ataque DDoS. Monitorar os recursos do sistema e identificar anomalias permite uma intervenção oportuna.

---

### Inacessibilidade de Recursos

A **inacessibilidade repentina de recursos essenciais**, como arquivos, bancos de dados ou serviços de rede, pode indicar um ataque de ransomware, falha de hardware ou outra atividade maliciosa. Uma investigação rápida é crucial para determinar a causa e restaurar o acesso.

---

### Registros Fora do Ciclo

**Registros fora do ciclo** referem-se a atividades de registro inesperadas ou irregulares fora dos padrões normais, podendo sinalizar uma intrusão ou acesso não autorizado. Analisar esses registros e correlacioná-los com outras atividades do sistema ajuda a identificar ameaças.

---

### Indicadores Publicados/Documentados

Alguns indicadores de ameaça são documentados publicamente ou compartilhados em comunidades de inteligência de ameaças. Utilizar esses indicadores conhecidos para compará-los com os comportamentos internos do sistema pode ajudar na detecção precoce de ameaças.

---

### Registros Ausentes

O desaparecimento ou alteração repentina de arquivos de registro pode indicar uma tentativa de o invasor ocultar suas ações. O monitoramento regular dos registros e a verificação de integridade são essenciais para detectar e responder a essas manipulações.

---

Ao entender e monitorar esses variados indicadores, as organizações podem detectar atividades suspeitas ou maliciosas cedo no ciclo de ataque. Combinar esses indicadores com medidas de segurança proativas e uma estratégia de resposta informada fortalece a resiliência geral e a segurança do sistema ou rede.

---

### Atividades de Revisão do Capítulo

Utilize as ferramentas nesta seção para estudar e revisar os tópicos deste capítulo.

### Revisão dos Tópicos Principais

Revise os tópicos mais importantes do capítulo, indicados com o ícone de Tópico Principal na margem externa da página. A Tabela 8-2 lista esses tópicos principais e o número da página onde cada um pode ser encontrado.

| Elemento de Tópico Principal | Descrição | Número da Página |
| --- | --- | --- |
| Seção | Ataques de Malware | 152 |
| Seção | Ransomware | 152 |
| Seção | Trojans | 153 |
| Seção | Worms | 154 |
| Seção | Bomba Lógica | 157 |
| Seção | Rootkit | 157 |
| Seção | Ataques de Rede | 160 |
| Seção | Downgrade | 163 |
| Seção | Aniversário | 164 |
| Seção | Pulverização de Senha | 165 |
| Seção | Ataques de Força Bruta | 165 |
