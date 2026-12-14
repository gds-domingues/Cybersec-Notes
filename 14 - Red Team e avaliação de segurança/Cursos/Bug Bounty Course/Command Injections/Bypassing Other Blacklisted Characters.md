---
tipo: curso
notion_id: 1c3b843c69aa817b9cfce756324efc6b
fonte_url: https://app.notion.com/p/1c3b843c69aa817b9cfce756324efc6b
titulo_original: Bypassing Other Blacklisted Characters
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Command Injections/Command Injection Notes/Bypassing Other Blacklisted Characters 1c3b843c69aa817b9cfce756324efc6b.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: aula
curso: Bug Bounty Course
modulo: Command Injections
---
# Bypassing Other Blacklisted Characters

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Command Injections|Bug Bounty Course]]

Tags: Filter Evasion
Página: 7

Além dos operadores de injeção e dos caracteres de espaço, um caractere muito comumente bloqueado é a barra (`/`) ou a barra invertida (`\`), pois são necessários para especificar diretórios no Linux ou no Windows. Podemos utilizar várias técnicas para produzir qualquer caractere que desejamos enquanto evitamos o uso de caracteres bloqueados.

### Linux

Existem muitas técnicas que podemos utilizar para ter barras em nosso payload. Uma dessas técnicas envolve variáveis de ambiente do Linux, como fizemos com `${IFS}`. Enquanto `${IFS}` é substituído diretamente por um espaço, não há uma variável de ambiente para barras ou ponto e vírgula. No entanto, esses caracteres podem ser usados em uma variável de ambiente, e podemos especificar o início e o comprimento da nossa string para corresponder exatamente a esse caractere.

Por exemplo, se olharmos para a variável de ambiente `$PATH` no Linux, ela pode parecer algo como o seguinte:

**Contornando Outros Caracteres Bloqueados**

```bash
Gabriel D@htb[/htb]$ echo ${PATH}
/usr/local/bin:/usr/bin:/bin:/usr/games
```

Então, se começarmos no caractere 0 e pegarmos apenas uma string de comprimento 1, terminaremos apenas com o caractere `/`, que podemos usar em nosso payload:

```bash
Gabriel D@htb[/htb]$ echo ${PATH:0:1}/
```

**Nota:** Quando usamos o comando acima em nosso payload, não adicionaremos `echo`, pois estamos apenas usando-o neste caso para mostrar o caractere exibido.

Podemos fazer o mesmo com as variáveis de ambiente `$HOME` ou `$PWD`. Também podemos usar o mesmo conceito para obter um caractere de ponto e vírgula, para ser usado como operador de injeção. Por exemplo, o comando a seguir nos dá um ponto e vírgula:

```bash
Gabriel D@htb[/htb]$ echo ${LS_COLORS:10:1};
```

**Exercício:** Tente entender como o comando acima resultou em um ponto e vírgula e, em seguida, use-o no payload como um operador de injeção. Dica: O comando `printenv` exibe todas as variáveis de ambiente no Linux, então você pode verificar quais delas podem conter caracteres úteis e, em seguida, tentar reduzir a string para esse caractere específico.

Então, vamos tentar usar variáveis de ambiente para adicionar um ponto e vírgula e um espaço ao nosso payload `(127.0.0.1${LS_COLORS:10:1}${IFS})` e ver se conseguimos contornar o filtro:

![[99 - Anexos/GDS Defence/attachments/77c345de-36ee-415b-bc55-87a70e43049a/Untitled.png]]

**Filtro de Operador**

Como podemos ver, conseguimos contornar o filtro de caracteres desta vez também.

### Windows

O mesmo conceito funciona no Windows. Por exemplo, para produzir uma barra no Prompt de Comando (CMD) do Windows, podemos exibir uma variável do Windows (`%HOMEPATH%` -> `\Users\htb-student`), e então especificar uma posição inicial (~6 -> `\htb-student`), e finalmente especificar uma posição final negativa, que neste caso é o comprimento do nome de usuário `htb-student` (-11 -> `\`):

**Contornando Outros Caracteres Bloqueados**

```
C:\htb> echo %HOMEPATH:~6,-11%\
```

Podemos alcançar o mesmo resultado usando as mesmas variáveis no PowerShell do Windows. No PowerShell, uma palavra é considerada um array, então temos que especificar o índice do caractere de que precisamos. Como só precisamos de um caractere, não precisamos especificar as posições inicial e final:

**Contornando Outros Caracteres Bloqueados**

```powershell
PS C:\htb> $env:HOMEPATH[0]\

PS C:\htb> $env:PROGRAMFILES[10]
PS C:\htb>
```

Também podemos usar o comando `Get-ChildItem Env:` no PowerShell para exibir todas as variáveis de ambiente e, em seguida, escolher uma delas para produzir um caractere necessário. Tente ser criativo e encontrar diferentes comandos para produzir caracteres semelhantes.

### Deslocamento de Caracteres

Existem outras técnicas para produzir os caracteres necessários sem usá-los diretamente, como o deslocamento de caracteres. Por exemplo, o seguinte comando no Linux desloca o caractere que passamos em 1. Então, tudo o que precisamos fazer é encontrar o caractere na tabela ASCII que está imediatamente antes do nosso caractere desejado (podemos obtê-lo com o comando `man ascii`), e então adicioná-lo em vez de `[` no exemplo abaixo. Dessa forma, o último caractere impresso será o que precisamos:

**Contornando Outros Caracteres Bloqueados**

```bash
Gabriel D@htb[/htb]$ man ascii     # \ está em 92, antes dele está [ em 91
Gabriel D@htb[/htb]$ echo $(tr '!-}' '"-~'<<<[)\
```

Podemos usar comandos do PowerShell para alcançar o mesmo resultado no Windows, embora eles possam ser bastante mais longos do que os comandos do Linux.

**Exercício:** Tente usar a técnica de deslocamento de caracteres para produzir um caractere de ponto e vírgula (`;`). Primeiro, encontre o caractere antes dele na tabela ASCII e, em seguida, use-o no comando acima.
