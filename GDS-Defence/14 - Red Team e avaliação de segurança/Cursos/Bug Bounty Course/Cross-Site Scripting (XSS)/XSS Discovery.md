---
tipo: curso
notion_id: 1c3b843c69aa8153a9a2e407daca8f9a
fonte_url: https://app.notion.com/p/1c3b843c69aa8153a9a2e407daca8f9a
titulo_original: XSS Discovery
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Cross-Site Scripting (XSS)
- XSS Notes
tags_originais:
- XSS Basics
ultima_edicao_origem: '2025-03-27T17:42:03.387Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/seguranca-web
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Cross-Site Scripting (XSS)/XSS Notes/XSS Discovery 1c3b843c69aa8153a9a2e407daca8f9a.md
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
modulo: Cross-Site Scripting (XSS)
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# XSS Discovery

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Cross-Site Scripting (XSS)|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: XSS Basics
Página: 5

**Por agora, devemos ter uma boa compreensão do que é uma vulnerabilidade XSS, os três tipos de XSS e como cada tipo difere dos outros. Também devemos entender como o XSS funciona através da injeção de código JavaScript no código-fonte da página do lado do cliente, executando assim código adicional, que posteriormente aprenderemos a utilizar a nosso favor.**

Nesta seção, passaremos por várias maneiras de detectar vulnerabilidades XSS em uma aplicação web. Em vulnerabilidades de aplicações web (e todas as vulnerabilidades em geral), detectá-las pode ser tão difícil quanto explorá-las. No entanto, como as vulnerabilidades XSS são amplamente disseminadas, muitas ferramentas podem nos ajudar a detectá-las e identificá-las.

### **Descoberta Automatizada**

Quase todos os scanners de vulnerabilidades de aplicações web (como Nessus, Burp Pro ou ZAP) têm várias capacidades para detectar os três tipos de vulnerabilidades XSS. Esses scanners geralmente fazem dois tipos de varreduras: uma Varredura Passiva, que revisa o código do lado do cliente em busca de potenciais vulnerabilidades baseadas em DOM, e uma Varredura Ativa, que envia vários tipos de payloads para tentar acionar um XSS através da injeção de payloads no código-fonte da página.

Enquanto ferramentas pagas geralmente têm um nível mais alto de precisão na detecção de vulnerabilidades XSS (especialmente quando são necessários bypasses de segurança), ainda podemos encontrar ferramentas de código aberto que podem nos ajudar a identificar potenciais vulnerabilidades XSS. Tais ferramentas geralmente funcionam identificando campos de entrada em páginas web, enviando vários tipos de payloads XSS e, em seguida, comparando o código-fonte renderizado da página para ver se o mesmo payload pode ser encontrado nele, o que pode indicar uma injeção XSS bem-sucedida. Ainda assim, isso nem sempre será preciso, pois às vezes, mesmo se o mesmo payload for injetado, pode não levar a uma execução bem-sucedida por vários motivos, então devemos sempre verificar manualmente a injeção XSS.

Algumas das ferramentas de código aberto comuns que podem nos ajudar na descoberta de XSS são XSS Strike, Brute XSS e XSSer. Podemos tentar o XSS Strike clonando-o para nossa VM com git clone:

```
shellCopy code
Gabriel D@htb[/htb]$ git clone https://github.com/s0md3v/XSStrike.git
Gabriel D@htb[/htb]$ cd XSStrike
Gabriel D@htb[/htb]$ pip install -r requirements.txt
Gabriel D@htb[/htb]$ python xsstrike.py

```

```
shellCopy code
XSStrike v3.1.4
...SNIP...

```

Podemos então executar o script e fornecer uma URL com um parâmetro usando -u. Vamos tentar usá-lo com nosso exemplo de XSS Refletido da seção anterior:

```
shellCopy code
Gabriel D@htb[/htb]$ python xsstrike.py -u "http://SERVER_IP:PORT/index.php?task=test"

XSStrike v3.1.4

[~] Checking for DOM vulnerabilities
[+] WAF Status: Offline
[!] Testing parameter: task
[!] Reflections found: 1
[~] Analysing reflections
[~] Generating payloads
[!] Payloads generated: 3072
------------------------------------------------------------
[+] Payload: <HtMl%09onPoIntERENTER+=+confirm()>
[!] Efficiency: 100
[!] Confidence: 10
[?] Would you like to continue scanning? [y/N]

```

