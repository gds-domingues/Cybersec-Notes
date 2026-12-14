---
tipo: curso
notion_id: 1c3b843c69aa814f9d2cedf8a8af3d40
fonte_url: https://app.notion.com/p/1c3b843c69aa814f9d2cedf8a8af3d40
titulo_original: Identity and Access Management
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Security Engineer Introduction
- Introduction to Security Engineering
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:00.305Z'
tags:
- area/arquitetura-e-engenharia-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/autenticacao
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Security Engineer Introduction/Introduction to Security Engineering/Identity and Access Management 1c3b843c69aa814f9d2cedf8a8af3d40.md
cobertura_conteudo: completa
responsavel: gds_area_05
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar fontes e atualidade dos controles IAM e consolidar as notas duplicadas após reconciliar seus IDs e links.
notion_ids_associados:
- 1c3b843c69aa8103b23dd4af5f93c8a7
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa8103b23dd4af5f93c8a7
caminhos_notion_associados:
- GDS Defence / Conteúdo / Cursos / Cursos / Uma Semana de CyberSec / Dias / Básico de Engenharia de Segurança
areas_de_origem:
- 22 - Governança, riscos e conformidade
cursos_associados:
- Uma Semana de CyberSec
papel_estudo: aula
curso: Security Engineer Introduction
modulo: Aulas e materiais
areas_relacionadas:
- area/governanca-riscos-e-conformidade
---
# Identity and Access Management

