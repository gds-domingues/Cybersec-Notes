---
tipo: referência
notion_id: 1c3b843c69aa81a2afb5f6b6bb55bbbd
fonte_url: https://app.notion.com/p/1c3b843c69aa81a2afb5f6b6bb55bbbd
titulo_original: Comparando e Contrastando Implicações de Segurança em Diferentes Modelos de Arquitetura
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- 'CompTIA Security+ SY0-701 Cert Guide '
- Capítulos
tags_originais:
- Arquitetura de Segurança
ultima_edicao_origem: '2025-03-27T17:39:22.954Z'
tags:
- area/fundamentos-de-seguranca
- tipo/referencia
- origem/gds-defence
- estudo/capitulo
- tema/principios-de-seguranca
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/CompTIA Security+ SY0-701 Cert Guide/Capítulos/Comparando e Contrastando Implicações de Segurança 1c3b843c69aa81a2afb5f6b6bb55bbbd.md
cobertura_conteudo: completa
responsavel: gds_area_01
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 05 - Arquitetura e engenharia de segurança
papel_estudo: capitulo
obra: CompTIA Security+ SY0-701 Cert Guide
capitulo: 10
areas_relacionadas:
- area/arquitetura-e-engenharia-de-seguranca
ordem_leitura: 20
---
# 10 - Comparando e Contrastando Implicações de Segurança em Diferentes Modelos de Arquitetura

[[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/00 - Índice - CompTIA Security+ SY0-701 Cert Guide|CompTIA Security+ SY0-701 Cert Guide]]  ·  [[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/Questionários/10 - Questões de revisão|Prática]]  ·  [[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/09 - Compreendendo o Propósito das Técnicas de Mitigação Usadas para Proteger a Empresa|← Anterior]]  ·  [[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/11 - Compreendendo Métodos de Teste de Segurança e Avaliação de Vulnerabilidades|Próximo →]]

Parte: 3
Capítulo: 10
Status: Done
Tags: Arquitetura de Segurança

# Capítulo 10

**Este capítulo aborda os seguintes tópicos relacionados ao Objetivo 3.1 (Comparar e contrastar as implicações de segurança de diferentes modelos de arquitetura) do exame de certificação CompTIA Security+ SY0-701:**

- Conceitos de Arquitetura e Infraestrutura
- Considerações

Com o avanço constante das tecnologias, entender as implicações de segurança em diversos modelos de arquitetura se torna crucial. Este capítulo explora uma ampla gama de tópicos, incluindo infraestruturas tradicionais e baseadas na nuvem; conceitos modernos, como infraestrutura como código (IaC), computação sem servidor e microsserviços; e considerações relacionadas ao isolamento de rede, containerização, virtualização e sistemas de controle industrial (ICS). Também são discutidos tópicos essenciais relacionados à disponibilidade do sistema, como resiliência, custo, escalabilidade e fatores de risco que afetam a postura geral de segurança de uma organização.

**Conceitos de Arquitetura e Infraestrutura**

## **Nuvem**

A computação em nuvem é uma forma de oferecer serviços sob demanda que estende as capacidades de um computador ou rede. Esses serviços podem ser gratuitos, como o email baseado em navegador fornecido por diversos provedores, ou oferecidos com base no uso, como serviços de acesso a dados, armazenamento de dados, infraestrutura ou jogos online. Uma conexão de rede é necessária para acessar a nuvem e obter esses serviços em tempo real.

Alguns dos benefícios do uso de serviços baseados em nuvem incluem redução de custos, menos administração e manutenção, maior confiabilidade, escalabilidade aprimorada e, potencialmente, melhor desempenho. Um exemplo básico de um serviço baseado em nuvem é o email baseado em navegador. Uma pequena empresa com poucos funcionários precisa de email, mas pode não ter recursos para adquirir um servidor de email e talvez prefira não lidar com os custos e a manutenção associados a esse serviço. Conectando-se a um serviço gratuito baseado em navegador, a empresa obtém uma solução praticamente ilimitada para email, contatos e calendários. Contudo, este modelo não oferece controle administrativo, e existem algumas preocupações com a segurança.

