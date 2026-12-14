---
tipo: referência
notion_id: 1c3b843c69aa810caaedc5a9d4374832
fonte_url: https://app.notion.com/p/1c3b843c69aa810caaedc5a9d4374832
titulo_original: Implementação e Manutenção de Identidade e Gerenciamento de Acesso em Cenários
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- 'CompTIA Security+ SY0-701 Cert Guide '
- Capítulos
tags_originais:
- Operações de Segurança
ultima_edicao_origem: '2025-03-27T17:39:22.954Z'
tags:
- area/fundamentos-de-seguranca
- tipo/referencia
- origem/gds-defence
- estudo/capitulo
- tema/autenticacao
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/CompTIA Security+ SY0-701 Cert Guide/Capítulos/Implementação e Manutenção de Identidade e Gerenci 1c3b843c69aa810caaedc5a9d4374832.md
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
capitulo: 19
areas_relacionadas:
- area/hardware-firmware-e-sistemas-embarcados
ordem_leitura: 38
---
# 19 - Implementação e Manutenção de Identidade e Gerenciamento de Acesso em Cenários

[[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/00 - Índice - CompTIA Security+ SY0-701 Cert Guide|CompTIA Security+ SY0-701 Cert Guide]]  ·  [[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/Questionários/19 - Questões de revisão|Prática]]  ·  [[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/18 - Explicação das Capacidades para Fortalecer a Segurança Empresarial|← Anterior]]  ·  [[01 - Fundamentos de segurança/Livros/CompTIA Security+ SY0-701 Cert Guide/20 - Explicação da importância da automação e orquestração em operações seguras|Próximo →]]

Parte: 4
Capítulo: 19
Status: Done
Tags: Operações de Segurança

### Introdução

Este capítulo cobre o sexto objetivo do Domínio 4.0, Operações de Segurança, do exame CompTIA Security+.

Neste capítulo, você examinará o papel do Gerenciamento de Identidade e Acesso (IAM) na criação e na desativação de contas. Exploraremos diferentes métodos de autenticação, além do single sign-on (SSO) e diversos controles de acesso para prevenção de acesso não autorizado aos sistemas. As seções posteriores abordarão biometria e fatores de autenticação, além das melhores práticas para senhas e contas administrativas.

Este capítulo fornecerá uma visão geral de como e por que as empresas dependem desses processos para manter o ambiente seguro, assegurando que você esteja preparado para responder com sucesso a todas as perguntas de exame relacionadas a esses conceitos para sua certificação.

---

**Observação**

No final do capítulo, será apresentado um detalhamento completo do Objetivo do Exame 4.6.

---

### Provisionamento de Contas de Usuário

Provisionamento é o processo de criação, gerenciamento e configuração dos direitos de acesso de usuário aos recursos de uma organização de acordo com sua função. Envolve a alocação de permissões e recursos para novos usuários, permitindo que realizem suas funções de forma eficaz. O processo incorpora várias etapas importantes, incluindo a criação de identidades de usuário, atribuição de privilégios e alocação de recursos, personalizadas para atender às necessidades individuais e políticas organizacionais.

Um dos tipos mais comuns de contas de usuário é uma conta no Active Directory, que pode ser definida também como um serviço de diretório. Ele usa um protocolo de autenticação chamado Kerberos, como explicado na próxima seção. Ao final desta seção, será explicado como criar contas de usuário no Linux.

### Active Directory (Serviços de Diretório)

O gerenciamento de identidade em um ambiente corporativo geralmente utiliza um banco de dados de diretórios. Trata-se de um banco de dados centralizado que autentica todos os usuários do domínio. Nesta seção, analisaremos o Active Directory da Microsoft, que utiliza um protocolo chamado LDAP (Lightweight Directory Access Protocol) para gerenciar seus objetos.

Os objetos do Active Directory são armazenados no formato X.500, desenvolvido pela União Internacional de Telecomunicações (ITU). Esses objetos formam o que é chamado de "nome distinto" e são organizados e armazenados pelo LDAP. No X.500, existem apenas três valores: DC para "domain component" (componente de domínio), OU para "Organizational Unit" (Unidade Organizacional) e CN (nome comum) para qualquer outro objeto.

Abaixo, um exemplo de domínio chamado Domínio A e uma Unidade Organizacional (OU) chamada Vendas, onde estão localizados todos os computadores e usuários do departamento de vendas. A Figura 19.1 mostra uma visão interna da OU de Vendas com um computador, Computador 1:

---

**Figura 19.1**: Active Directory

---

Na Figura 19.1, o Computador 1 é um CN, Vendas é uma OU, e o nome do domínio (DomínioA.COM) é dividido em duas partes, indicadas pelo ponto, cada uma com o valor DC. Os nomes distintos para esses objetos são: CN=Computador1, OU=Vendas, DC=DomínioA e DC=com, respectivamente.

A maneira como os objetos são armazenados no Active Directory pode ser visualizada por meio de uma ferramenta chamada ADSI Edit:

---

**Figura 19.2**: ADSI Edit

---

Criar contas de usuário no Active Directory segue o mesmo processo. Cada vez que um objeto é criado, ele recebe um identificador chamado Identificador de Segurança (SID), o próximo Número de Sequência Atualizado (USN) e um carimbo de data/hora. Depois de criada a conta de usuário, o Active Directory a autentica usando o protocolo Kerberos, que envolve um processo chamado sessão de Ticket Granting Ticket (TGT).

### Criação de Novas Contas de Usuário

Antes que alguém ingresse em uma empresa e receba uma conta de usuário, essa pessoa deve primeiro passar por uma verificação de antecedentes e fornecer prova de identidade. A conta é configurada com um nome de usuário e senha, cartão inteligente ou acesso biométrico. O nível de acesso do usuário é então determinado pelo seu cargo. Por exemplo, o usuário pode ser limitado a acessar o sistema apenas em determinados horários e dias (como de segunda a sexta, entre 9h e 17h). Se o usuário for um administrador, ele terá duas contas: uma com direitos de usuário para acessar e-mails e outra com direitos administrativos para realizar tarefas de administração.

Quando alguém é contratado como empregado temporário (por exemplo, um estagiário de verão ou um contratado por três meses), a função de expiração de conta pode ser usada para desativar automaticamente a conta em uma data final predefinida.

### Kerberos

A autenticação Kerberos utiliza um processo chamado sessão TGT (Ticket Granting Ticket), em que o controlador de domínio fornece ao usuário um "ticket de serviço" usado para acessar recursos, como o servidor de e-mail.

Em uma sessão TGT, o usuário envia suas credenciais (nome de usuário e senha ou cartão inteligente e PIN) para um controlador de domínio, que inicia o processo de autenticação. Após a confirmação, o controlador de domínio envia um ticket de serviço com validade de 10 horas. Esse ticket é criptografado e não pode ser alterado.

Abaixo, a representação desse processo:

---

**Figura 19.3**: Sessão TGT

---

Os relógios dos computadores e servidores precisam estar sincronizados, com uma diferença de até cinco minutos entre si. Se a autenticação Kerberos falhar, isso geralmente ocorre devido à falta de sincronização entre o relógio do dispositivo do usuário e o controlador de domínio. Um servidor de protocolo de tempo de rede (NTP) pode ser colocado na LAN para manter os relógios sincronizados.

Kerberos permite **Single Sign-On (SSO)**, o que significa que o usuário não precisa fazer login novamente para acessar outros recursos, como o e-mail. O funcionamento do SSO envolve a apresentação do ticket de serviço em um processo chamado "autenticação mútua", onde o usuário troca seu ticket de serviço com o recurso, que então fornece um ticket de sessão. No exemplo da Figura 19.4, o usuário troca seu ticket de serviço para autenticação mútua com um servidor de e-mail:

---

**Figura 19.4**: Autenticação Mútua

---

No diagrama acima, o usuário autenticado troca seu ticket de serviço criptografado com o servidor de e-mail, que, em troca, fornece um ticket de sessão para autenticação mútua. O usuário verifica se o carimbo de data/hora do ticket de sessão está dentro de cinco minutos em relação ao controlador de domínio, permitindo que o Kerberos complete a autenticação mútua.

### NT Lan Manager (NTLM)

O **NT Lan Manager (NTLM)** é um protocolo de autenticação legado, anterior ao Kerberos, que armazena senhas usando o hash MD4 (facilmente quebrável). Esse protocolo estava sujeito a ataques de "pass-the-hash" e era utilizado em ambientes de produção até os anos 1990. O Kerberos foi implementado como uma solução mais segura, pois armazena senhas em um banco de dados criptografado chamado *ntds.dit* (usado pelo Active Directory), protegendo contra esse tipo de ataque.

