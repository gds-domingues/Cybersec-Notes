---
tipo: curso
notion_id: 1c3b843c69aa81e8ab0df3f49cf4227e
fonte_url: https://app.notion.com/p/1c3b843c69aa81e8ab0df3f49cf4227e
titulo_original: Burp Scanner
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
ultima_edicao_origem: '2025-03-27T17:41:41.851Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Using Web Proxies/Web Proxies Notes/Burp Scanner 1c3b843c69aa81e8ab0df3f49cf4227e.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Bug Bounty Course
modulo: Using Web Proxies
---
# Burp Scanner

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Using Web Proxies|Bug Bounty Course]]

Tags: Web Scanner
Página: 12

### Funcionalidades Essenciais do Burp Suite: Scanner e Crawler

Uma característica essencial das ferramentas de proxy web são os scanners web. O Burp Suite vem com o Burp Scanner, um scanner poderoso para vários tipos de vulnerabilidades web, utilizando um Crawler para construir a estrutura do site e o Scanner para varreduras passivas e ativas.

O Burp Scanner é uma funcionalidade disponível apenas na versão Pro do Burp Suite e não está disponível na versão gratuita Community. Devido ao amplo escopo que o Burp Scanner cobre e aos recursos avançados que inclui, ele se destaca como uma ferramenta de nível empresarial e, como tal, é esperado que seja uma funcionalidade paga.

### Escopo do Alvo

Para iniciar uma varredura no Burp Suite, temos as seguintes opções:

1. Iniciar a varredura em uma solicitação específica do histórico do Proxy.
2. Iniciar uma nova varredura em um conjunto de alvos.
3. Iniciar uma varredura em itens no escopo.

Para iniciar uma varredura em uma solicitação específica do histórico do Proxy, podemos clicar com o botão direito sobre ela assim que a localizarmos no histórico e selecionar `Scan` para configurar a varredura antes de executá-la, ou selecionar `Passive/Active Scan` para iniciar rapidamente uma varredura com as configurações padrão:

![[99 - Anexos/GDS Defence/attachments/77817055-77aa-4713-aa50-306affec44de/Untitled.png]]

Também podemos clicar no botão `New Scan` na guia `Dashboard`, o que abriria a janela de configuração de Nova Varredura para configurar uma varredura em um conjunto de alvos personalizados. 

![[99 - Anexos/GDS Defence/attachments/cfe9ee16-0893-4667-90ff-dbef6a12a8a8/Untitled.png]]

Ao invés de criar uma varredura personalizada do zero, vamos ver como podemos utilizar o escopo para definir corretamente o que está incluído/excluído das nossas varreduras utilizando o Escopo de Alvo. 

![[99 - Anexos/GDS Defence/attachments/e16209a2-b382-4f22-9d4f-422c3c84d019/Untitled.png]]

O Escopo de Alvo pode ser utilizado com todos os recursos do Burp para definir um conjunto personalizado de alvos que serão processados.

![[99 - Anexos/GDS Defence/attachments/ea551e93-2350-45e9-b779-e1c4496b040c/Untitled.png]]

 O Burp também nos permite limitar-se a itens no escopo para economizar recursos, ignorando quaisquer URLs fora do escopo.

![[99 - Anexos/GDS Defence/attachments/9e4802c8-4889-4218-a5c0-60712d38b2d4/Untitled.png]]

### Crawler

Uma vez que tenhamos nosso escopo pronto, podemos ir para a guia `Dashboard` e clicar em `New Scan` para configurar nossa varredura, que será automaticamente preenchida com nossos itens no escopo:

![[99 - Anexos/GDS Defence/attachments/7e5d22de-564a-45b1-99f0-8d1166fd851a/Untitled.png]]

Vemos que o Burp nos dá duas opções de varredura: `Crawl and Audit` e `Crawl`. Um Web Crawler navega por um site acessando todos os links encontrados em suas páginas, acessando quaisquer formulários e examinando todas as solicitações que ele faz para construir um mapa abrangente do site. No final, o Burp Scanner nos apresenta um mapa do alvo, mostrando todos os dados acessíveis publicamente em um só lugar. Se selecionarmos `Crawl and Audit`, o Burp executará seu scanner após o Crawler, como veremos mais adiante.

### Configuração da Varredura

Vamos selecionar `Crawl` para começar e ir para a guia de configuração de Varredura para configurar nossa varredura. A partir daqui, podemos optar por clicar em `New` para criar uma configuração personalizada, que nos permitirá definir configurações como a velocidade ou limite de rastreamento, se o Burp tentará fazer login em formulários de login, entre outras configurações úteis. Por uma questão de simplicidade, vamos clicar no botão `Select from library`, que nos dá algumas configurações predefinidas das quais podemos escolher (ou configurações personalizadas que definimos anteriormente):

