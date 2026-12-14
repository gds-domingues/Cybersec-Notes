---
tipo: curso
notion_id: 1c3b843c69aa8133bf13cbe1e5d450f9
fonte_url: https://app.notion.com/p/1c3b843c69aa8133bf13cbe1e5d450f9
titulo_original: ZAP Scanner
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Using Web Proxies
- Web Proxies Notes
tags_originais:
- Web Scanner
ultima_edicao_origem: '2025-03-27T17:41:41.853Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Using Web Proxies/Web Proxies Notes/ZAP Scanner 1c3b843c69aa8133bf13cbe1e5d450f9.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 02 - Redes e telecomunicações
papel_estudo: aula
curso: Bug Bounty Course
modulo: Using Web Proxies
areas_relacionadas:
- area/redes-e-telecomunicacoes
---
# ZAP Scanner

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Using Web Proxies|Bug Bounty Course]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

Tags: Web Scanner
Página: 13

O ZAP (Zed Attack Proxy) também vem com um scanner web, semelhante ao Burp Scanner. O ZAP Scanner é capaz de construir mapas do site usando o ZAP Spider e realizar varreduras passivas e ativas para procurar vários tipos de vulnerabilidades.

### Spider

Vamos começar com o ZAP Spider, que é semelhante ao recurso Crawler no Burp. Para iniciar uma varredura Spider em qualquer site, podemos localizar uma solicitação na aba de histórico e selecionar `Attack > Spider` no menu de contexto. Outra opção é usar o HUD no navegador pré-configurado. Uma vez que visitamos a página ou site onde queremos iniciar nossa varredura Spider, podemos clicar no segundo botão no painel direito (`Spider Start`), que nos solicitará a iniciar a varredura:

![[99 - Anexos/GDS Defence/attachments/8ae3b9da-33f6-4995-988e-bdbe5e4aee56/Untitled.png]]

**Nota:** Quando clicamos no botão Spider, o ZAP pode nos informar que o site atual não está no nosso escopo, e nos perguntará se queremos adicioná-lo automaticamente ao escopo antes de iniciar a varredura, ao que podemos responder 'Sim'. O Escopo é o conjunto de URLs que o ZAP testará se iniciarmos uma varredura genérica, e pode ser personalizado para escanear múltiplos sites e URLs. Tente adicionar múltiplos alvos ao escopo para ver como a varredura se comporta de maneira diferente.

Uma vez que clicamos em `Start` na janela pop-up, nossa varredura Spider deve começar a varrer o site procurando links e validando-os, muito similar ao funcionamento do Burp Crawler. Podemos ver o progresso da varredura Spider tanto no HUD quanto no botão Spider ou na interface principal do ZAP, que deve mudar automaticamente para a aba Spider atual para mostrar o progresso e as solicitações enviadas. Quando a varredura estiver completa, podemos verificar a aba `Sites` na interface principal do ZAP, ou clicar no primeiro botão no painel direito (`Sites Tree`), que deve nos mostrar uma visão de árvore expansível de todos os sites identificados e seus subdiretórios:

![[99 - Anexos/GDS Defence/attachments/2d332b22-fa27-4f61-a972-64704c597e30/Untitled.png]]

**Dica:** O ZAP também possui um tipo diferente de Spider chamado `Ajax Spider`, que pode ser iniciado a partir do terceiro botão no painel direito. A diferença entre este e o scanner normal é que o `Ajax Spider` também tenta identificar links solicitados através de requisições AJAX em JavaScript, que podem estar rodando na página mesmo após o carregamento. Tente executá-lo após a conclusão da varredura normal do Spider, pois isso pode proporcionar um resultado melhor e adicionar alguns links que o Spider normal pode ter perdido, embora possa levar um pouco mais de tempo para finalizar.

### Scanner Passivo