### Linux

Além do Active Directory, também é essencial entender como gerenciar contas de usuário no sistema Linux. Criar contas de usuário é uma tarefa fundamental para a segurança do sistema em ambientes Linux, seja em um servidor compartilhado, uma rede ampla ou um computador pessoal. O Linux oferece uma variedade de comandos e ferramentas para criar e gerenciar contas de usuário com segurança e organização.

A seguir, os passos para criar uma conta de usuário chamada **John Doe** no Linux:

### Criando uma Conta no Linux

1. Abra o Terminal no seu computador Linux.
2. Crie um novo usuário com o comando: `useradd johndoe`.
3. Defina uma senha com o comando `passwd johndoe` e siga as instruções para inserir e confirmar a senha.

As informações de contas de usuário no Linux são armazenadas em dois locais principais:

- **/etc/passwd**: Contém informações básicas sobre as contas de usuário.
- **/etc/shadow**: Armazena as informações de senha, acessível apenas ao administrador (*root*).

### Desprovisionamento de Contas de Usuário

O **desprovisionamento** de uma conta de usuário refere-se ao processo de desativar ou remover o acesso de um usuário e os recursos associados quando não há mais autorização para o uso. Esse procedimento é geralmente realizado durante o processo de desligamento de funcionários, onde o usuário devolve equipamentos como laptops, telefones e cartões inteligentes.

Ao desprovisionar uma conta, o administrador deve desativar e redefinir a senha para impedir que o usuário anterior acesse os dados, sem necessariamente deletar a conta imediatamente. Isso permite que a empresa tenha acesso a e-mails e outros dados da conta, se necessário, para o treinamento ou transição de um novo funcionário.

### Atribuição de Permissões e Implicações

A **atribuição de permissões** refere-se ao processo de conceder direitos específicos a usuários dentro de uma organização, delimitando o que podem acessar e quais ações podem realizar. Essas permissões são geralmente estruturadas com base no princípio do menor privilégio, garantindo que os usuários tenham apenas o nível mínimo de acesso necessário para executar suas funções. A concessão de permissões excessivas pode resultar em acesso não autorizado, vazamento de dados e vulnerabilidades de segurança.

### Autenticação Baseada em Grupos

Para organizações com grande número de usuários, o uso de **autenticação baseada em grupos** facilita o gerenciamento de permissões. Nesse modelo, grupos são criados para departamentos ou funções específicas, e os usuários são adicionados aos grupos de acordo com suas necessidades. Por exemplo, um grupo de vendas contém os funcionários da área de vendas, facilitando a concessão de acesso a recursos como impressoras ou estruturas de arquivos específicos para essa equipe.

Na Figura 19.5, podemos ver como Bill e Ben foram adicionados ao grupo de TI, permitindo-lhes acesso aos dados da pasta correspondente ao grupo de TI.

### Autenticação Contextual

A **autenticação contextual** é uma abordagem restritiva que considera vários fatores contextuais e comportamentais para decidir se um usuário deve receber acesso. Ela reforça a segurança ao avaliar, além dos fatores tradicionais como senha ou biometria, dados adicionais, como:

- **Localização**: Determinada por geolocalização de IP ou dados de GPS.
- **Horário**: O horário específico da solicitação de autenticação (como tentativas fora do horário comercial).
- **Dispositivo**: Informações sobre o tipo de dispositivo usado.
- **Rede**: Determina se o acesso é feito por uma rede segura ou por Wi-Fi público.
- **Biometria**: Características físicas ou comportamentais, como impressão digital ou padrões de digitação.

Outros métodos contextuais incluem **viagem impossível** (quando há tentativas de login em locais geograficamente distantes em um curto período) e **logins arriscados** (como acessar a conta a partir de um dispositivo novo).

### Comprovação de Identidade

A **comprovação de identidade** é o processo de verificação da identidade de uma pessoa para confirmar a autenticidade de suas ações. Esse processo é essencial para garantir a validade do ciclo de identidade e acesso em uma organização, ajudando a mitigar atividades fraudulentas. Os métodos de comprovação incluem a apresentação de documentos oficiais, como passaportes, carteiras de motorista ou números de segurança social.

### Federação

Os serviços de **federação** permitem o compartilhamento de informações de identidade entre organizações e sistemas de TI, normalmente para autenticação. A federação é usada em parcerias comerciais, onde a autenticação de terceiros é necessária, sem a necessidade de unificar infraestruturas de TI.

