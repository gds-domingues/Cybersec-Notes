---
tipo: curso
notion_id: 1c3b843c69aa8114ad5de4ca96ceadde
fonte_url: https://app.notion.com/p/1c3b843c69aa8114ad5de4ca96ceadde
titulo_original: Injecting Commands
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Command Injections
- Command Injection Notes
tags_originais:
- Exploitation
ultima_edicao_origem: '2025-03-27T17:42:17.478Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Command Injections/Command Injection Notes/Injecting Commands 1c3b843c69aa8114ad5de4ca96ceadde.md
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
modulo: Command Injections
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Injecting Commands

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Command Injections|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Exploitation
Página: 3

**Tentativa de Exploração da Injeção de Comando com o Operador de Ponto e Vírgula**

Até agora, identificamos que a aplicação web Host Checker pode ser vulnerável a injeções de comando e discutimos vários métodos de injeção que podemos utilizar para explorar a aplicação web. Vamos começar nossas tentativas de injeção de comando com o operador de ponto e vírgula (`;`).

### Injetando Nosso Comando

Podemos adicionar um ponto e vírgula após nosso IP de entrada 127.0.0.1 e, em seguida, adicionar nosso comando (por exemplo, `whoami`), de modo que o payload final que usaremos seja `(127.0.0.1; whoami)`. O comando final a ser executado seria:

```bash
ping -c 1 127.0.0.1; whoami
```

Primeiro, vamos testar o comando acima em nossa VM Linux para garantir que ele seja executado corretamente:

**Executando Comandos**

```bash
21y4d@htb[/htb]$ ping -c 1 127.0.0.1; whoami

PING 127.0.0.1 (127.0.0.1) 56(84) bytes of data.
64 bytes from 127.0.0.1: icmp_seq=1 ttl=64 time=1.03 ms

--- 127.0.0.1 ping statistics ---
1 packets transmitted, 1 received, 0% packet loss, time 0ms
rtt min/avg/max/mdev = 1.034/1.034/1.034/0.000 ms
21y4d
```

Como podemos ver, o comando final foi executado com sucesso e obtivemos a saída de ambos os comandos. Agora, podemos tentar usar nosso payload anterior na aplicação web Host Checker.

![[99 - Anexos/GDS Defence/attachments/676136f8-7f0e-466d-a25d-960a3ab37367/Untitled.png]]

**Tentativa de Injeção Básica**

Como podemos ver, a aplicação web rejeitou nossa entrada, pois parece aceitar apenas entradas no formato de IP. No entanto, pela aparência da mensagem de erro, parece que ela se origina do front-end e não do back-end. Podemos verificar isso com as Ferramentas de Desenvolvedor do Firefox clicando [CTRL + SHIFT + E] para mostrar a aba Network e, em seguida, clicando no botão Check novamente:

![[99 - Anexos/GDS Defence/attachments/829b9a60-53ee-44f9-8d49-9dd4a3bdd682/Untitled.png]]

**Injeção Básica**

Como podemos ver, nenhuma nova solicitação de rede foi feita quando clicamos no botão Check, e ainda assim recebemos uma mensagem de erro. Isso indica que a validação da entrada do usuário está ocorrendo no front-end.

Isso parece ser uma tentativa de impedir que enviemos payloads maliciosos, permitindo apenas entradas no formato de IP. No entanto, é muito comum que os desenvolvedores realizem a validação apenas no front-end, sem validar ou sanitizar a entrada no back-end. Isso ocorre por vários motivos, como ter duas equipes diferentes trabalhando no front-end e no back-end ou confiar na validação do front-end para impedir payloads maliciosos.

No entanto, como veremos, validações do front-end geralmente não são suficientes para prevenir injeções, pois podem ser facilmente contornadas enviando solicitações HTTP personalizadas diretamente ao back-end.

### Contornando a Validação do Front-End

O método mais fácil para personalizar as solicitações HTTP enviadas ao servidor back-end é usar um proxy web que pode interceptar as solicitações HTTP enviadas pela aplicação. Para isso, podemos iniciar o Burp Suite ou ZAP e configurar o Firefox para usar o proxy através deles. Em seguida, podemos ativar o recurso de interceptação do proxy, enviar uma solicitação padrão da aplicação web com qualquer IP (por exemplo, 127.0.0.1), e enviar a solicitação HTTP interceptada para o repeater clicando [CTRL + R]. Devemos ter a solicitação HTTP para personalização:

![[99 - Anexos/GDS Defence/attachments/38ce113b-c7d4-48de-b15d-b4975b505763/Untitled.png]]

**Injeção Básica**

Agora podemos personalizar nossa solicitação HTTP e enviá-la para ver como a aplicação web a manipula. Começaremos usando o mesmo payload anterior (127.0.0.1; whoami). Também devemos URL-encodar nosso payload para garantir que seja enviado conforme pretendido. Podemos fazer isso selecionando o payload e clicando [CTRL + U]. Finalmente, clicamos em Send para enviar nossa solicitação HTTP:

![[99 - Anexos/GDS Defence/attachments/e8bd9904-1efc-4f42-8cc3-b1b037c14dba/Untitled.png]]

**Injeção Básica**

Como podemos ver, a resposta que recebemos desta vez contém a saída do comando `ping` e o resultado do comando `whoami`, indicando que conseguimos injetar nosso novo comando com sucesso.
