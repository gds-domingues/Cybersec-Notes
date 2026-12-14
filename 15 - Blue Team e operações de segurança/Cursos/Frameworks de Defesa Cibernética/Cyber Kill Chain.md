---
tipo: curso
notion_id: 1c3b843c69aa8109a0f9edae082bca66
fonte_url: https://app.notion.com/p/1c3b843c69aa8109a0f9edae082bca66
titulo_original: Cyber Kill Chain
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Frameworks de Defesa Cibernética
- Tópicos
tags_originais:
- Framwork
ultima_edicao_origem: '2025-03-27T17:47:12.838Z'
tags:
- area/blue-team-e-operacoes-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/inteligencia-de-ameacas
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Frameworks de Defesa Cibernética/Tópicos/Cyber Kill Chain 1c3b843c69aa8109a0f9edae082bca66.md
cobertura_conteudo: completa
responsavel: gds_area_15
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Validar fontes e versões atuais dos frameworks e consolidar as cópias duplicadas após reconciliar IDs e links.
notion_ids_associados:
- 1c3b843c69aa81319819f52285f0b9e9
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa81319819f52285f0b9e9
caminhos_notion_associados:
- GDS Defence / Cursos / 30 Dias de CyberSec / Frameworks defensivos
areas_de_origem:
- 18 - Inteligência de ameaças e OSINT
cursos_associados:
- 30 Dias de CyberSec
papel_estudo: aula
curso: Frameworks de Defesa Cibernética
modulo: Aulas e materiais
areas_relacionadas:
- area/inteligencia-de-ameacas-e-osint
---
# Cyber Kill Chain

