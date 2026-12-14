---
tipo: curso
notion_id: 1c3b843c69aa8164923bc898adf1b5cc
fonte_url: https://app.notion.com/p/1c3b843c69aa8164923bc898adf1b5cc
titulo_original: Introduction to Sessions
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Session Security
- Session Security Notes
tags_originais:
- Introduction
ultima_edicao_origem: '2025-03-27T17:41:19.186Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Session Security/Session Security Notes/Introduction to Sessions 1c3b843c69aa8164923bc898adf1b5cc.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: aula
curso: Bug Bounty Course
modulo: Session Security
---
# Introduction to Sessions

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Session Security|Bug Bounty Course]]

Tags: Introduction
Página: 1

### Gerenciamento e Segurança de Sessões de Usuário

Uma sessão de usuário pode ser definida como uma sequência de requisições originadas do mesmo cliente e as respostas associadas durante um período específico. Aplicações web modernas precisam manter sessões de usuário para rastrear informações e status sobre cada usuário. As sessões de usuário facilitam a atribuição de direitos de acesso ou autorização, configurações de localização, etc., enquanto os usuários interagem com uma aplicação, tanto antes quanto após a autenticação.

O HTTP é um protocolo de comunicação sem estado, e como tal, qualquer transação de solicitação-resposta não está relacionada a outras transações. Isso significa que cada solicitação deve carregar todas as informações necessárias para que o servidor possa agir de forma apropriada, e o estado da sessão reside apenas no lado do cliente.

Para isso, as aplicações web utilizam cookies, parâmetros de URL, argumentos de URL (em requisições GET), argumentos de corpo (em requisições POST), e outras soluções proprietárias para rastreamento e gerenciamento de sessões.

### Segurança do Identificador de Sessão

Um identificador de sessão único (ID de Sessão) ou token é a base sobre a qual as sessões de usuário são geradas e diferenciadas.

**Risco de Roubo de Sessão:**

Se um atacante obtiver um identificador de sessão, isso pode resultar em sequestro de sessão, onde o atacante pode essencialmente se passar pela vítima na aplicação web.

Um atacante pode obter um identificador de sessão através de várias técnicas, que não incluem necessariamente ataques ativos à vítima. Um identificador de sessão também pode ser:

- Capturado através de sniffing de tráfego/pacotes passivos
- Identificado em logs
- Previsto
- Forçado por força bruta

**Nível de Segurança do Identificador de Sessão:**

O nível de segurança de um identificador de sessão depende de:

1. **Escopo de Validade:** Um identificador de sessão seguro deve ser válido para uma única sessão.
2. **Aleatoriedade:** Um identificador de sessão seguro deve ser gerado por um algoritmo robusto de geração de números/strings aleatórios para que não possa ser previsto.
3. **Tempo de Validade:** Um identificador de sessão seguro deve expirar após um determinado período.

Tecnologias de programação estabelecidas (PHP, JSP, etc.) geram identificadores de sessão que "compõem" com os requisitos de escopo de validade, aleatoriedade e tempo de validade mencionados. Se você encontrar uma implementação personalizada de geração de identificador de sessão, prossiga com extrema cautela e seja o mais exaustivo possível em seus testes.

O nível de segurança de um identificador de sessão também depende do local onde ele é armazenado:

- **URL:** Se for o caso, o cabeçalho HTTP Referer pode vazar um identificador de sessão para outros sites. Além disso, o histórico do navegador também conterá qualquer identificador de sessão armazenado na URL.
- **HTML:** Se for o caso, o identificador de sessão pode ser identificado tanto na memória cache do navegador quanto em proxies intermediários.
- **sessionStorage:** `sessionStorage` é um recurso de armazenamento do navegador introduzido no HTML5. Identificadores de sessão armazenados no `sessionStorage` podem ser recuperados enquanto a aba ou o navegador estiverem abertos. Em outras palavras, os dados do `sessionStorage` são limpos quando a sessão da página termina. Note que uma sessão de página sobrevive a recarregamentos e restaurações de página.
- **localStorage:** `localStorage` é um recurso de armazenamento do navegador introduzido no HTML5. Identificadores de sessão armazenados no `localStorage` podem ser recuperados enquanto o `localStorage` não for excluído pelo usuário. Isso ocorre porque os dados armazenados no `localStorage` não serão excluídos quando o processo do navegador for encerrado, com exceção das sessões de "navegação privada" ou "anônima", onde os dados armazenados no `localStorage` são excluídos quando a última aba é fechada.

Identificadores de sessão que são gerenciados sem interferência do servidor ou que não seguem as "características" seguras acima devem ser relatados como fracos.

### Tipos de Ataques a Sessões

Este módulo cobrirá diferentes tipos de ataques a sessões e como explorá-los. São eles:

