---
tipo: curso
notion_id: 1c3b843c69aa81ec924ceb8ec682f1c7
fonte_url: https://app.notion.com/p/1c3b843c69aa81ec924ceb8ec682f1c7
titulo_original: Other Injection Operators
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Command Injections/Command Injection Notes/Other Injection Operators 1c3b843c69aa81ec924ceb8ec682f1c7.md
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
# Other Injection Operators

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Command Injections|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Exploitation
Página: 4

**Testando Outros Operadores de Injeção**

Antes de prosseguirmos, vamos tentar alguns outros operadores de injeção e ver como a aplicação web lida com eles.

### Operador AND

Podemos começar com o operador AND (`&&`), de forma que nosso payload final seria `(127.0.0.1 && whoami)`, e o comando final a ser executado seria o seguinte:

```bash
ping -c 1 127.0.0.1 && whoami
```

Como sempre devemos fazer, vamos testar o comando em nossa VM Linux primeiro para garantir que ele seja um comando funcional:

**Outros Operadores de Injeção**

```bash
21y4d@htb[/htb]$ ping -c 1 127.0.0.1 && whoami

PING 127.0.0.1 (127.0.0.1) 56(84) bytes of data.
64 bytes from 127.0.0.1: icmp_seq=1 ttl=64 time=1.03 ms

--- 127.0.0.1 ping statistics ---
1 packets transmitted, 1 received, 0% packet loss, time 0ms
rtt min/avg/max/mdev = 1.034/1.034/1.034/0.000 ms
21y4d
```

Como podemos ver, o comando é executado com sucesso e obtemos a mesma saída que obtivemos anteriormente. Tente referir-se à tabela de operadores de injeção da seção anterior e verifique como o operador `&&` é diferente (se não escrever um IP e começar diretamente com `&&`, o comando ainda funcionaria?).

Agora, podemos fazer o mesmo que fizemos antes, copiando nosso payload, colando-o na nossa solicitação HTTP no Burp Suite, URL-encodando-o e, finalmente, enviando-o:

**Ataque Básico**

Como podemos ver, conseguimos injetar nosso comando com sucesso e recebemos a saída esperada de ambos os comandos.

### Operador OR

Finalmente, vamos tentar o operador OR (`||`). O operador OR só executa o segundo comando se o primeiro comando falhar. Isso pode ser útil para casos em que nossa injeção quebraria o comando original sem ter uma maneira sólida de fazer ambos os comandos funcionarem. Portanto, usar o operador OR faria com que nosso novo comando fosse executado se o primeiro falhasse.

Se tentarmos usar nosso payload usual com o operador `||` (127.0.0.1 || whoami), veremos que apenas o primeiro comando será executado:

**Outros Operadores de Injeção**

```bash
21y4d@htb[/htb]$ ping -c 1 127.0.0.1 || whoami

PING 127.0.0.1 (127.0.0.1) 56(84) bytes of data.
64 bytes from 127.0.0.1: icmp_seq=1 ttl=64 time=0.635 ms

--- 127.0.0.1 ping statistics ---
1 packets transmitted, 1 received, 0% packet loss, time 0ms
rtt min/avg/max/mdev = 0.635/0.635/0.635/0.000 ms
```

Isso se deve à forma como os comandos do bash funcionam. Como o primeiro comando retorna o código de saída 0 indicando execução bem-sucedida, o comando bash para e não tenta o outro comando. Ele só tentaria executar o outro comando se o primeiro falhasse e retornasse um código de saída 1.

Tente usar o payload acima na solicitação HTTP e veja como a aplicação web lida com isso.

Vamos tentar intencionalmente quebrar o primeiro comando, não fornecendo um IP e usando diretamente o operador `||` (`|| whoami`), de forma que o comando `ping` falharia e nosso comando injetado seria executado:

![[99 - Anexos/GDS Defence/attachments/227a8057-591e-42bc-a62a-98f5e555f546/Untitled.png]]

**Outros Operadores de Injeção**

```bash
21y4d@htb[/htb]$ ping -c 1 || whoami

ping: usage error: Destination address required
21y4d
```

Como podemos ver, desta vez, o comando `whoami` foi executado após o comando `ping` falhar e deu-nos uma mensagem de erro. Então, vamos tentar o payload `(|| whoami)` na nossa solicitação HTTP:

![[99 - Anexos/GDS Defence/attachments/010c7ff4-5579-4f78-916d-2d17c87193f8/Untitled.png]]

**Ataque Básico**

Vemos que desta vez obtivemos apenas a saída do segundo comando, conforme esperado. Com isso, estamos usando um payload muito mais simples e obtendo um resultado muito mais limpo.

### Tabela de Operadores de Injeção

Esses operadores podem ser usados para vários tipos de injeção, como injeções SQL, LDAP, XSS, SSRF, XML, etc. Criamos uma lista dos operadores mais comuns que podem ser usados para injeções:

| Tipo de Injeção | Operadores |
| --- | --- |
| SQL Injection | `' , ; -- /* */` |
| Command Injection | `; &&` |
| LDAP Injection | `* ( ) & |
| XPath Injection | `' or and not substring concat count` |
| OS Command Injection | `; & |
| Code Injection | `' ; -- /* */ $() ${} #{} %{} ^` |
| Directory Traversal/File Path Traversal | `../ ..\\ %00` |
| Object Injection | `; & |
| XQuery Injection | `' ; -- /* */` |
| Shellcode Injection | `\x \u %u %n` |
| Header Injection | `\n \r\n \t %0d %0a %09` |

Lembre-se de que esta tabela está incompleta e muitos outros operadores e opções são possíveis. Ela também depende muito do ambiente em que estamos trabalhando e testando.

Neste módulo, estamos lidando principalmente com injeções de comando diretas, nas quais nossa entrada vai diretamente para o comando do sistema e recebemos a saída do comando. Para mais informações sobre injeções de comando avançadas, como injeções indiretas ou blindas, consulte o módulo Whitebox Pentesting 101: Command Injection, que cobre métodos de injeção avançados e muitos outros tópicos.
