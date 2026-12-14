---
tipo: curso
notion_id: 1c3b843c69aa81858ab7d77ab11e9a15
fonte_url: https://app.notion.com/p/1c3b843c69aa81858ab7d77ab11e9a15
titulo_original: Type Filters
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
ultima_edicao_origem: '2025-03-27T17:41:51.996Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/File Upload Attacks/File Uploads Notes/Type Filters 1c3b843c69aa81858ab7d77ab11e9a15.md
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
# Type Filters

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#File Upload Attacks|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Bypassing Filters
Página: 7

Até agora, lidamos apenas com filtros de tipo que consideram apenas a extensão do arquivo no nome do arquivo. No entanto, como vimos na seção anterior, ainda podemos obter controle sobre o servidor back-end mesmo com extensões de imagem (por exemplo, shell.php.jpg). Além disso, podemos utilizar algumas extensões permitidas (por exemplo, SVG) para realizar outros ataques. Tudo isso indica que testar apenas a extensão do arquivo não é suficiente para prevenir ataques de upload de arquivos.

É por isso que muitos servidores web e aplicações web modernos também testam o conteúdo do arquivo enviado para garantir que ele corresponda ao tipo especificado. Enquanto os filtros de extensão podem aceitar várias extensões, os filtros de conteúdo geralmente especificam uma única categoria (por exemplo, imagens, vídeos, documentos), e por isso eles não costumam usar listas negras ou listas brancas. Isso ocorre porque os servidores web fornecem funções para verificar o tipo de conteúdo do arquivo, e geralmente ele se enquadra em uma categoria específica.

Existem dois métodos comuns para validar o conteúdo do arquivo: Header Content-Type ou Conteúdo do Arquivo. Vamos ver como podemos identificar cada filtro e como contornar ambos.

### Content-Type

Vamos começar o exercício no final desta seção e tentar enviar um script PHP:

![[99 - Anexos/GDS Defence/attachments/8879f784-2e7e-47cc-b301-b13b7c55bd39/Untitled.png]]

Vemos que recebemos uma mensagem dizendo "Only images are allowed". A mensagem de erro persiste, e nosso arquivo falha ao ser enviado, mesmo se tentarmos alguns dos truques que aprendemos nas seções anteriores. Se mudarmos o nome do arquivo para shell.jpg.phtml ou shell.php.jpg, ou mesmo se usarmos shell.jpg com conteúdo de um web shell, nosso upload falhará. Como a extensão do arquivo não afeta a mensagem de erro, a aplicação web deve estar testando o conteúdo do arquivo para validação do tipo. Como mencionado anteriormente, isso pode ser feito no Header Content-Type ou no Conteúdo do Arquivo.

O exemplo a seguir mostra como uma aplicação web em PHP testa o header Content-Type para validar o tipo do arquivo:

```php
$type = $_FILES['uploadFile']['type'];

if (!in_array($type, array('image/jpg', 'image/jpeg', 'image/png', 'image/gif'))) {
    echo "Only images are allowed";
    die();
}
```

O código define a variável ($type) a partir do header Content-Type do arquivo enviado. Nossos navegadores definem automaticamente o header Content-Type ao selecionar um arquivo através do diálogo de seleção de arquivos, geralmente derivado da extensão do arquivo. No entanto, como nossos navegadores definem isso, essa operação é uma operação do lado do cliente, e podemos manipulá-la para alterar o tipo de arquivo percebido e potencialmente contornar o filtro de tipo.

Podemos começar fuzzing no header Content-Type com a Wordlist de Content-Type do SecLists através do Burp Intruder, para ver quais tipos são permitidos. No entanto, a mensagem nos diz que apenas imagens são permitidas, então podemos limitar nosso scan a tipos de imagem, o que reduz a wordlist para apenas 45 tipos (comparado a cerca de 700 originalmente). Podemos fazer isso da seguinte forma:

### Type Filters

```
Gabriel D@htb[/htb]$ wget https://raw.githubusercontent.com/danielmiessler/SecLists/master/Miscellaneous/web/content-type.txt
Gabriel D@htb[/htb]$ cat content-type.txt | grep 'image/' > image-content-types.txt
```

**Exercício:** Tente executar o scan acima para encontrar quais Content-Types são permitidos.

Para simplificar, vamos apenas escolher um tipo de imagem (por exemplo, image/jpg), interceptar nossa solicitação de upload e alterar o header Content-Type para ele:

![[99 - Anexos/GDS Defence/attachments/f9f57d50-b0b8-4259-914d-fdef827a387f/Untitled.png]]

Desta vez recebemos "File successfully uploaded", e se visitarmos nosso arquivo, vemos que ele foi enviado com sucesso:

![[99 - Anexos/GDS Defence/attachments/1c55d3ba-2cb6-480c-9aa0-156a34938253/Untitled.png]]

**Nota:** Uma solicitação HTTP de upload de arquivo tem dois headers Content-Type, um para o arquivo anexado (na parte inferior), e outro para a solicitação completa (na parte superior). Normalmente, precisamos modificar o header Content-Type do arquivo, mas em alguns casos a solicitação terá apenas o header Content-Type principal (por exemplo, se o conteúdo enviado for enviado como dados POST), nesse caso, precisaremos modificar o header Content-Type principal.

