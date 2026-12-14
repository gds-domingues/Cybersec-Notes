---
tipo: curso
notion_id: 1c3b843c69aa81aab312fa71e27d58a0
fonte_url: https://app.notion.com/p/1c3b843c69aa81aab312fa71e27d58a0
titulo_original: ' Front End vs. Back End'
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Introduction to Web Applications/Intro Web Application Notes/Front End vs Back End 1c3b843c69aa81aab312fa71e27d58a0.md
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
# Front End vs. Back End

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Introduction to Web Applications|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Introduction
Página: 3

**Front End**

O front end de uma aplicação web contém os componentes do usuário diretamente por meio de seu navegador da web (lado do cliente). Esses componentes compõem o código-fonte da página da web que vemos ao visitar uma aplicação web e geralmente incluem HTML, CSS e JavaScript, que são então interpretados em tempo real por nossos navegadores.

Isso inclui tudo o que o usuário vê e interage, como os principais elementos da página, como o título e o texto em HTML, o design e a animação de todos os elementos em CSS, e qual função cada parte de uma página executa em JavaScript.

Nas aplicações web modernas, os componentes front end devem se adaptar a qualquer tamanho de tela e funcionar em qualquer navegador em qualquer dispositivo. Isso contrasta com os componentes back end, que geralmente são escritos para uma plataforma ou sistema operacional específico. Se o front end de uma aplicação web não estiver bem otimizado, pode tornar toda a aplicação web lenta e não responsiva. Nesse caso, alguns usuários podem pensar que o servidor de hospedagem, ou a internet deles, está lento, enquanto o problema reside inteiramente no lado do cliente no navegador do usuário. É por isso que o front end de uma aplicação web deve ser otimizado para a maioria das plataformas, dispositivos (incluindo mobile!) e tamanhos de tela.

Além do desenvolvimento de código front end, as seguintes são algumas das outras tarefas relacionadas ao desenvolvimento de aplicativos web front end:

- Design Visual de Conceito Web
- Design de Interface do Usuário (UI)
- Design de Experiência do Usuário (UX)

Existem muitos sites disponíveis para nós para praticar codificação front end. Um exemplo é este. Aqui podemos brincar com o editor, digitando e formatando texto e vendo o HTML, CSS e JavaScript resultantes sendo gerados para nós. Copie/cole este exemplo MUITO simples no lado direito do editor:

```html
<p><strong>Welcome to Hack The Box Academy</strong><strong></strong></p>
<p></p>
<p><em>This is some italic text.</em></p>
<p></p>
<p><span style="color: #0000ff;">This is some blue text.</span></p>
<p></p>
<p></p>
```

Back End

O back end de uma aplicação web controla todas as funcionalidades principais da aplicação web, todas as quais são executadas no servidor de back end, que processa tudo o que é necessário para que a aplicação web funcione corretamente. É a parte que talvez nunca vejamos ou interajamos diretamente, mas um site é apenas uma coleção de páginas da web estáticas sem um back end.

Existem quatro componentes principais de back end para aplicações web:

