---
tipo: curso
notion_id: 1c3b843c69aa81839c7fcfccff803a1d
fonte_url: https://app.notion.com/p/1c3b843c69aa81839c7fcfccff803a1d
titulo_original: Web Application Layout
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
ultima_edicao_origem: '2025-03-27T17:42:17.388Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Introduction to Web Applications/Intro Web Application Notes/Web Application Layout 1c3b843c69aa81839c7fcfccff803a1d.md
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
# Web Application Layout

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Introduction to Web Applications|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Introduction
Página: 2

**Layout de Aplicação Web**

Nenhuma das aplicações web são idênticas. As empresas criam aplicações web para uma infinidade de usos e públicos. As aplicações web são projetadas e programadas de maneiras diferentes, e a infraestrutura de back-end pode ser configurada de muitas maneiras diferentes. É importante compreender as diversas formas pelas quais as aplicações web podem operar nos bastidores, a estrutura de uma aplicação web, seus componentes e como podem ser configurados dentro da infraestrutura de uma empresa.

Os layouts de aplicação web consistem em muitas camadas diferentes que podem ser resumidas nas seguintes três categorias principais:

| **Categoria** | **Descrição** |
| --- | --- |
| Infraestrutura de Aplicação Web | Descreve a estrutura dos componentes necessários, como o banco de dados, necessários para que a aplicação web funcione conforme o previsto. Como a aplicação web pode ser configurada para ser executada em um servidor separado, é essencial saber em qual servidor de banco de dados ela precisa acessar. |
| Componentes de Aplicação Web | Os componentes que compõem uma aplicação web representam todos os componentes com os quais a aplicação web interage. Estes são divididos nas seguintes três áreas: Componentes de UI/UX, Cliente e Servidor. |
| Arquitetura de Aplicação Web | A arquitetura compreende todos os relacionamentos entre os diversos componentes de aplicação web. |

**Infraestrutura de Aplicação Web**

Aplicações web podem utilizar muitos diferentes setups de infraestrutura. Esses também são chamados de modelos. Os mais comuns podem ser agrupados nos seguintes quatro tipos:

1. **Cliente-Servidor**
2. **Um Servidor**
3. **Muitos Servidores - Um Banco de Dados**
4. **Muitos Servidores - Muitos Bancos de Dados**

**Cliente-Servidor**

As aplicações web frequentemente adotam o modelo cliente-servidor. Um servidor hospeda a aplicação web neste modelo e a distribui para qualquer cliente que tente acessá-la.

![[99 - Anexos/GDS Defence/attachments/45d9268f-791c-4a42-94e5-20e234dc788e/Untitled.png]]

Neste modelo, as aplicações web possuem dois tipos de componentes: os da frente, que normalmente são interpretados e executados no lado do cliente (navegador), e os componentes do back-end, geralmente compilados, interpretados e executados pelo servidor hospedeiro.

