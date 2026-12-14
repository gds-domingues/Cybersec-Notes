---
tipo: curso
notion_id: 1c3b843c69aa8134af03c93dd013c4af
fonte_url: https://app.notion.com/p/1c3b843c69aa8134af03c93dd013c4af
titulo_original: Attacking Session Tokens
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Broken Authentication
- Broken Authentication Notes
tags_originais:
- Session Attacks
ultima_edicao_origem: '2025-03-27T17:41:29.709Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Broken Authentication/Broken Authentication Notes/Attacking Session Tokens 1c3b843c69aa8134af03c93dd013c4af.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 08 - Segurança de aplicações e produtos
papel_estudo: aula
curso: Bug Bounty Course
modulo: Broken Authentication
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Attacking Session Tokens

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Broken Authentication|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Session Attacks
Página: 12

### Contornando Autenticação: Manipulação e Previsibilidade de Tokens de Sessão

Até agora, nos concentramos em abusar de implementações defeituosas da autenticação em aplicações web. No entanto, vulnerabilidades relacionadas à autenticação podem surgir não apenas da implementação da própria autenticação, mas também do manuseio de tokens de sessão. Tokens de sessão são identificadores únicos que uma aplicação web usa para identificar um usuário. Mais especificamente, o token de sessão está atrelado à sessão do usuário. Se um atacante puder obter um token de sessão válido de outro usuário, ele pode se passar pelo usuário para a aplicação web, assumindo assim a sessão deles.

### Ataque de Força Bruta

Suponha que um token de sessão não forneça aleatoriedade suficiente e seja criptograficamente fraco. Nesse caso, podemos realizar uma força bruta em tokens de sessão válidos de maneira semelhante à força bruta de tokens de redefinição de senha. Isso pode ocorrer se o token de sessão for muito curto ou contiver dados estáticos que não fornecem aleatoriedade ao token, ou seja, o token fornece entropia insuficiente.

Por exemplo, considere a seguinte aplicação web que atribui um token de sessão de quatro caracteres:

![[99 - Anexos/GDS Defence/attachments/17ef70b4-a891-46f1-8cd7-988a59c37921/Untitled.png]]

Como vimos em seções anteriores, uma string de quatro caracteres pode ser facilmente quebrada por força bruta. Assim, podemos usar as técnicas e comandos discutidos nas seções de Ataques de Força Bruta para realizar uma força bruta em todos os tokens de sessão possíveis e sequestrar todas as sessões ativas.

Esse cenário é relativamente raro no mundo real. Em uma variante um pouco mais comum, o próprio token de sessão tem comprimento suficiente; no entanto, o token consiste em valores fixos adicionados no início e no final, enquanto apenas uma pequena parte do token de sessão é dinâmica para fornecer aleatoriedade. Por exemplo, considere o seguinte token de sessão atribuído por uma aplicação web:

![[99 - Anexos/GDS Defence/attachments/f2a066cd-e21c-4f04-81a4-2e83ebcb6c10/Untitled.png]]

O token de sessão tem 32 caracteres; portanto, parece inviável enumerar os tokens válidos de outros usuários. No entanto, vamos enviar a solicitação de login várias vezes e registrar os tokens de sessão atribuídos pela aplicação web. Isso resulta nos seguintes tokens de sessão:

```
2c0c58b27c71a2ec5bf2b4b6e892b9f9
2c0c58b27c71a2ec5bf2b4546092b9f9
2c0c58b27c71a2ec5bf2b497f592b9f9
2c0c58b27c71a2ec5bf2b48bcf92b9f9
2c0c58b27c71a2ec5bf2b4735e92b9f9
```

