---
tipo: curso
notion_id: 1c3b843c69aa81ca8c47d8f4335ff4dc
fonte_url: https://app.notion.com/p/1c3b843c69aa81ca8c47d8f4335ff4dc
titulo_original: Defacing
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Cross-Site Scripting (XSS)
- XSS Notes
tags_originais:
- XSS Attacks
ultima_edicao_origem: '2025-03-27T17:42:03.385Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/seguranca-web
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Cross-Site Scripting (XSS)/XSS Notes/Defacing 1c3b843c69aa81ca8c47d8f4335ff4dc.md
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
modulo: Cross-Site Scripting (XSS)
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Defacing

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Cross-Site Scripting (XSS)|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: XSS Attacks
Página: 6

**Agora que entendemos os diferentes tipos de XSS e os vários métodos de descobrir vulnerabilidades XSS em páginas web, podemos começar a aprender como explorar essas vulnerabilidades XSS. Como mencionado anteriormente, o dano e o escopo de um ataque XSS dependem do tipo de XSS, sendo o XSS armazenado o mais crítico, enquanto o baseado em DOM é menos crítico.**

Um dos ataques mais comuns utilizados com vulnerabilidades XSS armazenadas é o ataque de desfiguração de sites. Desfigurar um site significa alterar sua aparência para qualquer pessoa que visite o site. É muito comum que grupos de hackers desfigurem um site para afirmar que o invadiram com sucesso, como quando hackers desfiguraram o Serviço Nacional de Saúde do Reino Unido (NHS) em 2018. Esses ataques podem ter grande repercussão na mídia e podem afetar significativamente os investimentos e os preços das ações de uma empresa, especialmente para bancos e empresas de tecnologia.

Embora muitas outras vulnerabilidades possam ser utilizadas para alcançar o mesmo objetivo, as vulnerabilidades XSS armazenadas estão entre as mais usadas para isso.

### **Elementos de Desfiguração**

Podemos utilizar código JavaScript injetado (através de XSS) para fazer uma página web parecer da maneira que quisermos. No entanto, desfigurar um site geralmente é usado para enviar uma mensagem simples (ou seja, nós o invadimos com sucesso), então dar uma aparência bonita à página desfigurada não é realmente o objetivo principal.

Três elementos HTML são geralmente utilizados para alterar a aparência principal de uma página web:

- Cor de fundo: `document.body.style.background`
- Imagem de fundo: `document.body.background`
- Título da página: `document.title`
- Texto da página: `DOM.innerHTML`

Podemos utilizar dois ou três desses elementos para escrever uma mensagem básica na página web e até remover o elemento vulnerável, de forma que seja mais difícil redefinir rapidamente a página, como veremos a seguir.

### **Alterando o Fundo**

Vamos voltar ao nosso exercício de XSS Armazenado e usá-lo como base para nosso ataque. Você pode voltar à seção de XSS Armazenado para iniciar o servidor e seguir os próximos passos.

Para alterar o fundo de uma página web, podemos escolher uma certa cor ou usar uma imagem. Usaremos uma cor como fundo, pois a maioria dos ataques de desfiguração usa uma cor escura para o fundo. Para fazer isso, podemos usar o seguinte payload:

```html
<script>document.body.style.background = "#141d2b"</script>
```

Dica: Aqui, definimos a cor de fundo para a cor padrão do fundo do Hack The Box. Podemos usar qualquer outro valor hexadecimal ou usar uma cor nomeada como "black".

Uma vez que adicionarmos nosso payload à lista de tarefas, veremos que a cor de fundo mudou:

![[99 - Anexos/GDS Defence/attachments/4de1b158-323b-4730-aeed-59f16e7f0d1c/Untitled.png]]

Isso será persistente através de atualizações da página e aparecerá para qualquer pessoa que visite a página, pois estamos utilizando uma vulnerabilidade XSS armazenada.

Outra opção seria definir uma imagem como fundo usando o seguinte payload:

```html
<script>document.body.background = "https://www.hackthebox.eu/images/logo-htb.svg"</script>
```

Tente usar o payload acima para ver como o resultado final pode parecer.

### **Alterando o Título da Página**

