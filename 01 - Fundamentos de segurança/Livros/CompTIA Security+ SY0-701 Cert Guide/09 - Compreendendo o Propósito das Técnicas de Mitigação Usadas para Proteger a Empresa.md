---
tipo: referência
notion_id: 1c3b843c69aa81619129de5242d43f5d
fonte_url: https://app.notion.com/p/1c3b843c69aa81619129de5242d43f5d
titulo_original: 'Compreendendo o Propósito das Técnicas de Mitigação Usadas para Proteger a Empresa

  '
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- 'CompTIA Security+ SY0-701 Cert Guide '
- Capítulos
tags_originais:
- Ameaças Vulnerabilidades e Mitigações
ultima_edicao_origem: '2025-03-27T17:39:22.956Z'
tags:
- area/fundamentos-de-seguranca
- tipo/referencia
- origem/gds-defence
- estudo/capitulo
- tema/principios-de-seguranca
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/CompTIA Security+ SY0-701 Cert Guide/Capítulos/Compreendendo o Propósito das Técnicas de Mitigaçã 1c3b843c69aa81619129de5242d43f5d.md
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
capitulo: 9
areas_relacionadas:
- area/hardware-firmware-e-sistemas-embarcados
ordem_leitura: 18
---
# 09 - Compreendendo o Propósito das Técnicas de Mitigação Usadas para Proteger a Empresa

[[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/00 - Índice - CompTIA Security+ SY0-701 Cert Guide|CompTIA Security+ SY0-701 Cert Guide]]  ·  [[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/Questionários/09 - Questões de revisão|Prática]]  ·  [[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/08 - Indicadores de atividade maliciosa|← Anterior]]  ·  [[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/10 - Comparando e Contrastando Implicações de Segurança em Diferentes Modelos de Arquitetura|Próximo →]]

Parte: 2
Capítulo: 9
Status: Done
Tags: Ameaças Vulnerabilidades e Mitigações

# Capítulo 9

Este capítulo aborda os seguintes tópicos relacionados ao Objetivo 2.5 (Explicar o propósito das técnicas de mitigação usadas para proteger a empresa) do exame de certificação CompTIA Security+ SY0-701:

- Segmentação
- Controle de acesso
- Lista de permissões de aplicativos
- Isolamento
- Correções (Patching)
- Criptografia
- Monitoramento
- Princípio do menor privilégio
- Aplicação de configurações
- Descomissionamento
- Técnicas de endurecimento

Este capítulo explora diversas técnicas de mitigação para proteger a empresa. Ele foca na implementação e compreensão de práticas como segmentação, controle de acesso (incluindo listas de controle de acesso - ACLs e permissões), lista de permissões de aplicativos, isolamento, correções, criptografia, monitoramento, menor privilégio, aplicação de configurações, descomissionamento e técnicas de endurecimento, como criptografia, proteção de endpoints, firewall baseado em host, uso de sistemas de prevenção de intrusões em host (HIPS), desativação de portas/protocolos, alterações de senhas padrão e a remoção de softwares desnecessários. Juntas, essas medidas criam uma estratégia de defesa em camadas, melhorando a postura de segurança geral de uma organização ao minimizar vulnerabilidades e garantir que os princípios essenciais de confidencialidade, integridade e disponibilidade sejam mantidos.

**Segmentação**

A segmentação é o processo de dividir uma rede de computadores em sub-redes, cada uma das quais é um segmento ou camada de rede. Isso ajuda a melhorar o desempenho e aumenta a segurança ao isolar grupos de hosts juntos, limitando o acesso a informações sensíveis. Quando uma rede é dividida em segmentos, o impacto potencial de uma violação pode ser confinado, impedindo que um sistema comprometido acesse a rede inteira. Implementar a segmentação de rede de maneira apropriada requer o entendimento dos fluxos de dados e das necessidades empresariais, bem como a adesão às políticas e protocolos adequados para garantir que as divisões sirvam a propósitos funcionais e de segurança.

