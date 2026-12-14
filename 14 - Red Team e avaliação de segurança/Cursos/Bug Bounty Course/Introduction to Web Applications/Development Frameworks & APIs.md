---
tipo: curso
notion_id: 1c3b843c69aa8172aa13d56a3b5550fa
fonte_url: https://app.notion.com/p/1c3b843c69aa8172aa13d56a3b5550fa
titulo_original: Development Frameworks & APIs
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
- Back End Components
ultima_edicao_origem: '2025-03-27T17:42:17.389Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Introduction to Web Applications/Intro Web Application Notes/Development Frameworks & APIs 1c3b843c69aa8172aa13d56a3b5550fa.md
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
# Development Frameworks & APIs

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Introduction to Web Applications|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Back End Components
Página: 14

Development Frameworks & APIs

Além dos servidores da web que podem hospedar aplicações da web em várias linguagens, existem muitos frameworks de desenvolvimento da web comuns que ajudam no desenvolvimento dos arquivos e funcionalidades essenciais da aplicação da web. Com a crescente complexidade das aplicações da web, pode ser desafiador criar uma aplicação da web moderna e sofisticada do zero. Portanto, a maioria das aplicações da web populares é desenvolvida utilizando frameworks da web.

Como a maioria das aplicações da web compartilha funcionalidades comuns - como registro de usuário -, os frameworks de desenvolvimento da web tornam fácil implementar rapidamente essa funcionalidade e vinculá-los aos componentes da interface do usuário, tornando uma aplicação da web totalmente funcional. Alguns dos frameworks de desenvolvimento da web mais comuns incluem:

- Laravel (PHP): geralmente usado por startups e empresas menores, pois é poderoso e fácil de desenvolver.
- Express (Node.JS): usado por PayPal, Yahoo, Uber, IBM e MySpace.
- Django (Python): usado pelo Google, YouTube, Instagram, Mozilla e Pinterest.
- Rails (Ruby): usado pelo GitHub, Hulu, Twitch, Airbnb e até mesmo pelo Twitter no passado.

Deve-se notar que os sites populares geralmente utilizam uma variedade de frameworks e servidores da web, em vez de apenas um.

**APIs**

Um aspecto importante do desenvolvimento de aplicações da web no back-end é o uso de APIs da Web e parâmetros de solicitação HTTP para conectar o front-end e o back-end para ser capaz de enviar dados de ida e volta entre os componentes do front-end e do back-end e realizar várias funções dentro da aplicação da web.

Para que o componente front-end interaja com o back-end e peça para que determinadas tarefas sejam realizadas, eles utilizam APIs para solicitar ao componente back-end uma tarefa específica com entrada específica. Os componentes back-end processam essas solicitações, realizam as funções necessárias e retornam uma determinada resposta para os componentes front-end, que finalmente renderizam a saída do usuário final no lado do cliente.

**Parâmetros de Consulta**

O método padrão para enviar argumentos específicos para uma página da web é por meio de parâmetros de solicitação GET e POST. Isso permite que os componentes front-end especifiquem valores para determinados parâmetros usados dentro da página para que os componentes back-end os processem e respondam de acordo.

Por exemplo, uma página /search.php poderia receber um parâmetro item, que pode ser usado para especificar o item de pesquisa. Passar um parâmetro através de uma solicitação GET é feito através da URL '/search.php?item=apples', enquanto os parâmetros POST são passados através dos dados POST na parte inferior da solicitação HTTP POST:

```bash
POST /search.php HTTP/1.1
...SNIP...

item=apples
```

Os parâmetros de consulta permitem que uma única página receba vários tipos de entrada, cada um dos quais pode ser processado de forma diferente. Para outros cenários específicos, as APIs da Web podem ser muito mais rápidas e eficientes de usar. O módulo de solicitações da Web aprofunda-se nas solicitações HTTP.

**APIs da Web**

Uma API (Interface de Programação de Aplicativos) é uma interface dentro de uma aplicação que especifica como a aplicação pode interagir com outras aplicações. Para Aplicações da Web, é o que permite o acesso remoto a funcionalidades nos componentes do back-end. APIs não são exclusivas para aplicações da web e são usadas para aplicações de software em geral. APIs da Web geralmente são acessadas sobre o protocolo HTTP e são geralmente manipuladas e traduzidas por servidores da web.

