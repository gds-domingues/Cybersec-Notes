---
tipo: curso
notion_id: 1c3b843c69aa810b9911d44763ab5033
fonte_url: https://app.notion.com/p/1c3b843c69aa810b9911d44763ab5033
titulo_original: Advanced Command Obfuscation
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
- Filter Evasion
ultima_edicao_origem: '2025-03-27T17:42:17.479Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Command Injections/Command Injection Notes/Advanced Command Obfuscation 1c3b843c69aa810b9911d44763ab5033.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Bug Bounty Course
modulo: Command Injections
---
# Advanced Command Obfuscation

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Command Injections|Bug Bounty Course]]

Tags: Filter Evasion
Página: 9

### **Contornando Filtros Avançados com Técnicas de Ofuscação**

Em alguns casos, podemos estar lidando com soluções de filtragem avançadas, como Firewalls de Aplicações Web (WAFs), onde técnicas básicas de evasão podem não ser suficientes. Para essas ocasiões, podemos utilizar técnicas de ofuscação mais avançadas, que tornam a detecção dos comandos injetados muito menos provável.

### **Manipulação de Caso (Case Manipulation)**

Uma técnica de ofuscação de comandos que podemos usar é a manipulação de casos, como inverter os casos dos caracteres de um comando (por exemplo, WHOAMI) ou alternar entre casos (por exemplo, WhOaMi). Isso geralmente funciona porque uma blacklist de comandos pode não verificar variações de caso de uma única palavra, já que sistemas Linux são sensíveis a maiúsculas e minúsculas.

Se estivermos lidando com um servidor Windows, podemos alterar a capitalização dos caracteres do comando e enviá-lo. No Windows, comandos para PowerShell e CMD são insensíveis a maiúsculas e minúsculas, o que significa que eles executarão o comando independentemente do caso em que está escrito:

```powershell
PS C:\htb> WhOaMi

21y4d
```

No entanto, quando se trata de Linux e um shell bash, que é sensível a maiúsculas e minúsculas, precisamos ser um pouco criativos e encontrar um comando que transforme o comando em uma palavra totalmente em minúsculas. Um comando funcional que podemos usar é o seguinte:

```bash
21y4d@htb[/htb]$ $(tr "[A-Z]" "[a-z]"<<<"WhOaMi")

21y4d
```

Como podemos ver, o comando funcionou, mesmo que a palavra fornecida fosse (WhOaMi). Este comando usa `tr` para substituir todos os caracteres maiúsculos por minúsculos, resultando em um comando com caracteres todos em minúsculas. No entanto, se tentarmos usar o comando acima com a aplicação web Host Checker, veremos que ele ainda é bloqueado:

![[99 - Anexos/GDS Defence/attachments/1b90f75e-e842-49af-b6ed-57b7115b68d7/Untitled.png]]

*Filtros de Comando*

Você consegue adivinhar o motivo? É porque o comando acima contém espaços, que são caracteres filtrados em nossa aplicação web, como vimos antes. Portanto, com tais técnicas, devemos sempre garantir que não usamos caracteres filtrados, caso contrário, nossos pedidos falharão, e podemos pensar que as técnicas não funcionaram.

Uma vez que substituímos os espaços por tabs (%09), vemos que o comando funciona perfeitamente:

![[99 - Anexos/GDS Defence/attachments/35490921-417d-4869-84a4-c52926ebe913/Untitled.png]]

*Filtros de Comando*

Há muitos outros comandos que podemos usar para o mesmo propósito, como o seguinte:

```bash
$(a="WhOaMi";printf %s "${a,,}")
```

### **Exercício:**

Teste o comando acima para ver se ele funciona em sua VM Linux e depois tente evitar o uso de caracteres filtrados para fazê-lo funcionar na aplicação web.

### **Comandos Revertidos**

Outra técnica de ofuscação de comandos que discutiremos é reverter comandos e ter um template de comando que os inverte de volta e os executa em tempo real. Nesse caso, escreveremos `imaohw` em vez de `whoami` para evitar acionar o comando bloqueado.

Podemos ser criativos com essas técnicas e criar nossos próprios comandos Linux/Windows que eventualmente executam o comando sem jamais conter as palavras reais do comando. Primeiro, temos que obter a string revertida do nosso comando no terminal, da seguinte forma:

```bash
Gabriel D@htb[/htb]$ echo 'whoami' | rev
imaohw
```

Em seguida, podemos executar o comando original revertendo-o de volta em um sub-shell `$(())`, como segue:

```bash
21y4d@htb[/htb]$ $(rev<<<'imaohw')

21y4d
```

