---
tipo: curso
notion_id: 1c3b843c69aa8121b7ccffd0978f470c
fonte_url: https://app.notion.com/p/1c3b843c69aa8121b7ccffd0978f470c
titulo_original: Introduction
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Introduction to Web Applications
- Intro Web Application Notes
tags_originais:
- Introduction
ultima_edicao_origem: '2025-03-27T17:42:17.389Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Introduction to Web Applications/Intro Web Application Notes/Introduction 1c3b843c69aa8121b7ccffd0978f470c.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 08 - Segurança de aplicações e produtos
papel_estudo: aula
curso: Bug Bounty Course
modulo: Introduction to Web Applications
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Introduction

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Introduction to Web Applications|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Introduction
Página: 1

**Aplicações Web: Uma Visão Geral**

As **aplicações web** são aplicações interativas que funcionam nos navegadores da web. Essas aplicações geralmente adotam uma **arquitetura cliente-servidor** para funcionar e lidar com interações. Elas tipicamente possuem componentes de **front-end** (ou seja, a interface do site, ou "o que o usuário vê") que rodam no lado do cliente (navegador) e outros componentes de **back-end** (código-fonte da aplicação web) que rodam no lado do servidor (servidor de back-end/bancos de dados).

Isso permite que organizações hospedem aplicações poderosas com controle quase completo em tempo real sobre seu design e funcionalidade, ao mesmo tempo em que são acessíveis em todo o mundo. Alguns exemplos de aplicações web típicas incluem serviços de email online como o Gmail, varejistas online como a Amazon e processadores de texto online como o Google Docs.

![[99 - Anexos/GDS Defence/attachments/fb449af5-4ce4-48d3-b46e-e10c41b86af1/Untitled.png]]

**Aplicações Web: Acesso Universal e Desenvolvimento Democrático**

As **aplicações web** não são exclusivas de gigantes como Google ou Microsoft, mas podem ser desenvolvidas por qualquer desenvolvedor web e hospedadas online em qualquer um dos serviços de hospedagem comuns, para serem utilizadas por qualquer pessoa na internet. É por isso que hoje temos milhões de aplicações web espalhadas pela internet, com bilhões de usuários interagindo com elas todos os dias.

**Aplicações Web vs. Websites**
No passado, interagíamos com websites estáticos que não podem ser alterados em tempo real. Isso significa que os websites tradicionais eram criados de forma estática para representar informações específicas, e essas informações não mudavam com nossa interação. Para alterar o conteúdo do website, a página correspondente tinha que ser editada pelos desenvolvedores manualmente. Esses tipos de páginas estáticas não contêm funções e, portanto, não produzem alterações em tempo real. Esse tipo de website também é conhecido como Web 1.0.

![[99 - Anexos/GDS Defence/attachments/7a6423dc-8d45-4ee4-97cc-5ba331e0f4cc/Untitled.png]]

**Aplicações Web vs. Websites**

Por outro lado, a maioria dos sites executa aplicações web, ou Web 2.0, apresentando conteúdo dinâmico com base na interação do usuário. Outra diferença significativa é que as aplicações web são totalmente funcionais e podem realizar várias funcionalidades para o usuário final, enquanto os sites não possuem esse tipo de funcionalidade. Outras diferenças chave entre sites tradicionais e aplicações web incluem:

1. **Modularidade**: As aplicações web são modulares, o que significa que podem ser compostas por diferentes componentes que funcionam de forma independente.
2. **Compatibilidade com diferentes tamanhos de tela**: As aplicações web podem ser executadas em qualquer tamanho de tela, desde dispositivos móveis até desktops.
3. **Compatibilidade com qualquer plataforma sem otimização**: As aplicações web podem ser executadas em qualquer plataforma sem a necessidade de otimização específica para cada uma.

**Aplicações Web vs. Aplicações Nativas de Sistema Operacional**

Ao contrário das aplicações nativas de sistema operacional (SO nativo), as aplicações web são independentes de plataforma e podem ser executadas em um navegador em qualquer sistema operacional. Essas aplicações web não precisam ser instaladas no sistema do usuário, pois são executadas remotamente no servidor remoto e, portanto, não consomem espaço no disco rígido do usuário final.

Uma vantagem das aplicações web sobre as aplicações nativas de SO é a unidade de versão. Todos os usuários que acessam uma aplicação web usam a mesma versão e a mesma aplicação web, que pode ser continuamente atualizada e modificada sem precisar enviar atualizações para cada usuário. As aplicações web podem ser atualizadas em um único local (servidor web) sem desenvolver compilações diferentes para cada plataforma, o que reduz drasticamente os custos de manutenção e suporte, eliminando a necessidade de comunicar as mudanças para todos os usuários individualmente.