![[99 - Anexos/GDS Defence/attachments/832e14ff-dcdb-4189-a26f-ae28df7fef3c/Untitled.png]]

Selecionaremos a estratégia de Crawl mais rápida e continuaremos para a guia de login da aplicação. Nesta guia, podemos adicionar um conjunto de credenciais para o Burp tentar em quaisquer formulários/campos de login que encontrar. Também podemos gravar um conjunto de passos realizando um login manual no navegador pré-configurado, para que o Burp saiba quais passos seguir para obter uma sessão de login. Isso pode ser essencial se estivermos executando nossa varredura usando um usuário autenticado, permitindo-nos cobrir partes da aplicação web às quais o Burp não teria acesso de outra forma. Como não temos credenciais, deixaremos este campo vazio.

![[99 - Anexos/GDS Defence/attachments/b0e5c63d-812f-49ec-a753-e756c66fbe3b/Untitled.png]]

Com isso, podemos clicar no botão `Ok` para iniciar nossa varredura de Crawl. Assim que nossa varredura iniciar, poderemos ver seu progresso na guia `Dashboard` sob `Tasks`.

![[99 - Anexos/GDS Defence/attachments/ebe1078b-5f01-4388-ba6a-0a99c00d6379/Untitled.png]]

### Scanner Passivo

Agora que o mapa do site está totalmente construído, podemos optar por escanear este alvo em busca de vulnerabilidades potenciais. Ao escolher a opção `Crawl and Audit` na janela de Nova Varredura, o Burp realizará dois tipos de varreduras: uma varredura de Vulnerabilidade Passiva e uma varredura de Vulnerabilidade Ativa.

Diferentemente de uma varredura Ativa, uma Varredura Passiva não envia novas solicitações, mas analisa o código fonte das páginas já visitadas no alvo/escopo e tenta identificar potenciais vulnerabilidades. Isso é muito útil para uma análise rápida de um alvo específico, como tags HTML ausentes ou vulnerabilidades potenciais de XSS baseado em DOM. No entanto, sem enviar solicitações para testar e verificar essas vulnerabilidades, uma Varredura Passiva só pode sugerir uma lista de vulnerabilidades potenciais. Ainda assim, o Scanner Passivo do Burp fornece um nível de Confiança para cada vulnerabilidade identificada, o que também é útil para priorizar vulnerabilidades potenciais.

Vamos começar tentando realizar apenas uma varredura Passiva. Para isso, podemos selecionar novamente o alvo no `Target > Site map` ou uma solicitação no histórico do Proxy do Burp, clicar com o botão direito sobre ele e selecionar `Do passive scan` ou `Passively scan this target`. A varredura Passiva iniciará e sua tarefa pode ser vista também na guia `Dashboard`. Quando a varredura terminar, podemos clicar em `View Details` para revisar as vulnerabilidades identificadas e então selecionar a guia `Issue activity`.

![[99 - Anexos/GDS Defence/attachments/8db57169-3fd2-448a-986b-c1d277c08873/Untitled.png]]

Alternativamente, podemos visualizar todos os problemas identificados no painel de atividade de problemas na guia `Dashboard`. Como podemos ver, ele mostra a lista de vulnerabilidades potenciais, sua gravidade e confiança. Geralmente, procuramos vulnerabilidades com alta gravidade e alta confiança. No entanto, devemos incluir todos os níveis de gravidade e confiança para aplicações web muito sensíveis, com um foco especial em gravidade alta e confiança Confidente/Firme.

### Scanner Ativo

Finalmente, chegamos à parte mais poderosa do Burp Scanner, que é o seu Scanner Ativo de Vulnerabilidades. Uma varredura ativa realiza uma varredura mais abrangente do que uma Varredura Passiva, da seguinte forma:

1. Começa executando um Crawl e um web fuzzer (como dirbuster/ffuf) para identificar todas as páginas possíveis.
2. Executa uma Varredura Passiva em todas as páginas identificadas.
3. Verifica cada uma das vulnerabilidades identificadas pela Varredura Passiva e envia solicitações para verificá-las.
4. Realiza uma análise JavaScript para identificar outras vulnerabilidades potenciais.
5. Faz fuzzing em vários pontos de inserção e parâmetros identificados para procurar vulnerabilidades comuns como XSS, Injeção de Comando, Injeção SQL e outras vulnerabilidades web comuns.

O Scanner Ativo do Burp é considerado uma das melhores ferramentas nesse campo e é frequentemente atualizado para varrer novas vulnerabilidades web identificadas pela equipe de pesquisa do Burp.