Quando um cliente visita o URL da aplicação web (endereço web, por exemplo, [https://www.acme.local](https://www.acme.local/)), o servidor usa a interface principal da aplicação web (UI). Quando o usuário clica em um botão ou solicita uma função específica, o navegador envia uma solicitação web HTTP para o servidor, que interpreta essa solicitação e executa as tarefas necessárias para completá-la (como fazer login, adicionar um item ao carrinho de compras, navegar para outra página, etc.). Assim que o servidor tem os dados necessários, ele envia o resultado de volta para o navegador do cliente, exibindo o resultado de forma legível.

Este site com o qual estamos interagindo atualmente também é uma aplicação web, desenvolvida e hospedada pelo Hack The Box (servidor web), e nós o acessamos e interagimos com ele usando nosso navegador web (cliente).

No entanto, embora a maioria das aplicações web utilize uma arquitetura front-end/back-end cliente-servidor, existem muitas implementações de design.

**Um Servidor**

Nesta arquitetura, toda a aplicação web ou mesmo várias aplicações web e seus componentes, incluindo o banco de dados, são hospedados em um único servidor. Embora esse design seja simples e fácil de implementar, também é o mais arriscado.

![[99 - Anexos/GDS Defence/attachments/397a0232-c5fe-4166-ab12-88aff3510ada/Untitled.png]]

Se alguma aplicação web hospedada neste servidor for comprometida, todos os dados das aplicações web serão comprometidos. Este design representa uma abordagem de "colocar todos os ovos em uma cesta", pois se qualquer uma das aplicações web hospedadas for vulnerável, todo o servidor web se torna vulnerável.

Além disso, se o servidor web ficar inativo por qualquer motivo, todas as aplicações web hospedadas se tornam completamente inacessíveis até que o problema seja resolvido.

**Muitos Servidores - Um Banco de Dados**

Este modelo separa o banco de dados em seu próprio servidor de banco de dados e permite que o servidor de hospedagem das aplicações web acesse o servidor de banco de dados para armazenar e recuperar dados. Pode ser visto como muitos servidores para um banco de dados e um servidor para um banco de dados, desde que o banco de dados seja separado em seu próprio servidor de banco de dados.

![[99 - Anexos/GDS Defence/attachments/381c5e69-7d49-4ceb-b01d-f95be359a325/Untitled.png]]

Este modelo pode permitir que várias aplicações web acessem um único banco de dados para ter acesso aos mesmos dados sem sincronizar os dados entre elas. As aplicações web podem ser replicatas de uma aplicação principal (ou seja, primária/backup), ou podem ser aplicações web separadas que compartilham dados comuns.

A principal vantagem deste modelo (do ponto de vista da segurança) é a segmentação, onde cada um dos principais componentes de uma aplicação web está localizado e hospedado separadamente. Caso um servidor web seja comprometido, outros servidores web não são diretamente afetados. Da mesma forma, se o banco de dados for comprometido (por exemplo, através de uma vulnerabilidade de injeção de SQL), a aplicação web em si não é diretamente afetada. Ainda existem medidas de controle de acesso que precisam ser implementadas após a segmentação de ativos, como limitar o acesso da aplicação web apenas aos dados necessários para funcionar conforme o previsto.

**Muitos Servidores - Muitos Bancos de Dados**

Este modelo se baseia no modelo Muitos Servidores, Um Banco de Dados. No entanto, dentro do servidor de banco de dados, os dados de cada aplicação web são hospedados em um banco de dados separado. A aplicação web só pode acessar dados privados e dados comuns que são compartilhados entre as aplicações web. Também é possível hospedar o banco de dados de cada aplicação web em seu próprio servidor de banco de dados separado.

![[99 - Anexos/GDS Defence/attachments/e75510c3-b803-4800-9d73-450bfe1e67d5/Untitled.png]]

Este design também é amplamente utilizado para fins de redundância, então se algum servidor web ou banco de dados ficar offline, um backup será executado em seu lugar para reduzir o tempo de inatividade o máximo possível. Embora possa ser mais difícil de implementar e possa exigir ferramentas como balanceadores de carga para funcionar adequadamente, esta arquitetura é uma das melhores escolhas em termos de segurança devido às suas adequadas medidas de controle de acesso e segmentação adequada de ativos.

Além desses modelos, existem outros modelos de aplicação web disponíveis, como aplicações web serverless ou aplicações web que utilizam microservices.

**Componentes de Aplicação Web**

Cada aplicação web pode ter um número diferente de componentes. No entanto, todos os componentes dos modelos mencionados anteriormente podem ser decompostos em:

- Cliente
- Servidor
- Servidor Web
- Lógica de Aplicação Web
- Banco de Dados
- Serviços (Microservices)
- Integrações de Terceiros
- Integrações de Aplicação Web
- Funções (Serverless)

The components of a web application are divided into three different layers (AKA Three Tier Architecture).

| **Camada** | **Descrição** |
| --- | --- |
| Camada de Apresentação | Consiste em componentes de processo de IU que permitem a comunicação com a aplicação e o sistema. Estes podem ser acessados pelo cliente através do navegador da web e são retornados na forma de HTML, JavaScript e CSS. |
| Camada de Aplicação | Esta camada garante que todas as solicitações do cliente (solicitações web) sejam processadas corretamente. Vários critérios são verificados, como autorização, privilégios e dados transmitidos para o cliente. |
| Camada de Dados | A camada de dados trabalha em estreita colaboração com a camada de aplicação para determinar exatamente onde os dados necessários estão armazenados e podem ser acessados. |

An example of a web application architecture could look something like this:

![[99 - Anexos/GDS Defence/attachments/4a36b5c2-57b1-4ea9-98be-8a69182465a2/Untitled.png]]

Além disso, alguns servidores web podem executar chamadas e programas do sistema operacional, como o IIS ISAPI ou PHP-CGI.

**Microservices**

Podemos pensar nos microservices como componentes independentes da aplicação web, que na maioria dos casos são programados para uma única tarefa. Por exemplo, para uma loja online, podemos decompor as tarefas principais nos seguintes componentes:

1. Registro
2. Busca
3. Pagamentos
4. Avaliações
5. Comentários

Esses componentes se comunicam com o cliente e entre si. A comunicação entre esses microservices é stateless, o que significa que a solicitação e a resposta são independentes. Isso ocorre porque os dados armazenados são separados dos respectivos microservices. O uso de microservices é considerado uma arquitetura orientada a serviços (SOA), construída como uma coleção de diferentes funções automatizadas focadas em um único objetivo empresarial. No entanto, esses microservices dependem uns dos outros.

Outro componente de microservice essencial e eficiente é que eles podem ser escritos em diferentes linguagens de programação e ainda assim interagir. Os microservices se beneficiam de escalabilidade mais fácil e desenvolvimento mais rápido de aplicativos, o que incentiva a inovação e acelera a entrega ao mercado de novos recursos. Alguns benefícios dos microservices incluem:

- Agilidade
- Escalabilidade flexível
- Implantação fácil
- Código reutilizável
- Resiliência

A AWS disponibiliza um excelente documento técnico que fornece uma visão geral da implementação de microservices.

**Serverless**

Provedores de nuvem como AWS, GCP, Azure, entre outros, oferecem arquiteturas serverless. Essas plataformas fornecem frameworks de aplicativos para construir tais aplicações web sem ter que se preocupar com os servidores em si. Essas aplicações web então são executadas em contêineres de computação stateless (como o Docker, por exemplo). Esse tipo de arquitetura dá à empresa a flexibilidade para construir e implantar aplicativos e serviços sem precisar gerenciar a infraestrutura; todo o gerenciamento do servidor é feito pelo provedor de nuvem, o que elimina a necessidade de provisionar, dimensionar e manter servidores necessários para executar aplicativos e bancos de dados.

Você pode ler mais sobre computação serverless e seus diversos casos de uso aqui.

**Segurança da Arquitetura**

Compreender a arquitetura geral das aplicações web e o design específico de cada aplicação web é importante ao realizar um teste de penetração em qualquer aplicação web. Em muitos casos, a vulnerabilidade de <u>uma aplicação web individual pode não ser necessariamente causada por um erro de programação, mas por um erro de design em sua arquitetura.</u>

Por exemplo, uma aplicação web individual pode ter toda a sua funcionalidade central implementada com segurança. No entanto, devido à falta de medidas adequadas de controle de acesso em seu design, ou seja, uso de Controle de Acesso Baseado em Função (RBAC), os usuários podem ser capazes de acessar algumas funcionalidades de administrador que não são destinadas a serem acessadas diretamente por eles, ou até mesmo acessar informações privadas de outros usuários sem ter os privilégios para fazer isso. Para corrigir esse tipo de problema, uma mudança significativa de design precisaria ser implementada, o que provavelmente seria tanto custosa quanto demorada.

Outro exemplo seria se não pudéssemos encontrar o banco de dados após explorar uma vulnerabilidade e obter controle sobre o servidor de back-end, o que pode significar que o banco de dados está hospedado em um servidor separado. Podemos encontrar apenas parte dos dados do banco de dados, o que pode significar que existem vários bancos de dados em uso. É por isso que a segurança deve ser considerada em cada fase do desenvolvimento de aplicativos web, e testes de penetração devem ser realizados ao longo do ciclo de vida do desenvolvimento da aplicação web.