### **Controle de Acesso**

O controle de acesso é a restrição seletiva do acesso a um local ou recurso. É um aspecto essencial da gestão de segurança que garante que apenas usuários autorizados tenham acesso a recursos específicos, alcançado por meio de vários métodos, discutidos nas seções seguintes.

### **Listas de Controle de Acesso (ACLs)**

As listas de controle de acesso (ACLs) são ferramentas vitais na segurança de rede, permitindo que os administradores definam regras que controlam o tráfego de entrada e saída de uma rede. As regras das ACLs podem ser configuradas para conceder ou negar permissões a endereços IP específicos, protocolos ou portas, aumentando o controle sobre o acesso à rede.

Considere uma empresa com diferentes departamentos, como Recursos Humanos, Finanças e Desenvolvimento. Cada um desses departamentos requer acesso a diferentes recursos dentro da rede, e algumas informações devem permanecer confinadas a departamentos específicos. Nesse cenário, uma ACL pode ser aplicada à sub-rede do departamento de Finanças para garantir que apenas o pessoal autorizado dentro do departamento tenha acesso a dados financeiros sensíveis. As regras da ACL podem ser configuradas da seguinte forma:

- Permitir o acesso à sub-rede do departamento de Finanças a partir dos endereços IP das estações de trabalho autorizadas do departamento.
- Negar o acesso à sub-rede do departamento de Finanças a partir dos endereços IP dos departamentos de Recursos Humanos e Desenvolvimento.
- Permitir o acesso necessário a recursos compartilhados, como e-mail e intranet, mas continuar a restringir o acesso aos dados financeiros.

Configurações específicas de ACLs garantem que apenas os usuários pretendidos dentro do departamento de Finanças possam acessar as informações financeiras sensíveis, mantendo a confidencialidade e a integridade. Outros departamentos são restritos de acessar esses dados, mas ainda podem acessar recursos compartilhados comuns dentro da empresa.

As ACLs de rede podem ser implementadas em vários níveis do modelo OSI:

- Uma ACL de Camada 2 opera na camada de enlace de dados e implementa filtros baseados em informações da Camada 2. Um exemplo desse tipo de lista de acesso é uma lista de acesso de MAC, que usa informações sobre o endereço MAC para criar o filtro.

**Permissões**

Permissões são direitos definidos para realizar ações em um sistema. Elas geralmente estão associadas a arquivos, diretórios ou processos e determinam quem (ou o quê) pode lê-los, escrevê-los ou executá-los. Implementar permissões ajuda a garantir que os usuários e sistemas interajam apenas com os recursos necessários para seus papéis, limitando assim possíveis abusos ou erros que poderiam levar a incidentes de segurança.

**Permissões no Windows**

No Windows, as permissões são uma parte integrante do modelo de controle de acesso, que inclui permissões, propriedade de objetos, herança de permissões, direitos de usuário e auditoria de objetos. O sistema operacional usa identificadores de segurança (SIDs) para representar usuários e grupos, também conhecidos como “principais de segurança”. Esses SIDs recebem direitos e permissões que determinam suas ações em vários objetos, como arquivos, pastas, impressoras e chaves de registro.

As ACLs (listas de controle de acesso) são usadas para gerenciar permissões, permitindo que os gerentes de recursos realizem ações como:

- Negar acesso a usuários e grupos não autorizados.
- Estabelecer limites bem definidos de acesso para usuários e grupos autorizados.

As permissões podem ser definidas para vários objetos, incluindo arquivos, objetos do Active Directory e objetos do sistema, como processos. As permissões mais comuns incluem leitura, modificação, mudança de proprietário e exclusão. Os proprietários de objetos geralmente definem permissões no nível do contêiner para facilitar o gerenciamento do controle de acesso.

O Windows também suporta um recurso chamado herança, em que objetos filhos automaticamente herdam as permissões de seu contêiner pai. Isso simplifica o gerenciamento de permissões em uma hierarquia de objetos.

**Permissões no Linux**

