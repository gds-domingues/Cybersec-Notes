---
tipo: curso
notion_id: 1c3b843c69aa81be9dc2c30b86c3c2f4
fonte_url: https://app.notion.com/p/1c3b843c69aa81be9dc2c30b86c3c2f4
titulo_original: Local File Inclusion (LFI)
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- File Inclusion
- File Inclusion Notes
tags_originais:
- File Disclosure
ultima_edicao_origem: '2025-03-27T17:41:10.478Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/File Inclusion/File Inclusion Notes/Local File Inclusion (LFI) 1c3b843c69aa81be9dc2c30b86c3c2f4.md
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
modulo: File Inclusion
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Local File Inclusion (LFI)

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#File Inclusion|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: File Disclosure
Página: 2

Agora que entendemos o que são vulnerabilidades de Inclusão de Arquivo (File Inclusion) e como elas ocorrem, podemos começar a aprender como explorar essas vulnerabilidades em diferentes cenários para ler o conteúdo de arquivos locais no servidor back-end.

**LFI Básico**
O exercício que temos no final desta seção nos mostra um exemplo de um aplicativo web que permite aos usuários definir seu idioma como inglês ou espanhol:

![[99 - Anexos/GDS Defence/attachments/526f4eae-1af0-4162-9fe2-76e0b58e34c2/Untitled.png]]

Se selecionarmos um idioma clicando nele (por exemplo, espanhol), vemos que o texto do conteúdo muda para espanhol:

![[99 - Anexos/GDS Defence/attachments/7bfd8cbc-0639-4af6-836f-dff16def5636/Untitled.png]]

Também notamos que a URL inclui um parâmetro de idioma que agora está definido para o idioma selecionado (`es.php`). Existem várias maneiras de o conteúdo ser alterado para corresponder ao idioma especificado. Pode estar puxando o conteúdo de uma tabela de banco de dados diferente com base no parâmetro especificado, ou pode estar carregando uma versão totalmente diferente do aplicativo web. No entanto, como discutido anteriormente, carregar parte da página usando motores de template é o método mais fácil e comum utilizado.

Então, se o aplicativo web está realmente puxando um arquivo que agora está sendo incluído na página, podemos mudar o arquivo sendo puxado para ler o conteúdo de um arquivo local diferente. Dois arquivos comuns que podem ser lidos e estão disponíveis na maioria dos servidores back-end são `/etc/passwd` no Linux e `C:\Windows\boot.ini` no Windows. Vamos mudar o parâmetro de `es` para `/etc/passwd`:

![[99 - Anexos/GDS Defence/attachments/fecbf9d6-da33-48b6-b727-ff6784491df9/Untitled.png]]

Como podemos ver, a página está vulnerável e conseguimos ler o conteúdo do arquivo `passwd` e identificar quais usuários existem no servidor back-end.

**Traversal de Caminho**
No exemplo anterior, lemos um arquivo especificando seu caminho absoluto (por exemplo, `/etc/passwd`). Isso funcionaria se toda a entrada fosse usada dentro da função `include()` sem quaisquer adições, como no exemplo a seguir:

```php
include($_GET['language']);
```

Nesse caso, se tentarmos ler `/etc/passwd`, a função `include()` buscaria esse arquivo diretamente. No entanto, em muitas ocasiões, os desenvolvedores web podem adicionar ou preceder uma string ao parâmetro `language`. Por exemplo, o parâmetro `language` pode ser usado para o nome do arquivo e pode ser adicionado após um diretório, conforme segue:

```php
include("./languages/" . $_GET['language']);
```

Nesse caso, se tentarmos ler `/etc/passwd`, o caminho passado para `include()` seria `./languages//etc/passwd`, e como esse arquivo não existe, não conseguiremos ler nada:

```bash
http://<IP_DO_SERVIDOR>:<PORTA>/index.php?language=/etc/passwd
```

![[99 - Anexos/GDS Defence/attachments/ddd6e81a-a765-44d2-a0a4-55cfa1996099/Untitled.png]]

Como esperado, o erro verboso retornado nos mostra a string passada para a função `include()`, informando que não há `/etc/passwd` no diretório `languages`.

Nota: Estamos habilitando erros do PHP neste aplicativo web para fins educacionais, para que possamos entender adequadamente como o aplicativo web está lidando com nossa entrada. Para aplicativos web em produção, esses erros nunca devem ser exibidos. Além disso, todos os nossos ataques devem ser possíveis sem erros, pois não dependem deles.

Podemos facilmente contornar essa restrição percorrendo diretórios usando caminhos relativos. Para isso, podemos adicionar `../` antes do nome do nosso arquivo, o que se refere ao diretório pai. Por exemplo, se o caminho completo do diretório `languages` for `/var/www/html/languages/`, então usar `../index.php` se referiria ao arquivo `index.php` no diretório pai (ou seja, `/var/www/html/index.php`).

Assim, podemos usar esse truque para voltar vários diretórios até chegarmos ao caminho raiz (ou seja, `/`), e então especificar nosso caminho de arquivo absoluto (por exemplo, `../../../../etc/passwd`), e o arquivo deve existir:

```bash
http://<IP_DO_SERVIDOR>:<PORTA>/index.php?language=../../../../etc/passwd
```

![[99 - Anexos/GDS Defence/attachments/779e6446-167e-4690-b0fa-f1bd7aa3cac4/Untitled.png]]