## **Matriz de Responsabilidade**

Uma matriz de responsabilidade na computação em nuvem descreve a divisão de responsabilidades entre o provedor de serviços em nuvem (CSP) e o cliente. Essa matriz, frequentemente chamada de modelo de responsabilidade compartilhada, define quem é responsável pela segurança, conformidade, operações e gestão no ambiente de nuvem. Diferente dos ambientes tradicionais on-premises, onde a organização é responsável por cada aspecto, na nuvem as responsabilidades se distribuem entre o CSP e o cliente, dependendo do modelo de serviço (como IaaS, PaaS ou SaaS).

Normalmente, o CSP é responsável pela infraestrutura subjacente, incluindo hardware físico, componentes de rede e instalações de data center. Ele gerencia os recursos de computação em nuvem, como máquinas virtuais, bancos de dados e armazenamento, garantindo sua disponibilidade, escalabilidade e segurança no nível da infraestrutura. Para serviços de nível superior, como plataforma como serviço (PaaS) ou software como serviço (SaaS), o CSP pode ser responsável também pelo hosting da aplicação, ambientes de runtime e sistemas operacionais subjacentes. É essencial que o cliente compreenda suas responsabilidades para manter a segurança, conformidade e integridade dos dados, conforme delineado no contrato de serviço com o CSP.

## **Considerações sobre Nuvem Híbrida**

Uma nuvem híbrida é uma arquitetura que integra serviços de nuvem privada e pública, facilitando o compartilhamento de dados e aplicações entre eles. A nuvem híbrida proporciona flexibilidade, escalabilidade e opções variadas de implantação, mas requer uma análise cuidadosa em aspectos como integração de dados, conectividade de rede, segurança, conformidade e custo. Uma nuvem híbrida bem estruturada oferece o controle de uma nuvem privada aliado à eficiência de uma nuvem pública. No entanto, pode apresentar desafios na gestão de múltiplos ambientes e na garantia de uma integração sem falhas.

Principais considerações em um ambiente híbrido:

- **Integração de Dados:** Nuvens híbridas permitem o compartilhamento de dados entre ambientes privados e públicos, o que pode criar complexidades na sincronização de dados, consistência e governança.
- **Conectividade de Rede:** A nuvem híbrida exige conectividade robusta para viabilizar a comunicação contínua entre ambientes privados e públicos. Os desafios incluem manter conexões seguras e rápidas, minimizar a latência e implementar políticas de rede consistentes.
- **Segurança:** As considerações de segurança em uma nuvem híbrida podem ser complexas, pois os dados e aplicações podem estar em diferentes ambientes, cada um com protocolos de segurança distintos. Políticas de segurança unificadas, criptografia e gerenciamento de identidade são essenciais para proteger os dados em todos os domínios.
- **Conformidade:** A conformidade regulatória pode ser desafiadora devido às diferentes exigências legais em ambientes públicos e privados. Alinhamento cuidadoso de políticas de privacidade e controles de conformidade na infraestrutura híbrida é crucial.
- **Custo:** Embora uma nuvem híbrida ofereça flexibilidade, a gestão de múltiplos ambientes pode aumentar a complexidade e o custo. Um gerenciamento eficaz de custos requer compreensão da estrutura de preços dos serviços de nuvem pública e o overhead de manter a infraestrutura privada.

**Vendedores Terceirizados**

Vendedores terceirizados são organizações ou prestadores de serviço externos que oferecem serviços ou aplicativos especializados que integram com as ofertas do provedor de nuvem. Vendedores terceirizados podem fornecer ferramentas de segurança, plataformas de análise ou aplicativos específicos de setor, ampliando as funcionalidades do ambiente de nuvem. No entanto, trabalhar com fornecedores terceirizados também apresenta riscos, incluindo vulnerabilidades de segurança ou problemas de conformidade. Uma preocupação significativa ao aproveitar serviços de terceiros é o aumento da exposição da organização a vulnerabilidades que podem ser difíceis de gerenciar.

---

