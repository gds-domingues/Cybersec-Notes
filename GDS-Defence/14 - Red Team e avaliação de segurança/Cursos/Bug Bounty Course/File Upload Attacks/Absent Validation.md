---
tipo: curso
notion_id: 1c3b843c69aa81b184fdf70a754edd29
fonte_url: https://app.notion.com/p/1c3b843c69aa81b184fdf70a754edd29
titulo_original: Absent Validation
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- File Upload Attacks
- File Uploads Notes
tags_originais:
- Basic Exploitation
ultima_edicao_origem: '2025-03-27T17:41:51.995Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/File Upload Attacks/File Uploads Notes/Absent Validation 1c3b843c69aa81b184fdf70a754edd29.md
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
modulo: File Upload Attacks
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Absent Validation

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#File Upload Attacks|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Basic Exploitation
Página: 2

O tipo mais básico de vulnerabilidade de upload de arquivos ocorre quando a aplicação web não possui nenhum tipo de filtro de validação nos arquivos enviados, permitindo o upload de qualquer tipo de arquivo por padrão.

Com esses tipos de aplicativos web vulneráveis, podemos enviar diretamente nossa web shell ou script de reverse shell para a aplicação web, e então, ao apenas visitar o script enviado, podemos interagir com nossa web shell ou enviar a reverse shell.

## Upload Arbitrário de Arquivos

Vamos começar o exercício no final desta seção, onde veremos uma aplicação web de Gerenciamento de Arquivos de Funcionários, que permite que enviemos arquivos pessoais para a aplicação web:

![[99 - Anexos/GDS Defence/attachments/a2b847a2-3e9c-44d0-bcca-deff75d73339/Untitled.png]]

A aplicação web não menciona nada sobre quais tipos de arquivos são permitidos, e podemos arrastar e soltar qualquer arquivo que quisermos, e seu nome aparecerá no formulário de upload, incluindo arquivos .php:

![[99 - Anexos/GDS Defence/attachments/71c78018-c281-4433-ac85-63bc6f143fc5/Untitled.png]]

Além disso, se clicarmos no formulário para selecionar um arquivo, o diálogo de seleção de arquivos não especifica nenhum tipo de arquivo, pois diz Todos os Arquivos para o tipo de arquivo, o que também pode sugerir que nenhum tipo de restrição ou limitação foi especificado para a aplicação web:

![[99 - Anexos/GDS Defence/attachments/3afe9997-19ac-4e59-a36e-987e4dcd671c/Untitled.png]]

Tudo isso nos diz que o programa parece não ter restrições de tipo de arquivo no front-end, e se não houver restrições especificadas no back-end, podemos ser capazes de fazer o upload de tipos de arquivos arbitrários para o servidor de back-end e obter controle total sobre ele.

## Identificando o Framework Web

Precisamos enviar um script malicioso para testar se podemos fazer upload de qualquer tipo de arquivo para o servidor de back-end e testar se podemos usar isso para explorar o servidor de back-end. Muitos tipos de scripts podem nos ajudar a explorar aplicações web através de uploads arbitrários de arquivos, mais comumente um script de Web Shell e um script de Reverse Shell.

Um Web Shell nos fornece um método fácil para interagir com o servidor de back-end, aceitando comandos de shell e imprimindo sua saída de volta para nós no navegador web. Um web shell deve ser escrito na mesma linguagem de programação que executa o servidor web, pois ele executa funções e comandos específicos da plataforma para executar comandos do sistema no servidor de back-end, tornando os web shells scripts não multiplataforma. Portanto, o primeiro passo seria identificar qual linguagem executa a aplicação web.

Isso geralmente é relativamente simples, pois muitas vezes podemos ver a extensão da página web nos URLs, o que pode revelar a linguagem de programação que executa a aplicação web. No entanto, em certos frameworks web e linguagens web, Rotas Web são usadas para mapear URLs para páginas web, caso em que a extensão da página web pode não ser exibida. Além disso, a exploração de upload de arquivos também seria diferente, pois nossos arquivos enviados podem não ser diretamente roteáveis ou acessíveis.