![[99 - Anexos/GDS Defence/attachments/2dac22cb-0add-48a6-9d9d-887b2e0cd1c4/Untitled.png]]

Um exemplo de API é uma aplicação da web de previsão do tempo, que pode ter uma API específica para recuperar o clima atual para uma determinada cidade. Podemos solicitar a URL da API e passar o nome da cidade ou o ID da cidade, e ela retornaria o clima atual em um objeto JSON. Outro exemplo é a API do Twitter, que nos permite recuperar os Tweets mais recentes de uma determinada conta em formatos XML ou JSON, e até mesmo nos permite enviar um Tweet 'se autenticado', e assim por diante.

Para habilitar o uso de APIs dentro de uma aplicação da web, os desenvolvedores têm que desenvolver essa funcionalidade no back-end da aplicação da web usando os padrões de API como SOAP ou REST.

**SOAP**

O padrão SOAP (Simple Objects Access) compartilha dados através de XML, onde a solicitação é feita em XML por meio de uma solicitação HTTP, e a resposta também é retornada em XML. Os componentes front-end são projetados para analisar adequadamente essa saída XML. O seguinte é um exemplo de mensagem SOAP:

```xml
<?xml version="1.0"?>

<soap:Envelope
xmlns:soap="http://www.example.com/soap/soap/"
soap:encodingStyle="http://www.w3.org/soap/soap-encoding">

<soap:Header>
</soap:Header>

<soap:Body>
  <soap:Fault>
  </soap:Fault>
</soap:Body>

</soap:Envelope>
```

O SOAP é muito útil para transferir dados estruturados (ou seja, um objeto de classe inteiro), ou mesmo dados binários, e muitas vezes é usado com objetos serializados, tudo isso permite compartilhar dados complexos entre componentes front-end e back-end e analisá-los corretamente. Também é muito útil para compartilhar objetos em estado - isto é, compartilhando/mudando o estado atual de uma página da web -, o que está se tornando mais comum com as aplicações da web modernas e as aplicações móveis.

No entanto, o SOAP pode ser difícil de usar para iniciantes ou exigir solicitações longas e complicadas mesmo para consultas menores, como consultas de pesquisa ou filtragem básicas. É aqui que o padrão de API REST é mais útil.

**REST**

O padrão REST (Representational State Transfer) compartilha dados através do caminho da URL 'ou seja, search/users/1', e geralmente retorna a saída no formato JSON 'ou seja, userid 1'.

Ao contrário dos Parâmetros de Consulta, as APIs REST geralmente se concentram em páginas que esperam um tipo de entrada passado diretamente através do caminho da URL, sem especificar seu nome ou tipo. Isso geralmente é útil para consultas como pesquisa, classificação ou filtragem. É por isso que as APIs REST geralmente dividem a funcionalidade da aplicação da web em APIs menores e utilizam essas solicitações de API menores para permitir que a aplicação da web realize ações mais avançadas, tornando a aplicação da web mais modular e escalável.

As respostas às solicitações de API REST geralmente são feitas no formato JSON, e então os componentes front-end são desenvolvidos para lidar com essa resposta e renderizá-la corretamente. Outros formatos de saída para REST incluem XML, x-www-form-urlencoded ou até mesmo dados brutos. Como visto anteriormente na seção de banco de dados, o seguinte é um exemplo de uma resposta JSON para a solicitação de API GET /category/posts/:

```json
{
  "100001": {
    "date": "01-01-2021",
    "content": "Bem-vindo a esta aplicação da web."
  },
  "100002": {
    "date": "02-01-2021",
    "content": "Este é o primeiro post nesta aplicação da web."
  },
  "100003": {
    "date": "02-01-2021",
    "content": "Lembrete: Amanhã é ..."
  }
}
```

O REST usa vários métodos HTTP para realizar diferentes ações na aplicação da web:

- Solicitação GET para recuperar dados
- Solicitação POST para criar dados (não idempotente)
- Solicitação PUT para criar ou substituir dados existentes (idempotente)
- Solicitação DELETE para remover dados