**Dica:** O documento SP 800-145 da NIST fornece uma ótima visão geral das definições de conceitos de computação em nuvem.

## **Infraestrutura como Código (IaC)**

Organizações estão adotando um framework conhecido como infraestrutura como código (IaC), que envolve o gerenciamento e o provisionamento de data centers através de arquivos de definição legíveis por máquina, ao invés de configurações manuais de hardware ou interativas. Esse método permite que a infraestrutura seja gerenciada e provisionada com scripts, garantindo consistência e eficiência ao implantar, monitorar e ajustar a infraestrutura.

A complexidade crescente das implementações modernas, tanto em ambientes on-premises quanto na nuvem, introduz riscos, como erros de configuração de rede que podem causar períodos de inatividade significativos e desafios de segurança de rede. Funções de rede, como roteamento, otimização e segurança, também evoluíram para suportar a introdução e rápida evolução de novas tecnologias. A infraestrutura de rede deve ser capaz de acompanhar o ambiente de negócios e suportar capacidades modernas que promovam a simplificação da rede.

**Computação Sem Servidor (Serverless)**

Uma arquitetura popular hoje é a arquitetura serverless (ou sem servidor). É importante entender que o termo “sem servidor” não significa que não há um servidor envolvido, mas sim que o provedor de nuvem gerencia automaticamente o servidor que hospeda o código. Em uma arquitetura serverless, o código é hospedado em plataformas de nuvem, como Amazon Web Services (AWS), Microsoft Azure ou Google Cloud Platform (GCP), onde os servidores são provisionados dinamicamente pelo provedor conforme necessário.

A computação serverless é um modelo de execução onde o provedor de nuvem gerencia automaticamente a alocação e o provisionamento dos servidores. Aplicações serverless rodam em containers sem estado que são efêmeros e acionados por eventos, sendo totalmente gerenciados pelo provedor de nuvem. Um dos exemplos mais populares desse tipo de arquitetura é o AWS Lambda. No Lambda, o código é executado sem a necessidade de provisionar ou gerenciar servidores, e os usuários pagam apenas pelo tempo de execução consumido. Isso garante alta disponibilidade e redundância.

**Microsserviços**

Microsserviços se referem a uma abordagem de arquitetura onde uma aplicação é composta por um conjunto de serviços pequenos e independentes, que são altamente testáveis e mantíveis. Esses serviços são organizados em torno de funcionalidades específicas e facilitam a entrega rápida e confiável de aplicações complexas e de grande escala. A maioria dos microsserviços é baseada em containers.

As APIs (interfaces de programação de aplicativos), como APIs RESTful, servem como frameworks que permitem a comunicação entre os microsserviços. APIs também permitem que dados e funcionalidades de aplicativos sejam expostos a sistemas de terceiros. A segurança dos microsserviços e APIs é crucial, especialmente em ambientes containerizados e virtualizados, onde estratégias tradicionais de segmentação não são eficazes. Esse controle de segmentação na camada de container e de máquina virtual é conhecido como microsegmentação.

Soluções de microsegmentação geralmente aplicam um modelo de confiança zero (zero trust), que impede a comunicação entre usuários e aplicações e entre aplicações e outras aplicações, a menos que exista um conjunto específico de políticas que permita essas interações.

## **Infraestrutura de Rede**

A infraestrutura de rede refere-se aos recursos de hardware e software que facilitam a conectividade e a comunicação em uma rede empresarial, suportando operações e gerenciando os serviços de comunicação entre usuários, processos, aplicações e redes externas.

- **Isolamento Físico**: Consiste na separação de partes da rede através de componentes físicos distintos, como cabos, switches e firewalls de hardware dedicados. Por exemplo, uma organização pode isolar fisicamente seus servidores de dados sensíveis, colocando-os em uma sala protegida com acesso restrito e conectando-os a switches de rede separados e protegidos por firewalls de hardware.
- **Air Gap (Desconexão Física)**: Air gap é a prática de garantir que um sistema não tenha conexão física com outras redes. Um sistema air-gapped não está conectado a outros computadores, redes ou sistemas não seguros, reduzindo assim a possibilidade de ataques de rede. Para comprometer esse tipo de sistema, um invasor precisaria de acesso físico ao computador.
- **Segmentação Lógica**: Diferente do isolamento físico, a segmentação lógica é feita através de software e configuração, em vez de componentes físicos. Esse método divide a rede em segmentos ou sub-redes baseados em fatores como funcionalidade, requisitos de segurança ou divisão departamental. Mesmo com infraestruturas compartilhadas, a segmentação lógica garante que os dados e recursos permaneçam isolados com base em critérios específicos.

