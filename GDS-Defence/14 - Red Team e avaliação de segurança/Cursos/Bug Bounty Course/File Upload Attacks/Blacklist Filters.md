---
tipo: curso
notion_id: 1c3b843c69aa81a5a900daa3fca805f8
fonte_url: https://app.notion.com/p/1c3b843c69aa81a5a900daa3fca805f8
titulo_original: Blacklist Filters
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/File Upload Attacks/File Uploads Notes/Blacklist Filters 1c3b843c69aa81a5a900daa3fca805f8.md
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
# Blacklist Filters

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#File Upload Attacks|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Bypassing Filters
Página: 5

Na seção anterior, vimos um exemplo de uma aplicação web que aplicava controles de validação de tipo apenas no front-end (ou seja, no lado do cliente), o que tornou trivial contornar esses controles. É por isso que sempre se recomenda implementar todos os controles de segurança no servidor back-end, onde os atacantes não podem manipulá-los diretamente.

Ainda assim, se os controles de validação de tipo no servidor back-end não forem codificados de maneira segura, um atacante pode utilizar várias técnicas para contorná-los e conseguir fazer upload de arquivos PHP.

O exercício que encontramos nesta seção é semelhante ao que vimos na seção anterior, mas ele possui uma lista negra de extensões proibidas para impedir o upload de scripts web. Veremos por que usar uma lista negra de extensões comuns pode não ser suficiente para impedir uploads arbitrários de arquivos e discutiremos vários métodos para contorná-la.

## Lista Negra de Extensões

Vamos começar tentando um dos métodos de bypass do lado do cliente que aprendemos na seção anterior para fazer upload de um script PHP no servidor back-end. Vamos interceptar uma solicitação de upload de imagem com o Burp, substituir o conteúdo do arquivo e o nome do arquivo pelo nosso script PHP e encaminhar a solicitação:

![[99 - Anexos/GDS Defence/attachments/cf2d88b7-2f6c-42fe-bdd3-58333d623f56/Untitled.png]]

Como podemos ver, nosso ataque não teve sucesso desta vez, pois recebemos a mensagem "Extensão não permitida". Isso indica que a aplicação web pode ter algum tipo de validação de tipo de arquivo no back-end, além das validações do front-end.

Geralmente, existem duas formas comuns de validar uma extensão de arquivo no back-end:

- Testar contra uma lista negra de tipos
- Testar contra uma lista branca de tipos

Além disso, a validação pode também verificar o tipo de arquivo ou o conteúdo do arquivo para correspondência de tipo. A forma mais fraca de validação entre estas é testar a extensão do arquivo contra uma lista negra de extensões para determinar se a solicitação de upload deve ser bloqueada. Por exemplo, o seguinte trecho de código verifica se a extensão do arquivo enviado é PHP e cancela a solicitação se for:

```php
phpCopy code
$fileName = basename($_FILES["uploadFile"]["name"]);
$extension = pathinfo($fileName, PATHINFO_EXTENSION);
$blacklist = array('php', 'php7', 'phps');

if (in_array($extension, $blacklist)) {
    echo "File type not allowed";
    die();
}

```

O código está obtendo a extensão do arquivo ($extension) a partir do nome do arquivo enviado ($fileName) e comparando-a com uma lista de extensões na lista negra ($blacklist). No entanto, esse método de validação tem uma falha importante. Ele não é abrangente, pois muitas outras extensões não estão incluídas nesta lista, que ainda podem ser usadas para executar código PHP no servidor back-end se forem enviadas.

Dica: A comparação acima também é sensível a maiúsculas e minúsculas e está considerando apenas extensões em minúsculas. Em servidores Windows, os nomes de arquivos não diferenciam maiúsculas de minúsculas, então podemos tentar enviar um arquivo PHP com maiúsculas e minúsculas misturadas (por exemplo, pHp), que pode contornar a lista negra e ainda assim ser executado como um script PHP.

Portanto, vamos tentar explorar essa fraqueza para contornar a lista negra e fazer upload de um arquivo PHP.

### Fuzzing de Extensões

Como a aplicação web parece estar testando a extensão do arquivo, nosso primeiro passo é realizar um fuzzing na funcionalidade de upload com uma lista de extensões potenciais e ver quais delas retornam a mensagem de erro anterior. Quaisquer solicitações de upload que não retornarem uma mensagem de erro, retornarem uma mensagem diferente ou tiverem sucesso em enviar o arquivo podem indicar uma extensão de arquivo permitida.

Existem muitas listas de extensões que podemos utilizar em nossa varredura de fuzzing. O PayloadsAllTheThings fornece listas de extensões para aplicações web PHP e .NET. Também podemos usar a lista de extensões comuns do SecLists.

Podemos usar qualquer uma das listas acima para nossa varredura de fuzzing. Como estamos testando uma aplicação PHP, vamos baixar e usar a lista de PHP acima. Em seguida, no Burp History, podemos localizar nossa última solicitação para `/upload.php`, clicar com o botão direito nela e selecionar "Send to Intruder". Na guia Positions, podemos limpar qualquer posição automaticamente definida, e então selecionar a extensão `.php` em `filename="HTB.php"` e clicar no botão Add para adicioná-la como uma posição de fuzzing:

![[99 - Anexos/GDS Defence/attachments/8c50630f-b3ee-4c5e-be1f-c1ba779c592b/Untitled.png]]

Vamos manter o conteúdo do arquivo para este ataque, pois estamos apenas interessados em fuzzing de extensões de arquivos. Finalmente, podemos carregar a lista de extensões PHP acima na guia Payloads em Payload Options. Também desmarcaremos a opção de URL Encoding para evitar codificar o ponto (.) antes da extensão do arquivo. Uma vez feito isso, podemos clicar em "Start Attack" para iniciar o fuzzing para extensões de arquivos que não estão na lista negra:

![[99 - Anexos/GDS Defence/attachments/845f470e-b9fc-460b-b4c5-3a1c6e73d145/Untitled.png]]

Podemos ordenar os resultados por comprimento, e veremos que todas as solicitações com o Content-Length (193) passaram na validação de extensão, pois todas responderam com "File successfully uploaded". Em contraste, o restante respondeu com uma mensagem de erro dizendo "Extension not allowed".

### Extensões Não Listadas na Lista Negra

Agora, podemos tentar fazer upload de um arquivo usando qualquer uma das extensões permitidas acima, e algumas delas podem permitir que executemos código PHP. Nem todas as extensões funcionarão com todas as configurações de servidor web, então podemos precisar tentar várias extensões para encontrar uma que execute o código PHP com sucesso.

Vamos usar a extensão `.phtml`, que servidores web PHP frequentemente permitem para direitos de execução de código. Podemos clicar com o botão direito na solicitação dela nos resultados do Intruder e selecionar "Send to Repeater". Agora, tudo o que precisamos fazer é repetir o que fizemos nas duas seções anteriores, alterando o nome do arquivo para usar a extensão `.phtml` e alterando o conteúdo para o de uma web shell PHP:

![[99 - Anexos/GDS Defence/attachments/91f0070f-a345-41ac-8804-7a174526c2fd/Untitled.png]]

Como podemos ver, nosso arquivo parece ter sido enviado com sucesso. O passo final é visitar nosso arquivo enviado, que deve estar no diretório de upload de imagens (profile_images), como vimos na seção anterior. Em seguida, podemos testar a execução de um comando, o que deve confirmar que contornamos com sucesso a lista negra e enviamos nossa web shell:

![[99 - Anexos/GDS Defence/attachments/7a060bd4-aeef-432f-a9a7-9b500089566b/Untitled.png]]