Podemos iniciar uma varredura Ativa da mesma forma que começamos uma Varredura Passiva, selecionando `Do active scan` no menu de contexto em uma solicitação no histórico do Proxy do Burp. Alternativamente, podemos executar uma varredura em nosso escopo com o botão `New Scan` na guia `Dashboard`, o que nos permitiria configurar nossa varredura ativa. Desta vez, selecionaremos a opção `Crawl and Audit`, que realizará todos os pontos mencionados acima e tudo o que discutimos até agora.

![[99 - Anexos/GDS Defence/attachments/d10af576-c3fb-496c-87f4-57c0728b1bbd/Untitled.png]]

Também podemos definir as configurações de Crawl (como discutimos anteriormente) e as configurações de Auditoria. As configurações de Auditoria nos permitem selecionar que tipo de vulnerabilidades queremos verificar (padrão para todas), onde o scanner tentará inserir seus payloads, além de muitas outras configurações úteis. Mais uma vez, podemos selecionar uma configuração predefinida com o botão `Select from library`. Para nosso teste, como estamos interessados em vulnerabilidades graves que possam nos permitir controlar o servidor backend, selecionaremos a opção `Audit checks - critical issues only`. Finalmente, podemos adicionar detalhes de login, como vimos anteriormente com as configurações de Crawl.

![[99 - Anexos/GDS Defence/attachments/9408142e-a8c6-4faf-925d-6225577f42d8/Untitled.png]]

Assim que selecionarmos nossas configurações, podemos clicar no botão `Ok` para iniciar a varredura, e a tarefa de varredura ativa será adicionada no painel de `Tasks` na guia `Dashboard`:

![[99 - Anexos/GDS Defence/attachments/294ce8c7-ee87-453a-bd6b-15a2a89fa8e0/Untitled.png]]

A varredura executará todos os passos mencionados acima, o que é por isso que levará significativamente mais tempo para ser concluída do que nossas varreduras anteriores, dependendo das configurações que selecionamos. Conforme a varredura está em execução, podemos visualizar as várias solicitações que está fazendo clicando em `View details` e selecionando a guia `Logger`, ou indo para a guia `Logger` no Burp, que mostra todas as solicitações que passaram ou foram feitas pelo Burp.

Quando a varredura estiver concluída, podemos olhar para o painel de atividade de problemas na guia `Dashboard` para visualizar e filtrar todos os problemas identificados até agora. Do filtro acima dos resultados, vamos selecionar `High` e `Certain` e ver nossos resultados filtrados:

![[99 - Anexos/GDS Defence/attachments/b3bd2db3-265b-484e-b839-bd02fd0dc368/Untitled.png]]

Vemos que o Burp identificou uma vulnerabilidade de injeção de comando no sistema operacional (OS command injection), classificada com alta gravidade e confiança firme. Como o Burp tem firme confiança de que esta vulnerabilidade severa existe, podemos ler sobre ela clicando nela e lendo o aviso mostrado, além de visualizar a solicitação enviada e a resposta recebida, para saber se a vulnerabilidade pode ser explorada ou como ela representa uma ameaça ao servidor web:

### Relatórios

Finalmente, assim que todas as nossas varreduras forem concluídas e todos os problemas potenciais tiverem sido identificados, podemos ir para `Target > Site map`, clicar com o botão direito sobre nosso alvo e selecionar `Issue > Report issues for this host`. Seremos solicitados a selecionar o tipo de exportação para o relatório e quais informações gostaríamos de incluir nele. Depois de exportar o relatório, podemos abri-lo em qualquer navegador da web para visualizar seus detalhes:

![[99 - Anexos/GDS Defence/attachments/c2a31ff2-5333-4322-a27b-f7ab39f66c44/Untitled.png]]

Como podemos ver, o relatório do Burp é muito organizado e pode ser personalizado para incluir apenas problemas selecionados por gravidade/confiança. Ele também mostra detalhes de prova de conceito de como explorar a vulnerabilidade e informações sobre como remediá-la. Esses relatórios podem ser usados como dados suplementares para os relatórios detalhados que preparamos para nossos clientes ou desenvolvedores de aplicativos da web ao realizar um teste de penetração web ou podem ser armazenados para nossa referência futura. Nunca devemos simplesmente exportar um relatório de qualquer ferramenta de penetração e enviá-lo a um cliente como entrega final. Em vez disso, os relatórios e dados gerados pelas ferramentas podem ser úteis como apêndices para clientes que precisam dos dados brutos da varredura para esforços de remediação ou para importar em um painel de controle de rastreamento.