**Rede Definida por Software (SDN)**

A rede definida por software (SDN) é uma abordagem inovadora para o gerenciamento de redes, que separa o plano de controle do plano de dados nos dispositivos de rede. Essa separação permite que a lógica de controle (plano de controle) seja centralizada e programável, de maneira independente do hardware subjacente que encaminha os pacotes (plano de dados).

Historicamente, os dispositivos de rede eram gerenciados individualmente, usando interfaces de linha de comando (CLI) e interfaces gráficas (GUI). A SDN introduziu um controle centralizado que fornece uma visão abrangente de toda a rede, permitindo gerenciar e configurar componentes da infraestrutura de rede com um protocolo uniforme. Esse modelo representa uma mudança significativa do controle distribuído anterior para uma gestão de rede mais centralizada e inteligente.

## **On-Premises**

Dado o avanço dos sistemas baseados na nuvem, uma configuração relativamente incomum hoje é a arquitetura on-premises. Em uma arquitetura on-premises, os recursos de hardware, software, servidores e rede estão localizados e gerenciados fisicamente dentro da organização. Diferentemente das soluções em nuvem, onde provedores terceirizados hospedam os recursos, uma solução on-premises dá à organização controle total e responsabilidade pela infraestrutura de TI, incluindo gerenciamento, manutenção e segurança dos sistemas. Frequentemente chamada de “on-prem”, essa abordagem permite uma supervisão mais direta da tecnologia e dos dados, oferecendo níveis mais altos de personalização e conformidade com requisitos regulatórios específicos. Contudo, também pode envolver custos e complexidade mais elevados, exigindo pessoal e equipamentos dedicados para gerenciar e manter o ambiente de maneira eficaz.

**Centralizado vs. Descentralizado**

Em geral, o controle de acesso pode ser centralizado ou descentralizado:

- **Sistemas Centralizados**: Um sistema centralizado é caracterizado pela consolidação do controle, armazenamento de dados e processamento em um único local ou servidor. Com um sistema centralizado, apenas o departamento de TI, por exemplo, pode adicionar usuários a um sistema, e o setor de RH é o único responsável pelo processo de integração de novos funcionários. Essa abordagem proporciona uniformidade e consistência nas decisões e oferece um ponto único para monitoramento e controle. Em arquiteturas empresariais, sistemas centralizados simplificam o gerenciamento, mas podem apresentar desafios, como um ponto único de falha e possíveis dificuldades de escalabilidade e tempos de acesso mais longos para usuários remotos.
- **Sistemas Descentralizados**: Sistemas descentralizados distribuem dados e controle em múltiplos locais, servidores ou nós. Essa abordagem oferece maior resiliência e flexibilidade, permitindo operações independentes, maior autonomia e tempos de acesso mais rápidos. No entanto, sistemas descentralizados podem trazer complexidade no gerenciamento, possíveis inconsistências e a necessidade de mecanismos de coordenação mais robustos. A escolha entre sistemas centralizados e descentralizados deve considerar fatores como tamanho da organização, dispersão geográfica, escalabilidade e requisitos específicos de desempenho.

## **Containerização**

Antes de se pensar em construir um sistema distribuído, é fundamental entender como as imagens de container que contêm suas aplicações formam as peças subjacentes de tal sistema distribuído. Normalmente, uma aplicação é composta por um ambiente de execução (runtime), bibliotecas e código-fonte. Por exemplo, uma aplicação pode usar bibliotecas de código aberto ou compartilhadas, como o Kernel Linux, o nginx ou o OpenSSL. Essas bibliotecas compartilhadas são geralmente fornecidas como componentes no sistema operacional instalado em uma máquina. Dependências em bibliotecas específicas podem criar problemas ao implantar a aplicação em sistemas de produção, principalmente se essas bibliotecas não estiverem disponíveis ou se houver diferenças entre o sistema de desenvolvimento e o sistema de produção.

