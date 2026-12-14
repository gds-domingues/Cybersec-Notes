---
tipo: curso
notion_id: 1c3b843c69aa81fba881e75cb106e5de
fonte_url: https://app.notion.com/p/1c3b843c69aa81fba881e75cb106e5de
titulo_original: The data lifecycle
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Google Cybersecurity Certificate
- Assets, Threats, and Vulnerabilities V
- Module II
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:00.843Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/curso
- origem/gds-defence
- tema/ciclo-de-vida-dos-dados
- estudo/aula
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_16
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Confirmar integridade frente à fonte e revisar a cobertura de criação, uso, retenção e descarte dos dados.
areas_de_origem:
- 11 - Segurança de dados e privacidade
papel_estudo: aula
curso: Google Cybersecurity Certificate
modulo: 05 - Ativos e ameaças · Módulo II
areas_relacionadas:
- area/seguranca-de-dados-e-privacidade
---
# The data lifecycle

[[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/00 - Curso - Google Cybersecurity Certificate#05 - Ativos e ameaças · Módulo II|Google Cybersecurity Certificate]]  ·  [[11 - Segurança de dados e privacidade/Mapa - Segurança de dados e privacidade|Segurança de dados e privacidade]]

<b>Ciclo de Vida dos Dados: Protegendo Informações Cruciais</b>

Organizações de todos os tamanhos lidam com uma grande quantidade de dados que precisam ser mantidos em sigilo. Você aprendeu que os dados podem ser vulneráveis, estejam eles em repouso, em uso ou em trânsito. Independentemente do estado em que se encontram, as informações devem ser mantidas privadas limitando o acesso e a autorização.

Na segurança, as vulnerabilidades de dados são frequentemente mapeadas em um modelo conhecido como ciclo de vida dos dados. Cada estágio do ciclo de vida dos dados desempenha um papel importante nos controles de segurança estabelecidos para manter a tríade CIA das informações. Nesta leitura, você aprenderá sobre o ciclo de vida dos dados, os planos que determinam como os dados são protegidos e os tipos específicos de dados que exigem atenção especial.

---

<b>Ciclo de Vida dos Dados</b>

O ciclo de vida dos dados é um modelo importante considerado pelas equipes de segurança ao proteger as informações. Ele influencia como eles estabelecem políticas alinhadas com os objetivos de negócios. Além disso, desempenha um papel crucial nas tecnologias que as equipes de segurança usam para tornar as informações acessíveis.

Em geral, o ciclo de vida dos dados tem cinco estágios. Cada um descreve como os dados fluem por uma organização desde o momento em que são criados até não serem mais úteis:

1. <b>Coleta</b>
2. <b>Armazenamento</b>
3. <b>Uso</b>
4. <b>Arquivamento</b>
5. <b>Destruição</b>

Proteger informações em cada estágio desse processo descreve a necessidade de mantê-las acessíveis e recuperáveis caso algo dê errado.

---

<b>Governança de Dados</b>

Empresas lidam com quantidades massivas de dados todos os dias, constantemente coletando informações de fontes internas e externas. Uma abordagem estruturada para gerenciar todos esses dados é a melhor maneira de mantê-los privados e seguros.

A governança de dados é um conjunto de processos que define como uma organização gerencia informações. A governança geralmente inclui políticas que especificam como manter os dados privados, precisos, disponíveis e seguros durante todo o seu ciclo de vida.

A governança eficaz de dados é uma atividade colaborativa que depende das pessoas. As políticas de governança de dados geralmente categorizam indivíduos em funções específicas:

- <b>Proprietário de Dados:</b> a pessoa que decide quem pode acessar, editar, usar ou destruir suas informações.
- <b>Guardião de Dados:</b> qualquer pessoa ou coisa responsável pelo manuseio, transporte e armazenamento seguro de informações.
- <b>Zelador de Dados:</b> a pessoa ou grupo que mantém e implementa políticas de governança de dados estabelecidas por uma organização.

Empresas armazenam, movem e transformam dados usando uma ampla gama de sistemas de TI. As políticas de governança de dados frequentemente atribuem responsabilidade aos proprietários, guardiões e zeladores de dados.

<i>Nota: Como guardião de dados, você será principalmente responsável por manter regras de segurança e privacidade para a sua organização.</i>

---

<b>Protegendo Dados em Cada Estágio</b>

A maioria dos planos de segurança inclui uma política específica que detalha como as informações serão gerenciadas em toda a organização. Isso é conhecido como uma política de governança de dados. Esses documentos definem claramente os procedimentos a serem seguidos para participar na manutenção da segurança dos dados. Eles estabelecem limites sobre quem ou o que pode acessar os dados. Profissionais de segurança desempenham um papel importante na governança de dados. Como guardião de dados, você será responsável por garantir que os dados não sejam danificados, roubados ou mal utilizados.

---

<b>Informações Legalmente Protegidas</b>

Os dados são mais do que apenas um monte de 1s e 0s processados por um computador. Os dados podem representar pensamentos pessoais, ações e escolhas de alguém. Eles podem representar uma compra, uma decisão médica sensível e tudo mais. Por esse motivo, os proprietários de dados devem ser aqueles que decidem se desejam ou não compartilhar seus dados. Como profissional de segurança, é essencial respeitar sempre as decisões de privacidade dos dados de uma pessoa.

Proteger dados pode ser desafiador, em grande parte porque os proprietários de dados geram mais dados do que podem gerenciar. Como resultado, guardiões e zeladores de dados às vezes carecem de instruções diretas e explícitas sobre como lidar com tipos específicos de dados. Governos e outras agências reguladoras preencheram essa lacuna criando regras que especificam os tipos de informações que as organizações devem proteger por padrão:

- <b>PII (Informações Pessoais Identificáveis):</b> Qualquer informação usada para inferir a identidade de um indivíduo. Refere-se a informações que podem ser usadas para entrar em contato ou localizar alguém.
- <b>PHI (Informações Protegidas de Saúde):</b> Nos EUA, é regulamentado pela Lei de Portabilidade e Responsabilidade de Seguro Saúde (HIPAA), que define PHI como "informações que se relacionam com o passado, presente ou futuro estado físico ou mental de um indivíduo". Na UE, a PHI tem uma definição semelhante, mas é regulamentada pelo Regulamento Geral de Proteção de Dados (GDPR).
- <b>SPII (Informações Pessoais Identificáveis Sensíveis):</b> Um tipo específico de PII que está sujeito a diretrizes de manuseio mais rígidas. O "S" significa sensível, indicando que este é um tipo de informação pessoal identificável que só deve ser acessado com base na necessidade, como um número de conta bancária ou credenciais de login.

Em geral, é importante proteger todos os tipos de informações pessoais contra uso e divulgação não autorizados.

---

<b>Principais Conclusões</b>

Manter informações privadas nunca foi tão importante. Muitas organizações têm políticas de governança de dados que detalham como planejam proteger informações sensíveis. Como guardião de dados, você desempenhará um papel fundamental em manter as informações acessíveis e seguras durante todo o seu ciclo de vida. Existem vários tipos de informações e controles que você encontrará no campo. Conforme você avança neste curso, aprenderá mais sobre os principais controles de segurança que mantêm os dados privados.

[Original no Notion](https://app.notion.com/p/1c3b843c69aa81fba881e75cb106e5de)