[[15 - Blue Team e operações de segurança/Cursos/Frameworks de Defesa Cibernética/00 - Curso - Frameworks de Defesa Cibernética#Aulas e materiais|Frameworks de Defesa Cibernética]]  ·  [[18 - Inteligência de ameaças e OSINT/Mapa - Inteligência de ameaças e OSINT|Inteligência de ameaças e OSINT]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]]

Tags: Framwork

# Introdução

O termo "kill chain" é um conceito militar relacionado à estrutura de um ataque. Consiste em identificar o alvo, decidir e ordenar o ataque ao alvo e, finalmente, destruir o alvo.

Graças à Lockheed Martin, uma empresa global de segurança e aeroespacial, que estabeleceu a estrutura Cyber Kill Chain® para a indústria de cibersegurança em 2011, baseada no conceito militar. A estrutura define as etapas usadas por adversários ou atores mal-intencionados no ciberespaço. Para ter sucesso, um adversário precisa passar por todas as fases da Kill Chain. Vamos explorar as fases do ataque e ajudá-lo a entender melhor os adversários e suas técnicas usadas no ataque para se defender.

Então, por que é importante entender como a Cyber Kill Chain funciona?

A Cyber Kill Chain ajudará você a entender e se proteger contra ataques de ransomware, violações de segurança e Ameaças Persistentes Avançadas (APTs). Você pode usar a Cyber Kill Chain para avaliar a segurança da sua rede e sistemas, identificando controles de segurança ausentes e fechando certas lacunas de segurança com base na infraestrutura da sua empresa.

Ao entender a Kill Chain como um Analista de SOC, Pesquisador de Segurança, Caçador de Ameaças ou Respondedor de Incidentes, você será capaz de reconhecer tentativas de intrusão e compreender os objetivos do invasor.

Vamos explorar as seguintes fases de ataque nesta sala:

- Reconhecimento
- Armazenamento
- Entrega
- Exploração
- Instalação
- Comando e Controle
- Ações sobre Objetivos

**Objetivos de Aprendizagem:** Nesta sala, você aprenderá sobre cada fase do Framework Cyber Kill Chain, as vantagens e desvantagens da Kill Chain tradicional.

**Resultado:** Como resultado, você estará pronto para reconhecer diferentes fases ou etapas do ataque realizado por um adversário e será capaz de quebrar a "kill chain".

# Reconnaissance

Para entender o que é reconhecimento (reconnaissance) da perspectiva do atacante, primeiro vamos definir o termo.

Reconhecimento é o processo de descobrir e coletar informações sobre o sistema e a vítima. A fase de reconhecimento é a fase de planejamento para os adversários.

OSINT (Inteligência de Fonte Aberta) também se enquadra no reconhecimento. OSINT é o primeiro passo que um atacante precisa concluir para prosseguir nas demais fases de um ataque. O atacante precisa estudar a vítima, coletando todas as informações disponíveis sobre a empresa e seus funcionários, como o tamanho da empresa, endereços de e-mail, números de telefone de fontes públicas, para determinar o melhor alvo para o ataque.

Você pode encontrar mais informações sobre OSINT neste artigo da Varonis, "O que é OSINT?"

Vamos olhar do ponto de vista de um atacante que inicialmente não sabe qual empresa deseja atacar.

Aqui está o cenário: Um atacante malicioso que se autodenomina "Megatron" decide realizar um ataque muito sofisticado que vem planejando há anos; ele vem estudando e pesquisando diferentes ferramentas e técnicas que poderiam ajudá-lo a chegar à última fase da Cyber Kill Chain. Mas, primeiro, ele precisa começar pela fase de reconhecimento.

Para operar nesta fase, o atacante precisará realizar OSINT. Vamos dar uma olhada na coleta de e-mails.

A coleta de e-mails é o processo de obter endereços de e-mail de serviços públicos, pagos ou gratuitos. Um atacante pode usar a coleta de endereços de e-mail para um ataque de phishing (um tipo de ataque de engenharia social usado para roubar dados confidenciais, incluindo credenciais de login e números de cartões de crédito). O atacante terá um grande arsenal de ferramentas disponíveis para fins de reconhecimento. Aqui estão algumas delas:

- **theHarvester** - além de coletar e-mails, essa ferramenta também é capaz de reunir nomes, subdomínios, IPs e URLs usando várias fontes de dados públicas
- **Hunter.io** - uma ferramenta de busca de e-mails que permite obter informações de contato associadas ao domínio
- **OSINT Framework** - fornece uma coleção de ferramentas de OSINT baseadas em várias categorias

Um atacante também usaria sites de redes sociais, como LinkedIn, Facebook, Twitter e Instagram, para coletar informações sobre uma vítima específica que ele gostaria de atacar ou sobre a empresa. As informações encontradas nas redes sociais podem ser extremamente úteis para um atacante realizar um ataque de phishing.

# Weaponization

Após uma fase de reconhecimento bem-sucedida, "Megatron" começaria a elaborar uma "arma de destruição". Ele preferiria não interagir diretamente com a vítima; em vez disso, criaria um "weaponizer" que, segundo a Lockheed Martin, combina malware e exploit em um payload entregável. A maioria dos atacantes geralmente usa ferramentas automatizadas para gerar o malware ou recorre à Dark Web para comprá-lo. Atores mais sofisticados ou Grupos de Ameaça Persistente Avançada (APT) patrocinados por nações escreveriam seu próprio malware para tornar a amostra única e evitar a detecção no alvo.

Vamos definir alguns termos antes de analisarmos a fase de "Weaponization":

- **Malware** é um programa ou software projetado para danificar, interromper ou obter acesso não autorizado a um computador.
- **Exploit** é um programa ou código que tira proveito de uma vulnerabilidade ou falha em uma aplicação ou sistema.
- **Payload** é um código malicioso que o atacante executa no sistema.

Continuando com nosso adversário, "Megatron" escolhe...

"Megatron" opta por comprar um payload já escrito de outra pessoa na Dark Web, para que ele possa gastar mais tempo nas outras fases.

Na fase de Weaponization, o atacante pode:

- Criar um documento infectado do Microsoft Office contendo uma macro maliciosa ou scripts VBA (Visual Basic for Applications). Se quiser aprender sobre macros e VBA, consulte o artigo "Intro to Macros and VBA For Script Kiddies" da TrustedSec.
- Criar um payload malicioso ou um worm muito sofisticado, implantá-lo em pendrives e distribuí-los em locais públicos. Um exemplo é o uso de vírus.
- Escolher técnicas de Comando e Controle (C2) para executar comandos na máquina da vítima ou entregar mais payloads. Você pode ler mais sobre as técnicas de C2 na MITRE ATT&CK.
- Selecionar um implante de backdoor (método de acessar o sistema do computador, que inclui a superação dos mecanismos de segurança).

# Delivery

A fase de Entrega é quando "Megatron" decide qual método usará para transmitir o payload ou o malware. Ele possui várias opções:

- **E-mail de phishing**: após realizar o reconhecimento e identificar os alvos para o ataque, o ator malicioso criaria um e-mail malicioso direcionado a uma pessoa específica (ataque de spearphishing) ou a várias pessoas da empresa. O e-mail conteria um payload ou malware. Por exemplo, "Megatron" descobriu que Nancy, do departamento de Vendas da empresa A, curte constantemente as postagens de Scott, um Gerente de Entrega de Serviços da empresa B, no LinkedIn. Ele poderia supor que ambos se comunicam por e-mails de trabalho. "Megatron" então criaria um e-mail usando o nome e sobrenome de Scott, tornando o domínio semelhante ao da empresa de Scott, e enviaria um e-mail falso de "Fatura" para Nancy, contendo o payload.
- **Distribuição de pendrives infectados** em locais públicos, como cafeterias, estacionamentos ou nas ruas. Um atacante pode realizar um ataque sofisticado de "USB Drop" imprimindo o logotipo da empresa nos pendrives e enviando-os para a empresa, fingindo ser um cliente que está enviando os dispositivos como presente. Você pode ler sobre um ataque semelhante no artigo do CSO Online, "Grupo de cibercriminosos envia dongles USB maliciosos para empresas-alvo."
- **Ataque de Watering Hole**: um ataque de watering hole é um ataque direcionado a um grupo específico de pessoas, comprometendo o site que elas visitam regularmente e redirecionando-as para um site malicioso escolhido pelo atacante. O atacante procuraria uma vulnerabilidade conhecida no site e tentaria explorá-la. O atacante incentivaria as vítimas a visitar o site enviando e-mails "inofensivos" com o URL malicioso para tornar o ataque mais eficaz. Após visitar o site, a vítima baixaria, sem intenção, um malware ou uma aplicação maliciosa em seu computador. Esse tipo de ataque é conhecido como "drive-by download". Um exemplo pode ser um pop-up malicioso pedindo para baixar uma extensão falsa de navegador.

# Exploitation

Para obter acesso ao sistema, um atacante precisa explorar a vulnerabilidade. Nessa fase, "Megatron" ficou um pouco mais criativo: ele criou dois e-mails de phishing, um contendo um link para uma página falsa de login do Office 365 e outro com um anexo de macro que executaria ransomware ao ser aberto pela vítima. "Megatron" entregou com sucesso seus exploits e conseguiu que duas vítimas clicassem no link malicioso e abrissem o arquivo malicioso.

Após obter acesso ao sistema, o ator malicioso poderia explorar vulnerabilidades de software, sistema ou servidor para escalar privilégios ou mover-se lateralmente pela rede. Segundo a CrowdStrike, movimento lateral refere-se às técnicas que um ator malicioso usa após obter o acesso inicial à máquina da vítima para avançar mais fundo na rede e obter dados sensíveis.

Se quiser saber mais sobre vulnerabilidades baseadas em servidor ou web, consulte a sala OWASP Top 10 no TryHackMe.

O atacante também pode usar um "Exploit de Zero-Day" nessa fase. Segundo a FireEye, "o exploit de zero-day ou vulnerabilidade de zero-day é uma exploração desconhecida na natureza que expõe uma vulnerabilidade em software ou hardware e pode criar problemas complicados muito antes que alguém perceba que algo está errado. Um exploit de zero-day não deixa oportunidade para detecção no início."

Estes são exemplos de como um atacante realiza a exploração:

- A vítima aciona o exploit ao abrir o anexo de e-mail ou clicar em um link malicioso.
- Uso de um exploit de zero-day.
- Exploração de vulnerabilidades de software, hardware ou até mesmo humanas.
- O atacante aciona o exploit para vulnerabilidades baseadas em servidor.

# Installation

Como você aprendeu na fase de "Weaponization", a backdoor permite que o atacante contorne as medidas de segurança e oculte o acesso. Uma backdoor também é conhecida como ponto de acesso.

Uma vez que o atacante obtém acesso ao sistema, ele desejará recuperar o acesso caso perca a conexão, seja detectado e o acesso inicial removido, ou se o sistema for posteriormente corrigido. Nesse caso, ele não terá mais acesso. É aí que o atacante precisa instalar uma backdoor persistente. Uma backdoor persistente permitirá ao atacante acessar o sistema que comprometeu no passado. Você pode conferir a sala Windows Persistence no TryHackMe para aprender como um atacante pode alcançar persistência no Windows.

A persistência pode ser alcançada por meio de:

- **Instalação de um web shell no servidor web**. Um web shell é um script malicioso escrito em linguagens de programação de desenvolvimento web, como ASP, PHP ou JSP, usado por um atacante para manter o acesso ao sistema comprometido. Devido à simplicidade do web shell e à formatação de arquivos (.php, .asp, .aspx, .jsp, etc.), ele pode ser difícil de detectar e pode ser classificado como benigno. Confira este excelente artigo da Microsoft sobre vários ataques de web shell.
- **Instalação de uma backdoor na máquina da vítima**. Por exemplo, o atacante pode usar o Meterpreter para instalar uma backdoor na máquina da vítima. O Meterpreter é um payload do Metasploit Framework que oferece um shell interativo, a partir do qual o atacante pode interagir remotamente com a máquina da vítima e executar código malicioso.
- **Criação ou modificação de serviços do Windows**. Essa técnica é conhecida como T1543.003 no MITRE ATT&CK (MITRE ATT&CK® é uma base de conhecimento sobre táticas e técnicas de adversários baseadas em cenários do mundo real). Um atacante pode criar ou modificar serviços do Windows para executar scripts ou payloads maliciosos regularmente como parte da persistência. Ferramentas como sc.exe (que permite Criar, Iniciar, Parar, Consultar ou Excluir qualquer Serviço do Windows) e Reg podem ser usadas para modificar configurações de serviço. O atacante também pode disfarçar o payload malicioso usando um nome de serviço associado ao Sistema Operacional ou a um software legítimo.
- **Adição de entrada nas "chaves de execução" para o payload malicioso no Registro ou na Pasta de Inicialização**. Dessa forma, o payload será executado sempre que o usuário fizer login no computador. De acordo com o MITRE ATT&CK, há uma localização de pasta de inicialização para contas de usuário individuais e uma pasta de inicialização em todo o sistema que será verificada independentemente da conta de usuário que fizer login.

Você pode ler mais sobre a persistência em "Registry Run Keys / Startup Folder" em uma das técnicas do MITRE ATT&CK.

Nessa fase, o atacante também pode usar a técnica de **Timestomping** para evitar a detecção pelo investigador forense e fazer o malware parecer parte de um programa legítimo. A técnica de Timestomping permite ao atacante modificar as marcas de tempo dos arquivos, incluindo os tempos de modificação, acesso, criação e alteração.

# Command & Control

Após obter persistência e executar o malware na máquina da vítima, "Megatron" abre o canal C2 (Command and Control) através do malware para controlar e manipular remotamente a vítima. Esse termo também é conhecido como C&C ou C2 Beaconing, sendo um tipo de comunicação maliciosa entre um servidor C&C e o malware no host infectado. O host infectado comunicará consistentemente com o servidor C2, o que dá origem ao termo "beaconing".

O endpoint comprometido se comunica com um servidor externo configurado pelo atacante para estabelecer um canal de comando e controle. Após estabelecer a conexão, o atacante tem controle total sobre a máquina da vítima. Até recentemente, o IRC (Internet Relay Chat) era o canal C2 tradicional usado por atacantes. Esse não é mais o caso, pois soluções modernas de segurança conseguem detectar facilmente o tráfego malicioso do IRC.

Os canais C2 mais comuns usados atualmente por adversários:

- **Protocolos HTTP na porta 80 e HTTPS na porta 443** - esse tipo de beaconing mistura o tráfego malicioso com o tráfego legítimo, ajudando o atacante a evadir firewalls.
- **DNS (Domain Name Server)** - a máquina infectada faz constantes solicitações DNS para o servidor DNS pertencente ao atacante; esse tipo de comunicação C2 também é conhecido como "DNS Tunneling".

É importante notar que um adversário ou outro host comprometido pode ser o proprietário da infraestrutura C2.

# Actions on Objectives (Exfiltration)

Após passar por seis fases do ataque, "Megatron" pode finalmente alcançar seus objetivos, o que significa agir sobre os objetivos originais. Com acesso direto ao teclado, o atacante pode realizar as seguintes ações:

- Coletar credenciais de usuários.
- Executar escalonamento de privilégios (obter acesso elevado, como acesso de administrador de domínio, a partir de uma estação de trabalho, explorando a configuração incorreta).
- Realizar reconhecimento interno (por exemplo, o atacante interage com softwares internos para encontrar suas vulnerabilidades).
- Realizar movimento lateral pelo ambiente da empresa.
- Coletar e exfiltrar dados sensíveis.
- Excluir backups e cópias de sombra. Shadow Copy é uma tecnologia da Microsoft que permite criar cópias de backup, snapshots de arquivos de computador ou volumes.
- Sobrescrever ou corromper dados.

# Conclusão

A Cyber Kill Chain pode ser uma ótima ferramenta para melhorar a defesa de rede. Mas é perfeita e pode ser a única ferramenta confiável? Não.

A tradicional Cyber Kill Chain ou Cyber Kill Chain da Lockheed Martin foi modificada pela última vez em 2011, que, se você lembrar, é a data de sua criação. A ausência de atualizações e modificações cria lacunas de segurança.

A Kill Chain tradicional foi projetada para proteger o perímetro da rede e combater ameaças de malware. No entanto, as ameaças de cibersegurança evoluíram drasticamente hoje em dia, e os adversários estão combinando múltiplas TTP (táticas, técnicas e procedimentos) para atingir seus objetivos. Adversários conseguem driblar a inteligência de ameaças modificando hashes de arquivos e endereços IP. Empresas de soluções de segurança estão desenvolvendo tecnologias como IA (Inteligência Artificial) e diferentes algoritmos para detectar até mesmo pequenas alterações suspeitas.

Como o foco principal da Kill Chain é a entrega de malware e segurança de rede, ela não consegue identificar Ameaças Internas. Segundo a CISA, "A Ameaça Interna é o potencial de um colaborador autorizado usar seu acesso ou entendimento da organização para prejudicá-la."

Recomendamos não confiar apenas no modelo tradicional da Cyber Kill Chain, mas também recorrer ao MITRE ATT&CK e à Unified Kill Chain para aplicar uma abordagem mais abrangente às metodologias de defesa.

# Perguntas

1. O que é a Cyber Kill Chain e quem a desenvolveu?
2. Quais são as sete fases da Cyber Kill Chain?
3. Como a fase de reconhecimento é realizada por um atacante e quais ferramentas podem ser usadas?
4. O que é "weaponization" no contexto da Cyber Kill Chain?
5. Quais são alguns métodos comuns usados na fase de entrega?
6. O que é um exploit de zero-day e por que é significativo na fase de exploração?
7. Como um atacante pode alcançar persistência durante a fase de instalação?
8. O que é C2 (Command and Control) e quais são alguns canais comuns usados para comunicação C2?
9. Quais são algumas das ações que um atacante pode realizar na fase final de "Actions on Objectives"?
10. Quais são algumas limitações da Cyber Kill Chain tradicional e por que é recomendado usar outras frameworks em conjunto?