A containerização facilita o empacotamento de aplicações de maneira que elas possam ser compartilhadas e executadas em diferentes ambientes. Docker, uma das plataformas de container mais populares, permite que você empacote uma aplicação executável e a armazene em um registro remoto, de onde ela pode ser posteriormente acessada. Registries de container estão disponíveis em todos os principais provedores de nuvem pública (como AWS, Google Cloud e Microsoft Azure), além de serviços para construir imagens. Também é possível executar seu próprio registro usando sistemas de código aberto ou comerciais.

Uma **imagem de container** agrupa um programa e suas dependências em um único artefato sob um sistema de arquivos raiz. Um container é composto por uma série de camadas de sistema de arquivos. Cada camada adiciona, remove ou modifica arquivos da camada anterior. Durante a execução, implementações concretas diferentes desse sistema de arquivos são utilizadas, incluindo **aufs**, **overlay** e **overlay2**.

Vamos considerar um exemplo de como as imagens de container funcionam. Imagem de Container A poderia ser um sistema operacional base, como Ubuntu ou Debian. Imagem de Container B pode ser uma versão “forked” da Imagem A, com a adição de Python 3. Em seguida, a Imagem de Container C é criada a partir da Imagem B, e o programador adiciona OpenSSL e nginx para desenvolver um servidor web e habilitar TLS.

## **Virtualização**

A tecnologia de virtualização mudou fundamentalmente a maneira como as organizações gerenciam e alocam recursos de hardware. A virtualização permite criar múltiplos ambientes simulados ou recursos dedicados a partir de um único sistema de hardware físico. Entre os benefícios estão redução de custos, otimização de recursos e escalabilidade, mas é importante entender que esses benefícios também trazem desafios de segurança.

Principais preocupações de segurança na virtualização:

- **Falha de Isolamento**: O isolamento entre VMs (máquinas virtuais) é uma das bases da virtualização, mas não é infalível. Vulnerabilidades no hipervisor (o software que permite a virtualização) podem ser exploradas para comprometer esse isolamento, permitindo acesso não autorizado a dados sensíveis de outras VMs.
- **Proliferação de VMs**: A facilidade para criar VMs pode levar ao que se chama de “sprawl” ou proliferação de VMs, onde a organização perde o controle do número e do estado das VMs. Isso aumenta a superfície de ataque, e cada VM não monitorada se torna um possível ponto de entrada para invasores.
- **Exaustão de Recursos**: VMs compartilham os recursos do host físico. Um invasor pode sobrecarregar uma VM, causando exaustão de recursos que afeta todas as VMs no host. Um ataque de negação de serviço (DDoS) contra uma única VM pode, por exemplo, impactar outros serviços críticos no mesmo host.
- **Interfaces e APIs Inseguras**: Plataformas de virtualização frequentemente oferecem várias interfaces de gerenciamento, que, se não forem devidamente protegidas, podem ser exploradas. Um invasor com acesso a essas interfaces pode manipular configurações de VMs, alocar recursos ou até deletar VMs.
- **Vazamento de Dados**: Em ambientes multiusuário, onde vários clientes utilizam o mesmo hardware físico, configurações inadequadas podem levar a vazamento de dados entre VMs.

Esses desafios devem incentivar a implementação de melhores práticas para mitigar vulnerabilidades em ambientes virtualizados, ao invés de desencorajar o uso de virtualização. Estratégias práticas para proteger ambientes virtualizados incluem:

- **Aplicação Regular de Patches**: Manter o hipervisor e os sistemas operacionais nas VMs atualizados é essencial para reduzir o risco de exploração de vulnerabilidades conhecidas.
- **Controle de Acesso e Monitoramento**: Implementar mecanismos robustos de controle de acesso, como autenticação multifatorial, e monitoramento contínuo para detectar atividades não autorizadas em tempo real.
- **Criptografia e Segmentação de Rede**: Criptografar dados em repouso e em trânsito e utilizar a segmentação de rede para isolar VMs que tratam de dados sensíveis.
- **Governança e Política de Proliferação de VMs**: Estabelecer uma política de governança para o gerenciamento do ciclo de vida das VMs pode prevenir a proliferação descontrolada.

## **Internet das Coisas (IoT)**

A Internet das Coisas (IoT) é a rede interconectada de dispositivos físicos que se comunicam e trocam dados entre si por meio da Internet ou de outras tecnologias de rede. Esses dispositivos podem variar desde itens domésticos, como geladeiras e termostatos inteligentes, até máquinas industriais, equipamentos médicos e veículos.

Dispositivos IoT possuem sensores embutidos, software e outras tecnologias que lhes permitem coletar e transmitir dados, receber instruções e até operar de forma autônoma em alguns casos. Ao conectar esses dispositivos a sistemas centralizados, a IoT permite um compartilhamento de dados mais eficiente e a automação de tarefas, proporcionando maior controle, monitoramento e insights.

Embora os benefícios da IoT sejam claros, ataques de alto perfil e a falta de confiança em práticas de segurança impedem que muitas empresas adotem a tecnologia. Além disso, muitos usuários estão receosos sobre as consequências de brechas de segurança envolvendo IoT. Pesquisas recentes indicam que 90% dos consumidores não confiam na segurança dos dispositivos IoT.

**Nota**

Os fabricantes de dispositivos IoT devem realizar avaliações completas de risco que analisem vulnerabilidades nos dispositivos, nos sistemas de rede e nos sistemas de back-end. O risco deve ser mitigado ao longo de todo o ciclo de vida de implantação do IoT, especialmente à medida que o sistema escala.

## **Componentes da IoT**

- **Sensores**: Dispositivos que coletam dados do ambiente, como temperatura, luz ou movimentos. Sensores são amplamente usados em infraestrutura crítica, como plantas de energia e tráfego aéreo. Embora sejam pequenos e versáteis, sua segurança geralmente depende de sistemas externos de proteção.
- **Dispositivos Inteligentes**: Dispositivos como lâmpadas, sistemas de ar condicionado e segurança. Para proteger esses dispositivos, recomenda-se desativar funcionalidades não utilizadas, utilizar métodos de criptografia fortes e senhas complexas, além de ajustar as configurações de privacidade ao nível máximo.
- **Wearables**: Dispositivos vestíveis, como relógios inteligentes e rastreadores de fitness. A segurança desses dispositivos está melhorando com processadores mais eficientes, mas ainda há desafios. Por exemplo, já ocorreram vazamentos de padrões de corrida a partir de relógios inteligentes.
- **Automação Predial**: Sistemas de automação de prédios, como controle de iluminação e segurança. Esses sistemas, se não forem devidamente protegidos, podem representar riscos significativos à segurança física e dos ocupantes. Geralmente, esses sistemas são isolados da rede corporativa e protegidos por firewalls e políticas de confiança zero.
- **Padrões de Segurança Fracos**: Muitos dispositivos IoT são enviados com senhas padrão fracas e protocolos de segurança insuficientes. Mudanças legislativas estão sendo consideradas para exigir métodos de criptografia fortes e senhas complexas no momento da configuração. Até que essas regulamentações estejam em vigor, é fundamental modificar senhas padrão e utilizar os métodos de criptografia mais fortes suportados.

**Nota**

Para verificar a segurança dos dispositivos IoT, é recomendável executar auditorias e varreduras regulares para identificar dispositivos novos ou desconhecidos na rede e revisar logs em busca de atividades suspeitas.

**Sistemas de Controle Industrial (ICS)/Supervisory Control and Data Acquisition (SCADA)**

Os sistemas de supervisão e aquisição de dados (SCADA) e sistemas de controle industrial (ICS) são compostos por uma combinação de software e hardware especializados que permitem que organizações realizem:

- **Monitoramento de equipamentos e desempenho de processos**
- **Coleta e análise de dados**
- **Controle remoto de equipamentos e dispositivos**
- **Geração de relatórios e alarmes em caso de desvios de desempenho**

Os sistemas SCADA são essenciais para organizações industriais, ajudando a manter a eficiência e processar dados para tomadas de decisões mais inteligentes, além de comunicar problemas para mitigar o tempo de inatividade.

A arquitetura básica de um sistema SCADA começa com dispositivos configuráveis, como controladores lógicos programáveis (PLCs) ou unidades terminais remotas (RTUs). Esses dispositivos se comunicam com turbinas, sensores e dispositivos finais e, em seguida, encaminham as informações para computadores com software SCADA, que processam e distribuem os dados, permitindo que operadores analisem e tomem decisões importantes.

Por exemplo, um sistema SCADA pode alertar um operador sobre uma alta taxa de erros em uma linha de produção, permitindo interromper a operação para identificar o problema e evitar mais prejuízos.

## **Medidas de Segurança para SCADA**

Para proteger os sistemas SCADA de ataques cibernéticos:

- **Isolamento**: SCADA deve ser isolado da Internet, mesmo com firewalls. Conexões devem ser feitas apenas através de redes virtuais privadas (VPNs).
- **Autenticação e Controle de Acesso**: É importante configurar o processo de autenticação no software para identificar usuários autorizados e permitir apenas o acesso necessário para a função do usuário, com registros de atividades e alertas de desvios críticos.

Os sistemas SCADA são amplamente usados em diferentes setores, incluindo:

- **Instalações**: Para controle de iluminação, temperatura e consumo de energia em prédios.
- **Indústria**: Para monitorar e controlar processos, como o fluxo de petróleo.
- **Manufatura**: Para reduzir erros e melhorar a eficiência na linha de produção.
- **Energia**: Para ajudar no gerenciamento da demanda de energia, integrando fontes de energia alternativa como solar e eólica.
- **Logística**: Para rastreamento de inventários e automação de sinais de trânsito.

## **Sistemas Operacionais em Tempo Real (RTOS)**

Um sistema operacional em tempo real (RTOS) é um componente de software que alterna rapidamente entre tarefas, criando a impressão de que múltiplos programas estão sendo executados ao mesmo tempo em um único núcleo de processamento. O RTOS é projetado para proporcionar respostas rápidas e altamente previsíveis a eventos externos, o que o torna essencial em sistemas críticos.

**Segurança em RTOS**

A segurança de um RTOS começa com a minimização da superfície de ataque, desativando recursos, serviços e acessos desnecessários. Deve-se presumir que sistemas externos sejam inseguros, adotando uma abordagem de defesa robusta para evitar compromissos de segurança.

## **Sistemas Embarcados**

Sistemas embarcados são sistemas de computador especializados, projetados para realizar funções dedicadas ou tarefas específicas dentro de um sistema maior. Em comparação com aplicações de computação em desktops, muitos sistemas embarcados possuem restrições significativas de design, devido a fatores como custo, ciclo de vida prolongado, requisitos de tempo real e confiabilidade. Essas limitações tornam difícil aplicar metodologias e ferramentas tradicionais de design de computadores a aplicações embarcadas.

Em muitos casos, os sistemas embarcados devem ser otimizados para atender a fatores de ciclo de vida e direcionados por necessidades de negócios, em vez de serem projetados exclusivamente para segurança ou máxima eficiência computacional. Entender as forças e fraquezas dos sistemas embarcados atuais pode ajudar a estabelecer expectativas apropriadas, identificar áreas de risco e sugerir maneiras de atender às necessidades industriais.

## **Alta Disponibilidade (HA)**

Alta disponibilidade (HA) é uma característica de sistemas que visa garantir um nível acordado de desempenho operacional—geralmente tempo de atividade—por um período maior do que o normal. A modernização e a crescente dependência de sistemas conectados significam que muitos sistemas críticos precisam estar sempre disponíveis para garantir a continuidade dos negócios. A disponibilidade refere-se à capacidade de os usuários obterem um serviço ou acessar um sistema de maneira ininterrupta.

