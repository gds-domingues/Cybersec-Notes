---
tipo: curso
notion_id: 1c3b843c69aa819c8d3adcffdc84dd3a
fonte_url: https://app.notion.com/p/1c3b843c69aa819c8d3adcffdc84dd3a
titulo_original: Crawling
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
ultima_edicao_origem: '2025-03-27T17:41:51.995Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Information Gathering - Web Edition/Info Gathering Notes/Crawling 1c3b843c69aa819c8d3adcffdc84dd3a.md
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
# Crawling

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Information Gathering - Web Edition|Bug Bounty Course]]

Tags: Crawling
Página: 12

### Crawling: Automatizando a Exploração da Web

Crawling, também conhecido como spidering, é o processo automatizado de navegação sistemática na World Wide Web. Assim como uma aranha navega em sua teia, um web crawler segue links de uma página para outra, coletando informações. Esses crawlers são essencialmente bots que utilizam algoritmos predefinidos para descobrir e indexar páginas web, tornando-as acessíveis através de mecanismos de busca ou para outros propósitos, como análise de dados e reconhecimento web.

### Como os Web Crawlers Funcionam

A operação básica de um web crawler é simples, mas poderosa. Ele começa com uma URL inicial (seed URL), que é a página web inicial a ser rastreada. O crawler busca essa página, analisa seu conteúdo e extrai todos os seus links. Em seguida, adiciona esses links a uma fila e os rastreia, repetindo o processo iterativamente. Dependendo do seu escopo e configuração, o crawler pode explorar um site inteiro ou até mesmo uma vasta porção da web.

### Exemplo de Crawl:

- **Página Inicial**: Começamos com a página inicial que contém link1, link2 e link3.
    
    ```
    Homepage
    ├── link1
    ├── link2
    └── link3
    ```
    
- **Visita a link1**: Ao visitar link1, vemos a Homepage novamente, link2, e também link4 e link5.
    
    ```
    link1 Page
    ├── Homepage
    ├── link2
    ├── link4
    └── link5
    ```
    
- **Continuação do Crawl**: O crawler continua seguindo esses links sistematicamente, coletando todas as páginas acessíveis e seus links.

Este exemplo ilustra como um web crawler descobre e coleta informações seguindo sistematicamente links, distinguindo-o do fuzzing, que envolve a tentativa de adivinhar links potenciais.

### Estratégias de Crawling

Existem dois tipos principais de estratégias de crawling:

- **Breadth-First Crawling (Crawling em Largura)**:

![[99 - Anexos/GDS Defence/attachments/615f61f4-4e54-446d-8759-957d744e4a77/Untitled.png]]

Prioriza explorar a largura de um site antes de ir fundo. Começa rastreando todos os links na página seed e depois passa para os links dessas páginas, e assim por diante. É útil para obter uma visão ampla da estrutura e conteúdo de um site.

- **Depth-First Crawling (Crawling em Profundidade)**:
    
    ![[99 - Anexos/GDS Defence/attachments/d6d44b89-c871-4132-ac2c-6398d459305c/Untitled.png]]
    

Em contraste, prioriza a profundidade sobre a largura. Segue um único caminho de links o mais longe possível antes de retroceder e explorar outros caminhos. Pode ser útil para encontrar conteúdo específico ou alcançar profundamente na estrutura de um site.

A escolha da estratégia depende dos objetivos específicos do processo de crawling.

### Extração de Informações Valiosas

Os crawlers podem extrair uma ampla variedade de dados, cada um servindo a um propósito específico no processo de reconhecimento:

- **Links (Internos e Externos)**: Blocos fundamentais da web, conectando páginas dentro de um site (links internos) e a outros sites (links externos). Os crawlers meticulosamente coletam esses links, permitindo mapear a estrutura de um site, descobrir páginas ocultas e identificar relacionamentos com recursos externos.
- **Comentários**: Seções de comentários em blogs, fóruns ou outras páginas interativas podem ser uma mina de ouro de informações. Usuários frequentemente revelam inadvertidamente detalhes sensíveis, processos internos ou indícios de vulnerabilidades em seus comentários.
- **Metadados**: Dados sobre dados. No contexto de páginas web, inclui informações como títulos de página, descrições, palavras-chave, nomes de autores e datas. Esses metadados podem fornecer contexto valioso sobre o conteúdo de uma página, seu propósito e relevância para seus objetivos de reconhecimento.
- **Arquivos Sensíveis**: Crawlers podem ser configurados para buscar ativamente por arquivos sensíveis que possam ser inadvertidamente expostos em um site. Isso inclui arquivos de backup (por exemplo, .bak, .old), arquivos de configuração (por exemplo, web.config, settings.php), arquivos de log (por exemplo, error_log, access_log) e outros arquivos contendo senhas, chaves de API ou outras informações confidenciais.

### A Importância do Contexto

Entender o contexto em torno dos dados extraídos é crucial.

Um único dado, como um comentário mencionando uma versão específica de software, pode não parecer significativo por si só. No entanto, quando combinado com outras descobertas—como uma versão desatualizada listada nos metadados ou um arquivo de configuração potencialmente vulnerável descoberto através do crawling—pode se transformar em um indicador crítico de uma possível vulnerabilidade.

O verdadeiro valor dos dados extraídos está em conectar os pontos e construir uma imagem abrangente da paisagem digital do alvo.

Por exemplo, uma lista de links extraídos pode parecer inicialmente banal. Mas, ao examiná-los mais de perto, você percebe um padrão: vários URLs apontam para um diretório chamado /files/. Isso desperta sua curiosidade, e você decide visitar manualmente o diretório. Para sua surpresa, descobre que o diretório permite navegação, expondo uma série de arquivos, incluindo arquivos de backup, documentos internos e potencialmente dados sensíveis. Essa descoberta não teria sido possível apenas olhando para os links isoladamente; a análise contextual o levou a essa descoberta crítica.

Da mesma forma, comentários aparentemente inofensivos podem ganhar importância quando correlacionados com outras descobertas. Um comentário mencionando um "servidor de arquivos" pode não levantar suspeitas inicialmente. No entanto, quando combinado com a descoberta do diretório /files/, reforça a possibilidade de que o servidor de arquivos seja acessível publicamente, potencialmente expondo informações sensíveis ou dados confidenciais.

Portanto, é essencial abordar a análise de dados de forma holística, considerando as relações entre diferentes pontos de dados e suas potenciais implicações para seus objetivos de reconhecimento.
