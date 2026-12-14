---
tipo: curso
notion_id: 1c3b843c69aa8186981af73ab077c486
fonte_url: https://app.notion.com/p/1c3b843c69aa8186981af73ab077c486
titulo_original: Whitelist Filters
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
- Bypassing Filters
ultima_edicao_origem: '2025-03-27T17:41:51.997Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/File Upload Attacks/File Uploads Notes/Whitelist Filters 1c3b843c69aa8186981af73ab077c486.md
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
# Whitelist Filters

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#File Upload Attacks|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Bypassing Filters
Página: 6

Como discutido na seção anterior, outro tipo de validação de extensão de arquivo é utilizando uma lista branca de extensões permitidas. Uma lista branca geralmente é mais segura do que uma lista negra. O servidor web permitiria apenas as extensões especificadas, e a lista não precisaria ser abrangente ao cobrir extensões incomuns.

Ainda assim, existem diferentes casos de uso para uma lista negra e para uma lista branca. Uma lista negra pode ser útil em casos onde a funcionalidade de upload precisa permitir uma ampla variedade de tipos de arquivo (por exemplo, Gerenciador de Arquivos), enquanto uma lista branca geralmente é usada apenas com funcionalidades de upload onde apenas alguns tipos de arquivo são permitidos. Ambas também podem ser usadas em conjunto.

## Listas Brancas de Extensões

Vamos começar o exercício no final desta seção e tentar fazer upload de uma extensão PHP incomum, como `.phtml`, e ver se ainda conseguimos enviá-la como fizemos na seção anterior:

![[99 - Anexos/GDS Defence/attachments/9b0e8c6f-08da-4584-9e46-b100e24404c9/Untitled.png]]

Vemos que recebemos uma mensagem dizendo "Apenas imagens são permitidas", o que pode ser mais comum em aplicativos web do que ver um tipo de extensão bloqueada. No entanto, as mensagens de erro nem sempre refletem qual forma de validação está sendo utilizada, então vamos tentar fuzzing para extensões permitidas como fizemos na seção anterior, usando a mesma wordlist que usamos anteriormente:

![[99 - Anexos/GDS Defence/attachments/f5f76854-2ebe-4f78-b5a0-1396b24f1709/Untitled.png]]

Podemos ver que todas as variações de extensões PHP são bloqueadas (por exemplo, php5, php7, phtml). No entanto, a wordlist que usamos também continha outras extensões "maliciosas" que não foram bloqueadas e foram enviadas com sucesso. Então, vamos tentar entender como conseguimos enviar essas extensões e em quais casos podemos utilizá-las para executar código PHP no servidor back-end.

O seguinte é um exemplo de teste de lista branca de extensões de arquivo:

```php
$fileName = basename($_FILES["uploadFile"]["name"]);

if (!preg_match('^.*\.(jpg|jpeg|png|gif)', $fileName)) {
    echo "Apenas imagens são permitidas";
    die();
}
```

Vemos que o script usa uma Expressão Regular (regex) para testar se o nome do arquivo contém alguma extensão de imagem na lista branca. O problema aqui reside na regex, pois ela apenas verifica se o nome do arquivo contém a extensão e não se ele realmente termina com ela. Muitos desenvolvedores cometem esses erros devido a uma fraca compreensão dos padrões regex.

Então, vamos ver como podemos contornar esses testes para enviar scripts PHP.

### Extensões Duplas

O código apenas testa se o nome do arquivo contém uma extensão de imagem; um método direto de passar no teste regex é através de Extensões Duplas. Por exemplo, se a extensão `.jpg` fosse permitida, podemos adicioná-la em nosso nome de arquivo enviado e ainda terminar nosso nome de arquivo com `.php` (por exemplo, shell.jpg.php), caso em que devemos ser capazes de passar no teste da lista branca, enquanto ainda enviamos um script PHP que pode executar código PHP.

