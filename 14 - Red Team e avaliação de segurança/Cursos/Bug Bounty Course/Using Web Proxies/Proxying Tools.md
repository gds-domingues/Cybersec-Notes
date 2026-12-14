---
tipo: curso
notion_id: 1c3b843c69aa81a59b95d8e0df3b8e81
fonte_url: https://app.notion.com/p/1c3b843c69aa81a59b95d8e0df3b8e81
titulo_original: Proxying Tools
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Using Web Proxies/Web Proxies Notes/Proxying Tools 1c3b843c69aa81a59b95d8e0df3b8e81.md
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
# Proxying Tools

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Using Web Proxies|Bug Bounty Course]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

Tags: Web Proxy
Página: 9

### Interceptação de Solicitações da Web Feitas por Ferramentas de Linha de Comando e Aplicações Cliente

Um aspecto importante do uso de proxies web é habilitar a interceptação de solicitações web feitas por ferramentas de linha de comando e aplicações cliente robustas. Isso nos dá transparência sobre as solicitações web feitas por essas aplicações e nos permite utilizar todas as diferentes funcionalidades de proxy que usamos com aplicativos web.

Para rotear todas as solicitações web feitas por uma ferramenta específica através de nossos proxies web, precisamos configurá-los como proxy da ferramenta (ou seja, [http://127.0.0.1:8080](http://127.0.0.1:8080/)), da mesma forma que fizemos com nossos navegadores. Cada ferramenta pode ter um método diferente para configurar seu proxy, então podemos precisar investigar como fazer isso para cada uma.

Esta seção cobrirá alguns exemplos de como usar proxies web para interceptar solicitações web feitas por tais ferramentas. Você pode usar tanto o Burp quanto o ZAP, pois o processo de configuração é o mesmo.

**Nota:** Proxiar ferramentas geralmente as desacelera, portanto, só use proxies quando precisar investigar suas solicitações e não para uso normal.

### Proxychains

Uma ferramenta muito útil no Linux é o `proxychains`, que roteia todo o tráfego proveniente de qualquer ferramenta de linha de comando para qualquer proxy que especificarmos. Proxychains adiciona um proxy a qualquer ferramenta de linha de comando e, portanto, é o método mais simples e fácil de rotear o tráfego web de ferramentas de linha de comando através de nossos proxies web.

Para usar o `proxychains`, primeiro precisamos editar `/etc/proxychains.conf`, comentar a última linha e adicionar a seguinte linha ao final do arquivo:

```
#socks4         127.0.0.1 9050
http 127.0.0.1 8080
```

Devemos também habilitar o Modo Silencioso descomentando `quiet_mode`. Uma vez feito isso, podemos prefixar `proxychains` a qualquer comando, e o tráfego desse comando deve ser roteado através do `proxychains` (ou seja, nosso proxy web). Por exemplo, vamos tentar usar `cURL` em um dos nossos exercícios anteriores:

```
Gabriel D@htb[/htb]$ proxychains curl http://SERVER_IP:PORT

ProxyChains-3.1 (http://proxychains.sf.net)
<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <title>Ping IP</title>
    <link rel="stylesheet" href="./style.css">
</head>
...SNIP...
</html>
```

Vemos que funcionou como normalmente funcionaria, com a linha adicional `ProxyChains-3.1` no início, indicando que está sendo roteado através do `ProxyChains`. Se voltarmos ao nosso proxy web (Burp neste caso), veremos que a solicitação realmente passou por ele:

![[99 - Anexos/GDS Defence/attachments/8d5a20d9-8cd7-474e-9563-c94b1aba0eac/Untitled.png]]

### Nmap

Em seguida, vamos tentar proxiar o `nmap` através do nosso proxy web. Para descobrir como usar as configurações de proxy para qualquer ferramenta, podemos ver seu manual com `man nmap`, ou sua página de ajuda com `nmap -h`:

![[99 - Anexos/GDS Defence/attachments/4e8cc126-eae5-4c3f-aae7-1c14637aa6d0/Untitled.png]]

Como podemos ver, podemos usar a flag `--proxies`. Devemos também adicionar a flag `-Pn` para pular a descoberta de host (conforme recomendado na página do manual). Finalmente, também usaremos a flag `-sC` para examinar o que um escaneamento de script do `nmap` faz:

```
Gabriel D@htb[/htb]$ nmap --proxies http://127.0.0.1:8080 SERVER_IP -pPORT -Pn -sC

Starting Nmap 7.91 ( https://nmap.org )
Nmap scan report for SERVER_IP
Host is up (0.11s latency).

PORT      STATE SERVICE
PORT/tcp open  unknown

Nmap done: 1 IP address (1 host up) scanned in 0.49 second
```

Mais uma vez, se formos à nossa ferramenta de proxy web, veremos todas as solicitações feitas pelo `nmap` no histórico do proxy:

![[99 - Anexos/GDS Defence/attachments/20b119a4-d5ae-47b2-b617-b934666f57ac/Untitled.png]]

**Nota:** O proxy embutido do `nmap` ainda está em fase experimental, conforme mencionado no manual (`man nmap`), então nem todas as funções ou tráfego podem ser roteados através do proxy. Nesses casos, podemos simplesmente recorrer ao `proxychains`, como fizemos anteriormente.

### Metasploit

Finalmente, vamos tentar proxiar o tráfego web feito por módulos do Metasploit para investigar e depurá-los melhor. Devemos começar iniciando o Metasploit com `msfconsole`. Em seguida, para configurar um proxy para qualquer exploit dentro do Metasploit, podemos usar a flag `set PROXIES`. Vamos tentar o scanner `robots_txt` como exemplo e executá-lo contra um de nossos exercícios anteriores:

```
plaintextCopy code
Gabriel D@htb[/htb]$ msfconsole

msf6 > use auxiliary/scanner/http/robots_txt
msf6 auxiliary(scanner/http/robots_txt) > set PROXIES HTTP:127.0.0.1:8080

PROXIES => HTTP:127.0.0.1:8080

msf6 auxiliary(scanner/http/robots_txt) > set RHOST SERVER_IP

RHOST => SERVER_IP

msf6 auxiliary(scanner/http/robots_txt) > set RPORT PORT

RPORT => PORT

msf6 auxiliary(scanner/http/robots_txt) > run

[*] Scanned 1 of 1 hosts (100% complete)
[*] Auxiliary module execution completed

```

Mais uma vez, podemos voltar à nossa ferramenta de proxy web de escolha e examinar o histórico do proxy para ver todas as solicitações enviadas:

![[99 - Anexos/GDS Defence/attachments/20b119a4-d5ae-47b2-b617-b934666f57ac/Untitled.png]]

Vemos que a solicitação realmente passou pelo nosso proxy web. O mesmo método pode ser usado com outros scanners, exploits e outras funcionalidades no Metasploit.

Podemos usar nossos proxies web com outras ferramentas e aplicativos, incluindo scripts e clientes robustos. Tudo o que precisamos fazer é configurar o proxy de cada ferramenta para usar nosso proxy web. Isso nos permite examinar exatamente o que essas ferramentas estão enviando e recebendo e potencialmente repetir e modificar suas solicitações ao realizar testes de penetração de aplicativos web.
