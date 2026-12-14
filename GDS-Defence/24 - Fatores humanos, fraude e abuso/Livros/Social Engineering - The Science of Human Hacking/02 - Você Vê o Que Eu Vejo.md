---
tipo: referência
notion_id: 1c3b843c69aa818386fbc2404e1e156b
fonte_url: https://app.notion.com/p/1c3b843c69aa818386fbc2404e1e156b
titulo_original: Você Vê o Que Eu Vejo?
caminho_original:
- GDS Defence
- Conteúdo
- 'Biblioteca '
- Biblioteca
- Social Engineering - The Science of Human Hacking
- Capítulos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:46:52.314Z'
tags:
- area/fatores-humanos-fraude-e-abuso
- tipo/referencia
- origem/gds-defence
- estudo/capitulo
- tema/conscientizacao
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Biblioteca/Biblioteca/Social Engineering - The Science of Human Hacking/Capítulos/Você Vê o Que Eu Vejo 1c3b843c69aa818386fbc2404e1e156b.md
cobertura_conteudo: completa
responsavel: gds_area_24
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar tecnicamente conceitos e recomendações de engenharia social/phishing e cotejar com a fonte original para confirmar escopo.
papel_estudo: capitulo
obra: Social Engineering - The Science of Human Hacking
capitulo: 2
ordem_leitura: 4
---
# 02 - Você Vê o Que Eu Vejo

[[24 - Fatores humanos, fraude e abuso/Livros/Social Engineering - The Science of Human Hacking/00 - Índice - Social Engineering - The Science of Human Hacking|Social Engineering - The Science of Human Hacking]]  ·  [[24 - Fatores humanos, fraude e abuso/Livros/Social Engineering - The Science of Human Hacking/01 - Um Olhar no Novo Mundo da Engenharia Social Profissional|← Anterior]]  ·  [[24 - Fatores humanos, fraude e abuso/Livros/Social Engineering - The Science of Human Hacking/03 - Perfilando Pessoas Através da Comunicação|Próximo →]]

Capítulo: 2

### Inteligência de Fontes Abertas (OSINT)

**OSINT** significa Open Source Intelligence (Inteligência de Fonte Aberta), e é a "sangue vital" da engenharia social. A informação é o ponto de partida e suporte de todas as interações na engenharia social. Como a **OSINT** é crucial para nós, engenheiros sociais, é vital que você entenda as diferentes maneiras de obter informações sobre seus alvos.

Independentemente de como você obtém **OSINT**, você precisa ter uma ideia clara do que está procurando. Isso pode parecer simples, mas não é tão fácil quanto parece. Você não pode simplesmente dizer: "Quero todas as informações sobre o alvo." Cada tipo de informação tem um valor diferente, e o que é valioso pode mudar dependendo do tipo de ataque que você deseja realizar.

### Um Exemplo do Mundo Real de Coleta de OSINT