**Exercício:** Tente fazer fuzzing no formulário de upload com esta [Wordlist](notion://www.notion.so/cyber-certs/File-Upload-Attacks-6cb4ec253acb4716ad7db57b2a188918?p=a3d5389f9bbc4336a7bae9458765eb17&pm=s#) para descobrir quais extensões são permitidas pelo formulário de upload.

Vamos interceptar uma solicitação de upload normal e modificar o nome do arquivo para (shell.jpg.php) e modificar seu conteúdo para o de uma web shell:

![[99 - Anexos/GDS Defence/attachments/46629cef-c455-4080-bd05-ced341ceb477/Untitled.png]]

Agora, se visitarmos o arquivo enviado e tentarmos enviar um comando, podemos ver que ele realmente executa comandos do sistema com sucesso, significando que o arquivo que enviamos é um script PHP totalmente funcional:

![[99 - Anexos/GDS Defence/attachments/aaa24f02-b05f-4161-899f-4cedc0b4f24f/Untitled.png]]

No entanto, isso pode nem sempre funcionar, pois alguns aplicativos web podem usar um padrão regex estrito, como mencionado anteriormente, como o seguinte:

```php
if (!preg_match('/^.*\.(jpg|jpeg|png|gif)$/', $fileName)) { ...SNIP... }
```

Esse padrão deve considerar apenas a extensão final do arquivo, pois usa (^.*.) para corresponder a tudo até o último (.), e então usa ($) no final para corresponder apenas a extensões que terminam o nome do arquivo. Portanto, o ataque acima não funcionaria. No entanto, algumas técnicas de exploração podem nos permitir contornar esse padrão, mas a maioria depende de configurações incorretas ou sistemas desatualizados.

### Extensão Dupla Reversa

Em alguns casos, a própria funcionalidade de upload de arquivos pode não ser vulnerável, mas a configuração do servidor web pode levar a uma vulnerabilidade. Por exemplo, uma organização pode usar um aplicativo web de código aberto, que tem uma funcionalidade de upload de arquivos. Mesmo se a funcionalidade de upload de arquivos usar um padrão regex estrito que só corresponde à extensão final no nome do arquivo, a organização pode usar configurações inseguras para o servidor web.

Por exemplo, o /etc/apache2/mods-enabled/php7.4.conf para o servidor web Apache2 pode incluir a seguinte configuração:

```xml
<FilesMatch ".+\.ph(ar|p|tml)">
    SetHandler application/x-httpd-php
</FilesMatch>
```

A configuração acima é como o servidor web determina quais arquivos permitirão a execução de código PHP. Ela especifica uma lista branca com um padrão regex que corresponde a .phar, .php e .phtml. No entanto, esse padrão regex pode ter o mesmo erro que vimos anteriormente se esquecermos de terminá-lo com ($). Em tais casos, qualquer arquivo que contenha as extensões acima será permitido para execução de código PHP, mesmo que não termine com a extensão PHP. Por exemplo, o nome do arquivo (shell.php.jpg) deve passar no teste da lista branca anterior, pois termina com (.jpg), e seria capaz de executar código PHP devido à configuração incorreta acima, pois contém (.php) em seu nome.

**Exercício:** A aplicação web pode ainda utilizar uma lista negra para negar solicitações contendo extensões PHP. Tente fazer fuzzing no formulário de upload com a [Wordlist PHP](notion://www.notion.so/cyber-certs/File-Upload-Attacks-6cb4ec253acb4716ad7db57b2a188918?p=a3d5389f9bbc4336a7bae9458765eb17&pm=s#) para descobrir quais extensões são bloqueadas pelo formulário de upload.

Vamos tentar interceptar uma solicitação de upload de imagem normal e usar o nome de arquivo acima para passar no teste da lista branca estrita:

![[99 - Anexos/GDS Defence/attachments/890ab46e-666b-45eb-878a-a1d062b42b4a/Untitled.png]]

Agora, podemos visitar o arquivo enviado e tentar executar um comando:

![[99 - Anexos/GDS Defence/attachments/0d2c1f75-44f1-48c4-9ccd-43802e8bc397/Untitled.png]]

Como podemos ver, contornamos com sucesso o teste da lista branca estrita e exploramos a configuração incorreta do servidor web para executar código PHP e ganhar controle sobre o servidor.

### Injeção de Caracteres

Finalmente, vamos discutir outro método de contornar um teste de validação de lista branca através da Injeção de Caracteres. Podemos injetar vários caracteres antes ou depois da extensão final para fazer o aplicativo web interpretar erroneamente o nome do arquivo e executar o arquivo enviado como um script PHP.

Os seguintes são alguns dos caracteres que podemos tentar injetar:

- %20
- %0a
- %00
- %0d0a
- /
- .\
- .
- …
- :

Cada caractere tem um caso de uso específico que pode enganar o aplicativo web para interpretar erroneamente a extensão do arquivo. Por exemplo, (shell.php%00.jpg) funciona com servidores PHP na versão 5.X ou anterior, pois faz o servidor web PHP terminar o nome do arquivo após o (%00) e armazená-lo como (shell.php), enquanto ainda passa pela lista branca. O mesmo pode ser usado com aplicativos web hospedados em um servidor Windows injetando dois pontos (:) antes da extensão permitida (por exemplo, shell.aspx:.jpg), o que também deve gravar o arquivo como (shell.aspx). Da mesma forma, cada um dos outros caracteres tem um caso de uso que pode nos permitir enviar um script PHP enquanto contorna o teste de validação de tipo.

Podemos escrever um pequeno script bash que gera todas as permutações do nome do arquivo, onde os caracteres acima seriam injetados antes e depois das extensões PHP e JPG, como segue:

```bash
for char in '%20' '%0a' '%00' '%0d0a' '/' '.\\' '.' '…' ':'; do
    for ext in '.php' '.phps'; do
        echo "shell$char$ext.jpg" >> wordlist.txt
        echo "shell$ext$char.jpg" >> wordlist.txt
        echo "shell.jpg$char$ext" >> wordlist.txt
        echo "shell.jpg$ext$char" >> wordlist.txt
    done
done
```

Com esta wordlist personalizada, podemos executar uma varredura de fuzzing com o Burp Intruder, semelhante às que fizemos anteriormente. Se o back-end ou o servidor web estiver desatualizado ou tiver certas configurações incorretas, alguns dos nomes de arquivos gerados podem passar pelo teste da lista branca e executar código PHP.

**Exercício:** Tente adicionar mais extensões PHP ao script acima para gerar mais permutações de nomes de arquivo, depois faça fuzzing na funcionalidade de upload com a wordlist gerada para ver quais dos nomes de arquivo gerados podem ser enviados e quais podem executar código PHP após serem enviados.
