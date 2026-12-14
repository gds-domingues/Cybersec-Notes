---
tipo: curso
notion_id: 1c3b843c69aa81f6b2d0caa29a29efae
fonte_url: https://app.notion.com/p/1c3b843c69aa81f6b2d0caa29a29efae
titulo_original: Repeating Requests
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
- Web Proxy
ultima_edicao_origem: '2025-03-27T17:41:41.853Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Using Web Proxies/Web Proxies Notes/Repeating Requests 1c3b843c69aa81f6b2d0caa29a29efae.md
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
# Repeating Requests

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Using Web Proxies|Bug Bounty Course]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

Tags: Web Proxy
Página: 7

Nas seções anteriores, contornamos com sucesso a validação de entrada para usar uma entrada não numérica e alcançar a injeção de comandos no servidor remoto. Se quisermos repetir o mesmo processo com um comando diferente, teríamos que interceptar a solicitação novamente, fornecer uma carga útil diferente, encaminhá-la novamente e, finalmente, verificar nosso navegador para obter o resultado final.

Como você pode imaginar, se fizermos isso para cada comando, levaríamos uma eternidade para enumerar um sistema, já que cada comando exigiria 5-6 passos para ser executado. No entanto, para essas tarefas repetitivas, podemos utilizar a repetição de solicitações para tornar esse processo significativamente mais fácil.

A repetição de solicitações nos permite reenviar qualquer solicitação web que já tenha passado pelo proxy web. Isso nos permite fazer mudanças rápidas em qualquer solicitação antes de enviá-la e, em seguida, obter a resposta dentro de nossas ferramentas sem interceptar e modificar cada solicitação.

### Histórico de Proxy

Para começar, podemos visualizar o histórico de solicitações HTTP no Burp em `(Proxy > HTTP History)`:

![[99 - Anexos/GDS Defence/attachments/570b0f3f-3c44-4539-a542-10924d86b507/Untitled.png]]

No ZAP HUD, podemos encontrá-lo no painel inferior `History` ou na interface principal do ZAP, na aba `History`:

![[99 - Anexos/GDS Defence/attachments/f0f58bad-7df9-4c09-909e-ffec5e002d35/Untitled.png]]

Ambas as ferramentas também fornecem opções de filtragem e classificação para o histórico de solicitações, o que pode ser útil se lidarmos com um grande número de solicitações e quisermos localizar uma solicitação específica. Tente ver como os filtros funcionam em ambas as ferramentas.

**Nota:** Ambas as ferramentas também mantêm o histórico de `WebSockets`, que mostra todas as conexões iniciadas pelo aplicativo web mesmo após ser carregado, como atualizações assíncronas e busca de dados. `WebSockets` podem ser úteis ao realizar testes avançados de penetração web e estão fora do escopo deste módulo.

Se clicarmos em qualquer solicitação no histórico em qualquer uma das ferramentas, seus detalhes serão exibidos:

![[99 - Anexos/GDS Defence/attachments/220ca46b-f770-403b-9e71-4caa2cee34b0/Untitled.png]]

![[99 - Anexos/GDS Defence/attachments/b3f19e31-92d9-4cc0-b0b0-a6cc44781c21/Untitled.png]]

**Dica:** Enquanto o ZAP só mostra a solicitação final/modificada que foi enviada, o Burp fornece a capacidade de examinar tanto a solicitação original quanto a solicitação modificada. Se uma solicitação foi editada, o cabeçalho do painel dirá `Original Request`, e podemos clicar nela e selecionar `Edited Request` para examinar a solicitação final que foi enviada.

### Repetindo Solicitações

### Burp

Depois de localizar a solicitação que queremos repetir, podemos clicar em `[CTRL+R]` no Burp para enviá-la para a aba `Repeater`, e então podemos navegar até a aba `Repeater` ou clicar em `[CTRL+SHIFT+R]` para ir diretamente para ela. Uma vez na `Repeater`, podemos clicar em `Send` para enviar a solicitação:

![[99 - Anexos/GDS Defence/attachments/55784a02-b150-490d-9f8d-2c732e886489/Untitled.png]]

**Dica:** Também podemos clicar com o botão direito na solicitação e selecionar `Change Request Method` para mudar o método HTTP entre `POST/GET` sem precisar reescrever toda a solicitação.

### ZAP

No ZAP, uma vez que localizamos nossa solicitação, podemos clicar com o botão direito nela e selecionar `Open/Resend with Request Editor`, o que abrirá a janela do editor de solicitações, permitindo-nos reenviar a solicitação com o botão `Send` para enviar nossa solicitação:

![[99 - Anexos/GDS Defence/attachments/6ce85ca4-e14a-44dd-99dc-dbc2ccb3a10e/Untitled.png]]

Podemos também ver o menu suspenso `Method`, permitindo-nos alternar rapidamente o método da solicitação para qualquer outro método HTTP.

**Dica:** Por padrão, a janela do `Request Editor` no ZAP tem a `Request/Response` em abas diferentes. Você pode clicar nos botões de exibição para alterar como eles estão organizados. Para corresponder à aparência acima, escolha as mesmas opções de exibição mostradas na captura de tela.

Podemos alcançar o mesmo resultado no navegador preconfigurado com o `ZAP HUD`. Podemos localizar a solicitação no painel inferior `History`, e uma vez que clicarmos nela, a janela do `Request Editor` será exibida, permitindo-nos reenviá-la. Podemos selecionar `Replay in Console` para obter a resposta na mesma janela do HUD ou selecionar `Replay in Browser` para ver a resposta renderizada no navegador:

![[99 - Anexos/GDS Defence/attachments/12c104c6-0435-4cc1-a8f7-57f2b07af866/Untitled.png]]

Vamos tentar modificar nossa solicitação e enviá-la. Em todas as três opções (Burp Repeater, ZAP Request Editor e ZAP HUD), vemos que as solicitações são modificáveis, e podemos selecionar o texto que queremos alterar e substituí-lo por qualquer coisa que quisermos, e depois clicar no botão `Send` para enviá-la novamente:

![[99 - Anexos/GDS Defence/attachments/83b34d7a-789a-4bce-a41e-70b149803cd9/Untitled.png]]

Como podemos ver, conseguimos modificar facilmente o comando e obter instantaneamente sua saída usando o `Burp Repeater`. Tente fazer o mesmo no `ZAP Request Editor` e no `ZAP HUD` para ver como funcionam.

Finalmente, podemos ver em nossa solicitação `POST` anterior que os dados estão codificados em URL. Esta é uma parte essencial do envio de solicitações HTTP personalizadas, que discutiremos na próxima seção.