Vemos que, mesmo que o comando não contenha a palavra `whoami`, ele funciona da mesma forma e fornece a saída esperada. Podemos também testar esse comando com nosso exercício, e ele realmente funciona:

*Filtros de Comando*

**Dica:** Se você quiser contornar um filtro de caracteres com o método acima, também precisará reverter os caracteres filtrados ou incluí-los ao reverter o comando original.

O mesmo pode ser aplicado no Windows. Primeiro, revertendo uma string, como segue:

```powershell
PS C:\htb> "whoami"[-1..-20] -join ''

imaohw
```

Agora podemos usar o comando abaixo para executar uma string revertida com um sub-shell PowerShell (`iex "$()")`, como segue:

```powershell
PS C:\htb> iex "$('imaohw'[-1..-20] -join '')"

21y4d
```

### **Comandos Codificados**

A técnica final que discutiremos é útil para comandos contendo caracteres filtrados ou caracteres que podem ser decodificados pela URL pelo servidor. Isso pode permitir que o comando seja alterado quando chega ao shell e eventualmente falhe ao executar. Em vez de copiar um comando existente da internet, tentaremos criar nosso próprio comando de ofuscação exclusivo desta vez. Dessa forma, é muito menos provável que seja negado por um filtro ou WAF. O comando que criamos será único para cada caso, dependendo dos caracteres permitidos e do nível de segurança no servidor.

Podemos utilizar várias ferramentas de codificação, como base64 (para codificação b64) ou xxd (para codificação hex). Vamos usar base64 como exemplo. Primeiro, codificaremos o payload que queremos executar (que inclui caracteres filtrados):

```bash
Gabriel D@htb[/htb]$ echo -n 'cat /etc/passwd | grep 33' | base64

Y2F0IC9ldGMvcGFzc3dkIHwgZ3JlcCAzMw==
```

Agora podemos criar um comando que decodifica a string codificada em um sub-shell `$(())` e, em seguida, passá-la para o bash ser executada (`bash<<<`), como segue:

```bash
Gabriel D@htb[/htb]$ bash<<<$(base64 -d<<<Y2F0IC9ldGMvcGFzc3dkIHwgZ3JlcCAzMw==)

www-data:x:33:33:www-data:/var/www:/usr/sbin/nologin
```

Como podemos ver, o comando acima executa o comando perfeitamente. Não incluímos nenhum caractere filtrado e evitamos caracteres codificados que poderiam levar o comando a falhar na execução.

**Dica:** Observe que estamos usando `<<<` para evitar usar um pipe `|`, que é um caractere filtrado.

Agora podemos usar esse comando (uma vez que substituímos os espaços) para executar o mesmo comando através da injeção de comando:

![[99 - Anexos/GDS Defence/attachments/7ecfb4eb-a55d-45cf-bd3d-a62a2e0c5c1a/Untitled.png]]

*Filtros de Comando*

Mesmo que alguns comandos sejam filtrados, como `bash` ou `base64`, poderíamos contornar esse filtro com as técnicas discutidas na seção anterior (por exemplo, inserção de caracteres), ou usar outras alternativas como `sh` para execução de comandos e `openssl` para decodificação b64, ou `xxd` para decodificação hex.

Usamos a mesma técnica com Windows também. Primeiro, precisamos codificar nossa string em base64, como segue:

```powershell
PS C:\htb> [Convert]::ToBase64String([System.Text.Encoding]::Unicode.GetBytes('whoami'))

dwBoAG8AYQBtAGkA
```

Podemos também alcançar o mesmo resultado no Linux, mas precisaríamos converter a string de utf-8 para utf-16 antes de codificá-la em base64, como segue:

```bash
Gabriel D@htb[/htb]$ echo -n whoami | iconv -f utf-8 -t utf-16le | base64

dwBoAG8AYQBtAGkA
```

Finalmente, podemos decodificar a string b64 e executá-la com um sub-shell PowerShell (`iex "$()")`, como segue:

```powershell
PS C:\htb> iex "$([System.Text.Encoding]::Unicode.GetString([System.Convert]::FromBase64String('dwBoAG8AYQBtAGkA')))"

21y4d
```

Como podemos ver, podemos ser criativos com Bash ou PowerShell e criar novos métodos de contorno e ofuscação que não foram usados antes e, portanto, têm grande probabilidade de contornar filtros e WAFs. Várias ferramentas podem nos ajudar a ofuscar automaticamente nossos comandos, que discutiremos na próxima seção.

Além das técnicas discutidas, podemos utilizar várias outras, como curingas, regex, redirecionamento de saída, expansão de inteiros e muitos outros. Podemos encontrar algumas dessas técnicas em PayloadsAllTheThings.