O Linux utiliza um modelo relativamente simples, mas eficaz para permissões de arquivos, que são cruciais para a segurança do sistema. As permissões no Linux são exibidas com o comando `ls -l` e podem ser modificadas com o comando `chmod`. Arquivos e diretórios no Linux têm três conjuntos de permissões:

- Permissões do proprietário
- Permissões de grupo
- Permissões de outros

Essas permissões são representadas simbolicamente (r para leitura, w para escrita, x para execução) ou numericamente usando valores octais (4 para leitura, 2 para escrita, 1 para execução).

Para diretórios, as permissões funcionam de forma ligeiramente diferente:

- Leitura (r) permite que o usuário visualize o conteúdo do diretório.
- Escrita (w) permite que o usuário modifique o conteúdo do diretório, incluindo a adição ou remoção de arquivos.
- Execução (x) permite que o usuário acesse o diretório e seus metadados.

O Linux também suporta permissões especiais, como SUID e SGID, e o "sticky bit", que fornece privilégios adicionais além dos conjuntos de permissões padrão.

**Melhores Práticas**

No Windows, é mais seguro conceder permissões a grupos de segurança em vez de a usuários individuais, o que geralmente resulta em um gerenciamento mais fácil e em um melhor desempenho do sistema.

No Linux, usar os comandos `chown` e `chgrp` pode ajudar a alterar a propriedade de usuário e de grupo de um arquivo, proporcionando uma camada extra de controle.

---

### **Lista de Permissões de Aplicações**

Os sistemas de gerenciamento de segurança, como antivírus/anti-malware, firewall e gerenciamento de segurança de endpoints, geralmente possuem listas de permissões de aplicações, às vezes chamadas de listas de "whitelisting" de aplicações. Se você atualmente usa uma lista de bloqueio, pode considerar também implementar uma lista de permissões de aplicações gerenciada centralmente, que proporciona um controle mais granular. Com uma lista de permissões de aplicações, gasta-se tempo inicializando uma lista de aplicações aprovadas na rede. Em seguida, utilizando a solução de gerenciamento central ou de segurança de endpoint, a lista é implantada em toda a empresa.

Considere, por exemplo, uma grande organização financeira. Digamos que esta organização lida com dados financeiros sensíveis de milhares de clientes, e o departamento de TI é responsável por garantir a confidencialidade, integridade e disponibilidade desses dados. Uma das principais preocupações é que aplicações não autorizadas possam conter malware ou levar a vulnerabilidades de segurança.

Para lidar com esse desafio, a organização implementa uma lista de permissões de aplicações gerenciada centralmente dentro dos sistemas de antivírus/anti-malware, firewall e gerenciamento de segurança de endpoints da empresa. Vejamos como a organização pode abordar o que colocar na lista de permissões de aplicações:

1. **Identificar aplicações aprovadas**: Primeiramente, a equipe de segurança de TI identifica todas as aplicações legítimas e necessárias para várias funções na organização, incluindo software bancário, sistemas de gerenciamento de clientes, ferramentas de produtividade e aplicações de análise financeira especializadas.
2. **Construir a lista de permissões**: A equipe gasta tempo considerável construindo uma lista abrangente de aplicações aprovadas. Esta lista é meticulosamente elaborada para garantir que apenas aplicações verificadas e confiáveis estejam incluídas. (É importante auditar regularmente essa lista para garantir que todas as aplicações ainda devam ter acesso e que aplicações não autorizadas não tenham sido adicionadas).
3. **Implantar e gerenciar centralmente a solução**: A lista de permissões é integrada à solução de gerenciamento central da organização, permitindo controle unificado e aplicação consistente em todos os dispositivos e departamentos.
4. **Responder a um incidente e atualizar a lista**: Se ocorrer um incidente de segurança, como a descoberta de uma aplicação não autorizada ou uma violação, a lista de permissões precisa ser prontamente revisada e atualizada.