| **Componente** | **Descrição** |
| --- | --- |
| Servidores de Back End | O hardware e o sistema operacional que hospedam todos os outros componentes e geralmente são executados em sistemas operacionais como Linux, Windows ou usando Contêineres. |
| Servidores Web | Os servidores web lidam com solicitações e conexões HTTP. Alguns exemplos são Apache, NGINX e IIS. |
| Bancos de Dados | Bancos de dados (DBs) armazenam e recuperam os dados da aplicação web. Alguns exemplos de bancos de dados relacionais são MySQL, MSSQL, Oracle, PostgreSQL, enquanto exemplos de bancos de dados não relacionais incluem NoSQL e MongoDB. |
| Frameworks de Desenvolvimento | Frameworks de desenvolvimento são usados para desenvolver a aplicação web principal. Alguns frameworks conhecidos incluem Laravel (PHP), ASP.NET (C#), Spring (Java), Django (Python) e Express (NodeJS JavaScript). |

![[99 - Anexos/GDS Defence/attachments/ff3b2115-d421-4ff5-82e1-56fe7727a714/Untitled.png]]

Também é possível hospedar cada componente do back end em seu próprio servidor isolado, ou em contêineres isolados, utilizando serviços como o Docker. Para manter a separação lógica e mitigar o impacto das vulnerabilidades, diferentes componentes da aplicação web, como o banco de dados, podem ser instalados em um contêiner Docker, enquanto a aplicação web principal é instalada em outro, isolando assim cada parte de possíveis vulnerabilidades que possam afetar outro(s) contêiner(es). Também é possível separar cada um em seu servidor dedicado, o que pode ser mais intensivo em recursos e demorado de manter. Ainda assim, isso depende do caso comercial e do design/funcionalidade da aplicação web em questão.

Algumas das principais tarefas realizadas pelos componentes do back end incluem:

- Desenvolver a lógica principal e os serviços do back end da aplicação web
- Desenvolver o código principal e as funcionalidades da aplicação web
- Desenvolver e manter o banco de dados do back end
- Desenvolver e implementar bibliotecas a serem usadas pela aplicação web
- Implementar necessidades técnicas/comerciais para a aplicação web
- Implementar as principais APIs para comunicações de componentes de front end
- Integrar servidores remotos e serviços em nuvem na aplicação web

**Segurança do Front/Back End**

Mesmo que, na maioria dos casos, não tenhamos acesso ao código do back end para analisar as funções individuais e a estrutura do código, isso não torna a aplicação invulnerável. Ainda pode ser explorada por vários ataques de injeção, por exemplo.

Suponha que tenhamos uma função de pesquisa em uma aplicação web que, por engano, não processe corretamente nossas consultas de pesquisa. Nesse caso, poderíamos usar técnicas específicas para manipular as consultas de modo a obtermos acesso não autorizado a dados específicos do banco de dados, como injeções de SQL, ou até mesmo executar comandos do sistema operacional via aplicação web, também conhecido como Injeções de Comando.

Mais tarde, discutiremos como proteger cada componente usado nos fronts e backs ends. Quando temos acesso total ao código-fonte dos componentes de front end, podemos realizar uma revisão de código para encontrar vulnerabilidades, que faz parte do que é conhecido como Pentesting de Caixa Branca.

Por outro lado, o código-fonte dos componentes de back end é armazenado no servidor de back end, então não temos acesso a ele por padrão, o que nos força apenas a realizar o que é conhecido como Pentesting de Caixa Preta. No entanto, como veremos, algumas aplicações web são de código aberto, o que significa que provavelmente temos acesso ao seu código-fonte. Além disso, algumas vulnerabilidades, como Inclusão Local de Arquivos, poderiam nos permitir obter o código-fonte do servidor de back end. Com esse código-fonte em mãos, podemos então realizar uma revisão de código nos componentes de back end para entender melhor como a aplicação funciona, potencialmente encontrar dados sensíveis no código-fonte (como senhas) e até mesmo encontrar vulnerabilidades que seriam difíceis ou impossíveis de encontrar sem acesso ao código-fonte.

Os 20 erros mais comuns que os desenvolvedores web cometem e que são essenciais para nós como testadores de penetração são:

| **No.** | **Erro** |
| --- | --- |
| 1. | Permitir que Dados Inválidos Entrem no Banco de Dados |
| 2. | Focar no Sistema como um Todo |
| 3. | Estabelecer Métodos de Segurança Desenvolvidos Pessoalmente |
| 4. | Tratar a Segurança como Sua Última Etapa |
| 5. | Armazenamento de Senhas em Texto Puro |
| 6. | Criar Senhas Fracas |
| 7. | Armazenar Dados Não Criptografados no Banco de Dados |
| 8. | Depender Excessivamente do Lado do Cliente |
| 9. | Ser Muito Otimista |
| 10. | Permitir Variáveis via Nome do Caminho do URL |
| 11. | Confiar em Código de Terceiros |
| 12. | Criar Contas de Backdoor Codificadas |
| 13. | Injeções de SQL Não Verificadas |
| 14. | Inclusões de Arquivos Remotos |
| 15. | Manipulação de Dados Insegura |
| 16. | Falha em Criptografar Dados Adequadamente |
| 17. | Não Usar um Sistema Criptográfico Seguro |
| 18. | Ignorar a Camada 8 |
| 19. | Revisar Ações do Usuário |
| 20. | Má Configuração de Firewall de Aplicação Web |

Esses erros levam às 10 principais vulnerabilidades do OWASP para aplicações web, que discutiremos em outros módulos:

| **No.** | **Vulnerabilidade** |
| --- | --- |
| 1. | Controle de Acesso Quebrado |
| 2. | Falhas Criptográficas |
| 3. | Injeção |
| 4. | Design Inseguro |
| 5. | Configuração de Segurança |
| 6. | Componentes Vulneráveis e Desatualizados |
| 7. | Falhas de Identificação e Autenticação |
| 8. | Falhas de Integridade de Software e Dados |
| 9. | Falhas de Log e Monitoramento de Segurança |
| 10. | Falsificação de Solicitação do Lado do Servidor (SSRF - Server-Side Request Forgery) |

É importante começar a se familiarizar com essas falhas e vulnerabilidades, pois elas formam a base para muitos dos problemas que abordamos em futuros módulos relacionados a web e até mesmo não relacionados à web. Como testadores de penetração, devemos ter a capacidade de identificar, explorar e explicar essas vulnerabilidades de maneira competente para nossos clientes.