Conforme o ZAP Spider roda e faz solicitações a vários pontos finais, ele automaticamente executa seu scanner passivo em cada resposta para ver se pode identificar problemas potenciais no código fonte, como cabeçalhos de segurança ausentes ou vulnerabilidades de XSS baseadas em DOM. Por isso, mesmo antes de executar o Scanner Ativo, podemos ver o botão de alertas começando a ser populado com alguns problemas identificados. Os alertas no painel esquerdo mostram problemas identificados na página atual que estamos visitando, enquanto o painel direito mostra os alertas gerais nesta aplicação web, incluindo alertas encontrados em outras páginas:

![[99 - Anexos/GDS Defence/attachments/6e236e6c-b5a7-431e-bc37-9d74a0c77b7d/Untitled.png]]

Também podemos verificar a aba `Alerts` na interface principal do ZAP para ver todos os problemas identificados. Se clicarmos em qualquer alerta, o ZAP nos mostrará seus detalhes e as páginas onde foi encontrado:

![[99 - Anexos/GDS Defence/attachments/783a2b71-1fef-4028-a1f2-7ddb1e8af12b/Untitled.png]]

### Scanner Ativo

Uma vez que a árvore do site esteja populada, podemos clicar no botão `Active Scan` no painel direito para iniciar uma varredura ativa em todas as páginas identificadas. Se ainda não tivermos executado uma varredura Spider na aplicação web, o ZAP executará automaticamente para construir uma árvore do site como alvo da varredura. Uma vez que a varredura Ativa começa, podemos ver seu progresso da mesma forma que fizemos com a varredura Spider:

![[99 - Anexos/GDS Defence/attachments/486d203b-69dd-4dd0-9413-974c8cb5c0c6/Untitled.png]]

O Scanner Ativo tentará vários tipos de ataques contra todas as páginas e parâmetros HTTP identificados para encontrar o maior número possível de vulnerabilidades. Por isso, a varredura Ativa levará mais tempo para ser concluída. Conforme a varredura Ativa roda, veremos o botão de alertas começando a ser populado com mais alertas conforme o ZAP descobre mais problemas. Além disso, podemos verificar a interface principal do ZAP para mais detalhes sobre a varredura em andamento e visualizar as várias solicitações enviadas pelo ZAP:

![[99 - Anexos/GDS Defence/attachments/e355c584-3eb8-4c1a-a582-c230eba31bb7/Untitled.png]]

Quando a varredura Ativa termina, podemos visualizar os alertas para ver quais devemos seguir. Embora todos os alertas devam ser reportados e considerados, os alertas de Alta gravidade são os que geralmente levam a comprometer diretamente a aplicação web ou o servidor back-end. Se clicarmos no botão de `High Alerts`, ele mostrará os alertas de Alta gravidade identificados:

![[99 - Anexos/GDS Defence/attachments/b2b96835-2342-4be9-8c61-0de46fd2783d/Untitled.png]]

Também podemos clicar nele para ver mais detalhes sobre ele e como podemos replicar e corrigir essa vulnerabilidade:

![[99 - Anexos/GDS Defence/attachments/914d2087-ebeb-40f5-877b-2ad0b590c9d9/Untitled.png]]

Na janela de detalhes do alerta, também podemos clicar na URL para ver os detalhes da solicitação e resposta que o ZAP usou para identificar essa vulnerabilidade, e podemos repetir a solicitação através do HUD do ZAP ou do Editor de Solicitações do ZAP:

![[99 - Anexos/GDS Defence/attachments/5479e4df-7d18-4060-a898-ab9c487e8a9d/Untitled.png]]

### Relatórios

Finalmente, podemos gerar um relatório com todos os achados identificados pelo ZAP através de suas várias varreduras. Para fazer isso, podemos selecionar `Report > Generate HTML Report` na barra superior, o que nos solicitará a localização para salvar o relatório. Também podemos exportar o relatório em outros formatos como XML ou Markdown. Uma vez que geramos nosso relatório, podemos abri-lo em qualquer navegador para visualizá-lo:

![[99 - Anexos/GDS Defence/attachments/5ae753eb-5404-4634-a35b-4025231de8aa/Untitled.png]]

Como podemos ver, o relatório mostra todos os detalhes identificados de maneira organizada, o que pode ser útil para manter um registro para várias aplicações web que executamos nossas varreduras durante um teste de penetração.