A implementação de uma lista de permissões de aplicações pela instituição financeira ilustra como uma abordagem sofisticada para o gerenciamento de aplicações autorizadas pode fortalecer a segurança em um ambiente onde os dados são de valor crítico.

### **Isolamento**

Uma vez que um endpoint foi comprometido devido a malware, vírus ou trojan, ou quando faz parte de um ataque mais amplo, ele precisa ser automaticamente isolado e colocado em quarentena ou isolado manualmente. O isolamento é o processo de separar um dispositivo suspeito de estar infectado do restante do ambiente de computação.

No caso de um endpoint comprometido, você deve considerar três aspectos:

1. **Existe algo neste host (dados privados ou pessoais ou evidências críticas) que não pode ser obtido de outra fonte?**
2. **É possível reimaginar o dispositivo com segurança? Em outras palavras, é possível confiar nos sistemas subjacentes, BIOS/UEFI, drivers, firmware ou outros sistemas operacionais após a reimaginação?**
3. **É possível esperar até que a investigação seja concluída antes de tomar qualquer ação?**

As respostas a essas perguntas e a política corporativa ajudarão a determinar o curso de ação correto. Hosts isolados são boas fontes de evidências, seja no disco/mídia ou na memória, e por isso, os investigadores muitas vezes querem que permaneçam intactos. Os investigadores podem construir uma lista do que foi feito e como isso ocorreu. Essa lista pode ser usada para proteger melhor esses sistemas no futuro. Há maneiras de isolar um host do restante dos sistemas e da rede, de forma que ele só opere em uma sandbox para ser analisado por analistas e investigadores durante um incidente, permitindo uma maior coleta de evidências.

**Dica**