Em um projeto conjunto, por exemplo, cada entidade pode manter seus próprios usuários e autenticações. A federação permite que usuários externos se autentiquem usando credenciais de um **Provedor de Identidade** (IdP), garantindo acesso a serviços ou recursos compartilhados entre as empresas. A **SAML** (Linguagem de Marcação de Assertiva de Segurança) é um protocolo frequentemente usado para gerenciar a federação e facilitar a autenticação entre provedores de serviço e identidade.

### Single Sign-On (SSO)

**Single Sign-On (SSO)** é um processo de autenticação que permite aos usuários acessar múltiplos aplicativos ou serviços com um único conjunto de credenciais. Isso simplifica a experiência do usuário, reduzindo a quantidade de vezes que ele precisa fazer login para acessar diferentes recursos. Além de melhorar a produtividade, o SSO também reduz o tempo gasto com redefinições de senha e suporte técnico. No entanto, o SSO exige medidas de segurança rigorosas, pois uma violação nas credenciais de SSO pode comprometer todos os serviços acessados pelo usuário.

### Tipos de Autenticação que Utilizam SSO

1. **Autenticação Kerberos**: Utiliza o TGT (Ticket Granting Ticket) para obter tickets de serviço, possibilitando o acesso a recursos da rede sem a necessidade de reentrada das credenciais. É um exemplo de autenticação SSO contínua.
2. **Open Authorization (OAuth)**: Um padrão aberto usado para autenticação baseada em tokens, comumente utilizado na internet para delegação de acesso. OAuth permite que serviços terceiros acessem informações do usuário em outros sites sem expor a senha. Com OAuth, o usuário se autentica contra um servidor de autorização, recebe um token e, com isso, acessa diversos serviços.
    - Exemplo: Ao fazer login no Airbnb usando credenciais do Google ou Facebook, o OAuth permite essa autenticação segura e simplificada, sem precisar fornecer uma nova senha.
3. **Security Assertions Markup Language (SAML)**: Um padrão XML para troca de informações de autenticação e autorização entre diferentes partes. O SAML permite que um usuário faça login em vários aplicativos com um único nome de usuário e senha, compartilhando com segurança suas credenciais e atributos entre sistemas conectados. Muito usado para autenticação em federação, SAML é essencial para permitir o SSO entre provedores de identidade e serviço.

### Interoperabilidade

A **interoperabilidade** é a capacidade de diferentes plataformas e sistemas trabalharem juntos de forma integrada, permitindo a troca e o uso eficiente de informações. Em IAM, a interoperabilidade garante que diferentes sistemas, como aplicativos baseados na web e autenticações baseadas em diretório, possam compartilhar dados e recursos. Protocolos padrão, como HTTP/HTTPS e LDAP, são adotados para garantir essa compatibilidade entre sistemas e serviços.

### Atestação

A **atestado** no IAM envolve verificar atributos específicos, condições ou credenciais de uma entidade. Essa verificação é realizada por uma fonte ou autoridade confiável, como certificados, tokens, federações ou diretórios. Os meios de atestação incluem:

- **Certificados**: Emitidos por Autoridades Certificadoras, validam a legitimidade das entidades e garantem comunicação segura.
- **Tokens**: Usados em protocolos como OAuth para autenticar identidades e garantir o acesso controlado.
- **Serviços de Federação**: Estabelecem confiança entre domínios, permitindo o compartilhamento de recursos com a confirmação de identidades.
- **Active Directory (AD)**: Gerencia dados de usuários e protege recursos, garantindo a segurança e a integridade dos ambientes de rede.

### Modelos de Controle de Acesso

Um **modelo de controle de acesso** é uma estrutura que assegura que apenas usuários autenticados e autorizados possam acessar os recursos de acordo com suas funções dentro da organização. Abaixo estão os principais modelos de controle de acesso:

### Controle de Acesso Obrigatório (MAC)

O **MAC** é uma estratégia rígida que utiliza níveis de classificação para regular o acesso a informações com base na sensibilidade dos dados e no nível de autorização do usuário. Esses níveis (por exemplo, Top Secret, Secret, Confidential) evitam o acesso não autorizado e protegem informações sensíveis. A gestão de dados no MAC é realizada por meio de funções específicas:

- **Proprietário**: Define a classificação inicial dos dados.
- **Administrador de Dados**: Assegura a precisão e consistência dos dados.
- **Custódio**: Gerencia o armazenamento e a segurança física e técnica dos dados.
- **Administrador de Segurança**: Garante que apenas indivíduos autorizados tenham acesso aos dados.

### Controle de Acesso Baseado em Funções (RBAC)

No **RBAC**, o acesso ao sistema é restrito com base em funções específicas, garantindo que os usuários tenham acesso apenas aos recursos necessários para suas funções. Ele é frequentemente utilizado em departamentos onde funções específicas exigem acesso a determinados recursos, como permitir que apenas alguns funcionários de TI administrem um servidor de e-mail.

### Controle de Acesso Baseado em Atributos (ABAC)

O **ABAC** restringe o acesso com base em atributos específicos do usuário, como departamento, localização, ou nível de segurança. Essa abordagem permite políticas de acesso em um nível granular, proporcionando um controle rigoroso sobre quem pode acessar determinados recursos. Por exemplo, um desenvolvedor de software pode ter atributos de departamento, cargo e localização que determinam suas permissões de acesso, garantindo acesso apenas aos recursos necessários para sua função.

### Controle de Acesso Discricionário (DAC)

No **DAC**, o proprietário do objeto (como um arquivo ou diretório) determina quem pode acessá-lo, geralmente utilizando **Listas de Controle de Acesso** (ACLs). O proprietário pode definir permissões como leitura e escrita para cada usuário ou grupo.

**Exemplo**: Uma designer sênior pode criar arquivos sensíveis e configurar o DAC para conceder permissão de leitura e edição a colegas próximos e permissão de leitura apenas ao cliente, garantindo controle total sobre o acesso.

### Restrições de Hora do Dia

**Restrições de Hora do Dia** permitem definir horários específicos nos quais o acesso ao sistema é permitido. Um exemplo comum é a restrição de acesso a contratados durante o horário comercial, diminuindo o risco de acesso não autorizado fora desse período.

### Princípio do Menor Privilégio

O **Princípio do Menor Privilégio** garante que os usuários tenham apenas o acesso necessário para realizar suas tarefas. Isso reduz a superfície de ataque, limitando o potencial de acesso a sistemas e dados sensíveis a quem realmente precisa.

### Autenticação Multifatorial (MFA)

A **Autenticação Multifatorial (MFA)** adiciona camadas de segurança exigindo múltiplos fatores de verificação, o que dificulta o acesso para usuários não autorizados. Além das senhas, a MFA pode incluir tokens, biometria ou fatores baseados na localização. Isso torna a segurança mais robusta e menos vulnerável a fraudes.

### Implementações da MFA

1. **Biometria**: Usa características físicas ou comportamentais únicas do usuário para autenticação, como impressões digitais ou reconhecimento facial.
2. **Tokens de Autenticação Rígida**: Dispositivos físicos, como cartões inteligentes e chaves de segurança.
3. **Tokens de Autenticação Suave**: Senhas, PINs e autenticadores móveis.

### Fatores de Autenticação

Os **fatores de autenticação** garantem a segurança ao validar a identidade do usuário através de diferentes dimensões. São cinco tipos principais:

1. **Algo que você sabe**: Informação conhecida pelo usuário, como senha ou PIN.
2. **Algo que você possui**: Um item físico, como um token ou cartão inteligente.
3. **Algo que você é**: Características biométricas, como impressão digital ou padrão de voz.
4. **Algo que você faz**: Padrões de comportamento, como a maneira de digitar ou caminhar.
5. **Onde você está**: Verificação de identidade baseada na localização geográfica.

Quando perguntado sobre fatores de autenticação no exame CompTIA Security+ 701, é importante lembrar as seguintes classificações:

- **Fator único**: Combina várias verificações de um único grupo.
- **Fator duplo**: Combina verificações de dois grupos diferentes.
- **Múltiplos fatores**: Combina três ou mais fatores de grupos distintos, garantindo segurança elevada.

### Conceitos de Senhas

Os **conceitos de senhas** incluem práticas recomendadas e diretrizes para criar, gerenciar e usar senhas de forma segura, considerando aspectos como comprimento, complexidade, reutilização e expiração.

### Melhores Práticas para Senhas

1. **Comprimento e Complexidade**: Use senhas longas e diversificadas.
2. **Reutilização**: Evite reutilizar senhas antigas.
3. **Expiração e Idade**: Defina períodos para atualização regular de senhas.
4. **Bloqueio de Conta**: Limite o número de tentativas de login.