1. **Sequestro de Sessão:** Em ataques de sequestro de sessão, o atacante aproveita identificadores de sessão inseguros, encontra uma maneira de obtê-los e os usa para autenticar-se no servidor e se passar pela vítima.
2. **Fixação de Sessão:** A fixação de sessão ocorre quando um atacante consegue fixar um identificador de sessão (válido). Como você pode imaginar, o atacante precisará enganar a vítima para que ela faça login na aplicação usando o identificador de sessão mencionado. Se a vítima o fizer, o atacante pode prosseguir para um ataque de sequestro de sessão (uma vez que o identificador de sessão já é conhecido).
3. **XSS (Cross-Site Scripting):** Com foco em sessões de usuário. XSS pode permitir que um atacante execute código malicioso no navegador da vítima, potencialmente acessando ou manipulando identificadores de sessão.
4. **CSRF (Cross-Site Request Forgery):** O Cross-Site Request Forgery (CSRF ou XSRF) é um ataque que força um usuário final a executar ações inadvertidas em uma aplicação web na qual ele está atualmente autenticado. Esse ataque geralmente é realizado com a ajuda de páginas web criadas pelo atacante que a vítima deve visitar ou interagir. Essas páginas web contêm requisições maliciosas que herdam a identidade e privilégios da vítima para realizar uma função indesejada em nome da vítima.
5. **Redirecionamentos Abertos:** Uma vulnerabilidade de Redirecionamento Aberto ocorre quando um atacante pode redirecionar uma vítima para um site controlado pelo atacante, abusando da funcionalidade de redirecionamento de uma aplicação legítima. Nesse caso, tudo que o atacante precisa fazer é especificar um site sob seu controle em uma URL de redirecionamento de um site legítimo e passar essa URL para a vítima. Como você pode imaginar, isso é possível quando a funcionalidade de redirecionamento da aplicação legítima não realiza nenhum tipo de validação em relação aos sites para os quais o redirecionamento aponta.

### Alvos do Módulo

Durante as seções e exercícios do módulo, referiremos URLs como `http://xss.htb.net`. Utilizamos hosts virtuais (vhosts) para hospedar as aplicações web e simular um ambiente realista com vários servidores web. Como esses vhosts mapeiam para diferentes diretórios no mesmo host, precisamos fazer entradas manuais em nosso arquivo `/etc/hosts` no Pwnbox ou VM de ataque local para interagir com o laboratório. Isso precisa ser feito para qualquer exemplo que mostre varreduras ou capturas de tela usando um FQDN.

Para fazer isso rapidamente, podemos executar o seguinte comando (lembre-se de que a senha do seu usuário pode ser encontrada no arquivo `my_credentials.txt`, que está na área de trabalho do Pwnbox):

```bash
Gabriel D@htb[/htb]$ IP=ENTER SPAWNED TARGET IP HERE
Gabriel D@htb[/htb]$ printf "%s\t%s\n\n" "$IP" "xss.htb.net csrf.htb.net oredirect.htb.net minilab.htb.net" | sudo tee -a /etc/hosts
```

Depois desse comando, nosso arquivo `/etc/hosts` ficaria assim (em um Pwnbox recém-criado):

```
# Seu sistema configurou 'manage_etc_hosts' como True.
# Como resultado, se você deseja que as alterações a este arquivo persistam
# então você precisará fazer alterações no arquivo mestre em /etc/cloud/templates/hosts.debian.tmpl
# ou mudar ou remover o valor de 'manage_etc_hosts' em
#     /etc/cloud/cloud.cfg ou cloud-config a partir de user-data
#
127.0.1.1 htb-9zftpkslke.htb-cloud.com htb-9zftpkslke
127.0.0.1 localhost

# As seguintes linhas são desejáveis para hosts com IPv6
::1 ip6-localhost ip6-loopback
fe00::0 ip6-localnet
ff00::0 ip6-mcastprefix
ff02::1 ip6-allnodes
ff02::2 ip6-allrouters
ff02::3 ip6-allhosts

<TARGET IP> xss.htb.net csrf.htb.net oredirect.htb.net minilab.htb.net
```

Você pode escrever seu próprio script ou editar o arquivo hosts manualmente, o que é aceitável.

Se você criar um alvo durante uma seção e não conseguir acessá-lo diretamente pelo IP, certifique-se de verificar seu arquivo hosts e atualizar qualquer entrada!

Exercícios do módulo que requerem vhosts exibirão uma lista que você pode usar para editar seu arquivo hosts após criar a VM alvo na parte inferior da respectiva seção.

Agora, vamos mergulhar em cada um dos ataques e vulnerabilidades de sessão mencionados com mais detalhes.