Como podemos ver, desta vez conseguimos ler o arquivo independentemente do diretório em que estávamos. Esse truque funcionaria mesmo se todo o parâmetro fosse usado na função `include()`, então podemos padronizar essa técnica, e ela deve funcionar em ambos os casos. Além disso, se estivermos no caminho raiz (`/`) e usarmos `../`, ainda permaneceríamos no caminho raiz. Portanto, se não tivermos certeza do diretório em que o aplicativo web está, podemos adicionar `../` várias vezes, e isso não deve quebrar o caminho (mesmo se fizermos isso centenas de vezes!).

Dica: Sempre pode ser útil ser eficiente e não adicionar `../` desnecessários várias vezes, especialmente se estivermos escrevendo um relatório ou um exploit. Portanto, sempre tente encontrar o número mínimo de `../` que funciona e use-o. Você também pode calcular quantos diretórios você está distante do caminho raiz e usar esse número. Por exemplo, com `/var/www/html/`, estamos a 3 diretórios do caminho raiz, então podemos usar `../` 3 vezes (ou seja, `../../../`).

**Prefixo do Nome do Arquivo**
No exemplo anterior, usamos o parâmetro `language` após o diretório, então pudemos percorrer o caminho para ler o arquivo `passwd`. Em algumas ocasiões, nossa entrada pode ser adicionada após uma string diferente. Por exemplo, pode ser usada com um prefixo para obter o nome completo do arquivo, como no exemplo a seguir:

```php
include("lang_" . $_GET['language'])
```

Nesse caso, se tentarmos percorrer o diretório com `../../../etc/passwd`, a string final seria `lang_../../../etc/passwd`, que é inválida:

![[99 - Anexos/GDS Defence/attachments/122f5c61-7f4d-4274-a20f-114896670593/Untitled.png]]

Como esperado, o erro nos diz que esse arquivo não existe. Então, em vez de usar diretamente a travessia de caminho, podemos prefixar um `/` antes de nossa carga útil, e isso deve considerar o prefixo como um diretório, e então devemos contornar o nome do arquivo e ser capazes de percorrer diretórios:

```bash
http://<IP_DO_SERVIDOR>:<PORTA>/index.php?language=/../../../etc/passwd
```

![[99 - Anexos/GDS Defence/attachments/29f99d3b-7f0e-4fd0-a04e-85043cd09321/Untitled.png]]

Nota: Isso pode nem sempre funcionar, pois, neste exemplo, um diretório chamado `lang_/` pode não existir, então nosso caminho relativo pode não estar correto. Além disso, qualquer prefixo adicionado à nossa entrada pode quebrar algumas técnicas de inclusão de arquivos que discutiremos nas seções subsequentes, como usar wrappers e filtros PHP ou RFI.

**Extensões Adicionadas**
Outro exemplo muito comum é quando uma extensão é adicionada ao parâmetro `language`, como segue:

```php
include($_GET['language'] . ".php");
```

Isso é bastante comum, pois, nesse caso, não precisaríamos escrever a extensão toda vez que precisarmos mudar o idioma. Isso também pode ser mais seguro, pois pode nos restringir a incluir apenas arquivos PHP. Nesse caso, se tentarmos ler `/etc/passwd`, o arquivo incluído seria `/etc/passwd.php`, que não existe:

![[99 - Anexos/GDS Defence/attachments/62b002ad-cc57-4ac7-be68-1307f914c58a/Untitled.png]]

Existem várias técnicas que podemos usar para contornar isso, e as discutiremos nas seções subsequentes.

**Exercício**: Tente ler qualquer arquivo PHP (por exemplo, `index.php`) através de LFI e veja se você obtém seu código-fonte ou se o arquivo é renderizado como HTML.

**Ataques de Segunda Ordem**
Como podemos ver, os ataques LFI podem assumir diferentes formas. Outro ataque LFI comum e um pouco mais avançado é um Ataque de Segunda Ordem. Isso ocorre porque muitas funcionalidades de aplicativos web podem estar puxando arquivos do servidor back-end de forma insegura com base em parâmetros controlados pelo usuário.

Por exemplo, um aplicativo web pode nos permitir baixar nosso avatar através de uma URL como (/profile/$username/avatar.png). Se criarmos um nome de usuário malicioso com LFI (por exemplo, `../../../etc/passwd`), então pode ser possível alterar o arquivo sendo puxado para outro arquivo local no servidor e pegá-lo em vez do nosso avatar.

Nesse caso, estaríamos envenenando uma entrada de banco de dados com uma carga útil LFI maliciosa em nosso nome de usuário. Então, outra funcionalidade do aplicativo web utilizaria essa entrada envenenada para realizar nosso ataque (ou seja, baixar nosso avatar com base no valor do nome de usuário). É por isso que esse ataque é chamado de ataque de Segunda Ordem.

Os desenvolvedores frequentemente negligenciam essas vulnerabilidades, pois podem proteger contra a entrada direta do usuário (por exemplo, de um parâmetro `?page`), mas podem confiar em valores extraídos de seu banco de dados, como nosso nome de usuário neste caso. Se conseguirmos envenenar nosso nome de usuário durante nosso registro, então o ataque seria possível.

Explorar vulnerabilidades LFI usando ataques de segunda ordem é semelhante ao que discutimos nesta seção. A única diferença é que precisamos identificar uma função que puxe um arquivo com base em um valor que controlamos indiretamente e, em seguida, tentar controlar esse valor para explorar a vulnerabilidade.