**Gerenciadores de Senhas**: São ferramentas que armazenam senhas com segurança, ajudando a manter senhas complexas sem precisar memorizá-las.

### Autenticação Sem Senha

A **Autenticação Sem Senha** representa uma abordagem de segurança avançada que elimina a necessidade de senhas tradicionais, substituindo-as por métodos como biometria, cartões inteligentes, chaves de segurança SSH e outras tecnologias inovadoras para verificação de identidade. Esses métodos dependem de características físicas ou de dispositivos criptografados e podem ser encontrados em exemplos como Touch ID e Face ID em dispositivos Apple, além de cartões inteligentes e chaves SSH que utilizam PINs e certificados para uma autenticação segura.

### Gerenciamento de Acesso Privilegiado (PAM)

O **Gerenciamento de Acesso Privilegiado (PAM)** é uma prática voltada para restringir e proteger contas administrativas, de serviço e de raiz, garantindo que apenas pessoas autorizadas acessem permissões elevadas. O PAM usa credenciais efêmeras, que são de uso único e geralmente têm um prazo limitado. No PAM, as contas de usuário recebem direitos administrativos temporários, de acordo com sua função, e uma senha que não pode ser alterada. Assim que a sessão é encerrada, esses direitos expiram automaticamente.

Para exemplificar como o PAM é configurado, observe a **Figura 19.8**, que demonstra um domínio de usuários comuns e uma "floresta bastionada" onde ficam armazenadas as contas administrativas, unidas por uma confiança do PAM.

### Ferramentas de PAM

Esta seção explora ferramentas essenciais do PAM, como permissões Just-in-Time (JIT), cofres de senhas e credenciais efêmeras, cada uma projetada para aumentar a segurança e o controle no acesso privilegiado:

1. **Permissões Just-in-Time (JIT)**: As permissões são temporárias e concedidas minutos antes de serem necessárias, garantindo acesso por um tempo limitado, reduzindo riscos de privilégios excedentes. O processo de JIT envolve:
    - Solicitação de acesso pelo usuário.
    - Envio da solicitação por um fluxo de aprovação.
    - Concessão de acesso após aprovação por tempo limitado.
    - Revogação automática após o término do período.
2. **Cofre de Senhas**: Armazenamento seguro para senhas de contas privilegiadas, removendo-as do ambiente do Active Directory. Quando uma solicitação é aprovada, uma credencial temporária é liberada.
3. **Credenciais Efêmeras**: São credenciais temporárias de uso único que expiram logo após a conclusão de uma tarefa específica. Isso garante que, mesmo se um invasor obtiver acesso, terá uma janela de tempo muito curta para agir.

Essas ferramentas de PAM garantem maior segurança e controle, protegendo os ativos mais críticos de uma organização.

### Resumo

Este capítulo abordou aspectos importantes de controle de acesso, autenticação e gerenciamento de contas privilegiadas. Explorou o uso de modelos de controle de acesso como o Controle de Acesso Obrigatório (MAC) e o Controle de Acesso Baseado em Funções (RBAC), além de destacar a **Autenticação Multifatorial (MFA)**, com implementações biométricas e chaves de segurança. Foi discutida também a importância de práticas de segurança para senhas e o uso de gerenciadores de senhas. No final, o capítulo apresentou o **Gerenciamento de Acesso Privilegiado (PAM)** e ferramentas como JIT, cofres de senhas e credenciais efêmeras.

O próximo capítulo será o **Capítulo 20: Explicar a importância da automação e orquestração em operações seguras**.

### Objetivos do Exame 4.6

1. **Provisionamento de contas de usuário**: Criação de contas de usuário.
2. **Desprovisionamento de contas de usuário**: Desabilitar ou bloquear contas.
3. **Atribuição de permissões e implicações**: Alocar permissões.
4. **Comprovação de identidade**: Verificar identidades de forma segura.
5. **Federação**: Integrar identidade em sistemas diferentes.
6. **Single Sign-On (SSO)**: Simplificar acesso com um único login.
7. **Controle de Acesso**: Gerenciamento de quem pode acessar o quê.
8. **Autenticação Multifatorial**: Métodos de autenticação avançados, como biometria e chaves de segurança.
9. **Gerenciamento de Acesso Privilegiado**: Ferramentas para proteger acessos elevados.
