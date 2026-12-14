---
tipo: curso
notion_id: 1c3b843c69aa81c0b859d42f00172ed9
fonte_url: https://app.notion.com/p/1c3b843c69aa81c0b859d42f00172ed9
titulo_original: Threat Modelling
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Security Engineer Introduction
- Threats and Risks
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:00.306Z'
tags:
- area/arquitetura-e-engenharia-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/modelagem-de-ameacas
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Security Engineer Introduction/Threats and Risks/Threat Modelling 1c3b843c69aa81c0b859d42f00172ed9.md
cobertura_conteudo: completa
responsavel: gds_area_05
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Security Engineer Introduction
modulo: Aulas e materiais
---
# Threat Modelling

[[05 - Arquitetura e engenharia de segurança/Cursos/Security Engineer Introduction/00 - Curso - Security Engineer Introduction#Aulas e materiais|Security Engineer Introduction]]

![[99 - Anexos/GDS Defence/attachments/7297ad84-6a4f-44fc-a44e-a78ee26c4ff6/Untitled.png]]

## Introduction

Neste espaço, vamos aprender a aplicar diferentes frameworks de modelagem de ameaças para reduzir os riscos potenciais em um cenário organizacional. Além disso, abordaremos tópicos como os seguintes ao longo do espaço:

- **Importância da modelagem de ameaças na construção da resiliência de uma organização contra ameaças.**
- **Fundamentos para modelar uma ameaça significativa aplicável à sua organização para fins de emulação.**
- **Aprender diferentes frameworks de modelagem de ameaças, como MITRE ATT&CK, DREAD, STRIDE e PASTA.**

## Threat Modelling Overview

**O que é Modelagem de Ameaças?**

A modelagem de ameaças é uma abordagem sistemática para identificar, priorizar e abordar potenciais ameaças à segurança em toda a organização. Ao simular possíveis cenários de ataque e avaliar as vulnerabilidades existentes nos sistemas e aplicativos interconectados da organização, a modelagem de ameaças permite que as organizações desenvolvam medidas de segurança proativas e tomem decisões informadas sobre alocação de recursos.

A modelagem de ameaças visa reduzir a exposição total ao risco de uma organização, identificando vulnerabilidades e possíveis vetores de ataque, permitindo controles e estratégias de segurança adequados. Esse processo é essencial para a construção de uma estratégia de defesa robusta contra o cenário de ameaças cibernéticas em constante evolução.

Como mencionado acima, o principal objetivo da modelagem de ameaças é reduzir a exposição ao risco da organização. Antes de aprofundarmos em sua aplicação, vamos primeiro revisar as definições de Ameaça, Vulnerabilidade e Risco.

**Ameaça, Vulnerabilidade e Risco**

| **Type** | **Definition** |  |
| --- | --- | --- |
| **Threat** | Refers to any potential occurrence, event, or actor that may exploit 
vulnerabilities to compromise information confidentiality, integrity, or
 availability. It may come in various forms, such as cyber attacks, 
human error, or natural disasters. |  |
| **Vulnerability** | A weakness or flaw in a system, application, or process that may be 
exploited by a threat to cause harm. It may arise from software bugs, 
misconfiguration, or design flaws. |  |
| **Risk** | The possibility of being compromised because of a threat taking advantage 
of a vulnerability. A way to think about how likely an attack might be 
successful and how much damage it could cause. |  |

| **Type** | **Analogy** |  |
| --- | --- | --- |
| **Threat** | Occurrence of someone breaking inside your home and taking all your belongings. |  |
| **Vulnerability** | Weaknesses in your home security, such as broken locks or open windows. |  |
| **Risk** | Likelihood of being burglarised due to living in a neighbourhood with a high crime rate or a lack of an alarm system. |  |

**Compreensão das Diferenças entre Ameaça, Vulnerabilidade e Risco**

Entender as diferenças entre ameaça, vulnerabilidade e risco é essencial para uma modelagem de ameaças eficaz. Isso permite que a organização identifique e priorize efetivamente questões de segurança, resultando em uma maneira mais rápida de reduzir a exposição ao risco.

**Processo de Alto Nível da Modelagem de Ameaças**

Antes de explorarmos diferentes frameworks de modelagem de ameaças, vamos percorrer brevemente um processo simplificado de alto nível.

1. **Definir o Escopo**
    - Identificar os sistemas específicos, aplicativos e redes no exercício de modelagem de ameaças.
2. **Identificação de Ativos**
    - Desenvolver diagramas da arquitetura da organização e suas dependências. É essencial também identificar a importância de cada ativo com base nas informações que manipula, como dados de clientes, propriedade intelectual e informações financeiras.
3. **Identificar Ameaças**
    - Identificar ameaças potenciais que podem impactar os ativos identificados, como ataques cibernéticos, ataques físicos, engenharia social e ameaças internas.
4. **Analisar Vulnerabilidades e Priorizar Riscos**
    - Analisar as vulnerabilidades com base no impacto potencial das ameaças identificadas, em conjunto com a avaliação dos controles de segurança existentes. Dada a lista de vulnerabilidades, os riscos devem ser priorizados com base na probabilidade e impacto.
5. **Desenvolver e Implementar Contramedidas**
    - Projetar e implementar controles de segurança para lidar com os riscos identificados, como implementar controles de acesso, aplicar atualizações do sistema e realizar avaliações regulares de vulnerabilidade.
6. **Monitorar e Avaliar**
    - Testar e monitorar continuamente a eficácia das contramedidas implementadas e avaliar o sucesso do exercício de modelagem de ameaças. Um exemplo de uma medida simples de sucesso é rastrear os riscos identificados que foram efetivamente mitigados ou eliminados.

Seguindo essas etapas, uma organização pode realizar um exercício abrangente de modelagem de ameaças para identificar e mitigar possíveis riscos e vulnerabilidades de segurança em seus sistemas e aplicativos, desenvolvendo assim uma estratégia de segurança mais eficaz.

Lembre-se de que o exemplo acima é um processo genérico de alto nível; frameworks de modelagem de ameaças serão apresentados nas tarefas seguintes.

**Colaboração com Diferentes Equipes**

O processo de alto nível discutido acima envolve muitas tarefas, sendo crucial a colaboração de várias equipes. Cada unidade oferece habilidades e experiência valiosas, contribuindo para a melhoria da postura de segurança da organização. Ao colaborar, as organizações podem abordar e alinhar efetivamente os esforços de segurança necessários para construir uma defesa melhor.

Nesse contexto, apresentaremos as equipes geralmente envolvidas em um exercício de modelagem de ameaças.

| **Team** | **Role and Purpose** |  |
| --- | --- | --- |
| **Security Team** | The overarching team of red and blue teams. This team typically lead the 
threat modelling process, providing expertise on threats, 
vulnerabilities, and risk mitigation strategies. They also ensure 
security measures are implemented, validated, and continuously 
monitored. |  |
| **Development Team** | The development team is responsible for building secure systems and 
applications. Their involvement ensures that security is always 
incorporated throughout the development lifecycle. |  |
| **IT and Operations Team** | IT and Operations teams manage the organisation's infrastructure, 
including networks, servers, and other critical systems. Their knowledge
of network infrastructure, system configurations and application 
integrations is essential for effective threat modelling. |  |
| **Governance, Risk and Compliance Team** | The GRC team is responsible for organisation-wide compliance assessments 
based on industry regulations and internal policies. They collaborate 
with the security team to align threat modelling with the organisation's
 risk management objectives. |  |
| **Business Stakeholders** | The business stakeholders provide valuable input on the organisation's 
critical assets, business processes, and risk tolerance. Their 
involvement ensures that the efforts align with the organisation's 
strategic goals. |  |
| **End Users** | As direct users of a system or application, end users can provide unique insights and perspectives that other teams may not have, enabling the 
identification of vulnerabilities and risks specific to user 
interactions and behaviours. |  |

**Colaboração com Diferentes Equipas na Modelagem de Ameaças**

Note que a lista não se limita a essas equipas e pode variar dependendo da estrutura organizacional. Além disso, a colaboração dessas equipas não se limita a exercícios de modelagem de ameaças, pois elas também trabalham em conjunto para garantir a segurança da organização por meio de diferentes iniciativas.

**Árvores de Ataque**

Além da metodologia de alto nível discutida anteriormente, criar uma árvore de ataque é outra maneira eficaz de identificar e mapear ameaças.

Uma árvore de ataque é uma representação gráfica usada na modelagem de ameaças para descrever e analisar sistematicamente as ameaças potenciais contra um sistema, aplicativo ou infraestrutura. Ela fornece uma abordagem estruturada e hierárquica para decompor cenários de ataque em componentes menores. Cada nó na árvore representa um evento ou condição específica, sendo o nó raiz o objetivo principal do atacante.

Para um exemplo rápido, vamos usar o diagrama abaixo, que representa um cenário em que um atacante tenta obter acesso não autorizado a dados sensíveis armazenados em um sistema de armazenamento na nuvem.

![[99 - Anexos/GDS Defence/attachments/8ae68952-f91e-488a-a39a-3edf99bc7004/Untitled.png]]

Representação da Árvore de Ataque para Obter Acesso Não Autorizado a Dados Sensíveis.

Neste diagrama, o nó raiz representa o objetivo principal do atacante: obter acesso não autorizado a dados sensíveis. O primeiro nível de nós filhos representa diferentes estratégias de alto nível que um atacante pode usar para atingir o objetivo. Cada nó se desdobra em passos específicos, detalhando as possíveis técnicas e ações do atacante.

Além da estrutura hierárquica tradicional, as árvores de ataque podem ser organizadas como caminhos de ataque, que representam as rotas ou sequências possíveis de vulnerabilidades que um ator de ameaça pode explorar para atingir seu objetivo. Os caminhos de ataque são essencialmente cadeias de vulnerabilidades interconectadas.

Em uma representação de caminho de ataque, o nó inicial representa o ponto de entrada do atacante no sistema ou rede. A partir daí, os vários ramos ou nós representam as vulnerabilidades específicas, vetores de ataque ou passos que o ator de ameaça pode seguir para avançar em direção ao seu objetivo.

### Answer the questions below

What is a weakness or flaw in a system, application, or process that can be exploited by a threat?

R: Vulnerability,

| **Vulnerability** | Weaknesses in your home security, such as broken locks or open windows. |
| --- | --- |

Based on the provided high-level methodology, what is the process of developing diagrams to visualise the organisation's architecture and dependencies?

R: Asset Identification, “Desenvolver diagramas da arquitetura da organização e suas dependências”

What diagram describes and analyses potential threats against a system or application?

R: Attack tree “Uma árvore de ataque é uma representação gráfica usada na modelagem de ameaças para descrever e analisar sistematicamente as ameaças potenciais contra um sistema, aplicativo ou infraestrutura”

## Modelling with MITRE ATT&CK

**Framework MITRE ATT&CK**

Para um rápido reforço, vamos definir novamente o MITRE ATT&CK.

O MITRE ATT&CK (Adversarial Tactics, Techniques, and Common Knowledge) é uma base de conhecimento abrangente e globalmente acessível sobre o comportamento e táticas de adversários cibernéticos. Desenvolvido pela MITRE Corporation, é um recurso valioso para organizações compreenderem as diferentes etapas de ataques cibernéticos e desenvolverem defesas eficazes.

O framework ATT&CK é organizado em uma matriz que abrange várias táticas (objetivos de alto nível) e técnicas (métodos usados para atingir objetivos). O framework inclui descrições, exemplos e mitigações para cada técnica, proporcionando uma visão detalhada dos métodos e ferramentas de atores de ameaças.

Para um exemplo rápido, examinemos uma das técnicas no framework - Explorar Aplicações com Acesso Público - [Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/).

Como você pode ver no link fornecido, a página contém cinco seções significativas, a saber:

1. **Nome e Detalhes da Técnica**
    - Informações como nome, explicação detalhada da técnica, tipos de dados ou logs que podem ajudar na detecção e plataformas (Windows, MacOS, Linux) relevantes para a técnica.
    
    ![[99 - Anexos/GDS Defence/attachments/08294f00-2015-4572-8121-daa52eb80eaf/Untitled.png]]
    
2. **Exemplos de Procedimentos**
    - Exemplos do mundo real de como atores de ameaças empregaram a técnica em suas operações adversárias.
    
    ![[99 - Anexos/GDS Defence/attachments/a1373a53-7a2d-4651-9063-20fd2569576e/Untitled.png]]
    
3. **Mitigações**
    - Medidas de segurança recomendadas e melhores práticas para se proteger contra a técnica.
    
    ![[99 - Anexos/GDS Defence/attachments/d8d77e96-4512-4135-99c6-9c820bd30fb3/Untitled.png]]
    
4. **Detecções**
    - Estratégias e indicadores que podem ajudar a identificar a técnica, bem como desafios potenciais na detecção da técnica.
    
    ![[99 - Anexos/GDS Defence/attachments/3a74718d-c565-4622-a2b8-055b88bce67e/Untitled.png]]
    
5. **Referências**
    - Fontes externas, relatórios e artigos que fornecem informações adicionais, contexto ou exemplos relacionados à técnica.
    
    ![[99 - Anexos/GDS Defence/attachments/3172fc17-3678-45ec-89a3-cf82f8d85bb5/Untitled.png]]
    

Ao explorar o conteúdo de uma página de técnica do MITRE ATT&CK, você pode obter informações valiosas sobre os métodos específicos empregados por um adversário e aprimorar a postura de segurança geral de sua organização implementando as mitigações e estratégias de detecção sugeridas.

**Aplicando MITRE ATT&CK no Processo de Modelagem de Ameaças**

O MITRE ATT&CK pode ser integrado ao nosso processo de modelagem de ameaças mapeando as ameaças e vulnerabilidades identificadas às táticas e técnicas descritas no Framework ATT&CK. Podemos inserir uma nova entrada em nossa metodologia após a etapa "Identificar Ameaças".

1. **Identificar Ameaças**
    - Identificar ameaças potenciais que podem impactar os ativos identificados, como ataques cibernéticos, ataques físicos, engenharia social e ameaças internas.
2. **Mapear para MITRE ATT&CK**
    - Mapear as ameaças identificadas para as táticas e técnicas correspondentes no Framework MITRE ATT&CK. Para cada técnica mapeada, utilizar as informações encontradas na página correspondente da técnica ATT&CK, como descrição, exemplos de procedimentos, mitigações e estratégias de detecção, para obter uma compreensão mais profunda das ameaças e vulnerabilidades em seu sistema.

Incorporar o framework em nosso processo de modelagem de ameaças garante uma compreensão abrangente das potenciais ameaças à segurança. Isso possibilita uma aplicação mais eficaz de contramedidas para reduzir o risco geral para sua organização.

**Utilizando MITRE ATT&CK para Diferentes Casos de Uso**

Além de incorporar o MITRE ATT&CK em um processo de modelagem de ameaças, ele pode ser usado em vários casos, dependendo das necessidades da sua organização. Para concluir esta tarefa, aqui está uma lista de alguns casos de uso para utilizar este framework.

1. **Identificar possíveis caminhos de ataque com base na sua infraestrutura**
    - Com base nos seus ativos, o framework pode mapear possíveis caminhos de ataque que um atacante pode usar para comprometer sua organização. Por exemplo, se sua organização usar o Office 365, todas as técnicas atribuídas a essa plataforma são relevantes para seu exercício de modelagem de ameaças.
2. **Desenvolver cenários de ameaças**
    - O MITRE ATT&CK atribui todas as táticas e técnicas a grupos de ameaças conhecidos. Essas informações podem ser aproveitadas para avaliar sua organização com base em grupos de ameaças identificados como alvo da mesma indústria.
3. **Priorizar a remediação de vulnerabilidades**
    - As informações fornecidas para cada técnica do MITRE ATT&CK podem ser usadas para avaliar o impacto significativo que pode ocorrer se sua organização sofrer um ataque semelhante. Com base nisso, sua equipe de segurança pode identificar as vulnerabilidades mais críticas a serem abordadas.

Observe que o uso deste framework não se limita aos casos de uso fornecidos acima. Ainda está sob sua discrição como utilizar as informações fornecidas pelo framework de maneira eficaz.

Para melhorar o processo geral de modelagem de ameaças com o MITRE ATT&CK, vamos integrar o uso do ATT&CK Navigator no mapeamento das ameaças identificadas na próxima tarefa.

### Answer the questions below

What is the technique ID of "Exploit Public-Facing Application"?

R:T1190,

![[99 - Anexos/GDS Defence/attachments/bd9f042d-4912-488c-b8ca-f11531e64c84/Untitled.png]]

Under what tactic does this technique belong?

R:Initial Access,

![[99 - Anexos/GDS Defence/attachments/9542bb00-b8a8-4a22-a40e-c95992cfee9e/Untitled.png]]

## Mapping with ATT&CK Navigator

**Utilizando o ATT&CK Navigator na Modelagem de Ameaças**

Antes de discutir o ATT&CK Navigator, você pode iniciar a máquina conectada a esta sala clicando no botão "Start Machine". Depois que a máquina estiver funcionando, acesse a página da web ATT&CK Navigator via AttackBox ou VPN usando este link - http://MACHINE_IP. Você verá esta página inicial assim que acessar o link fornecido.

![[99 - Anexos/GDS Defence/attachments/909f1473-3721-43f3-9dbd-d0f8f51bd722/Untitled.png]]

*Nota: Esta aplicação de código aberto também é acessível através deste [link](https://mitre-attack.github.io/attack-navigator/). No entanto, usaremos a VM fornecida para manter a consistência na versão do ATT&CK Navigator usada nesta tarefa.*

Agora que a aplicação da web está em execução, vamos discutir o MITRE ATT&CK Navigator!

O MITRE ATT&CK Navigator é uma ferramenta de código aberto baseada na web que ajuda a visualizar e navegar no complexo cenário do Framework MITRE ATT&CK. Permite que as equipes de segurança criem matrizes personalizadas selecionando táticas e técnicas relevantes que se aplicam ao ambiente ou cenário de ameaça específico.

Esta tarefa fornecerá uma explicação sobre como criar uma camada e mapear as técnicas relevantes para o seu exercício de modelagem de ameaças. Aqui está uma breve visão geral das etapas e recursos que utilizaremos.

1. **Criação de uma Nova Camada**
    - Para começar, crie uma nova camada e escolha "Enterprise".
    
    ![[99 - Anexos/GDS Defence/attachments/9e38113c-58b4-4e4f-adb9-7573a0396df8/Untitled.png]]
    
    - Você pode ter observado que há três opções para criar uma nova camada. Essas camadas se referem às três matrizes MITRE ATT&CK, a saber:
        - **Enterprise:** A matriz Enterprise foca em ameaças e técnicas comumente usadas contra redes empresariais.
        - **Mobile:** A matriz Mobile concentra-se em ameaças e técnicas contra dispositivos móveis, como smartphones e tablets.
        - **ICS:** A matriz ICS foca em ameaças e técnicas contra sistemas de controle industrial, que controlam infraestruturas críticas, como usinas de energia, estações de tratamento de água e sistemas de transporte.
    
    Optamos pela Matriz Enterprise para abranger as técnicas típicas de atores de ameaças ao direcionar uma organização. Após criar uma nova camada, você terá esta visualização assim que a página da web for carregada.
    
    ![[99 - Anexos/GDS Defence/attachments/97d422c0-fe16-48dd-b927-ab3c4275b8b5/Untitled.png]]
    
2. **Pesquisa e Seleção de Técnicas**
    - O primeiro recurso importante que queremos utilizar nesta aplicação é a funcionalidade de pesquisa no painel de Controles de Seleção. Esta funcionalidade nos permite pesquisar e selecionar várias técnicas que desejamos destacar ou marcar.
        
        ![[99 - Anexos/GDS Defence/attachments/19b645b6-6215-4ba3-a9b2-fb6c952f67f3/Untitled.png]]
        
    - Para um exemplo rápido, pesquise por "APT41" e passe o mouse sobre a entrada na seção Grupos de Ameaças. Você pode observar que ele destacará todas as técnicas atribuídas a este grupo de ameaças. Ao clicar no botão de seleção, as técnicas destacadas serão escolhidas como grupo e podem ser anotadas com uma pontuação ou preenchimento de fundo, que será discutido nas instruções seguintes.
    
    ![[99 - Anexos/GDS Defence/attachments/5532dc2e-3bec-4b74-ae16-5c5cc839a57a/Untitled.png]]
    
    - Após selecionar o grupo de ameaças, você também pode observar que o botão de desseleção agora possui um valor numérico. Isso indica o número atual de técnicas escolhidas. Você pode pressionar este botão para remover todas as suas seleções atuais de técnicas.
    
    ![[99 - Anexos/GDS Defence/attachments/4dfb0dca-7931-47a1-a135-243ab470070a/Untitled.png]]
    
    - Por fim, você pode clicar com o botão direito em qualquer técnica se preferir fazer uma ação em uma única técnica (por exemplo, selecionar, adicionar à seleção, remover da seleção).
    
    ![[99 - Anexos/GDS Defence/attachments/c4342895-88b4-4d6e-816a-a0e27429ba46/Untitled.png]]
    
3. **Visualização, Classificação e Filtragem de Camadas**
    - Abordaremos o próximo conjunto de recursos no painel de Controles de Camadas. No entanto, nos concentraremos apenas nos seguintes:
        - **Recursos de exportação (download como JSON, Excel, SVG):** Isso permite que você descarregue as técnicas selecionadas, incluindo todas as anotações. Os dados exportados podem ser ingeridos novamente no ATT&CK Navigator para uso futuro.
        - **Filtros:** Permite filtrar técnicas com base em plataformas relevantes, como sistemas operacionais ou aplicativos. Por exemplo, a imagem abaixo mostra todas as técnicas atribuídas ao Office365.
        
        ![[99 - Anexos/GDS Defence/attachments/d3a005a2-e861-449f-afbf-16079676ac0a/Untitled.png]]
        
        - **Classificação:** Isso permite classificar as técnicas por sua organização alfabética ou escores numéricos. A imagem abaixo mostra que todas as técnicas são organizadas em ordem alfabética.
        
        ![[99 - Anexos/GDS Defence/attachments/24aee640-14ff-419e-8419-46bbd8cb5d6b/Untitled.png]]
        
        - **Expandir sub-técnicas:** Visualize todas as sub-técnicas subjacentes sob cada técnica, expandindo a visualização para todas as técnicas. Você terá uma visualização semelhante com a imagem abaixo depois de ter expandido as sub-técnicas.
        
        ![[99 - Anexos/GDS Defence/attachments/d83c9dda-9a60-4d20-be1f-960d087ae1ef/Untitled.png]]
        
4. **Anotação de Técnicas**
    - Agora, o último conjunto de recursos está no painel de Controles de Técnicas. Esses botões permitem que você faça anotações em técnicas selecionadas. Para uma rápida explicação, aqui estão os recursos mencionados no painel (da esquerda para a direita):
        
        ![[99 - Anexos/GDS Defence/attachments/f971be49-fcc3-4fc9-bd6c-56d2f4f8136b/Untitled.png]]
        
    - **Alternar estado:** Este recurso permite desativar as técnicas selecionadas, tornando sua visualização desbotada.
    
    ![[99 - Anexos/GDS Defence/attachments/c82dca22-a465-4b4c-9724-f79291fec730/Untitled.png]]
    
    - **Cor de fundo:** Isso permite que você mude a cor de fundo da técnica selecionada, para fins de destaque e agrupamento.
    
    ![[99 - Anexos/GDS Defence/attachments/39d3100e-9fc6-4e76-94d7-8e8fde5c8175/Untitled.png]]
    
    - **Pontuação:** Permite avaliar cada técnica ou conjunto de técnicas com base em critérios dependendo de suas necessidades, como o impacto de uma técnica.
    - **Comentário:** Permite adicionar notas e observações a uma técnica.
    - **Link:** Permite adicionar links externos, como referências adicionais relacionadas à técnica.
    - **Metadados:** Permite adicionar tags e rótulos personalizados a uma técnica específica.
    - **Limpar anotações em selecionados:** Remova todas as anotações nas técnicas selecionadas.
    
    A imagem abaixo é um exemplo de uso dos recursos de Pontuação, Comentário, Link e Metadados.
    
    ![[99 - Anexos/GDS Defence/attachments/02526648-e45c-497d-baf0-a4665ca69ac9/Untitled.png]]
    

**Utilizando o ATT&CK Navigator**

Para colocar os conceitos deste framework em prática, usemos o seguinte cenário abaixo.

Você recebeu a tarefa de utilizar o framework MITRE ATT&CK para o seu exercício de modelagem de ameaças. A organização com a qual você está trabalhando atualmente pertence à indústria de serviços financeiros. Dado isso, alguns grupos de ameaças conhecidos que visam essa indústria são:

- APT28 (Fancy Bear)
- APT29 (Cozy Bear)
- Carbanak
- FIN7 (Carbanak/Fancy Bear)
- Lazarus Group

Além disso, sua organização utiliza as seguintes tecnologias:

- Google Cloud Platform (GCP) para infraestrutura na nuvem
- Plataforma de banco online desenvolvida por desenvolvedores internos
- Um sistema de Gerenciamento de Relacionamento com o Cliente (CRM)

Por fim, os ativos críticos que você manipula com base nos seus stakeholders de negócios são os seguintes:

- Dados financeiros do cliente
- Registros de transações
- Informações pessoais identificáveis (PII)

Dado esse cenário, você pode usar o framework MITRE ATT&CK e o ATT&CK Navigator para mapear e entender as técnicas significativas atribuídas aos grupos de ameaças fornecidos e aquelas que afetam o GCP e aplicações da web.

![[99 - Anexos/GDS Defence/attachments/11610849-f011-433b-9975-f7c0dc1d43fe/Untitled.png]]

*Técnicas usadas por APT28*

![[99 - Anexos/GDS Defence/attachments/ef40964a-644a-4960-b391-43cab1cd9ff6/Untitled.png]]

*Técnicas relacionadas ao Google Cloud*

Assim que essas técnicas forem identificadas, você deve priorizar as potenciais vulnerabilidades que podem afetar os sistemas que manipulam seus ativos críticos (dados financeiros, registros de transações e PII). Algumas das técnicas que você pode considerar priorizar são as seguintes:

- **Explorar Aplicações com Acesso Público (T1190):** Proteger a aplicação de acesso público é crucial para evitar tentativas de acesso não autorizado.
- **Exploração para Escalonamento de Privilégios (T1068):** A prevenção de escalonamento de privilégios reduz as chances de obter dados críticos acessíveis apenas aos administradores.
- **Dados de Armazenamento em Nuvem (T1530):** Como a instância na nuvem contém dados críticos, salvaguardar a confidencialidade e integridade dos dados armazenados é crucial.
- **Negação de Serviço de Rede (T1498):** A técnica pode não visar diretamente os dados críticos dentro da instância na nuvem. Ainda assim, pode levar a interrupções de serviço e impactos potenciais na disponibilidade e acessibilidade dos dados.

Agora que identificamos essas técnicas, o próximo passo para o exercício de modelagem de ameaças é remediar e aplicar controles de segurança apropriados para reduzir a superfície de ataque potencial de nossa organização.

### Answer the questions below

How many MITRE ATT&CK techniques are attributed to APT33?

R: 31

Upon applying the IaaS platform filter, how many techniques are under the Discovery tactic?

R: 13

## DREAD Framework

**O que é o Framework DREAD?**

O Framework DREAD é um modelo de avaliação de riscos desenvolvido pela Microsoft para avaliar e priorizar ameaças e vulnerabilidades de segurança. Trata-se de um acrônimo que representa cinco categorias fundamentais:

- **Damage (Dano):** Avalia o potencial de danos causados pela exploração da vulnerabilidade. Isso inclui considerações sobre a extensão dos danos, impacto financeiro e reputacional.
- **Reproducibility (Reprodutibilidade):** Refere-se à facilidade com que uma ameaça pode ser reproduzida. Isso avalia se a exploração da vulnerabilidade é um incidente isolado ou se pode ser replicada facilmente.
- **Exploitability (Explorabilidade):** Mede a facilidade com que uma ameaça pode explorar a vulnerabilidade. Isso inclui considerações sobre a complexidade técnica e a especialização necessária para explorar com sucesso a falha de segurança.
- **Affected Users (Usuários Afetados):** Avalia o número de usuários afetados pela exploração da vulnerabilidade. Isso inclui tanto usuários internos quanto externos e pode impactar a gravidade percebida da ameaça.
- **Discoverability (Descoberta):** Refere-se à facilidade com que a vulnerabilidade pode ser descoberta por uma ameaça. Isso avalia se a falha é óbvia e facilmente identificada ou se requer habilidades e recursos mais avançados para ser detectada.

Ao empregar o Framework DREAD, as organizações podem realizar uma avaliação sistemática e abrangente das ameaças de segurança e das vulnerabilidades, auxiliando na identificação e mitigação eficaz de riscos.

| **DREAD** | **Definition** |
| --- | --- |
| **Damage** | The potential harm that could result from the successful exploitation of a 
vulnerability. This includes data loss, system downtime, or reputational damage. |
| **Reproducibility** | The ease with which an attacker can successfully recreate the exploitation of a 
vulnerability. A higher reproducibility score suggests that the 
vulnerability is straightforward to abuse, posing a greater risk. |
| **Exploitability** | The difficulty level involved in exploiting the vulnerability considering 
factors such as technical skills required, availability of tools or 
exploits, and the amount of time it would take to exploit the 
vulnerability successfully. |
| **Affected Users** | The number or portion of users impacted once the vulnerability has been exploited. |
| **Discoverability** | The ease with which an attacker can find and identify the vulnerability 
considering whether it is publicly known or how difficult it is to 
discover based on the exposure of the assets (publicly reachable or in a
 regulated environment). |

**Orientações do Framework DREAD**

Como mencionado anteriormente, o Framework DREAD é um modelo baseado em opiniões que depende fortemente da interpretação e avaliação de um analista. No entanto, a confiabilidade deste framework pode ser aprimorada seguindo algumas orientações:

- **Estabelecer um conjunto padronizado de diretrizes e definições para cada categoria DREAD:** Forneça uma compreensão consistente de como avaliar as vulnerabilidades. Isso pode ser apoiado ao fornecer exemplos e cenários para ilustrar como as pontuações devem ser atribuídas em diversas circunstâncias.
- **Incentivar a colaboração e a discussão entre várias equipes:** O feedback construtivo de diferentes membros auxilia na justificação das pontuações atribuídas, o que pode levar a uma avaliação mais precisa.
- **Utilizar o Framework DREAD em conjunto com outras metodologias de avaliação de riscos:** Faça revisões regulares e atualize os métodos e técnicas escolhidos para garantir que permaneçam relevantes e alinhados com as necessidades da organização.

Ao garantir que essas orientações sejam seguidas rigorosamente, as organizações podem reduzir a natureza subjetiva do framework, melhorando a precisão e confiabilidade de suas avaliações de risco.

**Análise Qualitativa Utilizando o Framework DREAD**

O Framework DREAD é tipicamente utilizado para Análise Qualitativa de Riscos, classificando cada categoria de um a dez com base em uma avaliação subjetiva e interpretação das perguntas acima. Além disso, a pontuação média de todos os critérios calculará a classificação geral de risco DREAD.

Para entender como a pontuação funciona, vamos colocar os conceitos em prática usando um cenário prático.

Uma empresa de software desenvolveu um novo site e precisa avaliar o risco associado a várias ameaças de segurança. Sua equipe criou um guia para pontuar cada componente do framework DREAD, conforme mostrado abaixo:

- **Dano (Damage):** Como isso seria ruim se ocorresse? (Escala de 1 a 10)
- **Reprodutibilidade (Reproducibility):** Quão fácil é reproduzir o ataque? (Escala de 1 a 10)
- **Explorabilidade (Exploitability):** Quanto trabalho é necessário para lançar o ataque? (Escala de 1 a 10)
- **Usuários Afetados (Affected Users):** Quantas pessoas serão impactadas? (Escala de 1 a 10)
- **Descoberta (Discoverability):** Quão fácil é descobrir a vulnerabilidade? (Escala de 1 a 10)

Os membros da equipe, ao avaliar uma ameaça específica, atribuem pontuações a cada categoria com base em sua percepção subjetiva. A média dessas pontuações oferece uma classificação geral de risco DREAD para a ameaça avaliada.

Essa abordagem qualitativa permite que a equipe obtenha uma visão geral do risco associado a cada ameaça de segurança, priorizando as áreas que precisam de mais atenção e mitigação.

| DREAD Score | 2.5 | 5 | 7.5 | 10 |
| --- | --- | --- | --- | --- |
| Damage | Minimal infrastructure information disclosure | Minimal information disclosure related to client data | Limited PII leak | Complete data leak |
| Reproducibility | Multiple attack vectors requiring technical expertise | Minor customisation for public exploits needed | Little prerequisite technical skills needed to run the exploit | Users with public exploits can successfully reproduce the exploit |
| Exploitability | Almost no public exploits are available and need customisation of scripts | Complicated exploit scripts available in the wild | Minimal technical skills are required to execute public exploits | Reliable Metasploit module exists |
| Affected Users | Almost none to a small subset | Around 10% of users | More than half of the user base | All users |
| Discoverability | The significant effort needed to discover the vulnerability chains for the exploit to work | Requires a manual way of verifying the vulnerability | Public scanning scripts not embedded in scanning tools exist | Almost all known scanning tools can find the vulnerability |

Given this guideline, we can assess some known vulnerabilities in the application. Below is an example of scoring provided for each 
vulnerability.

1. Unauthenticated Remote Code Execution (Score: 8)
    - Damage (D): **10**
    - Reproducibility (R): **7.5**
    - Exploitability (E): **10**
    - Affected Users (A): **10**
    - Discoverability (D): **2.5**
2. Insecure Direct Object References (IDOR) in User Profiles (Score: 6.5)
    - Damage (D): **2.5**
    - Reproducibility (R): **7.5**
    - Exploitability (E): **7.5**
    - Affected Users (A): **10**
    - Discoverability (D): **5**
3. Server Misconfiguration Leading to Information Disclosure (Score: 5)
    - Damage (D): **0**
    - Reproducibility (R): **10**
    - Exploitability (E): **10**
    - Affected Users (A): **0**
    - Discoverability (D): **5**

### Answer the questions below

What DREAD component assesses the potential harm from successfully exploiting a vulnerability?

R: Damage, “**Dano (Damage):** Como isso seria ruim se ocorresse?”

What DREAD component evaluates how others can easily find and identify the vulnerability?

R: Discoverability, “**Descoberta (Discoverability):** Quão fácil é descobrir a vulnerabilidade?”

Which DREAD component considers the number of impacted users when a vulnerability is exploited?

R: Affected Users, **Usuários Afetados (Affected Users): “**Quantas pessoas serão impactadas?”

## STRIDE Framework

**Orientações do Framework STRIDE**

O Framework STRIDE é uma metodologia de modelagem de ameaças também desenvolvida pela Microsoft, que ajuda a identificar e categorizar possíveis ameaças de segurança no desenvolvimento de software e no design de sistemas. O acrônimo STRIDE é baseado em seis categorias de ameaças, a saber:

- **Spoofing (Falsificação):** Acesso não autorizado ou personificação de um usuário ou sistema. (Política Violada: Autenticação)
- **Tampering (Violação):** Modificação ou manipulação não autorizada de dados ou código. (Política Violada: Integridade)
- **Repudiation (Repúdio):** Capacidade de negar ter agido, geralmente devido a auditoria ou registro insuficiente. (Política Violada: Não-Repúdio)
- **Information Disclosure (Divulgação de Informações):** Acesso não autorizado a informações sensíveis, como dados pessoais ou financeiros. (Política Violada: Confidencialidade)
- **Denial of Service (Negação de Serviço):** Disrupção da disponibilidade do sistema, impedindo que usuários legítimos o acessem. (Política Violada: Disponibilidade)
- **Elevation of Privilege (Elevação de Privilégio):** Elevação não autorizada de privilégios de acesso, permitindo que atores de ameaças realizem ações não intencionais. (Política Violada: Autorização)

Como pode ser visto, a tabela acima também fornece qual componente da tríade CIA é violado. O framework STRIDE é construído com base nesse conceito fundamental de segurança da informação.

Ao analisar sistematicamente essas seis categorias de ameaças, as organizações podem identificar e abordar proativamente possíveis vulnerabilidades em seus sistemas, aplicativos ou infraestrutura, aprimorando sua postura geral de segurança.

**Compreendendo o Framework STRIDE - Parte 2**

Para entender melhor o framework, vamos aprofundar em cada categoria e discutir alguns exemplos.

**Spoofing**

- Enviar um e-mail como outro usuário.
- Criar um site de phishing imitando um legítimo para coletar credenciais do usuário.

**Tampering**

- Atualizar a senha de outro usuário.
- Instalar backdoors em todo o sistema usando um acesso elevado.

**Repudiation**

- Negar transações não autorizadas de transferência de dinheiro, em que o sistema carece de auditoria.
- Negar o envio de uma mensagem ofensiva a outra pessoa, em que a pessoa não tem prova de recebimento.

**Information Disclosure**

- Acesso não autenticado a um banco de dados mal configurado que contém informações sensíveis do cliente.
- Acessar armazenamento em nuvem público que manipula documentos sensíveis.

**Denial of Service**

- Sobrecarregar um servidor web com muitas solicitações, sobrecarregando seus recursos e tornando-o indisponível para usuários legítimos.
- Implantar um ransomware que criptografa todos os dados do sistema, impedindo que outros sistemas acessem os recursos necessários do servidor comprometido.

**Elevation of Privilege**

- Criar um usuário comum, mas conseguir acessar o console do administrador.
- Obter privilégios de administrador local em uma máquina por meio do abuso de sistemas não corrigidos.

Esses exemplos ilustram vários cenários nos quais as categorias podem ocorrer, destacando a importância da implementação de medidas de segurança robustas para se proteger contra essas ameaças.

Uma representação típica dos resultados após usar o framework STRIDE é por meio de uma tabela de checklist, em que cada caso de uso é marcado com base no componente do STRIDE que o afeta. Além disso, alguns cenários podem abranger vários componentes do STRIDE.

| Cenário | Spoofing | Tampering | Repudiation | Information Disclosure | Denial of Service | Elevation of Privilege |
| --- | --- | --- | --- | --- | --- | --- |
| Enviar um e-mail forjado, onde o gateway de e-mail não possui configuração de segurança e registro. | ✔ |  | ✔ |  |  |  |
| Sobrecarregar um servidor web com muitas solicitações que não possuem capacidades de balanceamento de carga. |  |  |  |  | ✔ |  |
| Explorar uma vulnerabilidade de injeção SQL. | ✔ |  | ✔ |  |  |  |
| Acessar armazenamento em nuvem público (como AWS S3 ou Azure blob) que manipula dados do cliente. |  |  |  | ✔ |  |  |
| Explorar uma vulnerabilidade de escalonamento de privilégios local devido à falta de atualizações do sistema e modificar a configuração do sistema para um backdoor persistente. | ✔ |  |  | ✔ |  | ✔ |

**Modelagem de Ameaças com o Framework STRIDE**

Para implementar o framework STRIDE na modelagem de ameaças, é essencial integrar as seis categorias de ameaças em um processo sistemático que identifique, avalie e mitigue efetivamente os riscos de segurança. Aqui está uma abordagem de alto nível para incorporar o STRIDE nas metodologias de modelagem de ameaças que discutimos.

1. **Decomposição do Sistema**
    - Decomponha todos os sistemas em componentes, como aplicativos, redes e fluxos de dados. Compreenda a arquitetura, limites de confiança e superfícies de ataque potenciais.
2. **Aplicar Categorias do STRIDE**
    - Para cada componente, analise sua exposição às seis categorias de ameaças do STRIDE. Identifique ameaças e vulnerabilidades potenciais relacionadas a cada categoria.
3. **Avaliação de Ameaças**
    - Avalie o impacto e a probabilidade de cada ameaça identificada. Considere as consequências potenciais e a facilidade de exploração, priorizando ameaças com base em seu nível geral de risco.
4. **Desenvolver Contramedidas**
    - Projete e implemente controles de segurança para abordar as ameaças identificadas adaptadas a cada categoria do STRIDE. Por exemplo, para aprimorar a segurança de e-mails e mitigar ameaças de falsificação, implemente DMARC, DKIM e SPF, que são mecanismos de autenticação e validação de e-mails que ajudam a prevenir falsificação de e-mails, phishing e spam.
5. **Validação e Verificação**
    - Teste a eficácia das contramedidas implementadas para garantir que elas mitiguem efetivamente as ameaças identificadas. Se possível, realize testes de penetração, revisões de código ou auditorias de segurança.
6. **Melhoria Contínua**
    - Revise e atualize regularmente o modelo de ameaças à medida que o sistema evolui e novas ameaças surgem. Monitore a eficácia das contramedidas e atualize-as conforme necessário.

Seguindo essa abordagem, você pode incorporar efetivamente o framework STRIDE em seu processo de modelagem de ameaças, garantindo uma análise abrangente das ameaças potenciais de segurança.

**Aplicação do Framework STRIDE**

Para aplicar os conceitos discutidos nesta tarefa, vamos simular um cenário em que podemos usar o framework STRIDE.

**Ameaças ao Sistema de Processamento de Pagamentos - Cenário de Aplicação do Framework STRIDE**

*Nosso cenário envolve uma empresa de comércio eletrônico que está projetando um novo sistema de processamento de pagamentos. A tarefa é conduzir um exercício de modelagem de ameaças usando o framework STRIDE para garantir a segurança do sistema e minimizar o risco de comprometimento. Todos os ativos estão armazenados em uma infraestrutura de nuvem segura desenvolvida pelos arquitetos do sistema.*

Como líder dessa iniciativa, você trabalhará com diferentes equipes para criar um plano abrangente de modelagem de ameaças. O objetivo é identificar ameaças potenciais à segurança e proteger o sistema de processamento de pagamentos, garantindo a segurança das informações dos clientes.

Como guia, aqui estão os papéis e responsabilidades das equipes que participam da iniciativa:

**Equipe de Desenvolvimento**

- Responsável por construir sistemas e aplicativos usados pela organização.

**Equipe de Arquitetura de Sistemas**

- Responsável por projetar a arquitetura geral dos serviços em nuvem usados pela organização.

**Equipe de Segurança**

- Fornece expertise sobre ameaças, vulnerabilidades e estratégias de mitigação de riscos.

**Equipe de Stakeholders de Negócios**

- Fornece contribuições valiosas sobre ativos críticos e processos de negócios, garantindo alinhamento entre a iniciativa e os objetivos estratégicos da organização.

**Equipe de Infraestrutura de Rede**

- Gerencia a infraestrutura de rede da organização, incluindo servidores e sistemas críticos.

Para iniciar o trabalho, clique no botão verde "Visualizar Site" nesta tarefa para abrir o laboratório de site estático e começar a se preparar para o exercício de modelagem de ameaças, seguindo as instruções fornecidas.

### Answer the questions below

What foundational information security concept does the STRIDE framework build upon?

R: Cia Triad

What policy does Information Disclosure violate?

R: Confidentiality

Which STRIDE component involves unauthorised modification or manipulation of data?

R: Tampering, “Modificação ou manipulação não autorizada de dados ou código. (Política Violada: Integridade)”

Which STRIDE component refers to the disruption of the system's availability?

R: Denial of Service, “Disrupção da disponibilidade do sistema, impedindo que usuários legítimos o acessem. (Política Violada: Disponibilidade)”

Provide the flag for the simulated threat modelling exercise.

R: THM{m0d3ll1ng_w1th_STR1D3}, (tampering, information disclosure)>(information disclosure, denial of service)>(spoofing, repudiation)>(tampering, elevation of privileges)

## PASTA Framework

**Framework PASTA para Análise de Simulação de Ataque e Ameaça**

*O PASTA, ou Processo para Simulação de Ataque e Análise de Ameaças, é um framework estruturado de modelagem de ameaças centrado em riscos projetado para ajudar organizações a identificar e avaliar ameaças e vulnerabilidades de segurança em seus sistemas, aplicativos ou infraestrutura. O PASTA fornece um processo sistemático de sete etapas que permite às equipes de segurança entenderem melhor cenários potenciais de ataque, avaliar a probabilidade e o impacto das ameaças, e priorizar esforços de remediação de acordo.*

*Esse framework foi criado por Tony UcedaVélez e Marco Morana. Eles introduziram o framework PASTA em seu livro "Risk Centric Threat Modeling: Process for Attack Simulation and Threat Analysis", publicado em 2015.*

**Metodologia de Sete Etapas**

*Semelhante ao processo de alto nível discutido na tarefa anterior, o framework PASTA abrange uma série de etapas, desde a definição do escopo do exercício de modelagem de ameaças até a análise de riscos e impacto. Abaixo está uma visão geral da metodologia de sete etapas do framework PASTA.*

1. **Definir os Objetivos**
    - Estabelecer o escopo do exercício de modelagem de ameaças identificando sistemas, aplicativos ou redes a serem analisados, além de objetivos de segurança específicos e requisitos de conformidade a serem atendidos.
2. **Definir o Escopo Técnico**
    - Criar um inventário de ativos, como hardware, software e dados, e desenvolver uma compreensão clara da arquitetura do sistema, dependências e fluxos de dados.
3. **Decompor o Aplicativo**
    - Dividir o sistema em seus componentes, identificando pontos de entrada, limites de confiança e superfícies de ataque potenciais. Esta etapa também inclui o mapeamento de fluxos de dados e a compreensão de funções e privilégios do usuário no sistema.
4. **Analisar as Ameaças**
    - Identificar ameaças potenciais ao sistema considerando várias fontes de ameaças, como atacantes externos, ameaças internas e exposições acidentais. Frequentemente, isso envolve o uso de frameworks de classificação de ameaças ou bibliotecas de ataques padronizadas.
5. **Análise de Vulnerabilidades e Fraquezas**
    - Analisar o sistema em busca de vulnerabilidades existentes, como configurações incorretas, bugs de software ou sistemas não atualizados, que um atacante poderia explorar para alcançar seus objetivos. Ferramentas e técnicas de avaliação de vulnerabilidades, como análise de código estático e dinâmico ou testes de penetração, podem ser empregadas nesta etapa.
6. **Analisar os Ataques**
    - Simular cenários de ataque potenciais e avaliar a probabilidade e o impacto de cada ameaça. Esta etapa ajuda a determinar o nível de risco associado a cada ameaça identificada, permitindo que as equipes de segurança priorizem os riscos mais significativos.
7. **Análise de Risco e Impacto**
    - Desenvolver e implementar controles de segurança apropriados e contramedidas para abordar os riscos identificados, como atualização de software, aplicação de patches ou implementação de controles de acesso. As contramedidas escolhidas devem estar alinhadas com a tolerância ao risco e os objetivos de segurança da organização.

**Diretrizes para a Metodologia PASTA**

*Para implementar efetivamente o framework PASTA e otimizar seus benefícios, você pode seguir diretrizes práticas para cada etapa da metodologia.*

**Definir os Objetivos**

- Estabelecer objetivos claros e realistas de segurança para o exercício de modelagem de ameaças.
- Identificar requisitos de conformidade relevantes e padrões de segurança específicos da indústria.

**Definir o Escopo Técnico**

- Identificar todos os ativos críticos, como sistemas e aplicativos, que manipulam dados sensíveis de propriedade da organização.
- Desenvolver uma compreensão completa da arquitetura do sistema, incluindo fluxos de dados e dependências.

**Decompor o Aplicativo**

- Dividir o sistema em componentes ou módulos gerenciáveis.
- Identificar e documentar possíveis pontos de entrada de cada componente, limites de confiança, superfícies de ataque, fluxos de dados e fluxos de usuários.

**Analisar as Ameaças**

- Pesquisar e listar ameaças potenciais de várias fontes, como atacantes externos, ameaças internas e exposições acidentais.
- Alavancar feeds de inteligência de ameaças e melhores práticas do setor para se manter atualizado sobre ameaças emergentes.

**Análise de Vulnerabilidades e Fraquezas**

- Usar uma combinação de ferramentas e técnicas, como análise de código estático e dinâmico, varredura de vulnerabilidades e testes de penetração, para identificar fraquezas potenciais no sistema.
- Acompanhar vulnerabilidades conhecidas e garantir que sejam abordadas prontamente.

**Analisar os Ataques**

- Desenvolver cenários de ataque realistas e simulá-los para avaliar suas consequências potenciais.
- Criar um plano de cenários por meio de Árvores de Ataque e garantir que todos os casos de uso sejam abordados e alinhados com o objetivo do exercício.

**Análise de Risco e Impacto**

- Avaliar a probabilidade e o impacto de cada ameaça identificada e priorizar os riscos com base em sua gravidade global.
- Determinar as contramedidas mais eficazes e eficientes em termos de custos para os riscos identificados, considerando a tolerância ao risco e os objetivos de segurança da organização.

*Essas diretrizes fornecem uma base para usar efetivamente a metodologia de sete etapas do framework PASTA. No entanto, adaptar e personalizar a abordagem de acordo com as necessidades e requisitos únicos da sua organização é crucial.*

**Benefícios do Uso do Framework PASTA**

*Esse framework, centrado em riscos, oferece inúmeros benefícios para organizações que buscam aprimorar sua postura de segurança por meio da modelagem de ameaças.*

- *O framework é adaptável a objetivos exclusivos e ajuda as organizações a se alinharem com requisitos de conformidade, identificando e abordando sistematicamente os riscos de segurança e garantindo a implementação adequada de controles de segurança.*
- *Assim como outros frameworks, o PASTA promove a colaboração entre partes interessadas, como desenvolvedores, arquitetos e profissionais de segurança, promovendo uma compreensão compartilhada dos riscos de segurança e facilitando a comunicação em toda a organização.*
- *Além disso, a metodologia PASTA ajuda as organizações a atender aos requisitos de conformidade, identificando e abordando sistematicamente os riscos de segurança e garantindo que controles de segurança apropriados estejam em vigor.*
- *Por fim, a principal razão para usar o PASTA é seu processo abrangente e sistemático, garantindo uma análise completa de todo o cenário de riscos. As organizações podem abordar proativamente os riscos de segurança empregando o PASTA, adaptando a metodologia de sete etapas às suas necessidades exclusivas e mantendo uma sólida postura de segurança.*

**Aplicação do Framework PASTA**

*Para aplicar os conceitos discutidos nesta tarefa, vamos simular um cenário no qual podemos usar o framework PASTA.*

**Cenário:***Sua organização é conhecida por sua plataforma de banco online, atendendo a muitos usuários em toda a região da Ásia-Pacífico. Para garantir sua resiliência a ameaças potenciais, você recebeu a tarefa de conduzir um exercício de modelagem de ameaças usando o framework PASTA.*

*Como líder dessa iniciativa, você trabalhará com diferentes equipes para criar um plano abrangente de modelagem de ameaças. Juntos, vocês visam identificar possíveis ameaças à segurança e proteger sua plataforma de banco online, garantindo a segurança das informações de seus clientes.*

*Como guia, aqui estão os papéis e responsabilidades das equipes que participam da iniciativa:*

**Equipes e Responsabilidades:**

- **Equipe de Desenvolvimento**
    - Responsável por construir sistemas e aplicativos usados pela organização.
- **Equipe de Arquitetura de Sistemas**
    - Responsável por projetar a arquitetura geral dos serviços em nuvem usados pela organização.
- **Equipe de Segurança**
    - Fornece expertise sobre ameaças, vulnerabilidades e estratégias de mitigação de riscos.
- **Equipe de Stakeholders de Negócios**
    - Fornece contribuições valiosas sobre ativos críticos e processos de negócios, e garante alinhamento entre a iniciativa e os objetivos estratégicos da organização.

*Você deve seguir o processo de sete etapas do PASTA ao escolher a quem se aproximar para obter as informações necessárias para este exercício de modelagem de ameaças.*

*Para começar, clique no botão verde "Visualizar Site" nesta tarefa para abrir o laboratório de site estático e começar a se preparar para o exercício de modelagem de ameaças, seguindo as instruções fornecidas.*

### Answer the questions below

In which step of the framework do you break down the system into its components?

R: Decompose the Application, “Dividir o sistema em componentes ou módulos gerenciáveis.”

During which step of the PASTA framework do you simulate potential attack scenarios?

R: Analyse the Attacks, “Desenvolver cenários de ataque realistas e simulá-los para avaliar suas consequências potenciais.”

In which step of the PASTA framework do you create an inventory of assets?

R: Define the Technical Scope, “Criar um inventário de ativos, como hardware, software e dados, e desenvolver uma compreensão clara da arquitetura do sistema, dependências e fluxos de dados.”
Provide the flag for the simulated threat modelling exercise.

R: THM{c00k1ng_thr34ts_w_P4ST4}, (Strategic Planning)>(Strategic Architecture)>(Software Development)>(Information Security)>(Strategic Planning)>(2,2,1,2,1,1,3)

## Conclusion

**Resumo das Aplicações de Casos de Uso de Cada Framework de Modelagem de Ameaças**

1. **MITRE ATT&CK**
    - *Aplicações de Casos de Uso:*
        - Ao contrário do DREAD e do STRIDE, que se concentram mais em riscos e vulnerabilidades potenciais, o ATT&CK fornece uma abordagem prática e prática mapeando as táticas do adversário.
        - Avaliar a eficácia dos controles existentes contra técnicas de ataque conhecidas usadas por atores de ameaças.
2. **DREAD**
    - *Aplicações de Casos de Uso:*
        - DREAD oferece uma abordagem mais numérica e calculada para análise de ameaças do que o STRIDE ou o MITRE ATT&CK, sendo excelente para priorizar ameaças de forma clara.
        - Avaliar qualitativamente os riscos potenciais associados a ameaças específicas.
        - Priorizar a mitigação de riscos com base na pontuação coletiva produzida por cada componente do DREAD.
3. **STRIDE**
    - *Aplicações de Casos de Uso:*
        - Enquanto outros frameworks como o MITRE ATT&CK se concentram em táticas de adversários do mundo real, o STRIDE se destaca em sua estrutura e metodologia, permitindo uma revisão sistemática de ameaças específicas para sistemas de software.
        - Analisar e categorizar ameaças em sistemas de software.
        - Identificar vulnerabilidades potenciais em componentes do sistema com base nas seis categorias de ameaças do STRIDE.
        - Implementar controles de segurança apropriados para mitigar tipos específicos de ameaças.
4. **PASTA**
    - *Aplicações de Casos de Uso:*
        - Excelente para alinhar a modelagem de ameaças com objetivos de negócios. Ao contrário de outros frameworks, o PASTA integra contexto de negócios, tornando-o uma escolha mais holística e adaptável para organizações.
        - Conduzir exercícios de modelagem de ameaças centrados em riscos alinhados com objetivos de negócios.
        - Priorizar ameaças com base em seu impacto potencial e nível de risco para a organização.
        - Construir uma metodologia flexível que pode ser adaptada a diferentes contextos organizacionais.

**Em geral, todos esses frameworks auxiliam significativamente na redução de riscos em organizações por:**

- Aumentar a conscientização sobre ameaças e identificar vulnerabilidades.
- Priorizar esforços de mitigação de riscos e otimizar controles de segurança.
- Melhorar continuamente e se adaptar às ameaças em evolução.

*Os quatro frameworks têm pontos fortes e aplicações únicas na modelagem de ameaças. Alavancar esses frameworks em cenários do mundo real pode melhorar significativamente a capacidade de uma organização de identificar e mitigar riscos, reduzindo assim o cenário geral de riscos e aprimorando a resiliência contra ameaças potenciais.*

![[99 - Anexos/GDS Defence/attachments/c84ec768-e012-4d7d-80a6-b212f6e19e72/Untitled.png]]
