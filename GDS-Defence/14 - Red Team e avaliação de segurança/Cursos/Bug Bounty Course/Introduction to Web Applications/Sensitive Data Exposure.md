---
tipo: curso
notion_id: 1c3b843c69aa81a0ba29d59696e43222
fonte_url: https://app.notion.com/p/1c3b843c69aa81a0ba29d59696e43222
titulo_original: ' Sensitive Data Exposure'
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Introduction to Web Applications
- Intro Web Application Notes
tags_originais:
- Front End Vulnerabillities
ultima_edicao_origem: '2025-03-27T17:42:17.389Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Introduction to Web Applications/Intro Web Application Notes/Sensitive Data Exposure 1c3b843c69aa81a0ba29d59696e43222.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Cotejar a unidade com a fonte e revisar a atualidade das orientações técnicas sobre vulnerabilidades, exposição e atualização de sistemas.
areas_de_origem:
- 12 - Gestão de vulnerabilidades e exposição
papel_estudo: aula
curso: Bug Bounty Course
modulo: Introduction to Web Applications
areas_relacionadas:
- area/gestao-de-vulnerabilidades-e-exposicao
---
# Sensitive Data Exposure

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Introduction to Web Applications|Bug Bounty Course]]  ·  [[12 - Gestão de vulnerabilidades e exposição/Mapa - Gestão de vulnerabilidades e exposição|Gestão de vulnerabilidades e exposição]]

Tags: Front End Vulnerabillities
Página: 7

Todos os componentes de front-end que abordamos são interagidos no lado do cliente. Portanto, se forem atacados, não representam uma ameaça direta ao núcleo do backend da aplicação web e geralmente não causarão danos permanentes. No entanto, como esses componentes são executados no lado do cliente, colocam o usuário final em perigo de serem atacados e explorados se tiverem alguma vulnerabilidade. Se uma vulnerabilidade de front-end for aproveitada para atacar usuários administrativos, isso poderá resultar em acesso não autorizado, acesso a dados sensíveis, interrupção do serviço e muito mais.

Embora a maioria dos testes de penetração de aplicativos da web se concentre nos componentes do backend e em sua funcionalidade, também é importante testar os componentes de front-end em busca de vulnerabilidades potenciais, pois esses tipos de vulnerabilidades às vezes podem ser utilizados para obter acesso a funcionalidades sensíveis (ou seja, um painel de administração), o que pode levar à comprometimento do servidor inteiro.

A Exposição de Dados Sensíveis refere-se à disponibilidade de dados sensíveis em texto claro para o usuário final. Isso geralmente é encontrado no código-fonte da página da web ou na origem da página nos aplicativos da web. Este é o código-fonte HTML do aplicativo, não deve ser confundido com o código do backend que geralmente só é acessível no próprio servidor. Podemos visualizar a origem de qualquer página da web em nosso navegador clicando com o botão direito em qualquer lugar da página e selecionando "Exibir origem da página" no menu de contexto. Às vezes, um desenvolvedor pode desativar o clique com o botão direito em um aplicativo da web, mas isso não nos impede de visualizar a origem da página, pois podemos simplesmente pressionar ctrl + u ou visualizar a origem da página por meio de um proxy da web como o Burp Suite. Vamos dar uma olhada na origem da página do google.com. Clique com o botão direito e escolha "Exibir origem da página", e uma nova aba será aberta em nosso navegador com o URL view-source:[https://www.google.com/](https://www.google.com/). Aqui podemos ver o HTML, JavaScript e links externos. Tire um momento para navegar um pouco na origem da página.

![[99 - Anexos/GDS Defence/attachments/f7ad720e-31c1-4b15-a47f-2234da66300a/Untitled.png]]

```html
view-source:https://www.google.com/
```

Às vezes, podemos encontrar credenciais de login, hashes ou outros dados sensíveis ocultos nos comentários do código-fonte de uma página da web ou dentro do código JavaScript externo sendo importado. Outras informações sensíveis podem incluir links ou diretórios expostos ou até mesmo informações de usuário expostas, todos os quais podem ser potencialmente aproveitados para ampliar nosso acesso dentro do aplicativo da web ou até mesmo da infraestrutura de suporte do aplicativo da web (servidor web, servidor de banco de dados, etc.).

Por esse motivo, uma das primeiras coisas que devemos fazer ao avaliar um aplicativo da web é revisar seu código-fonte da página para ver se podemos identificar qualquer "fruto fácil", como credenciais expostas ou links ocultos.

Exemplo
À primeira vista, este formulário de login não parece nada fora do comum:

![[99 - Anexos/GDS Defence/attachments/baf2399c-e277-4024-9c23-b9dd2045007c/Untitled.png]]

Vamos dar uma olhada na origem da página:

```html
<form action="action_page.php" method="post">

    <div class="container">
        <label for="uname"><b>Nome de Usuário</b></label>
        <input type="text" required>

        <label for="psw"><b>Senha</b></label>
        <input type="password" required>

        <!-- TODO: remover credenciais de teste test:test -->

        <button type="submit">Login</button>
    </div>
</form>

</html>
```

Vemos que os desenvolvedores adicionaram alguns comentários que esqueceram de remover, que contêm credenciais de teste:

```html
<!-- TODO: remover credenciais de teste test:test -->
```

O comentário parece ser um lembrete para os desenvolvedores removerem as credenciais de teste. Dado que o comentário ainda não foi removido, essas credenciais podem ainda ser válidas.

Embora não seja muito comum encontrar credenciais de login em comentários de desenvolvedores, ainda podemos encontrar vários pedaços de informações sensíveis e valiosas ao examinar o código-fonte, como páginas ou diretórios de teste, parâmetros de depuração ou funcionalidades ocultas. Existem várias ferramentas automatizadas que podemos usar para escanear e analisar o código-fonte da página disponível para identificar possíveis caminhos ou diretórios e outras informações sensíveis.

Aproveitar esses tipos de informações pode nos dar um acesso mais amplo ao aplicativo da web, o que pode nos ajudar a atacar os componentes do backend para obter controle sobre o servidor.

Prevenção
Idealmente, o código-fonte do front-end deve conter apenas o código necessário para executar todas as funções do aplicativo da web, sem nenhum código ou comentário extra que não seja necessário para o funcionamento adequado do aplicativo da web. É sempre importante revisar o código que será visível para os usuários finais por meio da origem da página ou executá-lo por meio de ferramentas para verificar informações expostas.

Também é importante classificar os tipos de dados dentro do código-fonte e aplicar controles sobre o que pode ou não pode ser exposto no lado do cliente. Os desenvolvedores também devem revisar o código do lado do cliente para garantir que não haja comentários desnecessários ou links ocultos deixados para trás. Além disso, os desenvolvedores de front-end podem querer usar compactação ou ofuscação de código JavaScript para reduzir as chances de expor dados sensíveis por meio do código JavaScript. Essas técnicas podem impedir que ferramentas automatizadas localizem esses tipos de dados.
