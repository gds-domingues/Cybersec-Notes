---
tipo: curso
notion_id: 1c3b843c69aa81ceb8d5c3d5259bdebf
fonte_url: https://app.notion.com/p/1c3b843c69aa81ceb8d5c3d5259bdebf
titulo_original: Intercepting Respones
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Using Web Proxies/Web Proxies Notes/Intercepting Respones 1c3b843c69aa81ceb8d5c3d5259bdebf.md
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
# Intercepting Respones

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Using Web Proxies|Bug Bounty Course]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

Tags: Web Proxy
Página: 5

Em algumas situações, podemos precisar interceptar as respostas HTTP do servidor antes que elas cheguem ao navegador. Isso pode ser útil quando queremos alterar como uma página web específica aparece, como habilitar certos campos desativados ou mostrar certos campos ocultos, o que pode nos ajudar em nossas atividades de teste de penetração.

Então, vamos ver como podemos fazer isso com o exercício que testamos na seção anterior.

No nosso exercício anterior, o campo de IP só permitia a entrada de valores numéricos. Se interceptarmos a resposta antes que ela chegue ao nosso navegador, podemos editá-la para aceitar qualquer valor, o que nos permitiria inserir diretamente a payload que usamos da última vez.

### Burp

No Burp, podemos habilitar a interceptação de respostas indo para `(Proxy > Options)` e ativando `Intercept Response` em `Intercept Server Responses`:

![[99 - Anexos/GDS Defence/attachments/4b6e93df-840b-4c05-b43b-7e762bf91f9a/Untitled.png]]

Depois disso, podemos habilitar a interceptação de solicitações mais uma vez e atualizar a página com `[CTRL+SHIFT+R]` no nosso navegador (para forçar uma atualização completa). Quando voltarmos ao Burp, devemos ver a solicitação interceptada, e podemos clicar em `forward`. Assim que encaminharmos a solicitação, veremos nossa resposta interceptada:

![[99 - Anexos/GDS Defence/attachments/e504a035-0146-462b-84b0-7d7b36975be0/Untitled.png]]

Vamos tentar mudar `type="number"` na linha 27 para `type="text"`, o que deve nos permitir escrever qualquer valor que quisermos. Também vamos mudar `maxlength="3"` para `maxlength="100"` para podermos inserir entradas mais longas:

```html
<input type="text" id="ip" name="ip" min="1" max="255" maxlength="100"
    oninput="javascript: if (this.value.length > this.maxLength) this.value = this.value.slice(0, this.maxLength);"
    required>
```

Agora, uma vez que clicamos em `forward` novamente, podemos voltar ao Firefox para examinar a resposta editada:

![[99 - Anexos/GDS Defence/attachments/f34d953e-a75f-4a2e-b90c-4edb46147357/Untitled.png]]

Como podemos ver, conseguimos alterar a forma como a página é renderizada pelo navegador e agora podemos inserir qualquer valor que quisermos. Podemos usar a mesma técnica para habilitar permanentemente qualquer botão HTML desativado modificando seu código HTML.

*Exercício: Tente usar a payload que usamos da última vez diretamente no navegador, para testar como interceptar respostas pode facilitar o teste de penetração de aplicações web.*

### ZAP

Vamos tentar ver como podemos fazer o mesmo com o ZAP. Como vimos na seção anterior, quando nossas solicitações são interceptadas pelo ZAP, podemos clicar em `Step`, e ele enviará a solicitação e automaticamente interceptará a resposta:

Uma vez que façamos as mesmas alterações que fizemos anteriormente e clicamos em `Continue`, veremos que também podemos usar qualquer valor de entrada:

![[99 - Anexos/GDS Defence/attachments/bf13e2ac-f80e-4e9a-b251-1078c94b35b4/Untitled.png]]

No entanto, o ZAP HUD também possui outro recurso poderoso que pode nos ajudar em casos como este. Embora em muitas situações possamos precisar interceptar a resposta para fazer alterações personalizadas, se tudo o que quisermos for habilitar campos de entrada desativados ou mostrar campos de entrada ocultos, então podemos clicar no terceiro botão à esquerda (o ícone da lâmpada), e ele habilitará/exibirá esses campos sem precisarmos interceptar a resposta ou atualizar a página.

Por exemplo, a aplicação web abaixo tinha o campo de entrada de IP desativado:

Nesses casos, podemos clicar no botão `Show/Enable`, e ele habilitará o botão para nós, e podemos interagir com ele para adicionar nossa entrada:

![[99 - Anexos/GDS Defence/attachments/8e2e9dee-f07d-46c4-bdc2-09a6a853dd7a/Untitled.png]]

Podemos usar esse recurso de forma similar para mostrar todos os campos ou botões ocultos. O Burp também possui um recurso semelhante, que podemos habilitar em `Proxy > Options > Response Modification`, e então selecionar uma das opções, como `Unhide hidden form fields`.

![[99 - Anexos/GDS Defence/attachments/ecdfc39f-a0fe-4e74-9a96-c43e7df014a0/Untitled.png]]

Outro recurso semelhante é o botão `Comments`, que indicará as posições onde há comentários HTML que geralmente são visíveis apenas no código-fonte. Podemos clicar no botão `+` no painel esquerdo e selecionar `Comments` para adicionar o botão de `Comments`, e uma vez que clicamos nele, os indicadores de comentários devem ser exibidos. Por exemplo, a captura de tela abaixo mostra um indicador para uma posição que tem um comentário, e passar o cursor sobre ele mostra o conteúdo do comentário:

![[99 - Anexos/GDS Defence/attachments/6966bf1a-847a-4874-81a0-a45ad92100de/Untitled.png]]

Ser capaz de modificar a aparência da página web torna muito mais fácil para nós realizarmos testes de penetração de aplicações web em certos cenários, em vez de termos que enviar nossa entrada através de uma solicitação interceptada. Em seguida, veremos como podemos automatizar esse processo para modificar nossas alterações na resposta automaticamente, para que não precisemos continuar interceptando e alterando as respostas manualmente.