Como podemos ver, a ferramenta identificou o parâmetro como vulnerável a XSS a partir do primeiro payload. Tente verificar o payload acima testando-o em um dos exercícios anteriores. Você também pode tentar testar outras ferramentas e executá-las nos mesmos exercícios para ver quão capazes elas são na detecção de vulnerabilidades XSS.

### **Descoberta Manual**

Quando se trata de descoberta manual de XSS, a dificuldade de encontrar a vulnerabilidade XSS depende do nível de segurança da aplicação web. Vulnerabilidades XSS básicas geralmente podem ser encontradas testando vários payloads XSS, mas identificar vulnerabilidades XSS avançadas requer habilidades avançadas de revisão de código.

### **Payloads XSS**

O método mais básico de procurar vulnerabilidades XSS é testando manualmente vários payloads XSS contra um campo de entrada em uma determinada página web. Podemos encontrar listas enormes de payloads XSS online, como a do PayloadAllTheThings ou a do PayloadBox. Podemos então começar a testar esses payloads um por um, copiando cada um e adicionando-o em nosso formulário e vendo se uma caixa de alerta aparece.

Nota: XSS pode ser injetado em qualquer entrada na página HTML, o que não é exclusivo dos campos de entrada HTML, mas pode estar também em cabeçalhos HTTP como o Cookie ou User-Agent (ou seja, quando seus valores são exibidos na página).

Você notará que a maioria dos payloads acima não funciona com nossas aplicações web de exemplo, mesmo que estejamos lidando com os tipos mais básicos de vulnerabilidades XSS. Isso ocorre porque esses payloads são escritos para uma ampla variedade de pontos de injeção (como injetar após uma aspa simples) ou são projetados para evitar certas medidas de segurança (como filtros de sanitização). Além disso, tais payloads utilizam uma variedade de vetores de injeção para executar código JavaScript, como tags básicas `<script>`, outros atributos HTML como `<img>`, ou até mesmo atributos de estilo CSS. É por isso que podemos esperar que muitos desses payloads não funcionem em todos os casos de teste, pois são projetados para funcionar com certos tipos de injeções.

Por isso, não é muito eficiente recorrer a copiar/colar payloads XSS manualmente, pois mesmo se uma aplicação web for vulnerável, pode levar um tempo para identificar a vulnerabilidade, especialmente se tivermos muitos campos de entrada para testar. É por isso que pode ser mais eficiente escrever nosso próprio script Python para automatizar o envio desses payloads e depois comparar o código-fonte da página para ver como nossos payloads foram renderizados. Isso pode nos ajudar em casos avançados onde ferramentas de XSS não podem facilmente enviar e comparar payloads. Dessa forma, teríamos a vantagem de personalizar nossa ferramenta para nossa aplicação web alvo. No entanto, essa é uma abordagem avançada para descoberta de XSS e não faz parte do escopo deste módulo.

### **Revisão de Código**

O método mais confiável para detectar vulnerabilidades XSS é a revisão manual de código, que deve cobrir tanto o código do back-end quanto o do front-end. Se entendermos precisamente como nossa entrada está sendo manipulada até chegar ao navegador web, podemos escrever um payload personalizado que deve funcionar com alta confiança.

Na seção anterior, vimos um exemplo básico de revisão de código HTML ao discutir a Fonte e o Destino para vulnerabilidades XSS baseadas em DOM. Isso nos deu uma visão rápida de como a revisão de código do front-end funciona na identificação de vulnerabilidades XSS, embora em um exemplo de front-end muito básico.

É improvável que encontremos qualquer vulnerabilidade XSS através de listas de payloads ou ferramentas de XSS para as aplicações web mais comuns. Isso ocorre porque os desenvolvedores de tais aplicações web provavelmente executam sua aplicação através de ferramentas de avaliação de vulnerabilidades e depois corrigem quaisquer vulnerabilidades identificadas antes do lançamento. Para esses casos, a revisão manual de código pode revelar vulnerabilidades XSS não detectadas, que podem sobreviver aos lançamentos públicos de aplicações web comuns. Estas também são técnicas avançadas que estão fora do escopo deste módulo. Ainda assim, se você estiver interessado em aprendê-las, os módulos Secure Coding 101: JavaScript e Whitebox Pentesting 101: Command Injection cobrem esse tópico de forma aprofundada.