Os documentos NIST SP 800-123 e SP 800-83 são guias gerais para as melhores práticas de segurança de servidores e hosts, incluindo o isolamento de dispositivos comprometidos. Consulte [https://nvlpubs.nist.gov/nistpubs/specialpublications/nist.sp.800-83r1.pdf](https://nvlpubs.nist.gov/nistpubs/specialpublications/nist.sp.800-83r1.pdf) e [https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-123.pdf](https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-123.pdf).

### **Correção de Falhas (Patching)**

A correção de falhas refere-se à atualização ou correção de um sistema, incluindo aplicações de software, drivers e sistemas operacionais, aplicando patches ou atualizações. Essas atualizações geralmente contêm correções para vulnerabilidades de segurança conhecidas, melhorias de desempenho ou novos recursos. Por exemplo, se uma vulnerabilidade é descoberta no software do servidor web de uma empresa, um patch pode ser aplicado para corrigir o problema, fechando assim um possível ponto de entrada para atacantes. A aplicação regular de patches é essencial para manter a segurança dos sistemas e proteger contra ameaças conhecidas, pois sistemas desatualizados podem ser mais facilmente explorados.

A correção de falhas é uma prática universal de cibersegurança, mas setores diferentes costumam abordá-la de maneira específica, com base nos impactos em seu ambiente. Abaixo, alguns exemplos de como setores distintos abordam a aplicação de patches e os desafios especiais que enfrentam ao equilibrar a segurança com a demanda operacional:

**Setor de Saúde**:

- **Importância**: Como as informações pessoais de saúde (PHI) são altamente sensíveis, a correção regular de falhas na saúde é vital para proteger a confidencialidade dos pacientes.
- **Desafios**: A aplicação de patches em dispositivos médicos e sistemas legados sem interromper os serviços de atendimento ao paciente pode ser complexa.
- **Soluções**: Implementar uma política de gerenciamento de patches que inclua testes de patches em ambientes isolados antes da implantação pode reduzir potenciais riscos para sistemas críticos.

**Setor Financeiro**:

- **Importância**: Instituições financeiras lidam com grandes volumes de dados sensíveis relacionados a detalhes bancários e finanças. A aplicação pontual de patches é essencial para proteger contra fraudes e violações de dados.
- **Desafios**: A conformidade com requisitos regulatórios, como o PCI DSS, aumenta a complexidade do processo de aplicação de patches.
- **Soluções**: Um processo de gerenciamento de patches bem estruturado, alinhado com os requisitos regulatórios, ajuda a garantir segurança consistente, mantendo a conformidade.

---

### **Encriptação**

A encriptação é o processo de converter informações em uma forma codificada, tornando-as ilegíveis sem a chave ou o algoritmo de decriptação correto. Ela protege a confidencialidade e a integridade dos dados, tanto em trânsito quanto em repouso. Por exemplo, uma empresa pode encriptar dados sensíveis de clientes armazenados em um banco de dados ou usar a encriptação SSL/TLS para comunicações seguras pela internet. Encriptar esses dados impede que partes não autorizadas acessem ou alterem essas informações, garantindo que apenas aqueles com as credenciais adequadas possam visualizá-las ou modificá-las.

### **Monitoramento**

O monitoramento envolve a observação e análise contínuas das atividades e comportamentos do sistema para detectar e responder a possíveis incidentes de segurança. Pode incluir o monitoramento do tráfego de rede, da atividade do usuário, do desempenho do sistema e dos logs. Por exemplo, o sistema de gerenciamento de informações e eventos de segurança (SIEM) de uma empresa pode alertar os administradores se forem detectados padrões suspeitos de login, como várias tentativas de login falhadas a partir de um endereço IP estrangeiro. O monitoramento oferece insights em tempo real sobre o que está acontecendo nos sistemas e redes, permitindo a detecção rápida de atividades suspeitas ou anômalas e facilitando a resposta ágil para mitigar potenciais ameaças.

### **Princípio do Menor Privilégio**

O princípio do menor privilégio dita que indivíduos ou sistemas devem ter apenas os níveis mínimos de acesso—ou permissões—necessários para realizar suas tarefas. Isso minimiza os potenciais danos de acidentes ou atividades maliciosas intencionais.

Em um ambiente hospitalar, por exemplo, enfermeiros podem ter acesso aos prontuários médicos dos pacientes, mas não às informações financeiras do hospital. Da mesma forma, um técnico de TI pode ter o direito de atualizar o software do sistema, mas não de acessar registros confidenciais de RH.

A implementação do princípio do menor privilégio limita efetivamente o risco de acesso não autorizado e minimiza o impacto potencial de credenciais comprometidas.

### **Aplicação de Configuração (Configuration Enforcement)**

A aplicação de configuração envolve a padronização e aplicação consistente de configurações de sistema, políticas e controles em toda a rede, sistemas e dispositivos de uma organização. Isso garante que todos os elementos do ambiente de TI sigam políticas de segurança definidas e as melhores práticas, reduzindo vulnerabilidades.

Por exemplo, uma organização pode aplicar políticas de senha fortes em todas as contas de usuários, exigindo uma combinação de caracteres e mudanças periódicas de senha. A aplicação dessas configurações pode ser implementada por meio de uma Política de Grupo (Group Policy) ou outras ferramentas de gerenciamento centralizado. Ao padronizar e impor essas configurações de segurança, a organização garante que todos os usuários cumpram as melhores práticas, reduzindo o risco de senhas fracas que atacantes possam explorar.

### **Descomissionamento (Decommissioning)**

O descomissionamento refere-se ao processo planejado de desativação de hardware, software ou subsistemas de serviço ativo. Esse processo é essencial na gestão do ciclo de vida dos sistemas, pois dispositivos e sistemas se tornam obsoletos ou atingem o fim de sua vida útil.

Por exemplo, considere um servidor que hospeda uma aplicação que não é mais necessária. Desligar o servidor sem um processo de descomissionamento adequado pode deixar dados residuais, configurações ou conexões que poderiam ser exploradas posteriormente. Um processo de descomissionamento adequado inclui uma revisão cuidadosa do sistema, remoção de dados sensíveis, desinstalação de software e encerramento das conexões de rede. Em alguns casos, a destruição física do hardware pode ser necessária.

Seguir um processo estruturado de descomissionamento ajuda a mitigar riscos de segurança associados a sistemas obsoletos ou não utilizados, garantindo que o sistema seja retirado com segurança, sem deixar vulnerabilidades remanescentes.

### **Técnicas de Endurecimento (Hardening Techniques)**

Uma estratégia essencial para proteger sistemas empresariais e dados é o processo de endurecimento. As técnicas de endurecimento consistem em medidas sistemáticas para minimizar a superfície de ataque dos sistemas e reduzir vulnerabilidades. Ao eliminar funções desnecessárias, restringir o acesso, empregar ferramentas de proteção e configurar rigorosamente, a organização torna muito mais difícil que invasores explorem fraquezas. Essas práticas podem ser aplicadas a servidores, estações de trabalho, dispositivos de rede, aplicações e outros sistemas.

A seguir, algumas técnicas específicas de endurecimento, cada uma destinada a fortalecer a postura de segurança de uma organização e a proteger suas defesas contra possíveis ameaças.

---

### **Encriptação**

Como mencionado anteriormente, a encriptação transforma dados em uma forma codificada, tornando-os ilegíveis sem a chave de decriptação correta. A encriptação pode ser usada para proteger dados armazenados em discos (encriptação de disco completo), arquivos e pastas específicos, e dados transmitidos por redes. A encriptação garante que os dados permaneçam ininteligíveis sem as chaves adequadas, mesmo que uma pessoa não autorizada obtenha acesso a eles.

### **Instalação de Proteção de Endpoint**

A instalação de proteção de endpoint refere-se à implementação de soluções de segurança projetadas para proteger endpoints, ou dispositivos de usuário, como computadores, smartphones e tablets. Ao instalar software de proteção de endpoint, uma organização pode se proteger contra malware, ataques de phishing e outras ameaças que visam dispositivos de usuário. Essas soluções frequentemente incluem antivírus, anti-malware e outros recursos de segurança para defender dispositivos individuais.

### **Firewall Baseado em Host**

Um firewall baseado em host é um firewall de software instalado em dispositivos individuais. Diferente de um firewall de rede, que protege toda a rede, um firewall baseado em host controla o tráfego de entrada e saída para o host específico em que está instalado. Esse tipo de firewall pode ser configurado para permitir ou negar tráfego com base em regras definidas pelo administrador, proporcionando uma camada adicional de proteção para sistemas individuais.

### **Sistema de Prevenção de Intrusões Baseado em Host (HIPS)**

Um sistema de prevenção de intrusões baseado em host (HIPS) fornece proteção em tempo real contra ameaças conhecidas e desconhecidas, monitorando o comportamento do sistema host. Um HIPS pode bloquear ou alertar os administradores sobre ataques potenciais se uma atividade suspeita for detectada. Por exemplo, se uma aplicação tenta modificar um arquivo de sistema crítico, o HIPS pode bloquear a ação e notificar a equipe de segurança.

### **Desativação de Portas/Protocolos**

Portas e protocolos específicos em sistemas podem ser desnecessários para as operações da organização e podem representar riscos de segurança se deixados abertos. Identificar e desativar portas e protocolos não utilizados ou desnecessários reduz a superfície de ataque, limitando os pontos de entrada potenciais para atacantes. No entanto, é importante realizar essa tarefa com cautela.

### **Alteração de Senhas Padrão**

Muitos dispositivos e sistemas vêm com nomes de usuário e senhas padrão, que são frequentemente bem conhecidos e facilmente explorados. Alterar credenciais padrão para nomes de usuário e senhas fortes e exclusivos é uma técnica de endurecimento simples, mas eficaz, que impede o acesso não autorizado por meio de credenciais comumente exploradas.

### **Remoção de Software Desnecessário**

Software desnecessário inclui programas em um sistema que não estão mais em uso ou foram substituídos por versões atualizadas. Remover software que não é necessário para as operações comerciais reduz pontos fracos potenciais que atacantes poderiam explorar.
