---
tipo: curso
notion_id: 1c3b843c69aa81e796e2d65240150ffb
fonte_url: https://app.notion.com/p/1c3b843c69aa81e796e2d65240150ffb
titulo_original: Intercepting Web Request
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
ultima_edicao_origem: '2025-03-27T17:41:41.852Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Using Web Proxies/Web Proxies Notes/Intercepting Web Request 1c3b843c69aa81e796e2d65240150ffb.md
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
# Intercepting Web Request

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Using Web Proxies|Bug Bounty Course]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

Tags: Web Proxy
Página: 4

Agora que configuramos nosso proxy, podemos usá-lo para interceptar e manipular várias solicitações HTTP enviadas pela aplicação web que estamos testando. Vamos começar aprendendo como interceptar solicitações web, alterá-las e, em seguida, enviá-las para seu destino pretendido.

## Interceptando Solicitações

### Burp

No Burp, podemos navegar até a aba `Proxy`, e a interceptação de solicitações deve estar ativada por padrão. Se quisermos ligar ou desligar a interceptação de solicitações, podemos ir até a sub-aba `Intercept` e clicar no botão `Intercept is on/off` para fazer isso:

![[99 - Anexos/GDS Defence/attachments/a20af38e-e606-4455-9b28-7fbe0b6a4c33/Untitled.png]]

Assim que ativarmos a interceptação de solicitações, podemos iniciar o navegador pré-configurado e visitar nosso site-alvo após iniciá-lo no exercício ao final desta seção. Então, ao voltarmos ao Burp, veremos a solicitação interceptada aguardando nossa ação, e podemos clicar em `forward` para encaminhar a solicitação:

![[99 - Anexos/GDS Defence/attachments/be506921-3fca-43f8-8276-8c06d84bf3e8/Untitled.png]]

*Nota: como todo o tráfego do Firefox será interceptado neste caso, podemos ver outra solicitação sendo interceptada antes desta. Se isso acontecer, clique em 'Forward', até chegarmos à solicitação para o nosso IP alvo, como mostrado acima.*

### ZAP

No ZAP, a interceptação está desativada por padrão, como indicado pelo botão verde na barra superior (verde indica que as solicitações podem passar e não ser interceptadas). Podemos clicar neste botão para ligar ou desligar a Interceptação de Solicitações, ou podemos usar o atalho `[CTRL+B]` para alternar entre ativar ou desativar:

![[99 - Anexos/GDS Defence/attachments/435493d8-2d0a-484e-a7af-2bb55c0d9da4/Untitled.png]]

Então, podemos iniciar o navegador pré-configurado e revisitar a página do exercício. Veremos a solicitação interceptada no painel superior direito, e podemos clicar no passo (à direita do botão vermelho de interrupção) para encaminhar a solicitação:

![[99 - Anexos/GDS Defence/attachments/b2f5bdc8-ea1d-4a8a-9d9c-ed1c6b915557/Untitled.png]]

O ZAP também possui um recurso poderoso chamado **Heads Up Display (HUD)**, que nos permite controlar a maioria das principais funcionalidades do ZAP diretamente no navegador pré-configurado. Podemos habilitar o HUD clicando no botão no final da barra de menu superior:

![[99 - Anexos/GDS Defence/attachments/b8a1e8d0-6484-474c-bd07-683c290aa9ee/Untitled.png]]

O HUD possui muitos recursos que vamos abordar conforme avançamos no módulo. Para interceptar solicitações, podemos clicar no segundo botão de cima para baixo no painel esquerdo para ativar a interceptação de solicitações:

![[99 - Anexos/GDS Defence/attachments/c0e7b4cb-579f-4eea-bbe8-28aaca238ab6/Untitled.png]]

Agora, assim que atualizarmos a página ou enviarmos outra solicitação, o HUD interceptará a solicitação e a apresentará para nossa ação:

![[99 - Anexos/GDS Defence/attachments/408ba3fb-8d4e-416a-ae02-b630e474fcbd/Untitled.png]]