[[05 - Arquitetura e engenharia de segurança/Cursos/Security Engineer Introduction/00 - Curso - Security Engineer Introduction#Aulas e materiais|Security Engineer Introduction]]  ·  [[22 - Governança, riscos e conformidade/Mapa - Governança, riscos e conformidade|Governança, riscos e conformidade]]

Também em [[01 - Fundamentos de segurança/Cursos/Uma Semana de CyberSec/00 - Curso - Uma Semana de CyberSec|Uma Semana de CyberSec]]

![[99 - Anexos/GDS Defence/attachments/7297ad84-6a4f-44fc-a44e-a78ee26c4ff6/Untitled.png]]

## Introduction

Você já pensou em alguma das seguintes perguntas?

- Como podemos identificar de maneira única os diferentes usuários de um sistema?
- Como um usuário pode provar quem eles são para o sistema?
- Como podemos evitar que um atacante finja ser um usuário legítimo?
- Como podemos decidir a que um usuário deve ter acesso? Como podemos fazer valer essa decisão?
- Como podemos saber o que um usuário está fazendo após fazer login, para que possamos responsabilizá-lo por suas ações?

Neste contexto, respondemos às perguntas acima e outras utilizando termos técnicos formais. Se você estiver curioso, as respostas para as perguntas acima estão relacionadas aos seguintes conceitos e processos:

- Identificação
- Autenticação
- Senhas seguras e Autenticação Multifatorial (MFA)
- Autorização e Controle de Acesso
- Registro e Auditoria

Este contexto introduz o leitor a conceitos-chave relacionados à gestão de identidades e autorizações. Começa com identificação e autenticação, passa pela responsabilização e conclui com modelos de controle de acesso.

Objetivos de Aprendizagem

Ao final deste contexto, você deverá ter adquirido uma compreensão sólida dos seguintes processos e conceitos:

- Identificação
- Autenticação
- Autorização
- Responsabilização
- Modelos de Controle de Acesso
- Entrada Única (Single Sign-On)

### Answer the questions below

What is the name of the room recommended to finish before this one?

R:

## IAAA Model

**Identificação, Autenticação, Autorização e Responsabilização (IAAA)** são quatro pilares da segurança da informação. Cada um desses elementos desempenha um papel essencial em garantir a confidencialidade, integridade e disponibilidade de informações e recursos sensíveis.

![[99 - Anexos/GDS Defence/attachments/978325a3-7c7c-4b79-b5d9-1c260e271983/Untitled.png]]

No Modelo IAAA, IAAA significa Identificação, Autenticação, Autorização e Responsabilização. As quatro etapas do modelo IAAA são:

1. **Identificação:** é o processo de verificar quem é o usuário. Começa com o usuário reivindicando uma identidade específica, que pode ser representada por um identificador exclusivo, como um endereço de e-mail, um nome de usuário ou um número de identificação.
2. **Autenticação:** é o processo de garantir que o usuário seja quem diz ser. Isso envolve confirmar a identidade reivindicada, sendo uma maneira comum de autenticação fornecer a senha correta. Métodos adicionais, como digitar o código enviado por e-mail, também estão se tornando populares.
3. **Autorização:** determina o que o usuário tem permissão para acessar. Isso é feito atribuindo funções e permissões com base na função de trabalho do usuário ou no nível de autorização. Restringir o acesso apenas aos recursos necessários reduz o risco de acesso não autorizado ou violações de dados.
4. **Responsabilização:** rastreia a atividade do usuário para garantir que sejam responsáveis por suas ações. Após conceder acesso a um sistema, é essencial ter mecanismos que responsabilizem todos por suas ações. Isso é alcançado registrando toda a atividade do usuário e armazenando-a em um local centralizado.

O IAAA ajuda a prevenir acesso não autorizado, violações de dados e outros incidentes de segurança. Implementando essas melhores práticas, organizações podem proteger suas informações sensíveis e recursos de ameaças internas e externas.

Nas próximas tarefas, aprofundaremos esses processos.

Use um dos seguintes termos para responder às perguntas abaixo:

- Identificação
- Autenticação
- Autorização
- Responsabilização

### Answer the questions below

You are granted access to read and send an email. What is the name of this process?

R:
Which process would require you to enter your username?
R:

Although you have write access, you should only make changes if necessary for the task. Which process is required to enforce this policy?

R:

## Identification

**Identificação** é como um usuário (ou processo ou sistema) reivindica uma identidade específica. Vamos considerar alguns exemplos de nossa vida cotidiana. Digamos que você tenha sido convidado para uma festa e começou a socializar, então alguém pergunta: "Qual é o seu nome?" E muito provavelmente, você diria seu nome real. Afinal, você está lá para se divertir e fazer novos amigos. Espere um minuto; você também pode inventar um nome ou escolher algo de seu filme favorito e responder algo como "Thomas Anderson"! De qualquer forma, a outra pessoa não pediria sua identidade para provar quem você é; é apenas um evento social, não o acesso a uma área de alta segurança.

A identificação pode ser feita por meio de um nome de usuário. Um nome de usuário pode ter várias formas. Por exemplo, Thomas Anderson pode ser tanderson, thomasa, thomas01, ta001 ou até mesmo neo. Tudo depende da organização e da plataforma.

A identificação também pode ser feita por meio de um número, como:

- Número de identidade nacional
- Número de identidade de estudante
- Número de passaporte
- Número de telefone celular

Qualquer número único para o usuário pode ser usado para identificação. Muitos sites pedem um endereço de e-mail para registro porque o e-mail do usuário é garantido como único; isso poupa o usuário de tentar encontrar um nome de usuário único e lembrá-lo.

Vamos considerar outro exemplo fora dos computadores. Você acabou de começar a frequentar uma academia, e o recepcionista pediu seu nome. Você pode responder com um nome de seu filme favorito; no entanto, o recepcionista pode pedir seu cartão de identificação desta vez. Por que eles fariam isso? Para confirmar que você é quem está afirmando ser, isso é autenticação. Eles não querem deixar um cara aleatório entrar em sua academia e proclamar o nome de um de seus assinantes pagos. Se qualquer pessoa pudesse entrar e afirmar ser um assinante, os proprietários da academia não conseguiriam ter um negócio lucrativo.

Sem uma autenticação adequada, podem ocorrer danos graves; considere o caso de alguém reivindicando uma identidade falsa ao pegar um empréstimo no banco. No mundo da TI, sem autenticação, qualquer pessoa poderia acessar seu e-mail se conhecesse seu endereço de e-mail. A maioria dos sistemas não pode funcionar corretamente sem uma autenticação adequada; os sistemas não se limitam a sistemas de computadores e incluem sistemas bancários, sistemas de reserva de hotéis e sistemas de voo, entre muitos outros. Na próxima tarefa, abordaremos a autenticação de maneira mais detalhada.

### Answer the questions below

Which of the following cannot be used for identification?

1. Email address
2. Mobile number with international code
3. Year of birth
4. Passport number

R:

Which of the following cannot be used for identification?

1. Landline phone number
2. Street number
3. Health insurance card number
4. Student ID number

R:

## Authentication

**Autenticação** é o processo de verificar a identidade de um usuário ou sistema. Vamos voltar ao nosso exemplo da academia. O recepcionista na academia só permite membros assinantes. Como isso é alcançado no mundo analógico? Eles podem pedir seu cartão de associação à academia (supondo que a academia forneça um para cada assinante). Você deve ter um cartão de associação à academia com sua foto e detalhes relevantes da assinatura. O recepcionista pode confirmar sua identidade verificando seu cartão; o problema de autenticação está resolvido (a menos que alguém encontre uma maneira de falsificar o cartão, mas isso é outro problema).

A autenticação e a identificação são componentes essenciais de qualquer sistema de informação e rede. É fundamental entender a diferença entre autenticação e identificação.

Durante a identificação, o usuário (ou sistema ou processo) reivindica uma identidade específica (única) nas configurações respectivas. A autenticação consiste em provar a identidade do usuário (ou sistema ou processo). Esse processo geralmente é realizado por meio de um dos seguintes métodos:

- Algo que você sabe
- Algo que você tem
- Algo que você é

Dois métodos adicionais são usados, embora em menor grau:

- Onde você está (localização lógica/física)
- Algo que você faz (comportamento)

Vamos discutir cada um dos três principais mecanismos de autenticação.

**Algo que Você Sabe**

"Algo que você sabe" refere-se a algo que você conhece ou memorizou. Exemplos incluem:

- Senhas como 4SNoPawKkdFiCdnm e %WAdWi-;4,mxRMQB
- Frases-chave como "Judge Battle Advise Pain 9" e "Baggage Protection Dissatisfy Barrel 8"
- PIN (Número de Identificação Pessoal) como 25063 e 6285

A maioria dos telefones celulares é bloqueada automaticamente após alguns minutos de inatividade. Dependendo da configuração original, o usuário pode desbloqueá-los fornecendo o PIN, senha ou padrão correto. Embora desenhado, um padrão não é diferente de um PIN, ou seja, algo memorizado.

Considere o caso em que você faz login no TryHackMe. Você deve se identificar usando um nome de usuário ou e-mail e autenticar sua identidade usando uma senha. (Se você estiver entrando no TryHackMe com o Google, fornecerá suas credenciais de login ao Google, e o Google confirmará sua identidade ao TryHackMe.) O nome de usuário e o e-mail são únicos para você; portanto, a identificação pode ser realizada sem ambiguidade. A senha é assumida como conhecida apenas por você, provando que você é o titular da conta.

Esta captura de tela mostra a página de login do TryHackMe.

![[99 - Anexos/GDS Defence/attachments/49ca8679-d38f-41b8-93ed-2e17acb17d3e/Untitled.png]]

**Algo que Você Tem**

"Algo que você tem" refere-se a um objeto, geralmente físico, que você possui. Pode variar de um telefone a uma chave de segurança.

Por exemplo, ao se registrar em alguns aplicativos de mensagens instantâneas, você é solicitado a fornecer um número de telefone, geralmente um número de celular. Este número de telefone é sua identidade nesse aplicativo. Como você prova que este é realmente o seu número de telefone? Uma maneira é enviar um código via SMS ou ligar para você nesse número e comunicar o código. Ler a SMS dentro de alguns minutos ou receber uma ligação nesse número provaria que você possui esse número de telefone. No caso de um número de celular, seria prova suficiente de que você possui o cartão SIM (ou eSIM) em sua posse.

Uma chave de segurança de hardware é pequena o suficiente para ser carregada na chave ou na carteira. Você pode usar a chave de segurança para autenticação conectando-a à porta USB ou USB C ou aproximando-a de um leitor NFC (Comunicação por Campo de Proximidade). Exemplos de chaves de segurança de hardware incluem Yubico, Titan Security Key, Nitrokey e Thetis, para citar alguns.

**Algo que Você É**

"Algo que você é" refere-se a leitores biométricos. Exemplos incluem leitores de impressão digital, reconhecimento facial, scanners de retina e reconhecimento de voz.

Você provavelmente já experimentou a autenticação usando um leitor de impressão digital ao tentar desbloquear seu telefone. Muitos telefones celulares modernos permitem que o usuário se autentique usando uma impressão digital, mantendo a senha/PIN/padrão como opção de backup caso a autenticação por impressão digital falhe.

O reconhecimento facial também está se tornando popular em smartphones modernos. Ao longo dos anos, leitores e scanners biométricos estão se tornando não apenas mais confiáveis, mas também mais acessíveis. Essa tecnologia beneficia tanto as empresas que exigem alta segurança quanto os consumidores.

**Autenticação Multifatorial (MFA)**

A autenticação multifatorial (MFA) refere-se ao uso de dois ou mais dos mecanismos acima (algo que você sabe/tem/é). O objetivo é ter segurança adicional no caso de um mecanismo de autenticação ser comprometido.

Se você deseja usar um caixa eletrônico de um banco, insira seu cartão de crédito/débito e digite seu código PIN. Este procedimento é um dos primeiros exemplos de autenticação de dois fatores (2FA). A utilidade evidente é que não é suficiente para o atacante obter seu cartão, pois eles também precisariam conhecer o código PIN.

Muitos dos cofres domésticos disponíveis hoje utilizam o 2FA sem necessariamente comercializá-lo. Eles exigem que o proprietário insira uma chave e digite o código PIN correto para que o cofre se abra. Você precisa saber o PIN e ter a chave para abri-lo. Consequentemente, se outra pessoa conseguir pegar a chave do cofre, ainda não conseguirá abri-lo sem conhecer o código PIN.

Em resumo, o 2FA requer dois mecanismos de autenticação e se enquadra no MFA mais geral, que exige dois ou mais fatores de autenticação. Esse requisito pode melhorar significativamente a segurança e proteger contra vários ataques, como aqueles que se aproveitam de senhas fracas.

Responda às seguintes perguntas usando o número do item correto da lista numerada abaixo.

1. Algo que você sabe
2. Algo que você tem
3. Algo que você é
4. 2FA

### Answer the questions below

When you want to check your email, you 
enter your username and password. What kind of authentication is your 
email provider using?

R:

Your bank lets you finish most of your banking operations using its app. You can log in to your banking app by providing a username and a password and then entering the code received via SMS. What kind of authentication is the banking app using?

R:

Your new landline phone system at home allows callers to leave you a message when the call is not picked up. You can call your home number and enter a secret number to listen to recorded messages. What kind of authentication is being used here?

R:

You have just started working at an advanced research centre. You learned that you need to swipe your card and enter a four-digit PIN whenever you want to use the elevator. Under which group does this authentication fall?

R:

## Authorisation and Access Control

Após a autenticação, um usuário deve receber o nível adequado de acesso. A autorização especifica o que o usuário autenticado deve ser permitido acessar e fazer. Voltando ao nosso exemplo da academia, esperamos que um membro pagante da academia seja autorizado a acessar qualquer equipamento de treino durante o horário comercial estabelecido. O assinante não pode pegar emprestado e levar a esteira para casa por um mês. Uma academia não é uma biblioteca! Mecanismos de controle de acesso garantiriam que a autorização apropriada seja aplicada. Se a academia tiver um mecanismo de controle de acesso adequado, alguém o verá lutando para carregar a esteira e a removerá.

Vamos considerar outro exemplo não técnico; Linda reservou um quarto em um hotel por uma semana. Com esta reserva, Linda deve ser autorizada a acessar seu quarto de hotel, entre outras instalações públicas, durante toda a sua estadia. Embora ela tenha permissão para acessar seu quarto de hóspedes designado, ela não tem permissão para acessar outros quartos de hóspedes, por exemplo. Como isso pode ser aplicado? Novamente, a autorização é aplicada pelos mecanismos de controle de acesso.

No exemplo do hotel, Linda recebe uma chave que concede acesso ao seu quarto designado. Consequentemente, o controle de acesso é aplicado por meio de fechaduras e chaves. Um hotel mais sofisticado pode usar cartões inteligentes e leitores de cartões eletrônicos para destrancar as portas dos quartos. De qualquer maneira, há um mecanismo que aplicará a autorização.

Vamos considerar um exemplo técnico. Como parte da equipe de vendas, Edward deve ser capaz de acessar todos os arquivos relacionados às vendas que são necessários para realizar seu trabalho de maneira eficiente e eficaz. Não há necessidade de a equipe de vendas ter acesso a documentos relacionados a recursos humanos e contabilidade, por exemplo. Neste caso, o controle de acesso pode ser aplicado configurando as permissões de acesso adequadas nos arquivos da empresa e na base de conhecimento.

Em resumo, a autorização decide o que um usuário deve ser capaz de acessar, enquanto o controle de acesso aplica a política definida. Por exemplo, após fazer login em sua conta de e-mail, você deve poder ler suas mensagens de e-mail e enviar novas. No entanto, por padrão, você não deve ser capaz de acessar a caixa de entrada de nenhum de seus colegas. O servidor de e-mail deve ser projetado para permitir que um usuário acesse sua caixa de correio e negar o acesso às caixas de correio de outros usuários.

Nas próximas perguntas, responda com 1 ou 2 para indicar:

1. Autorização
2. Controle de Acesso

### Answer the questions below

The new policy states that the secretary should be able to send an email on the manager’s behalf. What is this policy dictating?

R:

You shared a document with your colleague and gave them view permissions so they could read without making changes. What would ensure that your file won’t be modified?

R:

The hotel management decided that the cleaning staff needed access to all the hotel rooms to do their work. What phase is this decision part of?

R:

## Accountability and Logging

**Responsabilidade (Accountability)**

A responsabilidade garante que os usuários sejam responsáveis pelas ações que realizam em um sistema. Em outras palavras, depois de autenticar sua identidade e obter autorização para acessar um sistema, eles podem ser responsabilizados por suas ações. A responsabilidade é possível se tivermos capacidades de auditoria, que geralmente requerem funcionalidades adequadas de registro.

Vamos começar com um exemplo não técnico: a academia. Você tem uma associação à academia e a visita três vezes por semana. Agora que você é um frequentador regular, a recepcionista o reconhece e não pede para mostrar seu cartão de associação. É como se você estivesse sempre "logado" na academia! Você observa que todos com "acesso" à academia seguem certas regras. Por exemplo, ninguém quebra o espelho da parede se não estiver satisfeito com a velocidade de seu progresso. Se fizerem isso, terão sua associação revogada e pagarão por todos os danos. Em outras palavras, todos são responsáveis por suas ações. Esse modelo torna conveniente para todos se exercitarem com segurança.

Vamos considerar um exemplo mais técnico, como um caixa de banco. Um funcionário assim pode visualizar e realizar várias transações na conta de um cliente. Como podemos garantir que um funcionário corrupto não abuse de tal autorização? Precisamos registrar todas as transações e os detalhes relevantes de maneira segura. Devemos ser capazes de auditar todas as transações realizadas e revisar quem fez o quê. Sem tal capacidade, não podemos confiar nem contar com tal sistema.

**Registro (Logging)**

Um aspecto crítico da responsabilidade é o registro. O registro é o processo de registrar eventos que ocorrem dentro de um sistema. Esse processo inclui ações do usuário, eventos do sistema e erros. Ao registrar as ações do usuário, uma organização pode manter um registro de quem acessou que informações e quando. Esse registro é vital para conformidade regulatória, resposta a incidentes e investigações forenses.

Com um sistema abrangente de registro em vigor, uma organização pode rastrear as ações de qualquer usuário, identificar quaisquer anomalias ou acesso não autorizado e tomar as medidas apropriadas. Por exemplo, se um usuário não autorizado tentar acessar dados sensíveis, o sistema de registro pode gerar um alerta para notificar o pessoal de segurança.

O registro também pode ajudar as organizações a detectar e responder a incidentes de segurança. Analisando dados de registro, as equipes de segurança podem identificar padrões de atividade suspeita, como tentativas repetidas de login malsucedidas ou padrões de acesso incomuns. Essas informações podem ser usadas para investigar e responder a ameaças potenciais à segurança.

Por ser uma parte crucial de qualquer infraestrutura segura, é preciso ter o devido cuidado para garantir que o registro seja realizado de maneira adequada e segura. Além disso, dependendo dos requisitos de segurança, os registros devem ser à prova de violação. A razão é que você não deseja que o invasor exclua ou altere os registros e oculte suas ações na rede. Portanto, é uma boa prática configurar um servidor de registro separado com uma única tarefa: receber e armazenar os registros de maneira segura. Daí temos o encaminhamento de registros.

**Encaminhamento de Registros (Log Forwarding)**

O encaminhamento de registros é o processo de enviar dados de registro de um sistema para outro. Esse processo muitas vezes agrega dados de log de várias fontes em um local central para análise e gerenciamento mais fácil. O encaminhamento de registros também pode ser usado para enviar dados de log para um serviço baseado em nuvem para armazenamento e análise.

Existem vários benefícios para o encaminhamento de registros. Ao centralizar os dados de log, as organizações podem analisar e correlacionar eventos de log de diferentes sistemas para identificar potenciais ameaças à segurança. Isso nos leva à Gerenciamento de Informações e Eventos de Segurança (SIEM).

**Registro e SIEM (Gerenciamento de Informações e Eventos de Segurança)**

O Gerenciamento de Informações e Eventos de Segurança (SIEM) é uma tecnologia que agrega dados de registro de várias fontes e os analisa em busca de sinais de ameaças à segurança. As soluções SIEM podem ajudar as organizações a identificar anomalias, detectar incidentes de segurança potenciais e fornecer alertas às equipes de segurança.

Integrando o registro e o SIEM, as organizações podem entender melhor a atividade de seu sistema e rede e supervisionar ameaças potenciais. Essa integração permite que as organizações identifiquem e respondam de maneira mais eficaz às ameaças à segurança.

Além disso, a integração do registro e do SIEM oferece benefícios adicionais, como relatórios de conformidade e investigações forenses. A geração de relatórios de conformidade é uma parte essencial da estrutura de segurança de qualquer organização, e o registro ajuda as organizações a atender aos requisitos de relatórios, coletando dados necessários para auditorias. As investigações forenses são cruciais para identificar a origem e a causa de um incidente de segurança. As soluções de registro e SIEM permitem que as organizações conduzam investigações forenses fornecendo um histórico detalhado da atividade do sistema e da rede.

## Identity Management

**Gerenciamento de Identidade (IdM)**

O Gerenciamento de Identidade (IdM) abrange todas as políticas e tecnologias necessárias para identificação, autenticação e autorização. O objetivo do IdM é garantir que pessoas autorizadas tenham acesso aos ativos e recursos necessários para o trabalho delas, enquanto pessoas não autorizadas são impedidas de acessar. O IdM exige que cada usuário ou dispositivo seja atribuído uma identidade digital.

O IdM ajuda as organizações a protegerem dados sensíveis e a manterem a conformidade com regulamentações. Também permite que as organizações otimizem os processos de acesso do usuário, reduzam os custos associados à gestão de identidade e melhorem a experiência do usuário. Ao implementar uma estratégia eficaz de IdM, as organizações podem garantir que seus usuários sejam autenticados e autorizados a acessar com segurança os recursos de que precisam.

Algumas fontes se referem ao IdM e ao Gerenciamento de Identidade e Acesso (IAM) de forma intercambiável. Outras fontes consideram o IdM mais focado nas questões de segurança relacionadas à identidade do usuário, como autenticação e permissões. Elas afirmam que o IdM se preocupa em gerenciar os atributos e permissões de usuários, dispositivos e grupos, enquanto o IAM se preocupa mais em avaliar os atributos e permissões e conceder ou negar acesso de acordo com a política da empresa. Nesta tarefa, apresentamos os dois como diferentes, embora a linha entre eles tenda a ser vaga.

**Gerenciamento de Identidade (IdM)**

O IdM é um componente essencial da cibersegurança que se refere ao processo de gerenciar e controlar identidades digitais. Envolve o gerenciamento de identidades de usuários, sua autenticação, autorização e controle de acesso. O principal objetivo do IdM é garantir que apenas indivíduos autorizados tenham acesso a recursos e informações específicos. Sistemas de IdM são usados para gerenciar identidades de usuários em toda a rede de uma organização.

Os sistemas de IdM usam um banco de dados centralizado para armazenar identidades de usuários e direitos de acesso. Eles também fornecem funcionalidades para gerenciar e monitorar o acesso do usuário a recursos. Geralmente, os sistemas de IdM incluem recursos como provisionamento de usuário, autenticação e autorização. O provisionamento de usuário refere-se ao processo de criação e gerenciamento de contas de usuários, enquanto autenticação e autorização referem-se à verificação da identidade de um usuário e à concessão de acesso a recursos específicos.

Os sistemas de IdM são críticos em organizações onde existem vários sistemas e aplicativos que requerem controle de acesso. Eles ajudam a simplificar a gestão de identidades de usuários, reduzindo o risco de acesso não autorizado a recursos. Além disso, os sistemas de IdM fornecem um ponto de referência único para o gerenciamento de identidade do usuário, facilitando para as organizações gerenciarem os direitos de acesso do usuário.

**Gerenciamento de Identidade e Acesso (IAM)**

O IAM é um conceito mais abrangente do que o IdM. Ele abrange todos os processos e tecnologias para gerenciar e proteger identidades digitais e direitos de acesso. Sistemas de IAM incluem uma variedade de funções, como provisionamento de usuário, controle de acesso, governança de identidade e gerenciamento de conformidade. Sistemas de IAM garantem que apenas usuários autorizados tenham acesso a recursos e dados específicos e que seu acesso seja monitorado e controlado.

Os sistemas de IAM fornecem uma solução abrangente para gerenciar e garantir acesso a recursos em uma organização. Eles se integram a vários sistemas e aplicativos, proporcionando uma visão centralizada de identidades e direitos de acesso do usuário. Sistemas de IAM usam várias tecnologias para gerenciar acesso, incluindo controle de acesso baseado em função, autenticação de vários fatores e logon único.

Sistemas de IAM ajudam as organizações a cumprirem requisitos regulatórios, como HIPAA, GDPR e PCI DSS. Eles fornecem funcionalidades para gerenciar o ciclo de vida de identidades de usuários, incluindo integração, desativação e revogação de acesso. Além disso, sistemas de IAM permitem que organizações rastreiem e auditem a atividade do usuário, o que ajuda a prevenir violações de segurança e garantir conformidade com regulamentações do setor.

O IdM e o IAM são componentes essenciais da cibersegurança. Eles garantem que apenas indivíduos autorizados tenham acesso a recursos e informações específicos. Sistemas de IdM gerenciam identidades de usuários, enquanto sistemas de IAM englobam funções mais amplas para gerenciar e garantir identidades digitais e direitos de acesso.

### Answer the questions below

What does IdM stand for?

R:

What does IAM stand for?

R:

## Attacks Against Authentication

**Ataques contra um Protocolo de Autenticação Inexperiente**

Esta tarefa abordará exemplos de ataques contra um protocolo de autenticação ingênuo. O objetivo é fornecer uma ideia sobre a importância de usar protocolos existentes e testados, em vez de criar um protocolo e usá-lo sem uma rigorosa avaliação por pares.

**Autenticação no Mundo Analógico**

Vamos supor que você pertence a um clube de equitação. O clube reserva um restaurante local para uma reunião semanal. Vocês podem conversar sobre suas aventuras enquanto desfrutam de seus pratos favoritos. O porteiro na porta não conhece todos os membros do clube. Então, você elabora um esquema de autenticação para permitir que o porteiro decida se deve abrir a porta.

Uma das ideias mais básicas seria usar uma frase secreta comum. Assim, qualquer pessoa que queira entrar precisa dizer uma frase secreta; ninguém receberá permissão a menos que diga, "sete cavalos" quando perguntado, "Quantos?". Esse mecanismo de autenticação funciona perfeitamente bem até que um atacante próximo ouça furtivamente e aprenda sua frase secreta. Agora, eles ganham entrada para o seu encontro privado como se fossem um de vocês. Você precisa de algo mais sofisticado.

Você pode planejar dez perguntas com dez respostas secretas diferentes em vez de apenas uma pergunta e uma resposta; no entanto, um atacante que esteja por perto o suficiente acabará aprendendo todas elas. Usar um mecanismo de autenticação seguro sem recorrer à criptografia pode ser quase impossível. Felizmente, para o cenário do porteiro, é fácil identificar pessoas suspeitas vagando por perto; caso contrário, toda a sua reunião seria comprometida.

**Autenticação no Mundo Digital**

A situação na rede é ainda mais desafiadora de proteger. Se o usuário enviar seu nome de usuário e senha em texto simples, qualquer pessoa capturando o tráfego na rede pode aprender o nome de usuário e a senha. Como podemos impedir que eles aprendam as credenciais de login?

O servidor e o usuário podem concordar com uma chave secreta fixa. Em vez de enviar a senha em texto simples, o usuário a criptografa usando a chave secreta selecionada. Sempre que os usuários desejam fazer login, enviam seu nome de usuário e senha criptografados usando sua chave secreta atribuída. Agora, o atacante nunca deveria ser capaz de saber a senha, certo? Infelizmente, embora eles não possam saber a senha, ainda podem se autenticar. Esse ataque é mostrado na figura abaixo.

Esta figura mostra um atacante usando um ataque de repetição. O atacante apenas reenvia o mesmo pacote que o usuário legítimo enviou anteriormente e ganha acesso ao servidor.

Embora o atacante não saiba a senha, eles ainda podem se autenticar repetindo a mesma resposta. Esse ataque é considerado um ataque de repetição. Há algo que podemos fazer para corrigir isso?

**Tornando o Desafio e a Resposta Únicos**

Uma senha criptografada que é sempre o mesmo valor é fácil de contornar. Precisamos de algum mecanismo para garantir que a resposta não seja reutilizada repetidamente. Uma abordagem seria usar a hora e a data atuais como parte da resposta. Em outras palavras, o usuário enviaria uma criptografia do horário (e data) atuais junto com a senha. Embora isso exija que ambas as partes sincronizem seus relógios, garante que a resposta seja válida apenas por um curto período, geralmente em milissegundos.

Esta tarefa tem como objetivo destacar alguns dos desafios relacionados à autenticação e aos protocolos de autenticação. Muitas outras vulnerabilidades podem surgir nos protocolos de autenticação; no entanto, isso está além do escopo desta sala.

### Answer the questions below

The attacker could authenticate using the user’s response when the authentication protocol required a password encrypted with a shared key. What is the name of the attack?

R:

## Access Control Models

Um sistema controla o acesso a vários recursos com base no modelo escolhido. Alguns dos modelos comuns de controle de acesso são:

1. **Controle de Acesso Discricionário (DAC):** Muitos já utilizaram o Controle de Acesso Discricionário (DAC) ao compartilhar arquivos ou pastas com amigos e colegas. Ao usar o DAC, o proprietário do recurso adiciona explicitamente usuários com as permissões adequadas.
2. **Controle de Acesso Baseado em Função (RBAC):** O Controle de Acesso Baseado em Função (RBAC) utiliza uma abordagem muito intuitiva. Cada usuário tem uma ou mais funções ou posições funcionais e, além disso, eles têm autorização para acessar diferentes recursos com base em suas funções.
3. **Controle de Acesso Obrigatório (MAC):** Um sistema operacional que utiliza o Controle de Acesso Obrigatório (MAC) prioriza a segurança e limita significativamente as habilidades dos usuários. Tais sistemas são usados para fins específicos ou para lidar com dados altamente classificados. Os usuários não precisam realizar tarefas além do estritamente necessário.

**Perguntas:**
Responda às seguintes perguntas usando o número do item correto da lista numerada abaixo:

1. DAC
2. RBAC
3. MAC

### Answer the questions below

You are sharing a document via a network share and giving edit permission only to the accounting department. What example of access control is this?

R:

You published a post on a social media platform and made it only visible to three out of your two hundred friends. What kind of access control did you use?

R:

## Single Sign-On

Os usuários precisam acessar várias fontes para realizar suas rotinas diárias de trabalho. Por exemplo, eles precisariam acessar seu e-mail, arquivos compartilhados e impressoras, entre outros. O acesso a esses recursos requer que o usuário tenha credenciais de login para autenticação bem-sucedida. O grande número de diferentes nomes de usuário e senhas torna isso bastante desafiador, especialmente se os usuários não estiverem reutilizando a mesma senha em vários sistemas, como seria ideal.

O Single Sign-On (SSO) aborda esse problema. Em vez de um usuário ter que lembrar vários nomes de usuário e senhas, eles só precisam lembrar um único conjunto de credenciais de login. Eles podem se autenticar em um sistema, concedendo-lhes acesso aos outros sistemas necessários para o trabalho deles.

Esta figura mostra um usuário se autenticando usando o Single Sign-On (SSO) e ganhando acesso a três servidores.

Tradicionalmente, um usuário precisa criar várias senhas, como uma senha para fazer login em seu computador, outra senha para verificar seu e-mail e uma terceira senha para acessar um compartilhamento de arquivos. Lembrar esse número de senhas pode ser complicado, especialmente porque, idealmente, uma senha não deve ser reutilizada. A abordagem melhor seria exigir que o usuário faça login uma vez e concedê-los acesso a todos os serviços necessários; é isso que o SSO faz.

O SSO permite que organizações autentiquem os usuários uma vez antes de conceder a eles acesso aos recursos necessários para o trabalho deles. Podemos obter muitas vantagens com isso. Vamos mencionar algumas.

- **Uma senha forte:** Esperar que um usuário lembre de uma única senha forte é mais aceitável do que pedir a eles que lembrem dez senhas fortes diferentes.
- **MFA mais fácil:** Adicionar MFA a cada serviço diferente é uma tarefa enorme de realizar e manter. Com o SSO, o MFA precisa ser habilitado e configurado apenas uma vez.
- **Suporte mais simples:** Solicitações de suporte, como redefinição de senha, tornam-se mais simples, pois agora estão limitadas a uma única conta.
- **Eficiência:** Um usuário não precisa fazer login toda vez que precisa acessar um novo serviço.

### Answer the questions below

What does SSO stand for?

R:

Is it true that SSO can be cumbersome as it requires the user to remember and input different passwords for the various services? (Yea/Nay)

R:

Does SSO allow users to access various services after signing in once? (Yea/Nay)

R:

Does the user need to create and remember a single password when using SSO? (Yea/Nay)

R:

## Scenarios

É válido reiterar que precisamos ter processos adequados em vigor para ajudar a proteger a segurança dos dados, sistemas e redes. Expressando isso em termos técnicos, proteger a segurança de um sistema, por exemplo, significa proteger a confidencialidade, integridade e disponibilidade desse sistema. E parte dos processos adequados requeridos inclui identificação apropriada, autenticação, autorização, controle de acesso, responsabilidade, e registro, entre outros. A inadequação em qualquer um desses processos resulta no enfraquecimento da segurança dos sistemas respectivos. Segurar um processo não substituirá a segurança dos outros processos.

## Conclusion

Neste ambiente, abordamos diferentes processos, desde a identificação até o registro (logging). Também discutimos modelos de controle de acesso, Single Sign-On (SSO) e padrões relacionados à autenticação e autorização.

Após este ambiente, recomendamos um dos seguintes ambientes no segundo módulo deste caminho:

- Governança e Regulação
- Modelagem de Ameaças
- Gerenciamento de Riscos

![[99 - Anexos/GDS Defence/attachments/c84ec768-e012-4d7d-80a6-b212f6e19e72/Untitled.png]]
