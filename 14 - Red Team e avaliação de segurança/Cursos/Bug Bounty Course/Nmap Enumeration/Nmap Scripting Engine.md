---
tipo: curso
notion_id: 1c3b843c69aa8138b0aaf1b05da8b30b
fonte_url: https://app.notion.com/p/1c3b843c69aa8138b0aaf1b05da8b30b
titulo_original: Nmap Scripting Engine
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Nmap Enumeration
- NMAP Notes
tags_originais:
- Enumeration
ultima_edicao_origem: '2025-03-27T17:44:20.096Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Nmap Enumeration/NMAP Notes/Nmap Scripting Engine 1c3b843c69aa8138b0aaf1b05da8b30b.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: aula
curso: Bug Bounty Course
modulo: Nmap Enumeration
---
# Nmap Scripting Engine

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Nmap Enumeration|Bug Bounty Course]]

Tags: Enumeration
Página: 7

O **Nmap Scripting Engine (NSE)** é mais uma funcionalidade útil do Nmap. Ele nos permite criar scripts em Lua para interação com serviços específicos. Existem um total de 14 categorias nas quais esses scripts podem ser divididos:

**Categorias de Scripts NSE:**

- **auth:** Determinação de credenciais de autenticação.
- **broadcast:** Scripts para descoberta de hosts por broadcast, onde hosts descobertos podem ser adicionados automaticamente aos scans restantes.
- **brute:** Scripts que tentam fazer login nos serviços correspondentes por força bruta.
- **default:** Scripts padrão executados com a opção `sC`.
- **discovery:** Avaliação de serviços acessíveis.
- **dos:** Verificação de vulnerabilidades de negação de serviço, usada com cuidado devido ao impacto nos serviços.
- **exploit:** Scripts que tentam explorar vulnerabilidades conhecidas nas portas escaneadas.
- **external:** Scripts que utilizam serviços externos para processamento adicional.
- **fuzzer:** Scripts para identificar vulnerabilidades e manipulação inesperada de pacotes enviando diferentes campos.
- **intrusive:** Scripts intrusivos que podem impactar negativamente o sistema alvo.
- **malware:** Verifica se há malware infectando o sistema alvo.
- **safe:** Scripts defensivos que não realizam acessos intrusivos ou destrutivos.
- **version:** Extensão para detecção de serviço.
- **vuln:** Identificação de vulnerabilidades específicas.

Existem várias maneiras de definir quais scripts usar no Nmap:

**Scripts Padrão:**

```bash
sudo nmap <alvo> -sC
```

**Categoria de Scripts Específicos:**

```bash
sudo nmap <alvo> --script <categoria>
```

**Scripts Definidos:**

```bash
sudo nmap <alvo> --script <nome-do-script>,<nome-do-script>,...
```

Por exemplo, continuando com a porta SMTP do alvo para ver os resultados com dois scripts definidos:

**Exemplo de Uso de Scripts:**

```bash
sudo nmap 10.129.2.28 -p 25 --script banner,smtp-commands
```

```less
Starting Nmap 7.80 ( https://nmap.org ) em 2020-06-16 23:21 CEST
Relatório de scan Nmap para 10.129.2.28
Host está ativo (latência 0.050s).

PORTA   ESTADO  SERVIÇO
25/tcp  aberto  smtp
|_banner: 220 inlane ESMTP Postfix (Ubuntu)
|_smtp-commands: inlane, PIPELINING, SIZE 10240000, VRFY, ETRN, STARTTLS, ENHANCEDSTATUSCODES, 8BITMIME, DSN, SMTPUTF8,
Endereço MAC: DE:AD:00:00:BE:EF (Intel Corporate)
```

Vemos que podemos reconhecer a distribuição Ubuntu Linux usando o script 'banner'. O script 'smtp-commands' nos mostra quais comandos podemos usar para interagir com o servidor SMTP alvo, o que pode ajudar a encontrar usuários existentes no alvo.

O Nmap também nos permite escanear nosso alvo com a opção agressiva (-A), que inclui detecção de serviço (-sV), detecção de SO (-O), traceroute (--traceroute) e scripts NSE padrão (-sC).

**Scan Agressivo com Nmap:**

```bash
sudo nmap 10.129.2.28 -p 80 -A
```

```less
Starting Nmap 7.80 ( https://nmap.org ) em 2020-06-17 01:38 CEST
Relatório de scan Nmap para 10.129.2.28
Host está ativo (latência 0.012s).

PORTA   ESTADO  SERVIÇO   VERSÃO
80/tcp  aberto  http      Apache httpd 2.4.29 ((Ubuntu))
|_http-generator: WordPress 5.3.4
|_http-server-header: Apache/2.4.29 (Ubuntu)
|_http-title: blog.inlanefreight.com
Endereço MAC: DE:AD:00:00:BE:EF (Intel Corporate)
```

Através da opção de scan utilizada (-A), descobrimos que o sistema está rodando o servidor web Apache 2.4.29, usando o aplicativo web WordPress 5.3.4 e o título da página web é 'blog.inlanefreight.com'. O Nmap também indica uma alta probabilidade de que o sistema operacional seja Linux (96%).

**Avaliação de Vulnerabilidades:**
Vamos agora explorar a porta HTTP 80 para encontrar informações e vulnerabilidades usando a categoria 'vuln' do NSE.

**Categoria de Vulnerabilidades com Nmap:**

```bash
sudo nmap 10.129.2.28 -p 80 -sV --script vuln
```

```bash
Relatório de scan Nmap para 10.129.2.28
Host está ativo (latência 0.036s).

PORTA   ESTADO  SERVIÇO   VERSÃO
80/tcp  aberto  http      Apache httpd 2.4.29 ((Ubuntu))
| http-enum:
|   /wp-login.php: Possível pasta de administração
|   /readme.html: Versão do WordPress: 2
|   /: Versão do WordPress: 5.3.4
|   /wp-includes/images/rss.png: Versão do WordPress 2.2 encontrada.
|   /wp-includes/js/jquery/suggest.js: Versão do WordPress 2.5 encontrada.
|   /wp-includes/images/blank.gif: Versão do WordPress 2.6 encontrada.
|   /wp-includes/js/comment-reply.js: Versão do WordPress 2.7 encontrada.
|   /wp-login.php: Página de login do WordPress.
|   /wp-admin/upgrade.php: Página de login do WordPress.
|_  /readme.html: Interessante, um readme.
|_http-server-header: Apache/2.4.29 (Ubuntu)
|_http-stored-xss: Não foram encontradas vulnerabilidades de XSS armazenadas.
| http-wordpress-users:
| Nome de usuário encontrado: admin
|_Pesquisa interrompida no ID #25. Aumente o limite superior se necessário com 'http-wordpress-users.limit'
| vulners:
|   cpe:/a:apache:http_server:2.4.29:
|     	CVE-2019-0211	7.2	https://vulners.com/cve/CVE-2019-0211
|     	CVE-2018-1312	6.8	https://vulners.com/cve/CVE-2018-1312
|     	CVE-2017-15715	6.8	https://vulners.com/cve/CVE-2017-15715
<SNIP>
```

Os scripts usados interagem com o servidor web e sua aplicação web para obter informações sobre suas versões e verificar diversas bases de dados para encontrar vulnerabilidades conhecidas. Mais informações sobre os scripts NSE e suas respectivas categorias podem ser encontradas em: [Nmap NSE Documentation](https://nmap.org/nsedoc/index.html).