Três princípios de design em engenharia de confiabilidade ajudam a atingir alta disponibilidade:

1. **Eliminação de pontos únicos de falha**: Isso significa adicionar ou construir redundâncias em um sistema, de modo que a falha de um componente não cause a falha do sistema inteiro.
2. **Confiabilidade de crossover**: Em sistemas redundantes, o ponto de crossover (onde um sistema substitui outro em caso de falha) tende a se tornar um ponto único de falha. Sistemas confiáveis devem garantir que esse crossover seja confiável.
3. **Detecção de falhas conforme ocorrem**: Se os dois princípios anteriores forem seguidos, o usuário pode não perceber a falha, mas a manutenção do sistema é essencial.

A **disponibilidade** é medida pelo tempo em que o sistema está acessível, sendo o padrão de referência a chamada "cinco noves" ou **99,999% de disponibilidade**, o que equivale a apenas 5 minutos e 15 segundos de inatividade por ano. Isso é uma métrica amplamente utilizada e difícil de alcançar, mas essencial para sistemas de alta disponibilidade.

**Considerações**

Arquiteturas de sistemas requerem considerações especiais, que incluem o planejamento, design, implementação e avaliação de um ambiente específico. Essas considerações incluem a análise de especificações técnicas, metas organizacionais, conformidade regulatória, necessidades de segurança e requisitos dos usuários, que influenciam diretamente o design e a implementação de um sistema. Tanto arquiteturas baseadas na nuvem quanto aquelas on-premises demandam uma abordagem multidimensional que equilibre especificações técnicas com objetivos organizacionais, políticas de segurança e necessidades dos usuários.

**Fatores Importantes**

- **Disponibilidade**: Garantir que um sistema ou componente estará acessível e pronto para uso quando necessário, sustentando operações de negócios contínuas.
- **Resiliência**: A resiliência em arquitetura de sistemas é a capacidade de um sistema de se recuperar e continuar operando mesmo após eventos adversos, como falhas de hardware ou ataques cibernéticos.
- **Custo**: Considerações de custo abrangem o investimento inicial em hardware e software, além dos custos operacionais contínuos. Otimizar a utilização de recursos e implementar soluções escaláveis pode ajudar a criar um ambiente econômico e eficiente.
- **Escalabilidade**: A capacidade de um sistema de crescer ou se adaptar em resposta às mudanças na demanda é crucial para um ambiente de TI sustentável e flexível. Designs modulares e uso de tecnologias de virtualização e nuvem são fundamentais para construir ambientes escaláveis.
- **Facilidade de Implantação**: Esse aspecto indica a simplicidade e eficiência com que um sistema pode ser implantado e integrado à infraestrutura existente, facilitando a implementação sem erros e minimizando interrupções.
- **Transferência de Risco**: Em arquitetura de sistemas, a transferência de risco envolve a mudança de certos riscos ou perdas potenciais para outra parte, como por meio de terceirização ou seguros.
- **Facilidade de Recuperação**: Ter um plano robusto de recuperação e continuidade dos negócios é fundamental para minimizar o impacto de falhas ou desastres.
- **Disponibilidade de Patches**: A disponibilidade de patches e atualizações de software é crucial para manter a segurança e a eficiência operacional. Um processo que permita atualizações regulares e monitoramento em tempo real dos patches ajuda a proteger o sistema contra vulnerabilidades.
- **Incapacidade de Aplicar Patches**: A incapacidade de aplicar patches impede o sistema de receber atualizações críticas de segurança, o que pode levar a vulnerabilidades e inatividade.
- **Consumo de Energia**: A eficiência energética é um fator importante em arquiteturas de nuvem e rede, considerando o impacto em data centers e dispositivos. Considerações sobre consumo de energia incluem otimização de uso e estratégias de resiliência contra ataques baseados em energia.
- **Recursos de Computação**: Recursos de computação incluem componentes de hardware e software necessários para o processamento de dados e computação, como CPUs, memória e armazenamento.
