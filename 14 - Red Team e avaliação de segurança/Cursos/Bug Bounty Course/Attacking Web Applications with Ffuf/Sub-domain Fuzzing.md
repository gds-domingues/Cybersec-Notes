---
tipo: curso
notion_id: 1c3b843c69aa81dbb1eff21a05d642e2
fonte_url: https://app.notion.com/p/1c3b843c69aa81dbb1eff21a05d642e2
titulo_original: Sub-domain Fuzzing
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Attacking Web Applications with Ffuf/Ffuf Notes/Sub-domain Fuzzing 1c3b843c69aa81dbb1eff21a05d642e2.md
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
# Sub-domain Fuzzing

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Attacking Web Applications with Ffuf|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Domain Fuzzing
Página: 7

### Fuzzing de Subdomínios

Nesta seção, aprenderemos como usar ffuf para identificar subdomínios (ou seja, *.website.com) para qualquer site.

### Subdomínios

Um subdomínio é qualquer site que está sob outro domínio. Por exemplo, [https://photos.google.com](https://photos.google.com/) é o subdomínio photos do google.com.

Para este exemplo, estamos verificando diferentes sites para ver se existem subdomínios, verificando se eles têm um registro DNS público que nos redirecionaria para um servidor IP funcional. Antes de iniciarmos nossa varredura, precisamos de duas coisas:

1. Uma lista de palavras (wordlist).
2. Um alvo (target).

Felizmente, no repositório SecLists, há uma seção específica para listas de palavras de subdomínios, consistindo de palavras comumente usadas para subdomínios. Podemos encontrá-la em /opt/useful/SecLists/Discovery/DNS/. Para nosso caso, usaremos uma lista de palavras mais curta, que é subdomains-top1million-5000.txt. Se desejarmos expandir nossa varredura, podemos escolher uma lista maior.

Quanto ao nosso alvo, usaremos inlanefreight.com e executaremos nossa varredura nele. Vamos usar ffuf e colocar a palavra-chave FUZZ no lugar dos subdomínios e ver se obtemos algum resultado:

```bash
Gabriel D@htb[/htb]$ ffuf -w /opt/useful/SecLists/Discovery/DNS/subdomains-top1million-5000.txt:FUZZ -u https://FUZZ.inlanefreight.com/
```

```bash
________________________________________________

 :: Método           : GET
 :: URL              : https://FUZZ.inlanefreight.com/
 :: Wordlist         : FUZZ: /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt
 :: Seguir redirecionamentos : false
 :: Calibração       : false
 :: Tempo limite     : 10
 :: Threads          : 40
 :: Matcher          : Status de resposta: 200,204,301,302,307,401,403,405,500
________________________________________________

[Status: 301, Size: 0, Palavras: 1, Linhas: 1, Duração: 381ms]
    * FUZZ: support

[Status: 301, Size: 0, Palavras: 1, Linhas: 1, Duração: 385ms]
    * FUZZ: ns3

[Status: 301, Size: 0, Palavras: 1, Linhas: 1, Duração: 402ms]
    * FUZZ: blog

[Status: 301, Size: 0, Palavras: 1, Linhas: 1, Duração: 180ms]
    * FUZZ: my

[Status: 200, Size: 22266, Palavras: 2903, Linhas: 316, Duração: 589ms]
    * FUZZ: www

<...SNIP...>
```

Observamos que recebemos alguns resultados de volta. Agora, podemos tentar executar a mesma coisa em academy.htb e ver se obtemos algum resultado:

```bash
Gabriel D@htb[/htb]$ ffuf -w /opt/useful/SecLists/Discovery/DNS/subdomains-top1million-5000.txt:FUZZ -u http://FUZZ.academy.htb/
```

```bash
________________________________________________

 :: Método           : GET
 :: URL              : https://FUZZ.academy.htb/
 :: Wordlist         : FUZZ: /opt/useful/SecLists/Discovery/DNS/subdomains-top1million-5000.txt
 :: Seguir redirecionamentos : false
 :: Calibração       : false
 :: Tempo limite     : 10
 :: Threads          : 40
 :: Matcher          : Status de resposta: 200,204,301,302,307,401,403
________________________________________________

:: Progresso: [4997/4997] :: Trabalho [1/1] :: 131 req/seg :: Duração: [0:00:38] :: Erros: 4997 ::
```

Observamos que não recebemos nenhum resultado de volta. Isso significa que não há subdomínios públicos sob academy.htb, pois ele não tem um registro DNS público, como mencionado anteriormente. Mesmo que tenhamos adicionado academy.htb ao nosso arquivo /etc/hosts, adicionamos apenas o domínio principal. Portanto, quando ffuf está procurando outros subdomínios, ele não os encontrará em /etc/hosts e perguntará ao DNS público, que obviamente não os terá.
