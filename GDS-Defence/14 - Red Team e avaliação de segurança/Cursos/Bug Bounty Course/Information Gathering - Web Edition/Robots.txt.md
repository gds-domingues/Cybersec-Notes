---
tipo: curso
notion_id: 1c3b843c69aa81cc91f3c40d8f58c2b2
fonte_url: https://app.notion.com/p/1c3b843c69aa81cc91f3c40d8f58c2b2
titulo_original: Robots.txt
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Information Gathering - Web Edition
- Info Gathering Notes
tags_originais:
- Crawling
ultima_edicao_origem: '2025-03-27T17:41:51.992Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Information Gathering - Web Edition/Info Gathering Notes/Robots txt 1c3b843c69aa81cc91f3c40d8f58c2b2.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Bug Bounty Course
modulo: Information Gathering - Web Edition
---
# Robots.txt

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Information Gathering - Web Edition|Bug Bounty Course]]

Tags: Crawling
Página: 13

### Entendendo robots.txt: Etiqueta Virtual para Web Crawlers

Imagine-se como um convidado em uma grande festa em uma casa. Enquanto você está livre para circular e explorar, pode haver certos quartos marcados como "Privado" dos quais você deve evitar. Isso é semelhante ao funcionamento do robots.txt no mundo do web crawling. Ele age como um "guia de etiqueta virtual" para bots, delineando quais áreas de um site eles têm permissão para acessar e quais são proibidas.

### O que é robots.txt?

Tecnicamente, o robots.txt é um arquivo de texto simples colocado no diretório raiz de um site (por exemplo, [www.example.com/robots.txt](http://www.example.com/robots.txt)). Ele adere ao padrão de exclusão de robôs, diretrizes sobre como os web crawlers devem se comportar ao visitar um site. Este arquivo contém instruções na forma de "diretivas" que dizem aos bots quais partes do site eles podem ou não podem rastrear.

### Como robots.txt Funciona

As diretivas em robots.txt geralmente têm como alvo agentes de usuário específicos, que são identificadores para diferentes tipos de bots. Por exemplo, uma diretiva pode ser assim:

```jsx
User-agent: *
Disallow: /private/
```

Esta diretiva diz a todos os agentes de usuário (* é um curinga) que eles não têm permissão para acessar URLs que comecem com /private/. Outras diretivas podem permitir acesso a diretórios ou arquivos específicos, definir atrasos de rastreamento para evitar sobrecarregar um servidor ou fornecer links para sitemaps para rastreamentos eficientes.

### Estrutura do robots.txt

O arquivo robots.txt é um documento de texto simples que reside no diretório raiz de um site. Ele segue uma estrutura direta, com cada conjunto de instruções, ou "registro", separado por uma linha em branco. Cada registro consiste em dois componentes principais:

- **User-agent:** Esta linha especifica a qual rastreador ou bot as regras seguintes se aplicam. Um curinga (*) indica que as regras se aplicam a todos os bots. Agentes de usuário específicos também podem ser direcionados, como "Googlebot" (rastreador do Google) ou "Bingbot" (rastreador da Microsoft).
- **Diretivas:** Estas linhas fornecem instruções específicas para o agente de usuário identificado.

Diretivas comuns incluem:

| Diretiva | Descrição | Exemplo |
| --- | --- | --- |
| Disallow | Especifica caminhos ou padrões que o bot não deve rastrear. | Disallow: /admin/ |
| Allow | Permite explicitamente que o bot rastreie caminhos ou padrões específicos. | Allow: /public/ |
| Crawl-delay | Define um atraso (em segundos) entre solicitações sucessivas do bot. | Crawl-delay: 10 |
| Sitemap | Fornece o URL de um sitemap XML para um rastreamento mais eficiente. | Sitemap: [https://www.example.com/sitemap.xml](https://www.example.com/sitemap.xml) |

### Por que Respeitar o robots.txt?

Embora o robots.txt não seja estritamente obrigatório (um bot desonesto pode ignorá-lo), a maioria dos web crawlers legítimos e bots de mecanismos de busca respeitará suas diretrizes. Isso é importante por várias razões:

- Evitar Sobrecarga de Servidores: Limitando o acesso do crawler a certas áreas, os proprietários de sites podem evitar tráfego excessivo que poderia retardar ou até mesmo travar seus servidores.
- Proteger Informações Sensíveis: O robots.txt pode proteger informações privadas ou confidenciais de serem indexadas por mecanismos de busca.
- Conformidade Legal e Ética: Em alguns casos, ignorar as diretrizes do robots.txt pode ser considerado uma violação dos termos de serviço de um site ou até mesmo uma questão legal, especialmente se envolver acesso a dados protegidos por direitos autorais ou privados.

### robots.txt na Reconhecimento Web

Para o reconhecimento web, o robots.txt serve como uma fonte valiosa de inteligência. Respeitando as diretrizes descritas neste arquivo, os profissionais de segurança podem obter insights cruciais sobre a estrutura e vulnerabilidades potenciais de um site-alvo:

- Descoberta de Diretórios Ocultos: Os caminhos desautorizados no robots.txt frequentemente apontam para diretórios ou arquivos que o proprietário do site deseja manter fora do alcance dos crawlers dos mecanismos de busca. Essas áreas ocultas podem conter informações sensíveis, arquivos de backup, painéis administrativos ou outros recursos de interesse para um atacante.
- Mapeamento da Estrutura do Site: Ao analisar os caminhos permitidos e não permitidos, os profissionais de segurança podem criar um mapa rudimentar da estrutura do site. Isso pode revelar seções que não estão vinculadas à navegação principal, potencialmente levando a páginas ou funcionalidades não descobertas.
- Detecção de Armadilhas para Crawlers: Alguns sites incluem intencionalmente diretórios "armadilha" no robots.txt para atrair bots maliciosos. Identificar essas armadilhas pode fornecer insights sobre a conscientização de segurança do alvo e medidas defensivas adotadas.

### Exemplo de Análise de robots.txt

Aqui está um exemplo de um arquivo robots.txt:

```jsx
User-agent: *
Disallow: /admin/
Disallow: /private/
Allow: /public/

User-agent: Googlebot
Crawl-delay: 10

Sitemap: https://www.example.com/sitemap.xml
```

Este arquivo contém as seguintes diretivas:

- Todos os agentes de usuário estão proibidos de acessar os diretórios /admin/ e /private/.
- Todos os agentes de usuário estão autorizados a acessar o diretório /public/.
- O Googlebot (crawler da Google) é especificamente instruído a esperar 10 segundos entre solicitações.
- O sitemap, localizado em [https://www.example.com/sitemap.xml](https://www.example.com/sitemap.xml), é fornecido para um rastreamento e indexação mais eficientes.

Ao analisar este robots.txt, podemos inferir que o site provavelmente possui um painel de administração localizado em /admin/ e algum conteúdo privado no diretório /private/.
