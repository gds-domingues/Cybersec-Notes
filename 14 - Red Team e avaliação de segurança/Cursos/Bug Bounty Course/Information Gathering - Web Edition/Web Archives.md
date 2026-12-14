---
tipo: curso
notion_id: 1c3b843c69aa811b8f44fbdd40f9caf1
fonte_url: https://app.notion.com/p/1c3b843c69aa811b8f44fbdd40f9caf1
titulo_original: Web Archives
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
- Web Archives
ultima_edicao_origem: '2025-03-27T17:41:51.995Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Information Gathering - Web Edition/Info Gathering Notes/Web Archives 1c3b843c69aa811b8f44fbdd40f9caf1.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: aula
curso: Bug Bounty Course
modulo: Information Gathering - Web Edition
---
# Web Archives

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Information Gathering - Web Edition|Bug Bounty Course]]

Tags: Web Archives
Página: 17

### A Importância da Wayback Machine na Reconstrução Web

No mundo digital acelerado, websites surgem e desaparecem, deixando apenas vestígios fugazes de sua existência. No entanto, graças à Wayback Machine do Internet Archive, temos uma oportunidade única de revisitar o passado e explorar as pegadas digitais dos websites como eram antigamente.

### O que é a Wayback Machine?

![[99 - Anexos/GDS Defence/attachments/0f048a15-cee0-4852-9642-4e11c3e5c61a/Untitled.png]]

A Wayback Machine é um arquivo digital da World Wide Web e de outras informações na internet. Fundada pelo Internet Archive, uma organização sem fins lucrativos, ela tem arquivado websites desde 1996.

Permite aos usuários "voltarem no tempo" e visualizarem capturas de websites conforme apareciam em diversos pontos de sua história. Essas capturas, conhecidas como "captures" ou arquivos, oferecem um vislumbre das versões passadas de um website, incluindo seu design, conteúdo e funcionalidade.

### Como Funciona a Wayback Machine?

A Wayback Machine opera utilizando web crawlers para capturar automaticamente snapshots de websites em intervalos regulares. Esses crawlers navegam pela web, seguindo links e indexando páginas, de forma semelhante aos crawlers de mecanismos de busca. No entanto, ao invés de apenas indexar as informações para fins de busca, a Wayback Machine armazena o conteúdo completo das páginas, incluindo HTML, CSS, JavaScript, imagens e outros recursos.

O funcionamento da Wayback Machine pode ser visualizado em um processo de três etapas:

![[99 - Anexos/GDS Defence/attachments/26c9f817-d28f-487d-ac1b-0d89afc457c5/Untitled.png]]

1. **Crawling:** A Wayback Machine emprega crawlers web automatizados, frequentemente chamados de "bots", para navegar sistematicamente pela internet. Esses bots seguem links de uma página web para outra, como você clicaria em hiperlinks para explorar um website. No entanto, em vez de apenas ler o conteúdo, esses bots baixam cópias das páginas da web que encontram.
2. **Archiving:** As páginas da web baixadas, juntamente com seus recursos associados como imagens, folhas de estilo e scripts, são armazenadas no vasto arquivo da Wayback Machine. Cada página capturada é vinculada a uma data e hora específicas, criando um snapshot histórico do website naquele momento. Este processo de arquivamento ocorre em intervalos regulares, às vezes diariamente, semanalmente ou mensalmente, dependendo da popularidade do website e da frequência de atualizações.
3. **Acesso:** Os usuários podem acessar esses snapshots arquivados através da interface da Wayback Machine. Ao inserir a URL de um website e selecionar uma data, você pode ver como o website parecia naquele ponto específico. A Wayback Machine permite navegar por páginas individuais e fornece ferramentas para buscar termos específicos dentro do conteúdo arquivado ou baixar websites inteiros arquivados para análise offline.

A frequência com que a Wayback Machine arquiva um website varia. Alguns websites podem ser arquivados várias vezes ao dia, enquanto outros podem ter apenas alguns snapshots espalhados ao longo de vários anos. Fatores que influenciam essa frequência incluem a popularidade do website, sua taxa de mudança e os recursos disponíveis para o Internet Archive.

É importante notar que a Wayback Machine não captura todas as páginas da web online. Prioriza websites considerados de valor cultural, histórico ou de pesquisa. Além disso, os proprietários de websites podem solicitar a exclusão de seu conteúdo da Wayback Machine, embora isso não seja sempre garantido.

### Por que a Wayback Machine é Importante para a Reconstrução Web

A Wayback Machine é um tesouro para a reconstrução web, oferecendo informações que podem ser fundamentais em diversos cenários. Sua importância reside na capacidade de revelar o passado de um website, fornecendo insights valiosos que podem não ser facilmente aparentes em seu estado atual:

- **Descoberta de Ativos e Vulnerabilidades Ocultas:** A Wayback Machine permite descobrir páginas antigas, diretórios, arquivos ou subdomínios que podem não ser acessíveis no website atual, potencialmente expondo informações sensíveis ou falhas de segurança.
- **Rastreamento de Mudanças e Identificação de Padrões:** Comparando snapshots históricos, é possível observar como o website evoluiu, revelando mudanças na estrutura, conteúdo, tecnologias e vulnerabilidades potenciais.
- **Coleta de Inteligência:** O conteúdo arquivado pode ser uma fonte valiosa de OSINT, fornecendo insights sobre atividades passadas do alvo, estratégias de marketing, funcionários e escolhas tecnológicas.
- **Reconhecimento Discreto:** Acesso aos snapshots arquivados é uma atividade passiva que não interage diretamente com a infraestrutura do alvo, tornando-se uma forma menos detectável de coletar informações.

### Viajando no Tempo na HTB

Podemos visualizar a primeira versão arquivada do HackTheBox inserindo a página que procuramos na Wayback Machine e selecionando a data de captura mais antiga, que é 2017-06-10 @ 04h23:01.

![[99 - Anexos/GDS Defence/attachments/b52e6e3b-355f-4784-acd3-e30ae9da7f19/Untitled.png]]

Espero que este formato organizado ajude a compreender melhor a Wayback Machine e suas aplicações na reconstrução web.
