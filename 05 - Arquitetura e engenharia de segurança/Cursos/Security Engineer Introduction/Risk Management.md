---
tipo: curso
notion_id: 1c3b843c69aa81a199c3d2c7efbf5a4d
fonte_url: https://app.notion.com/p/1c3b843c69aa81a199c3d2c7efbf5a4d
titulo_original: Risk Management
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
- tema/risco-e-governanca
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Security Engineer Introduction/Threats and Risks/Risk Management 1c3b843c69aa81a199c3d2c7efbf5a4d.md
cobertura_conteudo: completa
responsavel: gds_area_05
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica e cotejar a unidade com a fonte original, atualizando versões de ferramentas, frameworks ou normas quando aplicável.
areas_de_origem:
- 22 - Governança, riscos e conformidade
papel_estudo: aula
curso: Security Engineer Introduction
modulo: Aulas e materiais
areas_relacionadas:
- area/governanca-riscos-e-conformidade
---
# Risk Management

[[05 - Arquitetura e engenharia de segurança/Cursos/Security Engineer Introduction/00 - Curso - Security Engineer Introduction#Aulas e materiais|Security Engineer Introduction]]  ·  [[22 - Governança, riscos e conformidade/Mapa - Governança, riscos e conformidade|Governança, riscos e conformidade]]

![[99 - Anexos/GDS Defence/attachments/7297ad84-6a4f-44fc-a44e-a78ee26c4ff6/Untitled.png]]

## Introduction

**Resumo sobre Risco e Resposta ao Risco no Contexto de um Exemplo do Cotidiano**

Imagine que você acabou de terminar seu trabalho, preparou uma xícara de café quente e decidiu concluir uma nova sala em sua plataforma favorita de treinamento em segurança cibernética. Agora, você deseja desfrutar do seu café enquanto conclui as tarefas da sala; no entanto, você faz uma pausa momentânea e pensa, "E se o café derramar na sua mesa e atingir o teclado?" Você pode considerar uma das seguintes opções:

1. **Apreciar o café antes de concluir algumas tarefas adicionais.** Dessa forma, você garante que não há chance de o café entrar no seu teclado.
2. **Tomar seu café enquanto realiza novas tarefas.** Não importa o quão pequeno, há uma chance de que sua caneca de café possa derramar e seu teclado precise de manutenção (ou substituição).
3. **Decidir que não consegue trabalhar sem café, então visitar uma loja de informática nas proximidades e comprar um protetor de teclado ou até mesmo um teclado resistente a derramamentos.** Dessa forma, qualquer derramamento de café não causará nenhum dano.

Todas as atividades envolvem algum nível de risco. Em termos leigos, o risco é a possibilidade de que algo indesejado ou prejudicial possa acontecer devido a uma ação ou evento. As respostas a riscos podem ser consideradas da seguinte maneira:

- Se decidir não trazer café para perto da sua mesa, isso seria **evitação de risco**.
- Beber café enquanto trabalha, com pleno conhecimento do risco, se enquadra na **aceitação de risco**.
- Finalmente, atualizar seu teclado seria uma forma de **redução de risco**.

Respostas a riscos serão exploradas e discutidas em detalhes em uma seção posterior; no entanto, espera-se que esse exemplo da vida cotidiana desperte seu interesse em aprender mais sobre gerenciamento de riscos formalmente.

**Objetivos de Aprendizagem da Sala:**

Ao final desta sala, você terá aprendido sobre:

- Vulnerabilidade, Ameaça e Risco.
- Gerenciamento de Riscos em Sistemas de Informação.
- Processo de Gerenciamento de Riscos: Enquadrar, Avaliar, Responder e Monitorar.
- Como decidir como responder a um risco.

### Answer the questions below

You have registered to attend a local workshop about offensive cyber security tools. The workshop requires the attendees to bring their own laptops. This workshop is critical for you, and you want to get the most out of it. Your laptop is good and reliable; however, as with any electronic device, there is always a chance, no matter how minuscule, that something might go wrong and it would fail.

You decide to carry an extra laptop; if your main laptop fails, the second laptop will be ready. What would you call this response to risk?

R:

You think your laptop has never failed before, and the chances of failing now are too slim. You decide not to take any extra actions. What do you call this response to risk?

R:

## Basic Terminology

**Resumo sobre Termos e Conceitos Essenciais em Gerenciamento de Riscos**

Antes de começar, é essencial definir os termos principais para evitar ambiguidade ou confusão. Para estudar o gerenciamento de riscos, é necessário garantir uma compreensão adequada dos seguintes termos:

1. **Ameaça (Threat):** um evento intencional ou acidental que pode comprometer a segurança de um sistema de informação. Exemplos incluem hacking, ataques de phishing, erro humano e desastres naturais.
2. **Vulnerabilidade (Vulnerability):** uma fraqueza de software, hardware ou rede que cibercriminosos podem explorar para obter acesso não autorizado ou comprometer um sistema.
3. **Ativo (Asset):** um recurso valioso ou componente (tangível ou intangível) no qual uma organização depende para alcançar seus objetivos.
4. **Risco (Risk):** a probabilidade de uma fonte de ameaça explorar uma vulnerabilidade existente e resultar em efeitos adversos nos negócios.
5. **Gerenciamento de Riscos (RM):** o processo de identificar, avaliar e mitigar riscos para manter níveis aceitáveis.

**Ameaça:**

- Uma potencial ameaça ou perigo para um indivíduo, organização ou sistema.
- Categorizadas em humanas, técnicas ou naturais.
- Ameaças humanas incluem terrorismo, guerra, ataques cibernéticos, entre outros.
- Ameaças técnicas surgem de falhas tecnológicas como falta de energia, falhas de software ou hardware.
- Ameaças naturais resultam de eventos naturais como terremotos ou inundações.

**Vulnerabilidade:**

- Uma fraqueza no sistema ou software explorada por uma ameaça para causar danos.
- Pode surgir de bugs de software, configurações incorretas ou segurança desatualizada.

**Ativo:**

- Um recurso econômico controlado por uma pessoa, empresa ou governo.
- Em sistemas de informação, refere-se a recursos valiosos necessários para operar a organização.

**Risco:**

- A probabilidade de uma fonte de ameaça explorar uma vulnerabilidade e causar efeitos adversos nos negócios.
- Resulta da interseção entre ameaça, vulnerabilidade e ativo.

**Gerenciamento de Riscos:**

- Processo de identificar, avaliar e responder a riscos associados a uma situação ou atividade.
- Envolve monitoramento contínuo da eficácia das soluções implementadas.

**Gerenciamento de Riscos em Sistemas de Informação:**

- Sistema de políticas, procedimentos e práticas para proteger o sistema de computadores de uma empresa contra diversas ameaças.
- Inclui identificação, avaliação e monitoramento de ameaças e alocar recursos para responder a potenciais ameaças.

O gerenciamento de riscos é uma parte crucial da segurança da informação, abordando incertezas e garantindo a confidencialidade, integridade e disponibilidade dos ativos digitais de uma organização.

### Answer the questions below

What do you call the potential for a loss or an incident that may harm the confidentiality, integrity or availability of an organisation’s information assets?

R:

What do you call a weakness an attacker could exploit to gain unauthorised access to a system or data?

R:

What do you consider a business laptop?

R:

Ransomware has become a lucrative business. From the perspective of legal business, how do you classify ransomware groups?

R:

## Risk Assessment Methodologies

**Resumo sobre Metodologias de Avaliação de Riscos e Processo de Gerenciamento com base no NIST SP 800-30**

Existem várias metodologias para a avaliação de riscos, e algumas delas incluem:

1. **NIST SP 800-30:**
    - Metodologia desenvolvida pelo National Institute of Standards and Technology (NIST).
    - Envolve a identificação e avaliação de riscos, determinação da probabilidade e impacto de cada risco, e desenvolvimento de um plano de resposta a riscos.
2. **Facilitated Risk Analysis Process (FRAP):**
    - Metodologia de avaliação de riscos que envolve um grupo de partes interessadas trabalhando juntas para identificar e avaliar riscos.
    - Abordagem colaborativa e inclusiva para a análise de riscos.
3. **Operationally Critical Threat, Asset, and Vulnerability Evaluation (OCTAVE):**
    - Metodologia de avaliação de riscos que se concentra na identificação e priorização de ativos com base em sua importância para a missão da organização.
    - Avaliação de ameaças e vulnerabilidades que podem impactar esses ativos.
4. **Failure Modes and Effect Analysis (FMEA):**
    - Metodologia de avaliação de riscos comumente usada em engenharia e manufatura.
    - Envolve a identificação de modos potenciais de falha para um sistema ou processo e a análise dos possíveis efeitos dessas falhas e da probabilidade de sua ocorrência.
    
    ![[99 - Anexos/GDS Defence/attachments/09d8d224-e58d-403a-9155-d37409f8375f/Untitled.png]]
    

Com base no NIST SP 800-30, o processo de gerenciamento de riscos envolve quatro etapas:

1. **Frame risk (Enquadrar o Risco):**
    - Estabelecer o contexto no qual todas as atividades de risco ocorrem.
2. **Assess risk (Avaliar o Risco):**
    - Identificar, analisar e avaliar os riscos potenciais, considerando sua probabilidade e impacto.
    - Essencial para decidir sobre uma resposta apropriada posteriormente.
3. **Respond to risk (Responder ao Risco):**
    - Tomar as medidas necessárias para mitigar a probabilidade ou impacto do risco.
    - A resposta depende de vários fatores.
4. **Monitor risk (Monitorar o Risco):**
    - Continuar rastreando e avaliando a eficácia das respostas aos riscos.
    - Identificar novos riscos e garantir que as atividades de gerenciamento de riscos sejam eficazes.
    - Monitoramento é um processo contínuo, pois muitos critérios podem mudar ao longo do tempo.

O processo de gerenciamento de riscos é crucial para garantir que as organizações identifiquem, avaliem e respondam adequadamente aos riscos, protegendo assim seus ativos e alcançando seus objetivos de maneira eficaz.

### Answer the questions below

What is the name of the risk assessment methodology developed by NIST?

R:

## Frame Risk

**Resumo sobre Início do Gerenciamento de Riscos: Enquadrar o Risco**

O gerenciamento de riscos começa com o estabelecimento de um contexto de risco, ou seja, enquadrar o risco. O propósito do enquadramento do risco é desenvolver uma estratégia de gerenciamento de risco.

Organizações devem definir um enquadramento de risco para estabelecer as bases para o gerenciamento de riscos e fornecer limites para as decisões baseadas em risco. Para criar um enquadramento de risco razoável, as organizações devem identificar o seguinte:

1. **Assunções de Risco:**
    - Quais são as suposições sobre ameaças e vulnerabilidades?
    - Qual é a probabilidade de ocorrência?
    - Qual seria o impacto e as consequências?
2. **Restrições de Risco:**
    - Quais são as restrições na avaliação, resposta e monitoramento de riscos?
3. **Tolerância a Riscos:**
    - Quais são os níveis aceitáveis de risco?
    - Qual é o grau aceitável de incerteza de risco?
4. **Prioridades e Compromissos:**
    - Quais são as funções de negócios de alta prioridade?
    - Quais são os compromissos entre os diferentes tipos de riscos enfrentados?

**Exemplo de Cenário:**

Considere o caso em que você faz parte da equipe de gerenciamento de riscos de uma empresa de contabilidade. Vamos revisitar as questões mencionadas acima, focando em um único risco: roubo de dados.

1. **Assunções de Risco:**
    - O fato de a empresa lidar com os dados contábeis de seus clientes aumenta o risco de ser alvo de adversários que tentariam lucrar com o roubo desses dados.
    - A menos que medidas adequadas sejam tomadas, a probabilidade de sucesso é relativamente alta, e o impacto seria desastroso para a imagem da empresa.
2. **Restrições de Risco:**
    - As principais restrições são esperadas estar relacionadas ao orçamento.
    - Proteger os dados requer melhorias na segurança física e cibernética, envolvendo treinamento em segurança cibernética e contratação de novo pessoal.
3. **Tolerância a Riscos:**
    - Considerando o tipo de negócio, o risco de roubo de dados não pode ser tolerado.
    - Tolerar o roubo de dados levaria ao encerramento completo das operações da empresa.
4. **Prioridades e Compromissos:**
    - A prioridade é manter uma imagem confiável de uma empresa que pode conduzir seus negócios com confidencialidade e integridade.

## Assess Risk

**Resumo sobre Avaliação de Riscos: Analisar Riscos**

A avaliação de riscos é a segunda parte do gerenciamento de riscos, que envolve examinar os riscos dentro do enquadramento de riscos da organização.

O objetivo da avaliação de riscos é determinar o seguinte:

1. **Ameaças:**
    - Quais são as ameaças que você precisa considerar?
2. **Vulnerabilidades:**
    - Quais são as vulnerabilidades com as quais você precisa lidar?
3. **Impacto:**
    - Qual seria o impacto se uma ameaça explorasse uma vulnerabilidade?
4. **Probabilidade:**
    - Qual é a probabilidade dessa vulnerabilidade ser explorada?

**Ameaças:**

Existem vários tipos de riscos porque as ameaças variam de seres humanos a causas naturais. Vamos considerar dois exemplos:

**Exemplo 1: Ameaça Natural - Tsunami**

- **Ameaça:** Tsunami
- **Vulnerabilidade:** O escritório está próximo à costa
- **Impacto:** Destruição de equipamentos de escritório
- **Probabilidade:** Negligenciável

**Exemplo 2: Ameaça Cibernética - Grupos de Ransomware**

- **Ameaça:** Grupos de Ransomware
- **Vulnerabilidade:** Os dados são armazenados em sistemas de computadores
- **Impacto:** Interrupção do trabalho de professores e funcionários (até que os dados sejam recuperados do backup)
- **Probabilidade:** Alta

Em ambos os exemplos, identificamos ameaças específicas, avaliamos as vulnerabilidades associadas, consideramos o potencial impacto e avaliamos a probabilidade de exploração dessas vulnerabilidades. Essa análise ajuda a orientar a resposta adequada aos riscos identificados.

## Risk Analysis

**Resumo sobre Análise de Risco: Abordagens Qualitativa e Quantitativa**

Existem duas abordagens quando se trata de análise de risco:

1. **Análise de Risco Qualitativa:**
    - Descrição com adjetivos qualitativos, como alto, médio e baixo, ou cores simbólicas, como vermelho, amarelo e verde.
    - Avalia a probabilidade de um risco ocorrer e o impacto do risco, se realizado.
2. **Análise de Risco Quantitativa:**
    - Atribuição de valores monetários como base para tomada de decisões.

**Análise de Risco Qualitativa:**

- Usa adjetivos qualitativos para descrever a probabilidade e o impacto de um risco.
- A resposta ao risco é determinada com base na probabilidade e no impacto.

*Exemplo Numérico:*

- Tabela com impacto (eixo horizontal) e probabilidade (eixo vertical).

![[99 - Anexos/GDS Defence/attachments/a6f8c499-c4b9-4aa6-948b-d0ba71b8a4e2/Untitled.png]]

**Análise de Risco Quantitativa:**

- **Perda Única Esperada (SLE):**
    - SLE = AssetValue × EF
    - Onde:
        - SLE é a perda devido à realização de uma ameaça representada como um valor monetário.
        - Asset Value é a valoração monetária de um ativo.
        - Exposure Factor (EF) é a porcentagem de perda que uma ameaça realizada pode causar a um ativo.
- **Exemplo Numérico SLE:**
    - Asset Value = $10.000; EF = 90%.
    - SLE = $10,000 × 90% = $9,000.
- **Perda Anual Esperada (ALE):**
    - ALE = SLE × ARO
    - Onde:
        - ALE é a perda que a empresa espera perder por ano devido à ameaça.
        - ARO é a taxa anual de ocorrência esperada, ou seja, a frequência por ano.
- **Exemplo Numérico ALE:**
    - SLE já calculado como $9.000.
    - ARO estimada como 0,5 (uma vez a cada dois anos).
    - ALE = $9,000 × 0.5 = $4,500.

Essas análises ajudam a decidir se é justificado investir em controles ou salvaguardas específicos com base nas perdas esperadas.

### Answer the questions below

Click on View Site. Decide whether each of the suggested safeguards (controls) is justified. Follow the instructions to retrieve the flag.

R:

## Respond to Risk

**Resumo sobre Respostas ao Risco e Análise Quantitativa**

O terceiro componente da gestão de riscos se concentra em como as organizações respondem aos riscos identificados por meio da avaliação de riscos. Aqui estão as possíveis respostas aos riscos:

1. **Evitar Risco:**
    - Eliminação da atividade que leva ao risco.
    - Exemplo: Um banco proíbe o acesso à Internet em computadores de funcionários para proteger contra ameaças online.
2. **Transferir Risco:**
    - Compra de seguro para lidar com riscos elevados.
    - Exemplo: Uma editora adquire seguro contra incêndios.
3. **Mitigar Risco:**
    - Investimento em contramedidas para reduzir o risco a um nível aceitável.
    - Exemplo: Instalar antivírus em todos os computadores para se proteger contra vírus de ransomware.
4. **Aceitar Risco:**
    - Aceitação consciente do risco, após análise de impacto e contramedidas.
    - Ressalta que "Ignorar Risco" não é uma opção válida; aceitar o risco não significa ignorá-lo.

**Análise Quantitativa:**

A análise quantitativa de riscos ajuda a decidir se um controle específico é justificado do ponto de vista dos negócios. A implementação de uma salvaguarda só faz sentido se seus benefícios superarem seus custos.

*Exemplo Numérico para Análise Quantitativa:*

- **Perda Única Esperada (SLE) antes da Salvaguarda:**
    - $9000 (baseado na ameaça de ransomware).
- **Perda Anual Esperada (ALE) antes da Salvaguarda:**
    - $4,500 (considerando a taxa anual de ocorrência de 0,5).
- **Calculando ALE após a Salvaguarda:**
    - $9,000 (SLE após a salvaguarda) × 0,02 (ARO após a salvaguarda) = $180.
- **Calculando o Valor da Salvaguarda:**
    - $4,500 (ALE antes da salvaguarda) - $180 (ALE após a salvaguarda) - $120 (custo anual da salvaguarda) = $4,200.

Concluímos que o valor da salvaguarda é positivo, justificando sua implementação do ponto de vista de análise de riscos, pois proporciona um benefício de $4,200 para a organização. Se o valor da salvaguarda fosse negativo, não seria justificado do ponto de vista de negócios.

### Answer the questions below

Click on View Site. Decide whether each of the suggested safeguards (controls) is justified. Follow the instructions to retrieve the flag.

R:

## Monitor Risk

**Resumo sobre Monitoramento de Riscos**

Após avaliar os riscos e implementar medidas adequadas, o próximo passo é continuar monitorando os riscos. Existem várias razões para continuar monitorando os riscos, mesmo após a implementação de respostas apropriadas. Estas incluem:

1. **Identificação de Novos Riscos:**
    - O monitoramento contínuo ajuda a identificar e adicionar novos riscos que possam surgir ao longo do tempo.
2. **Eliminação de Riscos Irrelevantes:**
    - Riscos que já não são relevantes para a organização podem ser eliminados, economizando recursos.
3. **Avaliação de Respostas a Riscos Existentes:**
    - É essencial avaliar se as respostas implementadas para riscos existentes estão sendo eficazes.

Para o monitoramento de riscos, é necessário focar nas seguintes áreas:

**1. Monitoramento de Eficácia:**

- Após a resposta a um risco, é importante monitorar continuamente a eficácia da medida. Uma solução que é eficaz agora pode se tornar ineficaz no futuro. Por exemplo, o monitoramento da eficácia de requisitos de complexidade de senha pode revelar se os funcionários estão recorrendo a práticas inseguras, como anotar senhas complexas em notas adesivas.

**2. Monitoramento de Mudanças:**

- O monitoramento de mudanças é vital, pois mudanças nos negócios ou nos sistemas de informação podem introduzir novos riscos. Mudanças nos negócios, como a abertura de novas filiais ou a aquisição de outras empresas, podem introduzir novos riscos. Da mesma forma, mudanças nos sistemas de informação, como a adição de novos equipamentos ou a migração para novos sistemas, podem trazer riscos desconhecidos.

**3. Monitoramento de Conformidade:**

- As mudanças em leis, requisitos regulatórios e políticas organizacionais precisam ser monitoradas. O não cumprimento dessas mudanças pode resultar em multas ou ações legais. Além disso, é crucial monitorar os resultados de auditorias para garantir que as descobertas sejam abordadas, evitando consequências negativas.

Em resumo, o monitoramento contínuo de riscos é essencial para garantir que as medidas de resposta permaneçam eficazes e para lidar proativamente com novos riscos ou mudanças no ambiente operacional.

### Answer the questions below

You want to confirm whether the new policy enforcing laptop disk encryption is helping mitigate data breach risk. What is it that you are monitoring in this case?

R:

You are keeping an eye on new regulations and laws. What is it that you are monitoring?

R:

## Supply Chain Risk Management

**Resumo sobre Riscos na Cadeia de Suprimentos em Sistemas de Informação**

Uma cadeia de suprimentos é uma sequência de fornecedores que leva à entrega de um produto. Nos sistemas de informação, o produto pode ser hardware, software ou serviço. Os riscos associados a uma cadeia de suprimentos incluem:

1. **Risco Associado a Hardware:**
    - Ameaças podem adicionar um Trojan de hardware a um dispositivo eletrônico, especialmente se o alvo for de grande importância. Assim como nos Trojans de software, o objetivo é fornecer funcionalidade não autorizada.
2. **Risco Associado a Software:**
    - Trojans de software podem ser adicionados ao software se o atacante tiver acesso a ele. No pior cenário, o atacante pode ter sucesso em adicionar o Trojan diretamente ao código-fonte.
3. **Risco Associado a Serviços:**
    - Os riscos podem variar desde períodos de inatividade até violações de dados. Uma empresa deve garantir que o provedor de serviços tenha um bom programa de segurança antes de usar seu serviço.

**Exemplo de Cenário: Contabilidade**

Considere o caso de uma empresa de contabilidade que oferece serviços como revisão de demonstrações financeiras, auditorias e declarações de impostos. Para realizar esses serviços, eles precisam de suprimentos como computadores, software de contabilidade e impressoras. Eles também precisam de uma forma de se comunicar com seus clientes, como e-mail.

- **Fornecedores:**
    - **Computadores:** Comprados de uma loja local que oferece manutenção.
    - **Software de Contabilidade:** Adquirido de uma empresa especializada em desenvolvimento de software contábil.
    - **Serviço de E-mail:** Fornecido por um dos principais provedores de Internet.

Embora a empresa de contabilidade possa implementar medidas de segurança, os riscos podem surgir de um dos fornecedores. Por exemplo, um ator ameaçador pode instalar código malicioso no software de contabilidade, ou o provedor de e-mail pode ter seus servidores comprometidos, expondo todas as comunicações confidenciais. O entendimento desses riscos é crucial para garantir a segurança de toda a cadeia de suprimentos de informações.

## Putting it Together

### Answer the questions below

Click on View Site and follow the instructions to retrieve the flag. Remember that your decision should be based on the value of the safeguard to the organisation, which is calculated as follows:

*ValueofSafeguard* = *ALEbeforeSafeguard* − *ALEafterSafeguard* − *AnnualCostSafeguard*

R:

![[99 - Anexos/GDS Defence/attachments/c84ec768-e012-4d7d-80a6-b212f6e19e72/Untitled.png]]
