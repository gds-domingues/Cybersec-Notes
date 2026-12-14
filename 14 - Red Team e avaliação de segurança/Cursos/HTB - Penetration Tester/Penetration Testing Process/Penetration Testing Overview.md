---
tipo: curso
notion_id: 1c3b843c69aa812eb2eaf02c3d10f461
fonte_url: https://app.notion.com/p/1c3b843c69aa812eb2eaf02c3d10f461
titulo_original: Penetration Testing Overview
caminho_original:
- GDS Defence
- Cursos
- Penetration Tester Course (HTB)
- Nova base de dados
- Penetration Testing Process
- Tópicos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:48:04.933Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/avaliacoes-e-escopo
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Penetration Tester Course (HTB)/Untitled/Penetration Testing Process/Tópicos/Penetration Testing Overview 1c3b843c69aa812eb2eaf02c3d10f461.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Penetration Tester Course (HTB)
modulo: Penetration Testing Process
---
# Penetration Testing Overview

[[14 - Red Team e avaliação de segurança/Cursos/HTB - Penetration Tester/00 - Curso - Penetration Tester Course (HTB)#Penetration Testing Process|Penetration Tester Course (HTB)]]

Categoria: Background & Preparation
Perguntas: Não

A TI é uma parte integral de praticamente todas as empresas. A quantidade de dados críticos e confidenciais armazenados nos sistemas de TI está em constante crescimento, assim como a dependência do funcionamento ininterrupto desses sistemas. Assim, ataques contra redes corporativas, interrupções na disponibilidade dos sistemas e outras formas de causar danos significativos a uma empresa (como ataques de ransomware) estão se tornando cada vez mais comuns. Informações importantes obtidas por meio de violações de segurança e ataques cibernéticos podem ser vendidas a concorrentes, vazadas em fóruns públicos ou usadas para outros fins maliciosos. As falhas de sistema são deliberadamente desencadeadas porque estão se tornando cada vez mais difíceis de neutralizar.

Um *Penetration Test* (Pentest) é uma tentativa de ataque organizada, direcionada e autorizada para testar a infraestrutura de TI e seus defensores a fim de determinar sua suscetibilidade a vulnerabilidades de segurança de TI. Um pentest utiliza métodos e técnicas que atacantes reais usariam. Como *penetration testers*, aplicamos diversas técnicas e análises para avaliar o impacto que uma vulnerabilidade ou cadeia de vulnerabilidades pode ter na confidencialidade, integridade e disponibilidade dos sistemas de TI e dados de uma organização.

O objetivo de um pentest é descobrir e identificar TODAS as vulnerabilidades nos sistemas em análise e melhorar a segurança dos sistemas testados. Outras avaliações, como uma avaliação de *red team*, podem ser baseadas em cenários e focar apenas nas vulnerabilidades usadas para atingir um objetivo específico (como acessar a caixa de e-mail do CEO ou obter uma “bandeira” plantada em um servidor crítico).

### Gestão de Riscos

Em geral, um pentest também faz parte da gestão de riscos de uma empresa. O objetivo principal da gestão de riscos de segurança de TI é identificar, avaliar e mitigar quaisquer riscos potenciais que possam comprometer a confidencialidade, integridade e disponibilidade dos sistemas de informação e dados de uma organização, reduzindo o risco geral a um nível aceitável. Isso inclui identificar ameaças potenciais, avaliar seus riscos e tomar as medidas necessárias para reduzi-los ou eliminá-los. Implementar controles e políticas de segurança apropriados, como controle de acesso e criptografia, é essencial para isso. Com uma gestão adequada dos riscos de segurança de TI, é possível garantir a segurança dos dados.

No entanto, não podemos eliminar todos os riscos. Existe o risco inerente de uma violação de segurança, presente mesmo quando a organização toma todas as medidas razoáveis para gerenciá-lo. Assim, alguns riscos permanecerão. Risco inerente é o nível de risco que existe mesmo quando os controles de segurança adequados estão implementados. As empresas podem aceitar, transferir, evitar ou mitigar riscos de várias maneiras. Por exemplo, podem adquirir seguro para cobrir certos riscos, como desastres naturais ou acidentes. Ao celebrar um contrato, também podem transferir riscos para terceiros, como um fornecedor de serviços. Além disso, podem implementar medidas preventivas para reduzir a probabilidade de certos riscos e, caso ocorram, definir processos para minimizar seu impacto. Instrumentos financeiros, como derivativos, também podem ser usados para reduzir as consequências econômicas de riscos específicos. Todas essas estratégias ajudam a gerenciar os riscos de forma eficaz.

Durante um pentest, preparamos uma documentação detalhada sobre as etapas realizadas e os resultados alcançados. No entanto, é responsabilidade do cliente ou do operador dos sistemas investigados corrigir as vulnerabilidades encontradas. Nosso papel é como consultores confiáveis para relatar vulnerabilidades, fornecer etapas detalhadas de reprodução e recomendar medidas corretivas apropriadas, mas não aplicamos patches ou fazemos alterações no código. É importante notar que um pentest não monitora a infraestrutura ou sistemas de TI, mas fornece uma "foto" momentânea do status de segurança. Esta declaração deve estar refletida no relatório de teste de penetração entregue.

### Avaliação de Vulnerabilidades

A análise de vulnerabilidades é um termo genérico que pode incluir avaliações de vulnerabilidade ou segurança e testes de penetração. Em contraste com um pentest, as avaliações de vulnerabilidade ou segurança são realizadas usando apenas ferramentas automatizadas. Os sistemas são verificados em busca de problemas conhecidos e vulnerabilidades de segurança por meio de ferramentas de varredura como Nessus, Qualys e OpenVAS. Em muitos casos, essas verificações automatizadas não conseguem adaptar os ataques à configuração do sistema-alvo, o que torna os testes manuais realizados por um testador humano experiente essenciais.

Por outro lado, um pentest é uma mistura de testes e validações automatizadas e manuais, realizado após uma extensa coleta de informações, que em grande parte dos casos é manual. Ele é personalizado e ajustado ao sistema sendo testado. O planejamento, a execução e a seleção das ferramentas usadas são muito mais complexos em um pentest. Tanto os pentests quanto outras avaliações de segurança só podem ser realizados após um acordo mútuo entre a empresa contratante e a organização que emprega o *penetration tester*. Isso ocorre porque testes e atividades realizados durante o pentest podem ser tratados como crimes caso o testador não tenha autorização explícita e por escrito para atacar os sistemas do cliente. A organização que solicita o pentest pode apenas solicitar testes contra seus próprios ativos. Caso utilizem terceiros para hospedar sites ou outras infraestruturas, geralmente precisam obter autorização explícita desses terceiros. Empresas como a Amazon, por exemplo, não exigem mais autorização prévia para testar determinados serviços do AWS, mas isso varia de provedor para provedor. Por isso, é sempre melhor confirmar a posse dos ativos com o cliente durante a fase de escopo e verificar se há terceiros que exijam um processo de solicitação formal antes de realizar qualquer teste.

Um pentest bem-sucedido exige uma quantidade significativa de organização e preparação. Deve haver um modelo de processo claro que possamos seguir e, ao mesmo tempo, adaptar às necessidades dos nossos clientes, pois cada ambiente será diferente e terá suas próprias nuances. Em alguns casos, podemos trabalhar com clientes que nunca passaram por um pentest antes, e devemos ser capazes de explicar detalhadamente esse processo para garantir que eles tenham um entendimento claro das atividades planejadas, ajudando-os a delimitar o escopo da avaliação com precisão.

Em princípio, os funcionários não são informados sobre os pentests iminentes. No entanto, os gestores podem decidir informá-los sobre os testes, pois os funcionários têm o direito de saber quando não há expectativa de privacidade.

Como *penetration testers*, podemos encontrar dados pessoais, como nomes, endereços e salários. A melhor prática para cumprir a Lei de Proteção de Dados é manter essas informações em sigilo. Outro exemplo é quando obtemos acesso a um banco de dados com números de cartão de crédito, nomes e códigos CVV. Nesse caso, recomendamos que nossos clientes alterem as senhas e criptografem os dados o quanto antes.

### Métodos de Teste

Uma parte essencial do processo é o ponto de partida a partir do qual realizamos o pentest. Cada pentest pode ser realizado a partir de duas perspectivas diferentes:

**Externo ou Interno**

**Pentest Externo**

Muitos pentests são realizados a partir de uma perspectiva externa ou como um usuário anônimo na internet. A maioria dos clientes quer garantir que estão o mais protegidos possível contra ataques ao perímetro externo da rede. Podemos realizar o teste a partir do nosso próprio *host* (de preferência usando uma conexão VPN para evitar bloqueios pelo ISP) ou de um VPS. Alguns clientes não se importam com a discrição, enquanto outros pedem que procedamos o mais silenciosamente possível para evitar alarmes nos sistemas de IDS/IPS e *firewalls*. Eles podem solicitar uma abordagem furtiva ou "híbrida", onde começamos de forma discreta e gradualmente ficamos "mais ruidosos" para testar a capacidade de detecção deles. Nosso objetivo final é acessar *hosts* externos, obter dados sensíveis ou entrar na rede interna.

**Pentest Interno**

Em contraste com um pentest externo, um pentest interno é realizado dentro da rede corporativa. Esta fase pode ocorrer após a penetração bem-sucedida da rede corporativa pelo pentest externo ou partindo de um cenário de invasão assumida. Pentests internos podem acessar sistemas isolados sem conexão com a internet, o que normalmente exige a presença física nas instalações do cliente.

### Tipos de Teste de Penetração

Independentemente de como começamos o pentest, o tipo de teste desempenha um papel importante, pois determina a quantidade de informação disponível. Podemos resumir os tipos da seguinte forma:

- **Blackbox**: Informações mínimas. Apenas dados essenciais, como endereços IP e domínios, são fornecidos.
- **Greybox**: Informações adicionais. Dados como URLs específicas, nomes de *host*, sub-redes, etc., são fornecidos.
- **Whitebox**: Informações máximas. Tudo é revelado, dando uma visão interna da estrutura completa para preparar um ataque com informações internas, incluindo configurações detalhadas, credenciais de administrador, código-fonte, etc.
- **Red-Teaming**: Pode incluir testes físicos e engenharia social, combinável com qualquer um dos tipos acima.
- **Purple-Teaming**: Também pode ser combinado com qualquer um dos tipos anteriores, com foco em trabalhar em conjunto com os defensores.

Quanto menos informações fornecidas, mais complexo e longo será o processo. Por exemplo, em um pentest *blackbox*, primeiro precisamos obter uma visão geral dos servidores, *hosts* e serviços presentes na infraestrutura, especialmente se redes inteiras estiverem sendo testadas. Esse tipo de reconhecimento pode demandar bastante tempo, principalmente se o cliente solicitar uma abordagem furtiva.

### Tipos de Ambientes de Teste

Além do método e do tipo de teste, outra consideração é o que deve ser testado, o que pode ser resumido nas seguintes categorias:

- **Rede**
- **Aplicação Web**
- **Aplicativo Móvel**
- **API**
- **Clientes Espessos (Thick Clients)**
- **IoT**
- **Nuvem (Cloud)**
- **Código Fonte**
- **Segurança Física**
- **Funcionários**
- **Hosts**
- **Servidores**
- **Políticas de Segurança**
- **Firewalls**
- **IDS/IPS**

É importante notar que essas categorias frequentemente se sobrepõem. Dependendo do tipo de teste a ser realizado, todos os componentes listados podem ser incluídos. Agora, vamos nos aprofundar no Processo de Penetração para ver como cada fase é decomposta e depende da anterior.
