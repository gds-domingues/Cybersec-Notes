---
tipo: curso
notion_id: 1c3b843c69aa81de8eb9f452f134a4d4
fonte_url: https://app.notion.com/p/1c3b843c69aa81de8eb9f452f134a4d4
titulo_original: Burp Intruder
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
- Web Fuzzer
ultima_edicao_origem: '2025-03-27T17:41:41.852Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Using Web Proxies/Web Proxies Notes/Burp Intruder 1c3b843c69aa81de8eb9f452f134a4d4.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: aula
curso: Bug Bounty Course
modulo: Using Web Proxies
---
# Burp Intruder

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Using Web Proxies|Bug Bounty Course]]

Tags: Web Fuzzer
Página: 10

### Recursos Adicionais do Burp e ZAP: Web Fuzzers e Web Scanners

Tanto o Burp quanto o ZAP oferecem funcionalidades adicionais além do proxy web padrão, essenciais para testes de penetração de aplicações web. Duas das características mais importantes são os web fuzzers e os web scanners. Os fuzzers integrados são ferramentas poderosas que atuam como ferramentas de fuzzing, enumeração e força bruta. Eles podem servir como uma alternativa para muitos dos fuzzers baseados em CLI que usamos, como ffuf, dirbuster, gobuster, wfuzz, entre outros.

O fuzzer web do Burp é chamado Burp Intruder, e pode ser usado para fuzzificar páginas, diretórios, subdomínios, parâmetros, valores de parâmetros, e muitas outras coisas. Embora seja muito mais avançado do que a maioria das ferramentas de fuzzing web baseadas em CLI, a versão gratuita Burp Community é limitada a uma velocidade de 1 solicitação por segundo, tornando-a extremamente lenta em comparação com ferramentas de fuzzing web baseadas em CLI, que podem processar até 10 mil solicitações por segundo. É por isso que usamos a versão gratuita do Burp Intruder apenas para consultas curtas. A versão Pro tem velocidade ilimitada, que pode rivalizar com as ferramentas de fuzzing web comuns, além das funcionalidades muito úteis do Burp Intruder, tornando-o uma das melhores ferramentas de fuzzing e força bruta para web.

Nesta seção, demonstraremos os diversos usos do Burp Intruder para fuzzing e enumeração na web.

### Target

Como de costume, vamos iniciar o Burp e seu navegador pré-configurado e, em seguida, visitar a aplicação web do exercício no final desta seção. Uma vez feito isso, podemos ir ao Proxy History, localizar nossa solicitação, clicar com o botão direito sobre ela e selecionar **Send to Intruder**, ou usar o atalho **[CTRL+I]** para enviar ao Intruder.

Podemos então ir ao Intruder clicando na sua aba ou com o atalho **[CTRL+SHIFT+I]**, que nos leva diretamente ao Burp Intruder:

![[99 - Anexos/GDS Defence/attachments/830fc1f1-e8ec-459d-9c0e-5504beea30d5/Untitled.png]]

Na primeira aba, 'Target', vemos os detalhes do alvo que iremos fuzzificar, alimentados pela solicitação que enviamos ao Intruder.

### Positions

A segunda aba, 'Positions', é onde colocamos o ponteiro de posição do payload, que é o ponto onde as palavras da nossa wordlist serão colocadas e iteradas. Vamos demonstrar como fuzzificar diretórios web, o que é semelhante ao que é feito por ferramentas como ffuf ou gobuster.

Para verificar se um diretório web existe, nosso fuzzing deve ser em 'GET /DIRECTORY/', de modo que páginas existentes retornem 200 OK, caso contrário, obteremos 404 NOT FOUND. Portanto, precisaremos selecionar DIRECTORY como a posição do payload, envolvendo-o com § ou selecionando a palavra DIRECTORY e clicando no botão **Add §**:

![[99 - Anexos/GDS Defence/attachments/eacb30b2-d2be-4799-8cc7-9eb524f5e4b5/Untitled.png]]

Dica: o DIRECTORY neste caso é o nome do ponteiro, que pode ser qualquer coisa, e pode ser usado para se referir a cada ponteiro, caso estejamos usando mais de uma posição com diferentes wordlists para cada.

A última coisa a selecionar na aba target é o Attack Type. O tipo de ataque define quantos ponteiros de payload são usados e determina qual payload é atribuído a qual posição. Para simplificar, vamos ficar com o primeiro tipo, Sniper, que usa apenas uma posição. Tente clicar no ? no topo da janela para ler mais sobre os tipos de ataque, ou confira este link.