Como podemos ver, todos os tokens de sessão são muito semelhantes. De fato, dos 32 caracteres, 28 são os mesmos para os cinco tokens capturados. Os tokens de sessão consistem na string estática `2c0c58b27c71a2ec5bf2b4` seguida por quatro caracteres aleatórios e a string estática `92b9f9`. Isso reduz a aleatoriedade efetiva dos tokens de sessão. Como 28 dos 32 caracteres são estáticos, há apenas quatro caracteres que precisamos enumerar para realizar uma força bruta em todas as sessões ativas existentes, permitindo-nos sequestrar todas as sessões ativas.

Outro exemplo vulnerável seria um identificador de sessão incrementado. Por exemplo, considere a captura dos tokens de sessão sucessivos:

```
141233
141234
141237
141238
141240
```

Como podemos ver, os tokens de sessão parecem ser números incrementais. Isso torna a enumeração de todas as sessões passadas e futuras trivial, já que precisamos simplesmente incrementar ou decrementar nosso token de sessão para obter sessões ativas e sequestrar contas de outros usuários.

Portanto, é crucial capturar múltiplos tokens de sessão e analisá-los para garantir que os tokens de sessão forneçam aleatoriedade suficiente para evitar ataques de força bruta contra eles.

### Ataques a Tokens de Sessão Previsíveis

Em um cenário mais realista, o token de sessão fornece aleatoriedade suficiente à primeira vista. No entanto, a geração de tokens de sessão não é verdadeiramente aleatória; pode ser prevista por um atacante com conhecimento da lógica de geração de tokens de sessão.

A forma mais simples de tokens de sessão previsíveis contém dados codificados que podemos manipular. Por exemplo, considere o seguinte token de sessão:

![[99 - Anexos/GDS Defence/attachments/61186327-aea4-4abf-bc53-ab690c180ef4/Untitled.png]]

Embora esse token de sessão possa parecer aleatório à primeira vista, uma análise simples revela que ele é dados codificados em base64:

```bash
Gabriel D@htb[/htb]$ echo -n dXNlcj1odGItc3RkbnQ7cm9sZT11c2Vy | base64 -d
user=htb-stdnt;role=user
```

Como podemos ver, o cookie contém informações sobre o usuário e o papel associado à sessão. No entanto, não há uma medida de segurança que nos impeça de manipular os dados. Podemos forjar nosso próprio token de sessão manipulando os dados e codificando-os em base64 para corresponder ao formato esperado. Isso nos permite forjar um cookie de admin:

```bash
Gabriel D@htb[/htb]$ echo -n 'user=htb-stdnt;role=admin' | base64
dXNlcj1odGItc3RkbnQ7cm9sZT1hZG1pbg==
```

Podemos enviar esse cookie para a aplicação web para obter acesso administrativo:

![[99 - Anexos/GDS Defence/attachments/409f1aa4-dc7b-4c67-a0f4-1eb83f3d0176/Untitled.png]]

O mesmo exploit funciona para cookies contendo dados codificados de maneira diferente. Também devemos ficar atentos a dados em codificação hex ou URL. Por exemplo, um token de sessão contendo dados codificados em hex pode parecer assim:

![[99 - Anexos/GDS Defence/attachments/67bc5248-4690-4430-9ff5-6147d9f5d8c3/Untitled.png]]

Assim como antes, podemos forjar um cookie de admin:

```bash
Gabriel D@htb[/htb]$ echo -n 'user=htb-stdnt;role=admin' | xxd -p
757365723d6874622d7374646e743b726f6c653d61646d696e
```

Outra variante de tokens de sessão contém o resultado de uma criptografia de uma sequência de dados. Um algoritmo criptográfico fraco pode levar ao escalonamento de privilégios ou contorno de autenticação, assim como a codificação simples. O manuseio inadequado de algoritmos criptográficos ou a injeção de dados fornecidos pelo usuário na entrada de uma função de criptografia podem levar a vulnerabilidades na geração de tokens de sessão. No entanto, muitas vezes é desafiador atacar tokens de sessão baseados em criptografia em uma abordagem de caixa preta sem acesso ao código-fonte responsável pela geração do token de sessão.
