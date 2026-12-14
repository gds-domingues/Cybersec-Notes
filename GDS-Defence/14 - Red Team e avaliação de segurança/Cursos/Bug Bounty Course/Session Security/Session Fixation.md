---
tipo: curso
notion_id: 1c3b843c69aa816a8ad2f2ee4844eb9d
fonte_url: https://app.notion.com/p/1c3b843c69aa816a8ad2f2ee4844eb9d
titulo_original: Session Fixation
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Session Security
- Session Security Notes
tags_originais:
- Session Attacks
ultima_edicao_origem: '2025-03-27T17:41:19.186Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Session Security/Session Security Notes/Session Fixation 1c3b843c69aa816a8ad2f2ee4844eb9d.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
papel_estudo: aula
curso: Bug Bounty Course
modulo: Session Security
---
# Session Fixation

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Session Security|Bug Bounty Course]]

Tags: Session Attacks
Página: 3

### Fixação de Sessão

A fixação de sessão ocorre quando um atacante consegue fixar um identificador de sessão (válido). Como você pode imaginar, o atacante então terá que enganar a vítima para que ela faça login na aplicação usando o identificador de sessão mencionado. Se a vítima fizer isso, o atacante pode prosseguir com um ataque de sequestro de sessão, uma vez que o identificador de sessão já é conhecido.

Esse tipo de falha geralmente ocorre quando identificadores de sessão (como cookies) são aceitos a partir de Strings de Consultas de URL ou Dados POST.

Os ataques de fixação de sessão são normalmente realizados em três etapas:

### Etapa 1: O Atacante Obtém um Identificador de Sessão Válido

Autenticar-se em uma aplicação não é sempre um requisito para obter um identificador de sessão válido, e um grande número de aplicações atribui identificadores de sessão válidos para qualquer pessoa que navegue por elas. Isso também significa que um atacante pode ser atribuído um identificador de sessão válido sem precisar se autenticar.

**Nota:** Um atacante também pode obter um identificador de sessão válido criando uma conta na aplicação alvo (se essa for uma possibilidade).

### Etapa 2: O Atacante Consegue Fixar um Identificador de Sessão Válido

O comportamento acima é esperado, mas pode se transformar em uma vulnerabilidade de fixação de sessão se:

- O identificador de sessão atribuído antes do login permanecer o mesmo após o login e
- Identificadores de sessão (como cookies) estiverem sendo aceitos a partir de Strings de Consultas de URL ou Dados POST e propagados para a aplicação

Por exemplo, se um parâmetro relacionado à sessão estiver incluído na URL (e não no cabeçalho do cookie) e qualquer valor especificado eventualmente se tornar um identificador de sessão, então o atacante pode fixar uma sessão.

### Etapa 3: O Atacante Engana a Vítima para Estabelecer uma Sessão Usando o Identificador de Sessão Mencionado

Tudo o que o atacante precisa fazer é criar uma URL e atrair a vítima para visitá-la. Se a vítima fizer isso, a aplicação web então atribuirá esse identificador de sessão à vítima.

O atacante pode então prosseguir para um ataque de sequestro de sessão, uma vez que o identificador de sessão já é conhecido.

### Exemplo de Fixação de Sessão

Siga para o final desta seção e clique em "Clique aqui para criar o sistema alvo!" ou no ícone "Reset Target". Use o Pwnbox fornecido ou uma VM local com a chave VPN fornecida para acessar a aplicação alvo e seguir os passos. Não se esqueça de configurar o vhost especificado (`oredirect.htb.net`) para acessar a aplicação.

**Parte 1: Identificação da Fixação de Sessão**

1. Navegue para `http://oredirect.htb.net`. Você encontrará uma URL no formato abaixo:
    
    ```bash
    http://oredirect.htb.net/?redirect_uri=/complete.html&token=<VALOR ALEATÓRIO DO TOKEN>
    ```
    
2. Usando as Ferramentas de Desenvolvedor Web (Shift+Ctrl+I no Firefox), observe que a aplicação usa um cookie de sessão chamado `PHPSESSID` e que o valor do cookie é o mesmo que o valor do parâmetro `token` na URL.

![[99 - Anexos/GDS Defence/attachments/56f7197f-59f0-4c49-9944-cec81bc6f53f/Untitled.png]]

Se qualquer valor ou um identificador de sessão válido especificado no parâmetro `token` na URL for propagado para o valor do cookie `PHPSESSID`, provavelmente estamos lidando com uma vulnerabilidade de fixação de sessão.

**Parte 2: Tentativa de Exploração da Fixação de Sessão**

1. Abra uma Nova Janela Privada e navegue para `http://oredirect.htb.net/?redirect_uri=/complete.html&token=IControlThisCookie`.
2. Usando as Ferramentas de Desenvolvedor Web (Shift+Ctrl+I no Firefox), observe que o valor do cookie `PHPSESSID` é `IControlThisCookie`.

![[99 - Anexos/GDS Defence/attachments/0b3113e0-d125-4d29-8b0b-1589694c5d63/Untitled.png]]

Estamos lidando com uma vulnerabilidade de Fixação de Sessão. Um atacante poderia enviar uma URL semelhante à acima para uma vítima. Se a vítima fizer login na aplicação, o atacante poderia facilmente sequestrar a sessão dela, uma vez que o identificador de sessão já é conhecido (o atacante o fixou).

**Nota:** Outra maneira de identificar isso é colocando cegamente o nome e o valor do identificador de sessão na URL e, em seguida, atualizando.

Por exemplo, suponha que estamos analisando `http://insecure.exampleapp.com/login` para bugs de fixação de sessão, e o identificador de sessão em uso é um cookie chamado `PHPSESSID`. Para testar a fixação de sessão, poderíamos tentar o seguinte: `http://insecure.exampleapp.com/login?PHPSESSID=AttackerSpecifiedCookieValue` e ver se o valor especificado do cookie é propagado para a aplicação (como fizemos no exercício de laboratório desta seção).

Abaixo está o código vulnerável do exercício de laboratório desta seção:

```php
<?php
    if (!isset($_GET["token"])) {
        session_start();
        header("Location: /?redirect_uri=/complete.html&token=" . session_id());
    } else {
        setcookie("PHPSESSID", $_GET["token"]);
    }
?>
```

Vamos detalhar o código acima:

- **`if (!isset($_GET["token"])) { session_start();`**
    
    O código acima pode ser traduzido da seguinte forma: Se o parâmetro `token` não estiver definido, inicie uma sessão (gere e forneça um identificador de sessão válido).
    
- **`header("Location: /?redirect_uri=/complete.html&token=" . session_id());`**
    
    O código acima pode ser traduzido da seguinte forma: Redirecione o usuário para `/?redirect_uri=/complete.html&token=` e depois chame a função `session_id()` para adicionar o `session_id` ao valor do token.
    
- **`} else { setcookie("PHPSESSID", $_GET["token"]);`**
    
    O código acima pode ser traduzido da seguinte forma: Se o parâmetro `token` já estiver definido (declaração `else`), defina `PHPSESSID` para o valor do parâmetro `token`. Qualquer URL no formato `http://oredirect.htb.net/?redirect_uri=/complete.html&token=AttackerSpecifiedCookieValue` atualizará o valor de `PHPSESSID` com o valor do parâmetro `token`.
    

Agora que cobrimos o sequestro e a fixação de sessão, vamos explorar algumas maneiras através das quais um caçador de bugs ou um tester de penetração pode obter identificadores de sessão válidos que podem ser usados para sequestrar a sessão de um usuário.