Um método fácil para determinar qual linguagem executa a aplicação web é visitar a página /index.ext, onde substituiríamos ext por várias extensões web comuns, como php, asp, aspx, entre outras, para ver se alguma delas existe.

Por exemplo, ao visitar nosso exercício abaixo, vemos seu URL como:

![[99 - Anexos/GDS Defence/attachments/955e27a0-bc3a-4e0a-b053-d519304c5d5a/Untitled.png]]

Como a página index geralmente está oculta por padrão. Mas, se tentarmos visitar:

![[99 - Anexos/GDS Defence/attachments/18cdf326-0c91-4948-b922-222f4171707d/Untitled.png]]

Veremos a mesma página, o que significa que esta é de fato uma aplicação web PHP. Não precisamos fazer isso manualmente, é claro, pois podemos usar uma ferramenta como o Burp Intruder para fuzzing da extensão do arquivo usando uma wordlist de Extensões Web, como veremos nas próximas seções. Este método pode não ser sempre preciso, no entanto, pois a aplicação web pode não utilizar páginas index ou pode utilizar mais de uma extensão web.

Outras técnicas podem ajudar a identificar as tecnologias que executam a aplicação web, como usar a extensão Wappalyzer, que está disponível para todos os principais navegadores. Uma vez adicionada ao nosso navegador, podemos clicar em seu ícone para visualizar todas as tecnologias que executam a aplicação web:

![[99 - Anexos/GDS Defence/attachments/37cf7931-bdb1-4ea0-b674-d6d4d9e9cbee/Untitled.png]]

Como podemos ver, a extensão nos informou não apenas que a aplicação web executa em PHP, mas também identificou o tipo e a versão do servidor web, o sistema operacional de back-end e outras tecnologias em uso. Essas extensões são essenciais no arsenal de um testador de penetração web, embora seja sempre melhor conhecer métodos manuais alternativos para identificar o framework web, como o método que discutimos anteriormente.

Podemos também usar scanners web para identificar o framework web, como scanners Burp/ZAP ou outras ferramentas de Avaliação de Vulnerabilidades Web. No final, uma vez que identificamos a linguagem que executa a aplicação web, podemos enviar um script malicioso escrito na mesma linguagem para explorar a aplicação web e obter controle remoto sobre o servidor de back-end.

## Identificação de Vulnerabilidades

Agora que identificamos o framework web que executa a aplicação web e sua linguagem de programação, podemos testar se podemos enviar um arquivo com a mesma extensão. Como um teste inicial para identificar se podemos enviar arquivos PHP arbitrários, vamos criar um script básico de Hello World para testar se podemos executar código PHP com nosso arquivo enviado.

Para fazer isso, vamos escrever:

```php
<?php echo "Hello HTB";?>
```

no arquivo `test.php`, e tentar enviá-lo para a aplicação web:

![[99 - Anexos/GDS Defence/attachments/852e9472-360d-41b6-8930-ce5241fde79c/Untitled.png]]

O arquivo parece ter sido enviado com sucesso, pois recebemos uma mensagem dizendo Arquivo enviado com sucesso, o que significa que a aplicação web não possui nenhuma validação de arquivos no back-end. Agora, podemos clicar no botão Download, e a aplicação web nos levará ao nosso arquivo enviado:

![[99 - Anexos/GDS Defence/attachments/bb2e64fc-6106-48aa-b438-99b9c44cec28/Untitled.png]]

Como podemos ver, a página imprime nossa mensagem Hello HTB, o que significa que a função echo foi executada para imprimir nossa string, e conseguimos executar código PHP no servidor de back-end. Se a página não pudesse executar código PHP, veríamos nosso código-fonte impresso na página.

Na próxima seção, veremos como explorar essa vulnerabilidade para executar código no servidor de back-end e tomar controle sobre ele.