**Nota:** Certifique-se de deixar as duas linhas extras no final da solicitação, caso contrário, podemos receber uma resposta de erro do servidor.

### Payloads

Na terceira aba, 'Payloads', podemos escolher e personalizar nossos payloads/wordlists. Este payload/wordlist é o que será iterado, e cada elemento/linha dele será colocado e testado um por um na Posição do Payload que escolhemos anteriormente. Há quatro coisas principais que precisamos configurar:

- **Payload Sets**
- **Payload Options**
- **Payload Processing**
- **Payload Encoding**

### Payload Sets

A primeira coisa que devemos configurar é o Payload Set. O conjunto de payloads identifica o número de Payload, dependendo do tipo de ataque e do número de Payloads que usamos nos Pontos de Posição de Payload:

![[99 - Anexos/GDS Defence/attachments/e3af80fa-d664-4db4-be03-bb724cabb0f4/Untitled.png]]

Neste caso, temos apenas um Payload Set, pois escolhemos o tipo de ataque 'Sniper' com apenas uma posição de payload. Se tivéssemos escolhido o tipo de ataque 'Cluster Bomb', por exemplo, e adicionado várias posições de payload, teríamos mais conjuntos de payloads para escolher e diferentes opções para cada um. No nosso caso, selecionaremos 1 para o conjunto de payloads.

Em seguida, precisamos selecionar o Payload Type, que é o tipo de payloads/wordlists que usaremos. O Burp fornece uma variedade de Tipos de Payload, cada um dos quais age de uma certa maneira. Por exemplo:

- **Simple List:** O tipo mais básico e fundamental. Fornecemos uma wordlist, e o Intruder itera sobre cada linha nela.
- **Runtime file:** Semelhante ao Simple List, mas carrega linha por linha conforme a varredura é executada para evitar o uso excessivo de memória pelo Burp.
- **Character Substitution:** Permite especificar uma lista de caracteres e suas substituições, e o Burp Intruder tenta todas as permutações potenciais.

Há muitos outros Tipos de Payload, cada um com suas próprias opções, e muitos dos quais podem construir wordlists personalizadas para cada ataque. Tente clicar no ? ao lado de Payload Sets, e depois clique em Payload Type, para saber mais sobre cada Tipo de Payload. No nosso caso, vamos usar um Simple List básico.

### Payload Options

Em seguida, devemos especificar as Opções de Payload, que são diferentes para cada Tipo de Payload que selecionamos em Payload Sets. Para um Simple List, temos que criar ou carregar uma wordlist. Para isso, podemos inserir cada item manualmente clicando em Add, o que construiria nossa wordlist em tempo real. A outra opção mais comum é clicar em Load e, em seguida, selecionar um arquivo para carregar no Burp Intruder.

Selecionaremos `/opt/useful/SecLists/Discovery/Web-Content/common.txt` como nossa wordlist. Podemos ver que o Burp Intruder carrega todas as linhas da nossa wordlist na tabela de Opções de Payload:

![[99 - Anexos/GDS Defence/attachments/437fe88a-2989-4641-a4b3-b64002adf915/Untitled.png]]

Podemos adicionar outra wordlist ou adicionar manualmente alguns itens, e eles seriam anexados à mesma lista de itens. Podemos usar isso para combinar várias wordlists ou criar wordlists personalizadas. No Burp Pro, também podemos selecionar de uma lista de wordlists existentes contidas no Burp escolhendo a opção do menu **Add from list**.

Dica: Caso você queira usar uma wordlist muito grande, é melhor usar `Runtime file` como Tipo de Payload em vez de Simple List, para que o Burp Intruder não tenha que carregar toda a wordlist com antecedência, o que pode consumir muita memória.

### Payload Processing

Outra opção que podemos aplicar é o Payload Processing, que nos permite determinar regras de fuzzing sobre a wordlist carregada. Por exemplo, se quisermos adicionar uma extensão após nosso item de payload, ou se quisermos filtrar a wordlist com base em critérios específicos, podemos fazer isso com o processamento de payload.

Vamos tentar adicionar uma regra que pula qualquer linha que comece com um . (como mostrado na captura de tela da wordlist anteriormente). Podemos fazer isso clicando no botão Add e, em seguida, selecionando `Skip if matches regex`, que nos permite fornecer um padrão regex para itens que queremos pular. Em seguida, podemos fornecer um padrão regex que corresponda a linhas começando com ., que é: `^\..*$`:

![[99 - Anexos/GDS Defence/attachments/cf836eb8-45b4-44ca-9033-fa646ef31051/Untitled.png]]

Podemos ver que nossa regra é adicionada e habilitada:

![[99 - Anexos/GDS Defence/attachments/d89e78cd-13e4-4326-8270-15ef2c2f68a2/Untitled.png]]

### Payload Encoding

A quarta e última opção que podemos aplicar é o Payload Encoding, permitindo-nos habilitar ou desabilitar a codificação URL do Payload.

![[99 - Anexos/GDS Defence/attachments/ae6f1cc4-fe23-4fbd-90e0-8a4d734fce04/Untitled.png]]

Deixaremos habilitado.

### Options

Finalmente, podemos personalizar nossas opções de ataque na aba Options. Há muitas opções que podemos personalizar (ou deixar no padrão) para nosso ataque. Por exemplo, podemos definir o número de tentativas em caso de falha e a pausa antes da tentativa para 0.

Outra opção útil é o Grep - Match, que nos permite marcar solicitações específicas dependendo de suas respostas. Como estamos fuzzificando diretórios web, estamos interessados apenas em respostas com o código HTTP 200 OK. Então, primeiro vamos habilitá-lo e depois clicar em **Clear** para limpar a lista atual. Depois disso, podemos digitar `200 OK` para corresponder a qualquer solicitação com essa string e clicar em **Add** para adicionar a nova regra. Finalmente, também desabilitaremos **Exclude HTTP Headers**, pois o que estamos procurando está no cabeçalho HTTP:

![[99 - Anexos/GDS Defence/attachments/77a89477-d2b6-45b6-af84-70cfe04d1848/Untitled.png]]

Podemos também utilizar a opção Grep - Extract, que é útil se as respostas HTTP forem longas, e estamos interessados apenas em uma parte específica da resposta. Isso nos ajuda a mostrar apenas uma parte específica da resposta. Estamos procurando apenas respostas com o código HTTP 200 OK, independentemente do seu conteúdo, então não optaremos por esta opção.

Experimente outras opções do Intruder e use a ajuda do Burp clicando no ? ao lado de cada uma para saber mais sobre cada opção.

**Nota:** Podemos também usar a aba Resource Pool para especificar quanto dos recursos de rede o Intruder usará, o que pode ser útil para ataques muito grandes. Para nosso exemplo, deixaremos nos valores padrão.

### Attack

Agora que tudo está devidamente configurado, podemos clicar no botão **Start Attack** e esperar que nosso ataque termine. Mais uma vez, na versão gratuita Community, esses ataques serão muito lentos e levarão um tempo considerável para wordlists mais longas.

A primeira coisa que notaremos é que todas as linhas começando com . foram puladas, e começamos diretamente com as linhas seguintes:

![[99 - Anexos/GDS Defence/attachments/4abe00a2-634b-43a9-b96f-8c447675129d/Untitled.png]]

Podemos também ver a coluna `200 OK`, que mostra as solicitações que correspondem ao valor grep `200 OK` que especificamos na aba Options. Podemos clicar nela para ordenar por ela, de modo que teremos resultados correspondentes no topo. Caso contrário, podemos ordenar por status ou por Length. Uma vez que nossa varredura esteja concluída, veremos que obtemos um hit em `/admin`:

![[99 - Anexos/GDS Defence/attachments/ca0aa9f2-e660-4585-a5d4-74020f22c350/Untitled.png]]

Agora podemos visitar manualmente a página `<http://SERVER_IP:PORT/admin/>`, para garantir que ela realmente existe.

Da mesma forma, podemos usar o Burp Intruder para fazer qualquer tipo de fuzzing e força bruta na web, incluindo força bruta para senhas, ou fuzzing para certos parâmetros PHP, e assim por diante. Podemos até usar o Intruder para realizar ataques de password spraying contra aplicações que utilizam autenticação Active Directory (AD), como Outlook Web Access (OWA), portais VPN SSL, Serviços de Área de Trabalho Remota (RDS), Citrix, aplicações web personalizadas que usam autenticação AD, e mais. No entanto, como a versão gratuita do Intruder é extremamente limitada, na próxima seção, veremos o fuzzer do ZAP e suas várias opções, que não têm um nível pago.
