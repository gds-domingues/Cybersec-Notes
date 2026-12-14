---
tipo: curso
notion_id: 1c3b843c69aa8106a7a2dda09e5e770f
fonte_url: https://app.notion.com/p/1c3b843c69aa8106a7a2dda09e5e770f
titulo_original: Automatic Modification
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Using Web Proxies/Web Proxies Notes/Automatic Modification 1c3b843c69aa8106a7a2dda09e5e770f.md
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
# Automatic Modification

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Using Web Proxies|Bug Bounty Course]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

Tags: Web Proxy
Página: 6

Podemos querer aplicar certas modificações a todas as solicitações HTTP saindo ou a todas as respostas HTTP recebidas em determinadas situações. Nesses casos, podemos utilizar modificações automáticas baseadas em regras que definimos, para que as ferramentas de proxy web as apliquem automaticamente.

### Modificação Automática de Solicitações

Vamos começar com um exemplo de modificação automática de solicitações. Podemos escolher corresponder qualquer texto dentro de nossas solicitações, seja no cabeçalho da solicitação ou no corpo da solicitação, e depois substituí-los por textos diferentes. Para fins de demonstração, vamos substituir nosso User-Agent por "HackTheBox Agent 1.0", o que pode ser útil em casos onde estamos lidando com filtros que bloqueiam certos User-Agents.

### Burp

Podemos ir para `(Proxy > Options > Match and Replace)` e clicar em `Add` no Burp. Conforme mostra a captura de tela abaixo, vamos definir as seguintes opções:

![[99 - Anexos/GDS Defence/attachments/56e2ec23-b26e-40fe-85b9-d6295ed6c2fe/Untitled.png]]

1. **Type:** Request header
    - Porque a mudança que queremos fazer será no cabeçalho da solicitação e não no corpo.
2. **Match:** ^User-Agent.*$
    - O padrão regex que corresponde a toda a linha com `User-Agent`.
3. **Replace:** User-Agent: HackTheBox Agent 1.0
    - Este é o valor que substituirá a linha que correspondemos acima.
4. **Regex match:** True
    - Não sabemos a string exata do User-Agent que queremos substituir, então usaremos regex para corresponder qualquer valor que corresponda ao padrão que especificamos acima.

Uma vez que inserirmos as opções acima e clicarmos em `Ok`, nossa nova opção de `Match and Replace` será adicionada e ativada, e começará automaticamente a substituir o cabeçalho `User-Agent` em nossas solicitações com nosso novo `User-Agent`. Podemos verificar isso visitando qualquer site usando o navegador preconfigurado do Burp e revisando a solicitação interceptada. Veremos que nosso User-Agent foi automaticamente substituído:

![[99 - Anexos/GDS Defence/attachments/4a9f17a2-1a8d-493a-911a-dec97847a9a4/Untitled.png]]

### ZAP

O ZAP tem um recurso semelhante chamado `Replacer`, que podemos acessar pressionando `[CTRL+R]` ou clicando em `Replacer` no menu de opções do ZAP. É bastante semelhante ao que fizemos acima, então podemos clicar em `Add` e adicionar as mesmas opções que usamos anteriormente:

![[99 - Anexos/GDS Defence/attachments/d3cccf73-7735-49cf-9d02-26d186809df8/Untitled.png]]

1. **Description:** HTB User-Agent.
2. **Match Type:** Request Header (será adicionado se não estiver presente).
3. **Match String:** User-Agent.
    - Podemos selecionar o cabeçalho que queremos no menu suspenso, e o ZAP substituirá seu valor.
4. **Replacement String:** HackTheBox Agent 1.0.
5. **Enable:** True.

O ZAP também tem a opção `Request Header String` que podemos usar com um padrão Regex. Tente usar essa opção com os mesmos valores que usamos para o Burp para ver como funciona.

O ZAP também fornece a opção de definir os `Initiators`, que podemos acessar clicando na outra aba na janela mostrada acima. `Initiators` nos permite selecionar onde nossa opção `Replacer` será aplicada. Manteremos a opção padrão de `Apply to all HTTP(S) messages` para aplicar em todos os lugares.

Podemos agora habilitar a interceptação de solicitações pressionando `[CTRL+B]`, depois podemos visitar qualquer página no navegador preconfigurado do ZAP:

![[99 - Anexos/GDS Defence/attachments/e5b8ea00-c61b-419d-bd28-1dc48ed5cf4f/Untitled.png]]

### Modificação Automática de Respostas

O mesmo conceito pode ser usado com respostas HTTP também. Na seção anterior, você deve ter notado que quando interceptamos a resposta, as modificações que fizemos no campo IP foram temporárias e não foram aplicadas quando atualizamos a página, a menos que interceptássemos a resposta e as adicionássemos novamente. Para resolver isso, podemos automatizar a modificação da resposta de maneira semelhante ao que fizemos acima para habilitar automaticamente qualquer caractere no campo IP para facilitar a injeção de comandos.

Vamos voltar para `(Proxy > Options > Match and Replace)` no Burp para adicionar outra regra. Desta vez, usaremos o tipo `Response body` já que a mudança que queremos fazer existe no corpo da resposta e não nos cabeçalhos. Neste caso, não precisamos usar regex, pois sabemos a string exata que queremos substituir, embora seja possível usar regex para fazer a mesma coisa, se preferirmos.

![[99 - Anexos/GDS Defence/attachments/6c8d93cc-a61b-44c1-9f6a-936e3ad06d90/Untitled.png]]

1. **Type:** Response body.
2. **Match:** type="number".
3. **Replace:** type="text".
4. **Regex match:** False.

Tente adicionar outra regra para mudar `maxlength="3"` para `maxlength="100"`.

Agora, uma vez que atualizarmos a página com `[CTRL+SHIFT+R]`, veremos que podemos adicionar qualquer entrada ao campo de entrada, e isso deve persistir entre as atualizações da página também:

![[99 - Anexos/GDS Defence/attachments/aae4f1a2-b78a-4cc6-a9f8-c0c8519a416d/Untitled.png]]

Podemos agora clicar em `Ping`, e nossa injeção de comando deve funcionar sem interceptar e modificar a solicitação.

*Exercício 1:* Tente aplicar as mesmas regras com o `ZAP Replacer`. Você pode clicar na aba abaixo para mostrar as opções corretas.

*Exercício 2:* Tente adicionar uma regra que automaticamente adicione `;ls;` quando clicarmos em `Ping`, correspondendo e substituindo o corpo da solicitação do pedido `Ping`.