### MIME-Type

O segundo e mais comum tipo de validação de conteúdo de arquivo é testar o MIME-Type do arquivo enviado. Multipurpose Internet Mail Extensions (MIME) é um padrão da internet que determina o tipo de um arquivo através do seu formato geral e estrutura de bytes.

Isso é geralmente feito inspecionando os primeiros bytes do conteúdo do arquivo, que contêm a Assinatura do Arquivo ou Magic Bytes. Por exemplo, se um arquivo começar com (GIF87a ou GIF89a), isso indica que é uma imagem GIF, enquanto um arquivo que começa com texto simples geralmente é considerado um arquivo de texto. Se mudarmos os primeiros bytes de qualquer arquivo para os magic bytes GIF, seu tipo MIME seria alterado para uma imagem GIF, independentemente de seu conteúdo restante ou extensão.

**Dica:** Muitos outros tipos de imagem têm bytes não imprimíveis para suas assinaturas de arquivo, enquanto uma imagem GIF começa com bytes ASCII imprimíveis (como mostrado acima), então é o mais fácil de imitar. Além disso, como a string GIF8 é comum entre ambas as assinaturas GIF, geralmente é suficiente imitar uma imagem GIF.

Vamos pegar um exemplo básico para demonstrar isso. O comando `file` em sistemas Unix encontra o tipo de arquivo através do tipo MIME. Se criarmos um arquivo básico com texto nele, ele será considerado um arquivo de texto, como segue:

### Type Filters

```
Gabriel D@htb[/htb]$ echo "this is a text file" > text.jpg
Gabriel D@htb[/htb]$ file text.jpg
text.jpg: ASCII text
```

Como vemos, o tipo MIME do arquivo é ASCII text, mesmo que sua extensão seja .jpg. No entanto, se escrevermos GIF8 no início do arquivo, ele será considerado uma imagem GIF em vez disso, mesmo que sua extensão ainda seja .jpg:

### Type Filters

```
Gabriel D@htb[/htb]$ echo "GIF8" > text.jpg
Gabriel D@htb[/htb]$ file text.jpg
text.jpg: GIF image data
```

Os servidores web também podem utilizar esse padrão para determinar tipos de arquivos, o que geralmente é mais preciso do que testar a extensão do arquivo. O exemplo a seguir mostra como uma aplicação web em PHP pode testar o tipo MIME de um arquivo enviado:

```php
$type = mime_content_type($_FILES['uploadFile']['tmp_name']);

if (!in_array($type, array('image/jpg', 'image/jpeg', 'image/png', 'image/gif'))) {
    echo "Only images are allowed";
    die();
}
```

Como podemos ver, os tipos MIME são semelhantes aos encontrados nos headers Content-Type, mas sua origem é diferente, pois o PHP usa a função `mime_content_type()` para obter o tipo MIME de um arquivo. Vamos tentar repetir nosso último ataque, mas agora com um exercício que testa tanto o header Content-Type quanto o tipo MIME:

![[99 - Anexos/GDS Defence/attachments/68f4e19f-d1b6-478d-bd72-e99954ed3e76/Untitled.png]]

Uma vez que encaminhamos nossa solicitação, notamos que recebemos a mensagem de erro "Only images are allowed". Agora, vamos tentar adicionar GIF8 antes do nosso código PHP para tentar imitar uma imagem GIF enquanto mantemos nossa extensão de arquivo como .php, para que ele execute código PHP independentemente:

![[99 - Anexos/GDS Defence/attachments/33d75812-8e6a-400b-982e-24a9f7ce1ac4/Untitled.png]]

Desta vez recebemos "File successfully uploaded", e nosso arquivo é enviado com sucesso para o servidor:

![[99 - Anexos/GDS Defence/attachments/8733d07e-d810-435f-93e3-9ead76bb9650/Untitled.png]]

Agora podemos visitar nosso arquivo enviado, e veremos que podemos executar comandos do sistema com sucesso:

![[99 - Anexos/GDS Defence/attachments/464b6ce5-146a-4b04-9126-a4421ecfc329/Untitled.png]]

**Nota:** Vemos que a saída do comando começa com GIF8, pois esta foi a primeira linha no nosso script PHP para imitar os magic bytes GIF, e agora está sendo exibida como texto simples antes de nosso código PHP ser executado.

Podemos usar uma combinação dos dois métodos discutidos nesta seção, o que pode nos ajudar a contornar alguns filtros de conteúdo mais robustos. Por exemplo, podemos tentar usar um tipo MIME permitido com um Content-Type não permitido, um tipo MIME/Content-Type permitido com uma extensão não permitida, ou um tipo MIME/Content-Type não permitido com uma extensão permitida, e assim por diante. Da mesma forma, podemos tentar outras combinações e permutações para tentar confundir o servidor web, e dependendo do nível de segurança do código, podemos ser capazes de contornar vários filtros.
