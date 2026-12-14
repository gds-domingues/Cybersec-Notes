---
tipo: curso
notion_id: 1c3b843c69aa810bb967c5ba2293c0cc
fonte_url: https://app.notion.com/p/1c3b843c69aa810bb967c5ba2293c0cc
titulo_original: Identifying SSTI
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Server-side Attacks
- Server-side Attack Notes
tags_originais:
- SSTI
ultima_edicao_origem: '2025-03-27T17:43:37.471Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Server-side Attacks/Server-side Attack Notes/Identifying SSTI 1c3b843c69aa810bb967c5ba2293c0cc.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Bug Bounty Course
modulo: Server-side Attacks
---
# Identifying SSTI

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Server-side Attacks|Bug Bounty Course]]

Tags: SSTI
Página: 9

### Confirmando e Identificando uma Vulnerabilidade SSTI

Antes de explorar uma vulnerabilidade de Injeção de Template no Lado do Servidor (SSTI), é essencial confirmar que a vulnerabilidade está presente. Além disso, precisamos identificar o motor de template que a aplicação web alvo utiliza, pois o processo de exploração depende altamente do motor de template em uso. Isso ocorre porque cada motor de template usa uma sintaxe ligeiramente diferente e suporta diferentes funções que podemos usar para fins de exploração.

### Confirmando SSTI

O processo de identificar uma vulnerabilidade SSTI é semelhante ao processo de identificar qualquer outra vulnerabilidade de injeção, como a injeção de SQL. A maneira mais eficaz é injetar caracteres especiais com significado semântico nos motores de template e observar o comportamento da aplicação web. Assim, a seguinte string de teste é comumente usada para provocar uma mensagem de erro em uma aplicação web vulnerável a SSTI, pois consiste em todos os caracteres especiais que têm um propósito semântico específico em motores de template populares:

```bash
${{<%[[99 - Anexos/GDS Defence/attachments/e300c4ec-d4d3-443f-9468-af27a78ca8c5/Untitled.png|%'"}}%\.
```

Como a string de teste acima deve quase certamente violar a sintaxe do template, ela deve resultar em um erro se a aplicação web for vulnerável a SSTI. Esse comportamento é semelhante a como injetar uma única aspa (') em uma aplicação web vulnerável a injeção de SQL pode quebrar a sintaxe de uma consulta SQL e, assim, resultar em um erro SQL.

Como exemplo prático, vamos olhar para nossa aplicação web de exemplo. Podemos inserir um nome, que então é refletido na página seguinte:

![Untitled]]

Para testar uma vulnerabilidade SSTI, podemos injetar a string de teste acima. Isso resulta na seguinte resposta da aplicação web:

![[99 - Anexos/GDS Defence/attachments/fa3d040a-6cf2-4c37-885e-420ef957aa82/Untitled.png]]

Como podemos ver, a aplicação web lança um erro. Embora isso não confirme que a aplicação web é vulnerável a SSTI, deve aumentar nossa suspeita de que o parâmetro pode estar vulnerável.

![[99 - Anexos/GDS Defence/attachments/8cfcd8f9-9c1c-484e-82b1-17910beb8dd4/Untitled.png]]

### Identificando o Motor de Template

Para permitir a exploração bem-sucedida de uma vulnerabilidade SSTI, primeiro precisamos determinar o motor de template usado pela aplicação web. Podemos utilizar pequenas variações no comportamento de diferentes motores de template para conseguir isso. Por exemplo, considere a seguinte visão geral comumente usada que contém pequenas diferenças em motores de template populares:

![[99 - Anexos/GDS Defence/attachments/af2cbffc-176e-41f7-a811-3a55ceb010bd/Untitled.png]]

Começaremos injetando o payload `${7*7}` e seguiremos o diagrama da esquerda para a direita, dependendo do resultado da injeção. Suponha que a injeção resultou em uma execução bem-sucedida do payload injetado. Nesse caso, seguimos a seta verde; caso contrário, seguimos a seta vermelha até chegarmos a um motor de template resultante.

Injetando o payload `${7*7}` em nossa aplicação web de exemplo resulta no seguinte comportamento:

![[99 - Anexos/GDS Defence/attachments/55ce1a2e-0102-42f3-8d09-5271e98e0cbc/Untitled.png]]

Como o payload injetado não foi executado, seguimos a seta vermelha e agora injetamos o payload `{{7*7}}`:

![[99 - Anexos/GDS Defence/attachments/a808edbd-b2a6-43c1-a4a2-00b75c84610d/Untitled.png]]

Desta vez, o payload foi executado pelo motor de template. Portanto, seguimos a seta verde e injetamos o payload `{{7*'7'}}`. O resultado nos permitirá deduzir o motor de template usado pela aplicação web. No Jinja, o resultado será `7777777`, enquanto no Twig, o resultado será `49`.

Ao seguir este processo, podemos confirmar a presença de uma vulnerabilidade SSTI e identificar o motor de template utilizado, permitindo-nos planejar e executar a exploração da vulnerabilidade de maneira eficaz.
