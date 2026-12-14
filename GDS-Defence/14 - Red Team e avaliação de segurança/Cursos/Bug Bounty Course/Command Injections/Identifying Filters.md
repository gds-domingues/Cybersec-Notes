---
tipo: curso
notion_id: 1c3b843c69aa81c49198da48032d9126
fonte_url: https://app.notion.com/p/1c3b843c69aa81c49198da48032d9126
titulo_original: Identifying Filters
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Command Injections/Command Injection Notes/Identifying Filters 1c3b843c69aa81c49198da48032d9126.md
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
modulo: Command Injections
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Identifying Filters

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Command Injections|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Filter Evasion
Página: 5

**Detecção e Bloqueio de Injeções**

Como vimos na seção anterior, mesmo que os desenvolvedores tentem proteger a aplicação web contra injeções, ela ainda pode ser explorável se não for codificada de forma segura. Outro tipo de mitigação de injeção é a utilização de caracteres e palavras na lista negra no back-end para detectar tentativas de injeção e negar a solicitação se algum dos caracteres ou palavras estiver presente. Mais uma camada sobre isso é a utilização de Firewalls de Aplicações Web (WAFs), que podem ter um escopo mais amplo e vários métodos de detecção de injeção e prevenir outros ataques como injeções SQL ou ataques XSS.

Esta seção analisará alguns exemplos de como as injeções de comando podem ser detectadas e bloqueadas e como podemos identificar o que está sendo bloqueado.

### Detecção de Filtros/WAF

Vamos começar visitando a aplicação web no exercício no final desta seção. Vemos a mesma aplicação Host Checker que estivemos explorando, mas agora ela possui algumas mitigação adicionais. Se tentarmos os operadores anteriores que testamos, como (`;`, `&&`, `||`), recebemos a mensagem de erro **invalid input: Filter**.

![[99 - Anexos/GDS Defence/attachments/eb85c74f-a786-4d5d-b77f-a2ec1e9de9b7/Untitled.png]]

Isso indica que algo que enviamos acionou um mecanismo de segurança que negou nossa solicitação. Esta mensagem de erro pode ser exibida de várias maneiras. Neste caso, vemos na área onde a saída é exibida, o que significa que foi detectado e prevenido pela própria aplicação PHP. Se a mensagem de erro exibisse uma página diferente, com informações como nosso IP e nossa solicitação, isso pode indicar que foi negado por um WAF.

Vamos verificar o payload que enviamos:

```bash
127.0.0.1; whoami
```

Além do IP (que sabemos que não está na lista negra), enviamos:

- Um caractere ponto e vírgula (`;`)
- Um caractere de espaço
- Um comando `whoami`

Então, a aplicação web pode ter detectado um caractere ou comando na lista negra, ou ambos. Vamos ver como contornar cada um desses filtros.

### Caracteres na Lista Negra

Uma aplicação web pode ter uma lista de caracteres na lista negra e, se o comando contiver algum desses caracteres, a solicitação será negada. O código PHP pode ser algo assim:

```php
$blacklist = ['&', '|', ';', ...SNIP...];
foreach ($blacklist as $character) {
    if (strpos($_POST['ip'], $character) !== false) {
        echo "Invalid input";
    }
}
```

Se qualquer caractere na string que enviamos corresponder a um caractere na lista negra, nossa solicitação é negada. Antes de começarmos nossas tentativas de contornar o filtro, devemos tentar identificar qual caractere causou o bloqueio.

### Identificando o Caractere da Lista Negra

Vamos reduzir nossa solicitação para um caractere de cada vez e ver quando ela é bloqueada. Sabemos que o payload `(127.0.0.1)` funciona, então vamos começar adicionando o ponto e vírgula (`127.0.0.1;`):

![[99 - Anexos/GDS Defence/attachments/d5d06fa5-b71b-4746-9a92-b892c88c13fa/Untitled.png]]

**Filtro de Caracteres**

```bash
127.0.0.1;
```

Ainda obtemos uma mensagem de erro **invalid input**, o que significa que um ponto e vírgula está na lista negra. Agora, vamos verificar se todos os operadores de injeção que discutimos anteriormente estão na lista negra.

**Tentando Outros Caracteres de Injeção**

Vamos testar os seguintes operadores:

- `&` (E comercial)
- `|` (Pipe)
- `&&` (AND)
- `||` (OR)
- (Backticks)
- `$()` (Subshell)

Cada um desses caracteres e operadores pode ser verificado individualmente para determinar se estão na lista negra. Isso pode ser feito repetindo o processo de teste de forma similar ao exemplo do ponto e vírgula.

**Conclusão**

Depois de identificar quais caracteres ou operadores estão bloqueados, podemos buscar alternativas para contornar esses filtros ou tentar outras técnicas de injeção que não envolvam os caracteres proibidos. Além disso, ferramentas como Burp Suite podem ser úteis para modificar e testar payloads diretamente.

Para injeções mais avançadas, como injeções indiretas ou blindas, pode ser necessário usar técnicas mais sofisticadas e outras abordagens. O módulo Whitebox Pentesting 101: Command Injection cobre métodos avançados de injeção e tópicos relacionados.
