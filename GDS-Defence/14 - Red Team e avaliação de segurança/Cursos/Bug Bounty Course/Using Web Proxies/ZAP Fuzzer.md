---
tipo: curso
notion_id: 1c3b843c69aa819e8d83e558145adfc0
fonte_url: https://app.notion.com/p/1c3b843c69aa819e8d83e558145adfc0
titulo_original: ZAP Fuzzer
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
ultima_edicao_origem: '2025-03-27T17:41:41.853Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Using Web Proxies/Web Proxies Notes/ZAP Fuzzer 1c3b843c69aa819e8d83e558145adfc0.md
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
# ZAP Fuzzer

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Using Web Proxies|Bug Bounty Course]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

Tags: Web Fuzzer
Página: 11

### Recursos Adicionais do ZAP: Web Fuzzers e Web Scanners

O ZAP (Zed Attack Proxy) oferece funcionalidades adicionais além do proxy web padrão, essenciais para testes de penetração de aplicações web. Uma das características mais importantes é o ZAP Fuzzer. Embora o ZAP Fuzzer não tenha algumas das funcionalidades avançadas do Burp Intruder, ele não limita a velocidade do fuzzing, o que o torna mais útil do que a versão gratuita do Intruder do Burp.

Nesta seção, tentaremos replicar o que fizemos na seção anterior usando o ZAP Fuzzer para ter uma comparação direta e decidir qual preferimos.

### Fuzzing

Para começar nosso fuzzing, visitaremos a URL do exercício no final desta seção para capturar uma solicitação de amostra. Como faremos fuzzing para diretórios, vamos visitar `<http://SERVER_IP:PORT/test/>` para colocar nossa localização de fuzzing em `test` posteriormente. Uma vez que localizarmos nossa solicitação no histórico do proxy, clicaremos com o botão direito sobre ela e selecionaremos `Attack > Fuzz`, o que abrirá a janela do Fuzzer:

![[99 - Anexos/GDS Defence/attachments/e9d31da7-30fe-4e54-b3bf-dbff4a9215b7/Untitled.png]]

As principais opções que precisamos configurar para nosso ataque de fuzzing são:

- **Fuzz Location**
- **Payloads**
- **Processors**
- **Options**

Vamos configurar cada uma delas para nosso ataque de fuzzing de diretórios web.

### Locations

A `Fuzz Location` é muito semelhante à `Payload Position` do Intruder, onde nossos payloads serão colocados. Para colocar nossa localização em uma certa palavra, podemos selecioná-la e clicar no botão `Add` no painel direito. Vamos selecionar `test` e clicar em `Add`:

![[99 - Anexos/GDS Defence/attachments/5682613e-f48d-4afc-9f09-ade279fffec7/Untitled.png]]

Podemos ver que isso colocou um marcador verde na nossa localização selecionada e abriu a janela de `Payloads` para configurarmos nossos payloads de ataque.

### Payloads

Os payloads de ataque no ZAP Fuzzer são semelhantes em conceito aos `Payloads` do Intruder, embora não sejam tão avançados quanto os do Intruder. Podemos clicar no botão `Add` para adicionar nossos payloads e selecionar entre 8 tipos diferentes de payload. Alguns deles são:

- **File:** Permite selecionar uma wordlist de payload a partir de um arquivo.
- **File Fuzzers:** Permite selecionar wordlists a partir de bancos de dados embutidos de wordlists.
- **Numberzz:** Gera sequências de números com incrementos personalizados.

Uma das vantagens do ZAP Fuzzer é ter wordlists embutidas que podemos escolher, de modo que não precisamos fornecer nossa própria wordlist. Mais bancos de dados podem ser instalados a partir do ZAP Marketplace, como veremos em uma seção posterior. Vamos selecionar `File Fuzzers` como o Tipo e, em seguida, escolher a primeira wordlist do dirbuster:

![[99 - Anexos/GDS Defence/attachments/baad6f72-3ef0-42e9-b49b-a3dfa553085f/Untitled.png]]

Uma vez que clicarmos no botão `Add`, nossa wordlist de payload será adicionada, e podemos examiná-la com o botão `Modify`.

### Processors

Também podemos querer realizar algum processamento em cada palavra da nossa wordlist de payload. Alguns dos processadores de payload que podemos usar são:

- Base64 Decode/Encode
- MD5 Hash
- Postfix String
- Prefix String
- SHA-1/256/512 Hash
- URL Decode/Encode
- Script

Como podemos ver, temos uma variedade de codificadores e algoritmos de hashing para selecionar. Podemos também adicionar uma string personalizada antes do payload com `Prefix String` ou uma string personalizada após o payload com `Postfix String`. Finalmente, o tipo `Script` permite selecionar um script personalizado que criamos e executá-lo em cada payload antes de usá-lo no ataque.

Vamos selecionar o processador `URL Encode` para nosso exercício para garantir que nosso payload seja codificado corretamente e evitar erros do servidor se nosso payload contiver caracteres especiais. Podemos clicar no botão `Generate Preview` para visualizar como nosso payload final ficará na solicitação:

![[99 - Anexos/GDS Defence/attachments/5d327cba-e66f-42bc-9628-f2a573569eda/Untitled.png]]

Uma vez feito isso, podemos clicar no botão `Add` para adicionar o processador e clicar em `Ok` nas janelas de processadores e payloads para fechá-las.

### Options

Finalmente, podemos configurar algumas opções para nossos fuzzers, semelhante ao que fizemos com o Burp Intruder. Por exemplo, podemos definir o número de threads simultâneos por varredura para 20, para que nossa varredura seja muito rápida:

![[99 - Anexos/GDS Defence/attachments/ac4cc085-c1f2-42d4-b697-3ec17cceb973/Untitled.png]]

O número de threads que configuramos pode ser limitado pela quantidade de poder de processamento do computador que queremos usar ou pelo número de conexões que o servidor nos permite estabelecer.

Podemos também escolher executar os payloads `Depth first`, que tentaria todas as palavras da wordlist em uma única posição de payload antes de passar para a próxima (por exemplo, tentar todas as senhas para um único usuário antes de realizar a força bruta no próximo usuário). Também poderíamos usar `Breadth first`, que executaria todas as palavras da wordlist em todas as posições de payload antes de passar para a próxima palavra (por exemplo, tentar todas as senhas para todos os usuários antes de passar para a próxima senha).

### Start

Com todas as nossas opções configuradas, podemos finalmente clicar no botão `Start Fuzzer` para iniciar nosso ataque. Uma vez que nosso ataque seja iniciado, podemos ordenar os resultados pelo código de resposta, pois estamos interessados apenas em respostas com código 200:

![[99 - Anexos/GDS Defence/attachments/b06e08a8-bb82-4da4-933a-fae7aaf45dbf/Untitled.png]]

Podemos ver que obtivemos um acerto com o código 200 com o payload `skills`, o que significa que o diretório `/skills/` existe no servidor e é acessível. Podemos clicar na solicitação na janela de resultados para ver seus detalhes:

![[99 - Anexos/GDS Defence/attachments/a2125d6e-776c-4b60-9c3c-55c099396642/Untitled.png]]

Podemos ver pela resposta que esta página é de fato acessível para nós. Há outros campos que podem indicar um acerto bem-sucedido, dependendo do cenário do ataque, como `Size Resp. Body`, que pode indicar que obtivemos uma página diferente se seu tamanho for diferente de outras respostas, ou `RTT` para ataques como injeções SQL baseadas em tempo, que são detectadas por um atraso no tempo de resposta do servidor.