Podemos alterar o título da página de 2Do para qualquer título de nossa escolha, usando a função JavaScript `document.title`:

```html
<script>document.title = 'HackTheBox Academy'</script>
```

Podemos ver na janela/aba da página que nosso novo título substituiu o anterior:

![[99 - Anexos/GDS Defence/attachments/98760627-d41b-46db-8309-52d91b2bb42e/Untitled.png]]

### **Alterando o Texto da Página**

Quando queremos alterar o texto exibido na página web, podemos utilizar várias funções JavaScript para isso. Por exemplo, podemos alterar o texto de um elemento HTML/DOM específico usando a função `innerHTML`:

```jsx
document.getElementById("todo").innerHTML = "Novo Texto"
```

Também podemos utilizar funções jQuery para alcançar o mesmo objetivo de forma mais eficiente ou para alterar o texto de múltiplos elementos em uma linha (para isso, a biblioteca jQuery deve ter sido importada no código-fonte da página):

```jsx
$("#todo").html('Novo Texto');
```

Isso nos dá várias opções para personalizar o texto na página web e fazer pequenos ajustes para atender às nossas necessidades. No entanto, como os grupos de hackers geralmente deixam uma mensagem simples na página web e não deixam mais nada, alteraremos todo o código HTML do corpo principal usando `innerHTML`, como segue:

```jsx
document.getElementsByTagName('body')[0].innerHTML = "Novo Texto"
```

Como podemos ver, podemos especificar o elemento body com `document.getElementsByTagName('body')`, e ao especificar [0], estamos selecionando o primeiro elemento body, o que deve alterar todo o texto da página web. Também podemos usar jQuery para alcançar o mesmo objetivo. No entanto, antes de enviar nosso payload e fazer uma alteração permanente, devemos preparar nosso código HTML separadamente e depois usar `innerHTML` para definir nosso código HTML no código-fonte da página.

Para nosso exercício, vamos usar o código HTML da página principal do Hack The Box Academy:

```html
<center>
    <h1 style="color: white">Treinamento em Segurança Cibernética</h1>
    <p style="color: white">por
        <img src="https://academy.hackthebox.com/images/logo-htb.svg" height="25px" alt="HTB Academy">
    </p>
</center>
```

Dica: Seria prudente tentar executar nosso código HTML localmente para ver como ele fica e garantir que ele funcione como esperado, antes de comprometê-lo em nosso payload final.

Minificaremos o código HTML em uma única linha e o adicionaremos ao nosso payload XSS anterior. O payload final deve ser o seguinte:

```html
<script>document.getElementsByTagName('body')[0].innerHTML = '<center><h1 style="color: white">Treinamento em Segurança Cibernética</h1><p style="color: white">por <img src="https://academy.hackthebox.com/images/logo-htb.svg" height="25px" alt="HTB Academy"> </p></center>'</script>
```

Uma vez que adicionarmos nosso payload à lista de tarefas vulnerável, veremos que nosso código HTML agora faz parte permanente do código-fonte da página e mostra nossa mensagem para qualquer pessoa que visite a página:

![[99 - Anexos/GDS Defence/attachments/d8385846-a6d0-4b13-9fe4-fb6f93c1e392/Untitled.png]]

Usando três payloads XSS, conseguimos desfigurar com sucesso nossa página web alvo. Se olharmos o código-fonte da página, veremos que o código-fonte original ainda existe e nossos payloads injetados aparecem no final:

```html
<div></div><ul class="list-unstyled" id="todo"><ul>
<script>document.body.style.background = "#141d2b"</script>
</ul><ul><script>document.title = 'HackTheBox Academy'</script>
</ul><ul><script>document.getElementsByTagName('body')[0].innerHTML = '...SNIP...'</script>
</ul></ul>
```

Isso ocorre porque nosso código JavaScript injetado altera a aparência da página quando é executado, o que, neste caso, está no final do código-fonte. Se nossa injeção estivesse em um elemento no meio do código-fonte, outros scripts ou elementos poderiam ser adicionados após ela, então teríamos que contabilizá-los para obter a aparência final que precisamos.

No entanto, para os usuários comuns, a página parece desfigurada e mostra nossa nova aparência.