Para dar uma perspectiva, de acordo com o site [www.worldwidewebsize.com](http://www.worldwidewebsize.com/), existem mais de 4,48 bilhões de sites indexados. Isso não conta sites não indexados, aqueles na deep web ou dark web, e assim por diante. O tráfego anual de internet no mundo chegou a 1,3 zettabytes (isso é 1,300,000,000,000,000,000,000 bytes). Algumas fontes indicam que a internet pode conter até 10 yottabytes de dados.

Aqui está um **fato curioso**: O yottabyte foi nomeado em homenagem ao personagem Yoda de Star Wars, e há categorias de números ainda maiores e com nomes mais estranhos, como **shilentnobyte** e **domegemegrottebyte**.

Agora que você entende o imenso tamanho da internet e a quantidade de informações disponíveis, pode começar a imaginar como deve ser organizada a coleta de **OSINT**.

### OSINT Não Técnica

Nem toda coleta de **OSINT** envolve o uso de ferramentas avançadas. Muito pode ser aprendido através da observação atenta e do uso de habilidades de comunicação. Aqui estão algumas perguntas que você pode fazer a si mesmo ao observar um alvo:

- Quais mídias sociais essa pessoa usa?
- Quais são seus hobbies ou interesses?
- Onde essa pessoa costuma passar as férias?
- Qual o nível de educação dela?

Ao coletar **OSINT** não técnica, é importante lembrar que seu objetivo é construir um perfil de seu alvo que possa ser usado para engajar uma conversa ou obter informações mais críticas.

### Habilidades de Observação

No campo da **engenharia social**, habilidades de observação desempenham um papel crucial. Coletar informações através da observação pode revelar detalhes importantes sobre o comportamento, hábitos e preferências de uma pessoa. Essas pequenas pistas podem ser usadas para criar um ataque mais eficaz. Por exemplo:

- Que tipo de dispositivo o alvo está usando?
- Ele está usando algum software específico?
- Qual é o ambiente de trabalho ao redor da pessoa?

Esses pequenos detalhes, quando combinados, podem formar um quadro mais completo de como abordar o alvo e o que usar em um ataque de **phishing** ou **vishing**.

### Técnicas de Coleta de OSINT Técnica

**OSINT técnica** envolve o uso de ferramentas digitais e motores de busca para encontrar informações públicas na internet. Aqui estão alguns métodos:

- **Pipl.com**: Este site permite pesquisar por nomes, apelidos e outras informações que possam estar associadas ao seu alvo. Ele agrega dados de diferentes fontes, como redes sociais e outros registros públicos.
- **Google**: Como engenheiro social, o Google é uma ferramenta essencial para buscar informações que podem ser usadas em ataques. Buscas específicas podem revelar detalhes como metadados de arquivos, informações pessoais vazadas e até mesmo bancos de dados acessíveis.

### Metadados e Como Usá-los

Metadados são informações ocultas armazenadas em arquivos, como fotos ou documentos, que podem revelar detalhes sobre quando e onde o arquivo foi criado. Em um exemplo dado, uma simples foto carregada em uma rede social com o GPS ativado pode fornecer coordenadas exatas sobre onde a pessoa estava quando tirou a foto. Isso pode ser utilizado para criar um ataque altamente direcionado.

---

Agora que cobrimos os conceitos básicos de **OSINT** e como ela pode ser usada na engenharia social, vamos nos aprofundar no uso de ferramentas específicas e técnicas avançadas de coleta de informações em capítulos futuros.

### Ferramentas de Coleta de OSINT Técnica

Agora que você compreende a importância do **OSINT**, vamos falar sobre algumas das ferramentas mais poderosas que um engenheiro social pode usar para coletar informações.

1. **Google Hacking**: O **Google Hacking**, também conhecido como **Google Dorking**, envolve a utilização de operadores avançados de busca no Google para encontrar informações que não deveriam ser acessíveis publicamente. Isso pode incluir arquivos confidenciais, senhas ou metadados que foram indexados acidentalmente. Operadores comuns incluem:
    - `filetype:` para buscar tipos específicos de arquivos (por exemplo, `filetype:pdf` para buscar apenas arquivos PDF);
    - `site:` para restringir a busca a um domínio específico (por exemplo, `site:empresa.com`);
    - `intitle:` ou `inurl:` para procurar palavras no título ou na URL de uma página.
    
    Exemplo: Você pode usar o operador `filetype:xls` para encontrar planilhas do Excel expostas online, muitas vezes contendo dados sensíveis.
    
2. **Maltego**: **Maltego** é uma ferramenta de visualização de dados que ajuda a mapear redes de informações, conexões entre pessoas, domínios, endereços IP e outras entidades. Ao usar o **Maltego**, você pode ver como diferentes elementos se conectam e obter uma visão mais clara das relações entre pessoas e organizações.
3. **Shodan**: Conhecido como "o motor de busca para dispositivos conectados à internet", **Shodan** permite que você encontre câmeras de segurança, servidores, roteadores e outros dispositivos que estão publicamente acessíveis. Um engenheiro social pode usar o **Shodan** para identificar dispositivos vulneráveis ou mal configurados que podem ser usados para ataques de engenharia social.
4. **Recon-ng**: **Recon-ng** é uma estrutura para realizar reconhecimento. Ele permite automatizar a coleta de **OSINT** e realizar uma varredura em várias fontes ao mesmo tempo. Com **Recon-ng**, você pode agregar dados de APIs de terceiros, como aquelas usadas em redes sociais, para obter um perfil detalhado do seu alvo.

### Exemplo de Como o OSINT Conduz ao Sucesso

Vamos considerar um exemplo prático de como as ferramentas e técnicas de **OSINT** podem ser usadas em um ataque de engenharia social:

Imagine que seu alvo é uma empresa de médio porte. Você começa a coletar **OSINT** sobre a empresa usando **Google Hacking** para procurar por arquivos abertos. Ao realizar a busca, você encontra um documento de política interna em formato PDF que contém metadados indicando o nome e o cargo de um funcionário-chave. A partir desse nome, você utiliza o **Pipl.com** para encontrar o perfil desse funcionário nas redes sociais. Lá, você descobre que ele gosta de postar sobre suas viagens e compromissos pessoais.

Agora você pode usar essa informação para criar um **pretexto** (ou seja, uma identidade falsa ou uma história plausível) para enganar esse funcionário. Por exemplo, sabendo que ele está viajando para uma conferência, você pode enviar um e-mail de **phishing** disfarçado como uma notificação da conferência, pedindo que ele faça login em um site falso para confirmar sua presença.

Esse é o poder do **OSINT**: transformar informações aparentemente inofensivas em algo que pode ser utilizado para comprometer a segurança de uma empresa ou indivíduo.

### Usando OSINT para Pretexting

O uso de **OSINT** para a criação de pretextos é uma das habilidades mais importantes que um engenheiro social pode desenvolver. Um **pretexto** bem construído pode fazer com que o alvo confie no atacante sem questionar. Para criar um pretexto eficaz, você precisa entender as motivações, interesses e pontos fracos do seu alvo, todos revelados através da coleta de **OSINT**.

Por exemplo, ao descobrir que um executivo de alto escalão tem um interesse específico em uma determinada caridade ou causa social, você pode se apresentar como representante dessa instituição. Com isso, é possível pedir informações pessoais sob o pretexto de uma "doação especial" ou algo relacionado à causa.

Aqui estão algumas perguntas que podem ajudá-lo a construir um bom pretexto a partir de **OSINT**:

- Quais são os hobbies do alvo?
- Ele tem algum envolvimento público em organizações ou caridades?
- Quais eventos ou conferências ele costuma participar?
- Quais são suas conexões sociais e profissionais?

### Privacidade e Prevenção de Exposição

Como o **OSINT** envolve a coleta de informações públicas, é essencial que indivíduos e empresas tomem medidas para proteger suas informações. Aqui estão algumas dicas para reduzir a exposição pública de dados sensíveis:

- Revise as configurações de privacidade nas redes sociais.
- Limite o compartilhamento de informações pessoais em blogs, perfis públicos e outras plataformas online.
- Monitore regularmente a presença digital da empresa ou indivíduo para garantir que dados sensíveis não estejam expostos.
- Use ferramentas de remoção de metadados antes de carregar arquivos online.

### O Risco de Exposição de Informações Pessoais

Agora que discutimos como usar **OSINT** para coletar informações, é importante entender os riscos associados à exposição de dados pessoais e como a engenharia social pode explorá-los. Em muitos casos, as pessoas não percebem a quantidade de informações que estão publicamente acessíveis e que podem ser usadas para ataques.

Um exemplo clássico são as redes sociais. Informações aparentemente inofensivas, como a localização em uma foto de férias, podem ser combinadas com outras pistas para montar um perfil completo do alvo. Se o engenheiro social souber que a pessoa está fora da cidade, isso pode ser explorado em um ataque de **vishing** (phishing por voz), onde o atacante liga se passando por alguém confiável e pede informações confidenciais, como detalhes de acesso a uma conta bancária ou senha de sistemas corporativos.

Aqui estão alguns exemplos de como as informações podem ser coletadas e usadas contra um alvo:

- **Localizações geográficas**: Metadados de imagens podem conter coordenadas GPS. Isso pode ser usado para confirmar a localização do alvo e criar um ataque de pretexto específico para a região em que ele se encontra.
- **Relacionamentos pessoais**: As conexões do alvo em redes sociais podem revelar familiares ou amigos próximos. Um atacante pode se passar por um amigo ou parente e pedir um "favor" que envolva a revelação de informações confidenciais.
- **Preferências e comportamentos**: Gostos e atividades postadas online (como hobbies, eventos frequentados ou causas apoiadas) podem ser usados para construir confiança. O atacante pode fingir ter os mesmos interesses para se aproximar do alvo.

### Exemplos de Coleta de OSINT em Ação

**Exemplo 1: Phishing Avançado**

Imagine que você encontrou informações sobre um funcionário da área de TI de uma empresa-alvo através de suas redes sociais. Ele mencionou que está assistindo a uma conferência de cibersegurança no final de semana. Usando **OSINT**, você descobre o site oficial da conferência e, com essa informação, cria um e-mail falso convidando-o a "atualizar seus dados de inscrição". Ao clicar no link, ele acessa um site que coleta suas credenciais corporativas.

Este é um exemplo claro de como a coleta de **OSINT** sobre atividades pessoais pode ser usada para direcionar ataques de **phishing** altamente eficazes.

**Exemplo 2: Pretexting em Chamadas Telefônicas**

Você está tentando obter informações de um fornecedor terceirizado de uma grande empresa. Usando **Google Dorking**, você descobre uma planilha de Excel pública que lista fornecedores aprovados e seus contatos. Agora, com essas informações, você pode ligar para o fornecedor fingindo ser um funcionário da empresa e solicitar detalhes confidenciais, como credenciais de acesso ou informações de entrega de produtos.

Esse é um exemplo de como **OSINT** técnico pode ser combinado com habilidades de **vishing** para manipular terceiros e conseguir informações valiosas.

### Ferramentas Populares de OSINT

Existem diversas ferramentas disponíveis para engenheiros sociais coletarem **OSINT** de maneira eficaz. Aqui estão algumas das mais populares e como usá-las:

1. **TheHarvester**: Ferramenta de código aberto que coleta informações públicas sobre empresas, como domínios, endereços de e-mail e subdomínios. Ela vasculha fontes como motores de busca, servidores de e-mail e outros bancos de dados públicos.
2. **SpiderFoot**: Uma ferramenta automatizada para a coleta de **OSINT** que realiza uma ampla gama de buscas sobre o alvo, como endereços de IP, e-mails, nomes de domínio e informações sobre redes sociais.
3. **Whois Lookup**: Permite que você obtenha informações sobre o proprietário de um domínio, incluindo detalhes de contato e registros de servidores. Com isso, você pode mapear quem está por trás de um site específico e obter mais informações para um ataque.
4. **LinkedIn**: Uma ferramenta poderosa para coletar informações de perfis profissionais. Aqui, você pode descobrir as conexões de um alvo, seu histórico de trabalho e até mesmo dados sobre os projetos nos quais está envolvido. Isso pode ser extremamente útil para planejar ataques de **pretexting** ou **phishing**.

### O Papel do OSINT na Engenharia Social Profissional

A coleta de **OSINT** não apenas ajuda a entender os alvos, mas também é essencial para o desenvolvimento de um pretexto convincente. Cada peça de informação é uma parte importante do quebra-cabeça que permite ao engenheiro social ganhar a confiança do alvo.

Por exemplo, em um ataque de **phishing**, as chances de sucesso aumentam dramaticamente se o e-mail parecer personalizado e relevante para o alvo. Isso só é possível se você tiver coletado informações detalhadas sobre o indivíduo ou empresa em questão.

Além disso, **OSINT** desempenha um papel fundamental na identificação de vulnerabilidades em sistemas corporativos. Uma busca simples pode revelar senhas fracas, dados de configuração mal protegidos ou arquivos de backup acessíveis publicamente.

### Prevenção e Mitigação de Ataques Baseados em OSINT

Como as informações públicas são a base da **OSINT**, proteger essas informações é essencial para evitar ataques de engenharia social. Aqui estão algumas práticas recomendadas para indivíduos e organizações:

- **Monitoramento contínuo da presença online**: Use ferramentas de monitoramento para rastrear quando informações sobre sua empresa ou seus funcionários são publicadas online. Isso pode ajudar a identificar vazamentos de dados ou exposições acidentais de arquivos.
- **Remoção de metadados**: Antes de compartilhar qualquer arquivo online, use ferramentas de remoção de metadados para garantir que detalhes confidenciais, como localização ou informações de criação de arquivos, não sejam incluídos.
- **Configurações de privacidade**: Revise as configurações de privacidade em plataformas de redes sociais para garantir que apenas informações essenciais sejam públicas. Isso inclui restringir o acesso a perfis e postagens a amigos ou colegas de confiança.
- **Treinamento de conscientização**: Tanto indivíduos quanto organizações devem estar cientes dos riscos de compartilhar informações públicas. Treinamentos regulares sobre segurança cibernética podem ajudar a identificar e mitigar esses riscos.

### Conclusão

O **OSINT** é uma parte essencial de qualquer ataque de engenharia social bem-sucedido. A coleta meticulosa de informações permite que os engenheiros sociais desenvolvam pretextos convincentes, lancem ataques personalizados e, finalmente, comprometam a segurança de um alvo. No entanto, o mesmo poder que faz do **OSINT** uma ferramenta tão eficaz para atacantes também pode ser utilizado por defensores para identificar vulnerabilidades e proteger informações sensíveis.

Ao longo deste capítulo, vimos como as ferramentas e técnicas de **OSINT** podem ser aplicadas na prática, desde o Google Dorking até ferramentas como **Maltego** e **Shodan**. Nos próximos capítulos, exploraremos como essas informações coletadas podem ser usadas para criar pretextos, desenvolver ataques e realizar defesas robustas contra ameaças de engenharia social.

## Perguntas Extra

- O que é OSINT e por que é essencial para a engenharia social?
- Quais são as principais fontes de informações abertas que um engenheiro social pode explorar?
- Como a observação de comportamentos não técnicos pode ajudar na coleta de informações?
- Por que a linha de base emocional é importante ao analisar comportamentos de um alvo?
- O que são metadados e como eles podem ser usados em um ataque de engenharia social?
- Como o Google Hacking pode ser utilizado para encontrar informações sensíveis?
- Qual a importância da documentação durante a fase de coleta de OSINT?
- Como ferramentas como Shodan podem ser usadas para identificar dispositivos vulneráveis?
- Quais os riscos de exposição de informações pessoais em redes sociais?
- Qual é a relação entre o desenvolvimento de pretextos e a coleta de OSINT?
- Como o LinkedIn pode ser usado para criar perfis detalhados de um alvo?
- Qual o papel do Recon-ng na automação da coleta de OSINT?
- Como as mudanças no comportamento digital podem afetar a coleta de OSINT?
- Por que é essencial remover metadados antes de compartilhar arquivos online?
- Como simulações e exercícios podem ajudar a fortalecer a segurança contra ataques baseados em OSINT?
