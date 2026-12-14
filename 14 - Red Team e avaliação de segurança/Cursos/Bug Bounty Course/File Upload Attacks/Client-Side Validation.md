---
tipo: curso
notion_id: 1c3b843c69aa81ff8534d98ce3ea9fa5
fonte_url: https://app.notion.com/p/1c3b843c69aa81ff8534d98ce3ea9fa5
titulo_original: Client-Side Validation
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
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/File Upload Attacks/File Uploads Notes/Client-Side Validation 1c3b843c69aa81ff8534d98ce3ea9fa5.md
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
# Client-Side Validation

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#File Upload Attacks|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Bypassing Filters
Página: 4

Muitas aplicações web confiam apenas no código JavaScript do front-end para validar o formato de arquivo selecionado antes de ser enviado e não o enviariam se o arquivo não estiver no formato requerido (por exemplo, não for uma imagem).

No entanto, como a validação do formato do arquivo está acontecendo no lado do cliente, podemos facilmente contorná-la interagindo diretamente com o servidor, ignorando as validações do front-end por completo. Também podemos modificar o código do front-end através das ferramentas de desenvolvedor do nosso navegador para desabilitar qualquer validação existente.

## Validação no Lado do Cliente

O exercício no final desta seção mostra uma funcionalidade básica de Imagem de Perfil, frequentemente vista em aplicações web que utilizam recursos de perfil de usuário, como aplicações web de redes sociais:

No entanto, desta vez, quando abrimos o diálogo de seleção de arquivo, não podemos ver nossos scripts PHP (ou podem estar desativados), pois o diálogo parece estar limitado apenas a formatos de imagem:

![[99 - Anexos/GDS Defence/attachments/16578bbb-b6cc-4a7a-a8ba-ed1e111c4621/Untitled.png]]

Ainda podemos selecionar a opção Todos os Arquivos para selecionar nosso script PHP, mas ao fazer isso, recebemos uma mensagem de erro dizendo (Somente imagens são permitidas!), e o botão de Upload é desativado:

![[99 - Anexos/GDS Defence/attachments/6316534b-c7ac-4525-981b-354a9bfcf49a/Untitled.png]]

Isso indica algum tipo de validação de tipo de arquivo, então não podemos simplesmente enviar uma web shell através do formulário de upload como fizemos na seção anterior. Felizmente, toda a validação parece estar acontecendo no lado do cliente, já que a página nunca é atualizada ou envia qualquer solicitação HTTP após a seleção do arquivo. Portanto, devemos ser capazes de ter controle completo sobre essas validações do lado do cliente.

Qualquer código que seja executado no lado do cliente está sob nosso controle. Enquanto o servidor web é responsável por enviar o código do front-end, a renderização e execução do código do front-end acontecem dentro do nosso navegador. Se a aplicação web não aplicar nenhuma dessas validações no back-end, devemos ser capazes de enviar qualquer tipo de arquivo.

Como mencionado anteriormente, para contornar essas proteções, podemos modificar a solicitação de upload para o servidor back-end, ou podemos manipular o código do front-end para desativar essas validações de tipo.

### Modificação da Solicitação de Back-end

Vamos começar examinando uma solicitação normal através do Burp. Quando selecionamos uma imagem, vemos que ela é refletida como nossa imagem de perfil, e quando clicamos em Upload, nossa imagem de perfil é atualizada e persiste através das atualizações. Isso indica que nossa imagem foi enviada para o servidor, que agora a está exibindo de volta para nós:

![[99 - Anexos/GDS Defence/attachments/38600928-5569-4674-ba3c-f02003732794/Untitled.png]]

Se capturarmos a solicitação de upload com o Burp, veremos a seguinte solicitação sendo enviada pela aplicação web:

![[99 - Anexos/GDS Defence/attachments/09d0b989-7c1d-403f-9d7e-2583980c396d/Untitled.png]]

A aplicação web parece estar enviando uma solicitação HTTP padrão de upload para `/upload.php`. Dessa forma, agora podemos modificar essa solicitação para atender às nossas necessidades sem ter as restrições de validação de tipo do front-end. Se o servidor back-end não validar o tipo de arquivo enviado, então teoricamente devemos ser capazes de enviar qualquer tipo de arquivo/conteúdo, e ele seria carregado no servidor.

As duas partes importantes na solicitação são `filename="HTB.png"` e o conteúdo do arquivo no final da solicitação. Se modificarmos o nome do arquivo para `shell.php` e modificarmos o conteúdo para a web shell que usamos na seção anterior, estaríamos enviando uma web shell PHP em vez de uma imagem.

Então, vamos capturar outra solicitação de upload de imagem e modificá-la conforme necessário:

![[99 - Anexos/GDS Defence/attachments/0526e669-1faf-4de2-b5e9-61157c2faee4/Untitled.png]]