Podemos escolher `step` para enviar a solicitação e examinar sua resposta e interromper quaisquer solicitações adicionais, ou podemos escolher `continue` e permitir que a página envie as solicitações restantes. O botão `step` é útil quando queremos examinar cada passo da funcionalidade da página, enquanto `continue` é útil quando estamos interessados apenas em uma única solicitação e podemos encaminhar as solicitações restantes uma vez que atingimos nossa solicitação-alvo.

*Dica: A primeira vez que você usar o navegador pré-configurado do ZAP, será apresentado o tutorial do HUD. Você pode considerar fazer este tutorial após esta seção, pois ele ensinará o básico do HUD. Mesmo que você não compreenda tudo, as próximas seções devem cobrir o que foi perdido. Se você não receber o tutorial, pode clicar no botão de configuração no canto inferior direito e escolher "Take the HUD tutorial".*

## Manipulando Solicitações Interceptadas

Uma vez que interceptamos a solicitação, ela permanecerá pendente até que a encaminhemos, como fizemos acima. Podemos examinar a solicitação, manipulá-la para fazer quaisquer alterações que desejarmos e, em seguida, enviá-la ao seu destino. Isso nos ajuda a entender melhor que informações uma aplicação web específica está enviando em suas solicitações web e como ela pode responder a quaisquer alterações que façamos nessa solicitação.

Existem inúmeras aplicações para isso no Teste de Penetração Web, como testar:

- **Injeções SQL**
- **Injeções de Comando**
- **Bypass de Upload**
- **Bypass de Autenticação**
- **XSS**
- **XXE**
- **Tratamento de Erros**
- **Desserialização**

E muitas outras potenciais vulnerabilidades web, como veremos em outros módulos web na HTB Academy. Então, vamos mostrar isso com um exemplo básico para demonstrar a interceptação e manipulação de solicitações web.

Vamos reativar a interceptação de solicitações na ferramenta de nossa escolha, definir o valor do IP na página e clicar no botão `Ping`. Assim que nossa solicitação for interceptada, deveremos obter uma solicitação HTTP similar à seguinte:

```
POST /ping HTTP/1.1
Host: 46.101.23.188:30820
Content-Length: 4
Cache-Control: max-age=0
Upgrade-Insecure-Requests: 1
Origin: http://46.101.23.188:30820
Content-Type: application/x-www-form-urlencoded
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.114 Safari/537.36
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9
Referer: http://46.101.23.188:30820/
Accept-Encoding: gzip, deflate
Accept-Language: en-US,en;q=0.9
Connection: close

ip=1
```

Normalmente, podemos especificar apenas números no campo de IP usando o navegador, pois a página web nos impede de enviar qualquer caractere não numérico usando JavaScript no front-end. No entanto, com o poder de interceptar e manipular solicitações HTTP, podemos tentar usar outros caracteres para "quebrar" a aplicação (alterando o fluxo de solicitação/resposta ao manipular o parâmetro de destino, sem danificar a aplicação web alvo). Se a aplicação web não verificar e validar as solicitações HTTP no back-end, podemos ser capazes de manipulá-la e explorá-la.

Então, vamos mudar o valor do parâmetro `ip` de `1` para `;ls;` e ver como a aplicação web lida com nossa entrada:

![[99 - Anexos/GDS Defence/attachments/879c9ac5-352b-4505-9361-5658942b71d0/Untitled.png]]

Uma vez que clicamos em `continue/forward`, veremos que a resposta mudou da saída padrão de ping para a saída de `ls`, o que significa que manipulamos com sucesso a solicitação para injetar nosso comando:

![[99 - Anexos/GDS Defence/attachments/949593d3-635c-4f30-9f66-314cb2a70215/Untitled.png]]

Isso demonstra um exemplo básico de como a interceptação e manipulação de solicitações podem ajudar no teste de aplicações web para várias vulnerabilidades, o que é considerado uma ferramenta essencial para testar diferentes aplicações web de forma eficaz.

*Nota: Conforme mencionado anteriormente, não abordaremos ataques web específicos neste módulo, mas sim como Proxies Web podem facilitar vários tipos de ataques. Outros módulos web na HTB Academy cobrem esses tipos de ataques em profundidade.*