Por outro lado, as aplicações nativas de SO têm certas vantagens sobre as aplicações web, principalmente sua velocidade de operação e a capacidade de utilizar bibliotecas e hardware nativos do sistema operacional. Como as aplicações nativas são construídas para utilizar bibliotecas nativas do SO, elas carregam e interagem muito mais rapidamente. Além disso, as aplicações nativas geralmente são mais capazes do que as aplicações web, pois possuem uma integração mais profunda com o sistema operacional e não estão limitadas às capacidades do navegador apenas.

Mais recentemente, no entanto, as aplicações web híbridas e progressivas estão se tornando mais comuns. Elas utilizam frameworks modernos para executar aplicações web utilizando as capacidades e recursos nativos do SO, tornando-as mais rápidas do que as aplicações web regulares e mais capazes.

**Distribuição de Aplicações Web**

Existem muitas aplicações web de código aberto usadas por organizações em todo o mundo que podem ser personalizadas para atender às necessidades de cada organização. Algumas aplicações web de código aberto comuns incluem:

1. WordPress
2. OpenCart
3. Joomla

Também existem aplicações web proprietárias 'de código fechado', que geralmente são desenvolvidas por uma determinada organização e depois vendidas para outra organização ou usadas por organizações por meio de um modelo de plano de assinatura. Algumas aplicações web de código fechado comuns incluem:

1. Wix
2. Shopify
3. DotNetNuke

**Riscos de Segurança das Aplicações Web**

Os ataques a aplicações web são prevalentes e representam um desafio para a maioria das organizações com presença na web, independentemente do seu tamanho. Afinal, elas geralmente são acessíveis de qualquer país por qualquer pessoa com uma conexão à internet e um navegador da web e geralmente oferecem uma vasta superfície de ataque. Existem muitas ferramentas automatizadas para escanear e atacar aplicações web que, nas mãos erradas, podem causar danos significativos. À medida que as aplicações web se tornam mais complicadas e avançadas, também aumenta a possibilidade de vulnerabilidades críticas serem incorporadas ao seu design.

Um ataque bem-sucedido a uma aplicação web pode resultar em perdas significativas e interrupções massivas nos negócios. Como as aplicações web são executadas em servidores que podem hospedar outras informações sensíveis e geralmente também estão vinculadas a bancos de dados que contêm dados sensíveis de usuários ou corporativos, todos esses dados podem ser comprometidos se um site for atacado com sucesso. Portanto, é fundamental para qualquer empresa que utiliza aplicações web testar adequadamente essas aplicações em busca de vulnerabilidades e corrigi-las rapidamente, enquanto testa se o patch corrige a falha e não introduz inadvertidamente novas falhas.

Os testes de penetração em aplicações web são uma habilidade cada vez mais crítica de se aprender. Qualquer organização que deseje proteger suas aplicações web voltadas para a internet (e internas) deve passar por testes frequentes de aplicações web e implementar práticas de codificação segura em cada estágio do ciclo de desenvolvimento. Para testar adequadamente as aplicações web, precisamos entender como elas funcionam, como são desenvolvidas e que tipo de risco existe em cada camada e componente da aplicação, dependendo das tecnologias em uso.

Sempre nos deparamos com várias aplicações web que são projetadas e configuradas de forma diferente. Um dos métodos mais atuais e amplamente utilizados para testar aplicações web é o OWASP Web Security Testing Guide.

<u>Um dos procedimentos mais comuns é começar revisando os componentes front-end de uma aplicação web, como HTML, CSS e JavaScript (também conhecido como a trindade front-end),</u> e tentar encontrar vulnerabilidades como Exposição de Dados Sensíveis e Cross-Site Scripting (XSS). Uma vez que todos os componentes front-end são testados minuciosamente, normalmente <u>revisamos a funcionalidade principal da aplicação web e a interação entre o navegador e o servidor web para enumerar as tecnologias que o servidor web utiliza e buscar falhas exploráveis.</u> Normalmente, avaliamos as aplicações web de uma perspectiva não autenticada e autenticada (se a aplicação tiver funcionalidade de login) para maximizar a cobertura e revisar todos os cenários de ataque possíveis.

**Atacando Aplicações Web**

Hoje em dia, é muito comum que toda empresa, independentemente do tamanho, tenha uma ou mais aplicações web dentro de seu perímetro externo. Essas aplicações podem ser desde sites estáticos simples até blogs alimentados por sistemas de gerenciamento de conteúdo (CMS) como WordPress, até aplicações complicadas com funcionalidade de cadastro/login que suportam vários papéis de usuário, desde usuários básicos até super administradores. Atualmente, não é muito comum encontrar um host externamente acessível diretamente explorável por meio de um exploit público conhecido (como um serviço vulnerável ou uma vulnerabilidade de execução remota de código do Windows), embora isso aconteça. As aplicações web fornecem uma vasta superfície de ataque, e sua natureza dinâmica significa que estão em constante mudança (e negligenciadas!). Uma mudança de código relativamente simples pode introduzir uma vulnerabilidade catastrófica ou uma série de vulnerabilidades que podem ser encadeadas para obter acesso a dados sensíveis ou execução remota de código no servidor web ou em outros hosts no ambiente, como servidores de banco de dados.

