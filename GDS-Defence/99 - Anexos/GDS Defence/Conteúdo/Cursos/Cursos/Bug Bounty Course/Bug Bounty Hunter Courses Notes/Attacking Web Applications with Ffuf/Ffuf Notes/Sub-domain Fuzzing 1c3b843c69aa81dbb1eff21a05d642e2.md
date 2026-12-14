# Sub-domain Fuzzing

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