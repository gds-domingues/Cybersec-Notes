---
tipo: curso
notion_id: 1c3b843c69aa814a90fdcfaa86c5884d
fonte_url: https://app.notion.com/p/1c3b843c69aa814a90fdcfaa86c5884d
titulo_original: Extensions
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
- Web Scanner
ultima_edicao_origem: '2025-03-27T17:41:41.853Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Using Web Proxies/Web Proxies Notes/Extensions 1c3b843c69aa814a90fdcfaa86c5884d.md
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
# Extensions

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Using Web Proxies|Bug Bounty Course]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

Tags: Web Scanner
Página: 14

### Extensões e Capacidades de Expansão no Burp e ZAP

Tanto o Burp quanto o ZAP possuem capacidades de extensão, permitindo que a comunidade de usuários desenvolva extensões para ambos os aplicativos. Essas extensões podem realizar ações específicas em qualquer solicitação capturada ou adicionar novos recursos, como decodificação e embelezamento de código. O Burp permite a extensibilidade através do seu recurso Extender e da BApp Store, enquanto o ZAP possui seu ZAP Marketplace para a instalação de novos plugins.

### BApp Store

Para encontrar todas as extensões disponíveis no Burp, podemos clicar na aba `Extender` e selecionar a sub-aba `BApp Store`. Ao fazer isso, veremos uma série de extensões. Podemos classificá-las por Popularidade para saber quais são as mais úteis para os usuários:

![[99 - Anexos/GDS Defence/attachments/9088d334-693e-4354-91bd-82fdc4c4c884/Untitled.png]]

**Nota:** Algumas extensões são exclusivas para usuários Pro, enquanto a maioria está disponível para todos.

Podemos ver muitas extensões úteis, então reserve um tempo para analisá-las e verificar quais são mais úteis para você. Vamos tentar instalar a extensão Decoder Improved:

![[99 - Anexos/GDS Defence/attachments/44261df0-7076-40db-8e15-5dd2e6a0578c/Untitled.png]]

**Nota:** Algumas extensões têm requisitos que normalmente não são instalados por padrão no Linux/macOS/Windows, como `Jython`, então você deve instalá-los antes de poder instalar a extensão.

Após instalar o Decoder Improved, veremos sua nova aba adicionada ao Burp. Cada extensão possui um uso diferente, portanto, podemos clicar na documentação de qualquer extensão na BApp Store para ler mais sobre ela ou visitar sua página no GitHub para obter mais informações sobre seu uso. Podemos usar esta extensão da mesma forma que usaríamos o Decoder do Burp, com o benefício de ter muitos codificadores adicionais incluídos. Por exemplo, podemos inserir texto que queremos hashear com MD5 e selecionar `Hash With > MD5`:

![[99 - Anexos/GDS Defence/attachments/db2c0cb9-c2be-4ce2-9127-83c297449df6/Untitled.png]]

Da mesma forma, podemos realizar outros tipos de codificação e hashing. Existem muitas outras extensões do Burp que podem ser utilizadas para expandir ainda mais a funcionalidade do Burp.

Algumas extensões que vale a pena conferir incluem, mas não se limitam a:

- .NET beautifier
- J2EEScan
- Software Vulnerability Scanner
- Software Version Reporter
- Active Scan++
- Additional Scanner Checks
- AWS Security Checks
- Backslash Powered Scanner
- Wsdler
- Java Deserialization Scanner
- C02
- Cloud Storage Tester
- CMS Scanner
- Error Message Checks
- Detect Dynamic JS
- Headers Analyzer
- HTML5 Auditor
- PHP Object Injection Check
- JavaScript Security
- Retire.JS
- CSP Auditor
- Random IP Address Header
- Autorize
- CSRF Scanner
- JS Link Finder

### ZAP Marketplace

O ZAP também possui uma funcionalidade de extensibilidade com o Marketplace, que permite a instalação de vários tipos de complementos desenvolvidos pela comunidade. Para acessar o marketplace do ZAP, podemos clicar no botão `Manage Add-ons` e, em seguida, selecionar a aba `Marketplace`:

![[99 - Anexos/GDS Defence/attachments/55ff396b-b2c9-44b8-8edc-175a00e3f1eb/Untitled.png]]

Nesta aba, podemos ver os diferentes complementos disponíveis para o ZAP. Alguns complementos podem estar em sua versão Release, o que significa que devem ser estáveis para uso, enquanto outros estão em suas versões Beta/Alpha, o que significa que podem apresentar alguns problemas em seu uso. Vamos tentar instalar os complementos FuzzDB Files e FuzzDB Offensive, que adicionam novas listas de palavras para serem usadas no fuzzer do ZAP:

![[99 - Anexos/GDS Defence/attachments/eab34d57-2765-4c5d-b60c-62153c418127/Untitled.png]]

Agora, teremos a opção de escolher entre as várias listas de palavras e payloads fornecidas pelo FuzzDB ao realizar um ataque. Por exemplo, suponha que fossemos realizar um ataque de fuzzing de injeção de comando em um dos exercícios que usamos anteriormente neste módulo. Nesse caso, veremos que temos mais opções nas listas de palavras do File Fuzzers, incluindo uma lista de palavras de injeção de comando do SO em `fuzzdb > attack > os-cmd-execution`, que seria perfeita para este ataque:

![[99 - Anexos/GDS Defence/attachments/0003d1ca-ad19-4a6b-8f7e-331fbe747d7e/Untitled.png]]

Agora, se executarmos o fuzzer em nosso exercício usando a lista de palavras acima, veremos que ele foi capaz de explorá-lo de várias maneiras, o que seria muito útil se estivéssemos lidando com uma aplicação web protegida por um WAF:

![[99 - Anexos/GDS Defence/attachments/0dba891b-48ef-4885-9ef1-c50b130a9364/Untitled.png]]

Tente repetir o acima com o primeiro exercício deste módulo para ver como os complementos podem ajudar a tornar seu teste de penetração mais fácil.

### Considerações Finais

Ao longo deste módulo, demonstramos o poder dos proxies Burp Suite e ZAP e analisamos as diferenças e semelhanças entre as versões gratuitas e profissionais do Burp e o proxy gratuito e de código aberto ZAP. Essas ferramentas são essenciais para testadores de penetração focados em avaliações de segurança de aplicações web, mas têm muitas aplicações para todos os profissionais de segurança ofensiva, assim como para os praticantes de blue team e desenvolvedores. Depois de trabalhar em cada um dos exemplos e exercícios deste módulo, tente algumas caixas focadas em ataques web na plataforma principal Hack The Box e outros módulos relacionados à segurança de aplicações web dentro do HTB Academy para fortalecer suas habilidades com ambas as ferramentas. Elas são essenciais na sua caixa de ferramentas ao lado de Nmap, Hashcat, Wireshark, tcpdump, sqlmap, Ffuf, Gobuster, etc.
