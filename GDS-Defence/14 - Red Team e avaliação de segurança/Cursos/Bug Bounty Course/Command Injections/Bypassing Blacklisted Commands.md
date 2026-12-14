---
tipo: curso
notion_id: 1c3b843c69aa81bd9791ecce3cfd08be
fonte_url: https://app.notion.com/p/1c3b843c69aa81bd9791ecce3cfd08be
titulo_original: Bypassing Blacklisted Commands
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
ultima_edicao_origem: '2025-03-27T17:42:17.478Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Command Injections/Command Injection Notes/Bypassing Blacklisted Commands 1c3b843c69aa81bd9791ecce3cfd08be.md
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
# Bypassing Blacklisted Commands

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Command Injections|Bug Bounty Course]]

Tags: Filter Evasion
Página: 8

### **Contornando Comandos Bloqueados**

Já discutimos várias técnicas para contornar filtros de caracteres individuais. No entanto, quando se trata de comandos bloqueados, a abordagem é um pouco diferente. Um blacklist de comandos geralmente consiste em um conjunto de palavras, e se conseguirmos ofuscar nossos comandos e fazê-los parecer diferentes, poderemos contornar esses filtros.

Há diversas técnicas de ofuscação de comandos que variam em complexidade, como abordaremos mais adiante com ferramentas de ofuscação de comandos. Vamos cobrir algumas técnicas básicas que podem nos permitir alterar a aparência de um comando para contornar filtros manualmente.

### **Lista de Comandos Bloqueados**

Até agora, conseguimos contornar o filtro de caracteres para espaços e ponto e vírgula em nosso payload. Vamos voltar ao nosso primeiro payload e re-adicionar o comando `whoami` para ver se ele é executado:

```
127.0.0.1%0a whoami
```

![[99 - Anexos/GDS Defence/attachments/a4461eb9-1c88-4711-90fe-4a4c8183d5c2/Untitled.png]]

Como vemos, mesmo que tenhamos usado caracteres que não são bloqueados pela aplicação web, a requisição é bloqueada novamente assim que adicionamos nosso comando. Isso é provavelmente devido a outro tipo de filtro, o filtro de blacklist de comandos.

Um filtro básico de blacklist de comandos em PHP pode ser semelhante ao seguinte:

```php
$blacklist = ['whoami', 'cat', ...SNIP...];
foreach ($blacklist as $word) {
    if (strpos('$_POST['ip']', $word) !== false) {
        echo "Invalid input";
    }
}
```

Como podemos ver, o código verifica cada palavra da entrada do usuário para ver se ela corresponde a alguma das palavras bloqueadas. No entanto, esse código procura uma correspondência exata do comando fornecido, então se enviarmos um comando ligeiramente diferente, ele pode não ser bloqueado. Felizmente, podemos utilizar várias técnicas de ofuscação que irão executar nosso comando sem usar a palavra exata do comando.

### **Linux e Windows**

Uma técnica comum e simples de ofuscação é inserir certos caracteres dentro do comando que são geralmente ignorados pelos shells de comando, como Bash ou PowerShell, e que executam o mesmo comando como se não estivessem lá. Alguns desses caracteres são aspas simples `'` e aspas duplas `"`, além de alguns outros.

### **1. Usando Aspas**

As aspas são as mais fáceis de usar e funcionam tanto no Linux quanto no Windows. Por exemplo, se quisermos ofuscar o comando `whoami`, podemos inserir aspas simples entre seus caracteres, como segue:

```bash
21y4d@htb[/htb]$ w'h'o'am'i
```

O mesmo funciona com aspas duplas:

```bash
21y4d@htb[/htb]$ w"h"o"am"i
```

O importante a lembrar é que não podemos misturar tipos de aspas e o número de aspas deve ser par. Podemos tentar um dos exemplos acima em nosso payload:

```
127.0.0.1%0aw'h'o'am'i
```

Como podemos ver, esse método funciona.

![[99 - Anexos/GDS Defence/attachments/9dcd97a0-c7e8-435a-b224-5131226b1e0f/Untitled.png]]

### **2. Linux Apenas**

Podemos inserir alguns outros caracteres exclusivos do Linux no meio dos comandos, e o shell Bash os ignoraria e executaria o comando. Esses caracteres incluem a barra invertida `\` e o caractere de parâmetro posicional `$@`. Isso funciona exatamente como as aspas, mas neste caso, o número de caracteres não precisa ser par, e podemos inserir apenas um deles se quisermos:

```bash
who$@ami
w\ho\am\i
```

### **Exercício**

Tente os exemplos acima em seu payload e veja se eles funcionam para contornar o filtro de comandos. Se não funcionarem, isso pode indicar que você pode ter usado um caractere filtrado. Você seria capaz de contornar isso também, usando as técnicas que aprendemos na seção anterior?

### **3. Apenas Windows**

No Windows, também há alguns caracteres exclusivos que podemos inserir no meio dos comandos que não afetam o resultado, como o caractere acento circunflexo `^`, como vemos no exemplo a seguir:

```
C:\htb> who^ami
```

Na próxima seção, discutiremos algumas técnicas mais avançadas para ofuscação de comandos e contorno de filtros.
