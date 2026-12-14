---
tipo: curso
notion_id: 1c3b843c69aa81feb61bc3cc1c59c040
fonte_url: https://app.notion.com/p/1c3b843c69aa81feb61bc3cc1c59c040
titulo_original: Vhost Fuzzing
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Attacking Web Applications with Ffuf
- Ffuf Notes
tags_originais:
- Domain Fuzzing
ultima_edicao_origem: '2025-03-27T17:41:19.107Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Attacking Web Applications with Ffuf/Ffuf Notes/Vhost Fuzzing 1c3b843c69aa81feb61bc3cc1c59c040.md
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
modulo: Attacking Web Applications with Ffuf
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Vhost Fuzzing

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Attacking Web Applications with Ffuf|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Domain Fuzzing
Página: 8

Como vimos na seção anterior, conseguimos fazer fuzzing em subdomínios públicos usando registros DNS públicos. No entanto, quando tentamos fazer fuzzing em subdomínios que não têm um registro DNS público ou subdomínios de websites que não são públicos, não podemos usar o mesmo método. Nesta seção, aprenderemos como fazer isso com o Vhost Fuzzing.

**VHosts vs. Sub-domínios**

A diferença chave entre VHosts e subdomínios é que um VHost é basicamente um 'subdomínio' servido no mesmo servidor e tem o mesmo IP, de modo que um único IP pode servir dois ou mais websites diferentes.

VHosts podem ou não ter registros DNS públicos.

Em muitos casos, muitos websites têm subdomínios que não são públicos e não os publicam nos registros DNS públicos. Portanto, se tentarmos acessá-los pelo navegador, falharemos na conexão, já que o DNS público não conhece o IP deles. Novamente, se usarmos o fuzzing de subdomínio, só poderemos identificar subdomínios públicos e não identificaremos subdomínios que não são públicos.

Aqui é onde utilizamos o VHosts Fuzzing em um IP que já conhecemos. Faremos uma varredura e testaremos nos mesmos IPs, e então poderemos identificar tanto subdomínios públicos quanto não públicos e VHosts.

**VHosts Fuzzing**

Para varrer VHosts, sem precisar adicionar manualmente toda a wordlist em nosso /etc/hosts, faremos fuzzing nos headers HTTP, especificamente no header Host:. Para isso, podemos usar a flag -H para especificar um header e utilizaremos a palavra-chave FUZZ dentro dele, da seguinte forma:

```
Gabriel D@htb[/htb]$ ffuf -w /opt/useful/SecLists/Discovery/DNS/subdomains-top1million-5000.txt:FUZZ -u http://academy.htb:PORT/ -H 'Host: FUZZ.academy.htb'
```

```yaml
        /'___\  /'___\           /'___\
       /\ \__/ /\ \__/  __  __  /\ \__/
       \ \ ,__\\ \ ,__\/\ \/\ \ \ \ ,__\
        \ \ \_/ \ \ \_/\ \ \_\ \ \ \ \_/
         \ \_\   \ \_\  \ \____/  \ \_\
          \/_/    \/_/   \/___/    \/_/

       v1.1.0-git
________________________________________________

 :: Método           : GET
 :: URL              : http://academy.htb:PORT/
 :: Wordlist         : FUZZ: /opt/useful/SecLists/Discovery/DNS/subdomains-top1million-5000.txt
 :: Header           : Host: FUZZ
 :: Seguir redirecionamentos : false
 :: Calibração       : false
 :: Tempo limite     : 10
 :: Threads          : 40
 :: Matcher          : Status de resposta: 200,204,301,302,307,401,403
________________________________________________

mail2                   [Status: 200, Tamanho: 900, Palavras: 423, Linhas: 56]
dns2                    [Status: 200, Tamanho: 900, Palavras: 423, Linhas: 56]
ns3                     [Status: 200, Tamanho: 900, Palavras: 423, Linhas: 56]
dns1                    [Status: 200, Tamanho: 900, Palavras: 423, Linhas: 56]
lists                   [Status: 200, Tamanho: 900, Palavras: 423, Linhas: 56]
webmail                 [Status: 200, Tamanho: 900, Palavras: 423, Linhas: 56]
static                  [Status: 200, Tamanho: 900, Palavras: 423, Linhas: 56]
web                     [Status: 200, Tamanho: 900, Palavras: 423, Linhas: 56]
www1                    [Status: 200, Tamanho: 900, Palavras: 423, Linhas: 56]
<...CORTADO...>
```

Vemos que todas as palavras na wordlist retornam 200 OK! Isso é esperado, pois estamos simplesmente alterando o header ao visitar http://academy.htb:PORT/. Portanto, sabemos que sempre receberemos 200 OK. No entanto, se o VHost existir e enviarmos um correto no header, deveríamos receber um tamanho de resposta diferente, pois nesse caso estaríamos recebendo a página desse VHost, que provavelmente mostrará uma página diferente.