*Nota*: Podemos também modificar o `Content-Type` do arquivo enviado, embora isso não deva desempenhar um papel importante neste estágio, então manteremos isso não modificado.

Como podemos ver, nossa solicitação de upload foi concluída, e recebemos "File successfully uploaded" na resposta. Portanto, agora podemos visitar nosso arquivo enviado e interagir com ele para obter execução remota de código.

### Desativando a Validação do Front-end

Outro método para contornar as validações do lado do cliente é manipulando o código do front-end. Como essas funções estão sendo completamente processadas dentro do nosso navegador web, temos controle total sobre elas. Então, podemos modificar esses scripts ou desativá-los completamente. Depois, podemos usar a funcionalidade de upload para enviar qualquer tipo de arquivo sem precisar utilizar o Burp para capturar e modificar nossas solicitações.

Para começar, podemos clicar em [CTRL+SHIFT+C] para alternar o Inspetor de Página do navegador e, em seguida, clicar na imagem de perfil, que é onde acionamos o seletor de arquivos para o formulário de upload:

![[99 - Anexos/GDS Defence/attachments/a58d46d4-78fe-4a6e-88d1-cf5b55eaa03c/Untitled.png]]

Isso destacará a seguinte entrada de arquivo HTML na linha 18:

```html
<input type="file" name="uploadFile" id="uploadFile" onchange="checkFile(this)" accept=".jpg,.jpeg,.png">
```

Aqui, vemos que a entrada de arquivo especifica `.jpg,.jpeg,.png` como os tipos de arquivos permitidos dentro do diálogo de seleção de arquivo. No entanto, podemos facilmente modificar isso e selecionar Todos os Arquivos como fizemos antes, então não é necessário alterar essa parte da página.

A parte mais interessante é `onchange="checkFile(this)"`, que parece executar um código JavaScript sempre que selecionamos um arquivo, que parece estar fazendo a validação do tipo de arquivo. Para obter os detalhes dessa função, podemos ir ao Console do navegador clicando em [CTRL+SHIFT+K] e, em seguida, podemos digitar o nome da função (checkFile) para obter seus detalhes:

```jsx
function checkFile(File) {
...SNIP...
    if (extension !== 'jpg' && extension !== 'jpeg' && extension !== 'png') {
        $('#error_message').text("Only images are allowed!");
        File.form.reset();
        $("#submit").attr("disabled", true);
    ...SNIP...
    }
}
```

A principal coisa que retiramos dessa função é onde ela verifica se a extensão do arquivo é uma imagem, e se não for, ela imprime a mensagem de erro que vimos anteriormente ("Somente imagens são permitidas!") e desativa o botão de Upload. Podemos adicionar PHP como uma das extensões permitidas ou modificar a função para remover a verificação de extensão.

Felizmente, não precisamos escrever e modificar o código JavaScript. Podemos remover essa função do código HTML, já que seu uso principal parece ser a validação do tipo de arquivo, e removê-la não deve quebrar nada.

Para fazer isso, podemos voltar ao nosso inspetor, clicar na imagem de perfil novamente, clicar duas vezes no nome da função (`checkFile`) na linha 18 e excluí-lo:

![[99 - Anexos/GDS Defence/attachments/8c981a9c-5a8b-45a7-9356-515ad8d63ce9/Untitled.png]]

*Dica*: Você também pode fazer o mesmo para remover `accept=".jpg,.jpeg,.png"`, o que deve facilitar a seleção da shell PHP no diálogo de seleção de arquivos, embora isso não seja obrigatório, como mencionado anteriormente.

Com a função `checkFile` removida da entrada de arquivo, devemos ser capazes de selecionar nossa web shell PHP através do diálogo de seleção de arquivo e carregá-la normalmente, sem validações, semelhante ao que fizemos na seção anterior.

*Nota*: A modificação que fizemos no código-fonte é temporária e não persistirá através das atualizações da página, pois estamos apenas alterando-a no lado do cliente. No entanto, nossa única necessidade é contornar a validação do lado do cliente, então isso deve ser suficiente para este propósito.

Uma vez que enviamos nossa web shell usando qualquer um dos métodos acima e atualizamos a página, podemos usar o Inspetor de Página mais uma vez com [CTRL+SHIFT+C], clicar na imagem de perfil, e devemos ver a URL da nossa web shell enviada:

```html
<img src="/profile_images/shell.php" class="profile-image" id="profile-image">
```

Se pudermos clicar no link acima, chegaremos à nossa web shell enviada, com a qual podemos interagir para executar comandos no servidor de back-end:

![[99 - Anexos/GDS Defence/attachments/9c7a9e45-edbe-4841-99bf-37bc076ac078/Untitled.png]]

*Nota*: Os passos mostrados se aplicam ao Firefox, pois outros navegadores podem ter métodos ligeiramente diferentes para aplicar alterações locais ao código-fonte, como o uso de substituições no Chrome.

4o