Não é incomum encontrar falhas que podem levar diretamente à execução de código, como um formulário de upload de arquivos que permite o upload de código malicioso ou uma vulnerabilidade de inclusão de arquivo que pode ser aproveitada para obter execução de código remoto. Uma vulnerabilidade bem conhecida e ainda bastante prevalente em vários tipos de aplicações web é a injeção de SQL. Esse tipo de vulnerabilidade surge do tratamento inadequado de entrada fornecida pelo usuário. Isso pode resultar em acesso a dados sensíveis, leitura/gravação de arquivos no servidor de banco de dados e até mesmo execução remota de código.

Muitas vezes, encontramos vulnerabilidades de injeção de SQL em aplicações web que usam o Active Directory para autenticação. Embora geralmente não consigamos aproveitar isso para extrair senhas (pois o Active Directory as administra), muitas vezes podemos obter a maioria ou todas os endereços de email dos usuários do Active Directory, que frequentemente são os mesmos que seus nomes de usuário. Esses dados podem então ser usados para realizar um ataque de spray de senha contra portais da web que usam o Active Directory para autenticação, como VPN ou Microsoft Outlook Web Access/Microsoft O365. Um spray de senha bem-sucedido frequentemente pode resultar em acesso a dados sensíveis, como email, ou até mesmo um ponto de apoio diretamente no ambiente da rede corporativa.

Esse exemplo mostra o dano que pode surgir a partir de uma única vulnerabilidade de aplicação web, especialmente quando "encadeada" para extrair dados de uma aplicação que podem ser usados para atacar outras partes da infraestrutura externa de uma empresa. Um profissional de segurança da informação completo deve ter um entendimento profundo de aplicações web e estar tão confortável atacando aplicações web quanto realizando testes de penetração em redes e ataques ao Active Directory. Um testador de penetração com uma base sólida em aplicações web muitas vezes pode se destacar dos seus colegas e encontrar falhas que outros podem ignorar. Alguns exemplos mais reais de ataques a aplicações web e o impacto são os seguintes:

**Falhas de Segurança em Aplicações Web: Cenários do Mundo Real**

| **Falha** | **Cenário do Mundo Real** |
| --- | --- |
| Injeção de SQL | Obtenção de nomes de usuário do Active Directory e realização de um ataque de pulverização de senhas contra um portal de VPN ou email. |
| Inclusão de Arquivo | Leitura do código-fonte para encontrar uma página ou diretório oculto que expõe funcionalidades adicionais que podem ser usadas para obter execução remota de código. |
| Upload de Arquivo Não Restrito | Uma aplicação web que permite que um usuário faça upload de uma foto de perfil que permite o upload de qualquer tipo de arquivo (não apenas imagens). Isso pode ser aproveitado para obter controle total do servidor da aplicação web ao enviar código malicioso. |
| Referência de Objeto Direto Insegura | Quando combinada com uma falha como controle de acesso quebrado, isso muitas vezes pode ser usado para acessar arquivos ou funcionalidades de outro usuário. Um exemplo seria editar o perfil de usuário navegando para uma página como /user/701/edit-profile. Se pudermos alterar o 701 para 702, podemos editar o perfil de outro usuário! |
| Controle de Acesso Quebrado | Outro exemplo é uma aplicação que permite que um usuário registre uma nova conta. Se a funcionalidade de registro de conta for mal projetada, um usuário pode realizar escalonamento de privilégios durante o registro. Considere a solicitação POST ao registrar um novo usuário, que envia os dados nome de usuário=bjones&senha=Welcome1&email=bjones@inlanefreight.local&roleid=3. E se pudermos manipular o parâmetro roleid e mudá-lo para 0 ou 1. Já vimos aplicações do mundo real onde isso foi possível e foi possível registrar rapidamente um usuário administrador e acessar muitas funcionalidades não intencionais da aplicação web. |

Comece a se familiarizar com os ataques comuns a aplicações web e suas implicações. Não se preocupe se algum desses termos parecer estranho neste momento; eles se tornarão mais claros à medida que você avançar e aplicar uma abordagem iterativa de aprendizado.

É imperativo estudar as aplicações web em profundidade e se familiarizar com seu funcionamento e com muitas pilhas de aplicativos diferentes. Veremos ataques a aplicações web repetidamente durante nossa jornada na Academia, na plataforma principal do HTB e em avaliações da vida real. Vamos mergulhar e aprender a estrutura/função das aplicações web para nos tornarmos atacantes mais bem informados, nos destacarmos de nossos colegas e encontrarmos falhas que outros possam negligenciar.
