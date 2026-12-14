---
tipo: curso
notion_id: 1c3b843c69aa8147a10de69d2b90d737
fonte_url: https://app.notion.com/p/1c3b843c69aa8147a10de69d2b90d737
titulo_original: IDOR in Insecure APIs
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Web Attacks
- Web Attacks Notes
tags_originais:
- Insecure Direct Object References (IDOR)
ultima_edicao_origem: '2025-03-27T17:41:10.474Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/seguranca-web
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Web Attacks/Web Attacks Notes/IDOR in Insecure APIs 1c3b843c69aa8147a10de69d2b90d737.md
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
modulo: Web Attacks
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# IDOR in Insecure APIs

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Web Attacks|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Insecure Direct Object References (IDOR)
Página: 10

### Explorando Vulnerabilidades IDOR em APIs e Funções Inseguras

Até agora, usamos vulnerabilidades IDOR para acessar arquivos e recursos fora do nosso acesso de usuário. No entanto, vulnerabilidades IDOR também podem existir em chamadas de funções e APIs, e explorá-las permitiria realizar várias ações como outros usuários.

Enquanto as **Vulnerabilidades de Divulgação de Informação IDOR** nos permitem ler vários tipos de recursos, as **Chamadas de Função Inseguras IDOR** nos permitem chamar APIs ou executar funções como outro usuário. Essas funções e APIs podem ser usadas para alterar informações privadas de outro usuário, redefinir a senha de outro usuário ou até mesmo comprar itens usando as informações de pagamento de outro usuário. Em muitos casos, podemos obter certas informações por meio de uma vulnerabilidade IDOR de divulgação de informações e então usar essas informações com vulnerabilidades de chamada de função insegura IDOR, como veremos mais adiante no módulo.

### Identificando APIs Inseguras

Voltando ao nosso aplicativo de gerenciamento de funcionários, podemos começar testando a página de Editar Perfil para vulnerabilidades IDOR:

![[99 - Anexos/GDS Defence/attachments/459852a9-6a6a-41c4-a03d-7ac426c019df/Untitled.png]]

Quando clicamos no botão Editar Perfil, somos levados a uma página para editar as informações do nosso perfil de usuário, como Nome Completo, Email e Sobre Mim, o que é uma funcionalidade comum em muitas aplicações web:

![[99 - Anexos/GDS Defence/attachments/8ee42db7-0254-4799-b5c6-31ae50738650/Untitled.png]]

Podemos alterar qualquer um dos detalhes em nosso perfil e clicar em Atualizar perfil, e veremos que eles são atualizados e persistem através das atualizações, o que significa que são atualizados em algum banco de dados. Vamos interceptar a requisição de Atualização no Burp e analisá-la:

![[99 - Anexos/GDS Defence/attachments/dbffcbd4-4cba-4865-a894-425b686c1d8f/Untitled.png]]

### Requisição de Atualização

Vemos que a página está enviando uma requisição PUT para o endpoint `/profile/api.php/profile/1`. Requisições PUT são geralmente usadas em APIs para atualizar detalhes de itens, enquanto POST é usado para criar novos itens, DELETE para deletar itens e GET para recuperar detalhes de itens. Então, uma requisição PUT para a função Atualizar Perfil é esperada. O interessante são os parâmetros JSON que ela está enviando:

```json
{
    "uid": 1,
    "uuid": "40f5888b67c748df7efba008e7c2f9d2",
    "role": "employee",
    "full_name": "Amy Lindon",
    "email": "a_lindon@employees.htb",
    "about": "A Release is like a boat. 80% of the holes plugged is not good enough."
}
```

Vemos que a requisição PUT inclui alguns parâmetros ocultos, como `uid`, `uuid`, e o mais interessante, `role`, que está definido como `employee`. A aplicação web também parece estar definindo os privilégios de acesso do usuário (por exemplo, `role`) no lado do cliente, na forma do cookie `role=employee`, que parece refletir o papel especificado para o nosso usuário. Este é um problema de segurança comum. Os privilégios de controle de acesso são enviados como parte da requisição HTTP do cliente, seja como um cookie ou como parte da requisição JSON, deixando-os sob o controle do cliente, o que pode ser manipulado para obter mais privilégios.

Então, a menos que a aplicação web tenha um sistema robusto de controle de acesso no back-end, devemos ser capazes de definir um papel arbitrário para nosso usuário, o que pode nos conceder mais privilégios. No entanto, como saber quais outros papéis existem?

### Explorando APIs Inseguras

Sabemos que podemos alterar os parâmetros `full_name`, `email` e `about`, pois são os que estão sob nosso controle no formulário HTML na página `/profile`. Então, vamos tentar manipular os outros parâmetros.

Há algumas coisas que poderíamos tentar neste caso:

1. **Alterar nosso `uid` para o `uid` de outro usuário**, de forma que possamos assumir suas contas.
2. **Alterar os detalhes de outro usuário**, o que pode nos permitir realizar vários ataques web.
3. **Criar novos usuários com detalhes arbitrários**, ou deletar usuários existentes.
4. **Alterar nosso papel para um papel mais privilegiado** (por exemplo, `admin`) para poder realizar mais ações.

Vamos começar alterando nosso `uid` para o `uid` de outro usuário (por exemplo, `"uid": 2`). No entanto, qualquer número que definirmos diferente do nosso próprio `uid` nos dá uma resposta de `uid mismatch`:

![[99 - Anexos/GDS Defence/attachments/ee2c03b4-6280-4552-8847-0154e3db577e/Untitled.png]]

### Desajuste de UID

A aplicação web parece estar comparando o `uid` da requisição com o endpoint da API (`/1`). Isso significa que uma forma de controle de acesso no back-end está nos impedindo de alterar arbitrariamente alguns parâmetros JSON, o que pode ser necessário para evitar que a aplicação web falhe ou retorne erros.

Talvez possamos tentar alterar os detalhes de outro usuário. Vamos alterar o endpoint da API para `/profile/api.php/profile/2`, e alterar `"uid": 2` para evitar o desajuste de `uid`:

![[99 - Anexos/GDS Defence/attachments/9393defe-907e-47bb-9c62-3f8fd66249f7/Untitled.png]]

### Desajuste de UUID

Como podemos ver, desta vez, recebemos uma mensagem de erro dizendo `uuid mismatch`. A aplicação web parece estar verificando se o valor `uuid` que estamos enviando corresponde ao `uuid` do usuário. Como estamos enviando nosso próprio `uuid`, nossa requisição está falhando. Isso parece ser outra forma de controle de acesso para impedir que os usuários alterem os detalhes de outro usuário.

A seguir, vamos tentar criar um novo usuário com uma requisição POST para o endpoint da API. Podemos alterar o método da requisição para POST, mudar o `uid` para um novo `uid`, e enviar a requisição para o endpoint da API do novo `uid`:

![[99 - Anexos/GDS Defence/attachments/e4efff8c-8cce-4737-972a-9ea6cfba43a2/Untitled.png]]

### Criação de Novo Usuário

Recebemos uma mensagem de erro dizendo `Creating new employees is for admins only`. A mesma coisa acontece quando enviamos uma requisição DELETE, recebendo `Deleting employees is for admins only`. A aplicação web pode estar verificando nossa autorização através do cookie `role=employee`, pois parece ser a única forma de autorização na requisição HTTP.

Finalmente, vamos tentar alterar nosso papel para `admin/administrator` para obter privilégios mais altos. Infelizmente, sem saber um nome de papel válido, recebemos `Invalid role` na resposta HTTP, e nosso papel não é atualizado:

![[99 - Anexos/GDS Defence/attachments/0e3095c5-ce60-4a2a-a424-bddb6c966f99/Untitled.png]]

### Papel Inválido

Então, todas as nossas tentativas parecem ter falhado. Não podemos criar ou deletar usuários, pois não conseguimos alterar nosso papel. Não podemos alterar nosso próprio `uid`, pois há medidas preventivas no back-end que não podemos controlar, nem podemos alterar os detalhes de outro usuário pelo mesmo motivo. Então, a aplicação web é segura contra ataques IDOR?

Até agora, estivemos apenas testando as **Chamadas de Função Inseguras IDOR**. No entanto, não testamos a requisição GET da API para **Vulnerabilidades de Divulgação de Informação IDOR**. Se não houver um sistema robusto de controle de acesso em vigor, poderíamos ser capazes de ler os detalhes de outros usuários, o que pode nos ajudar com os ataques anteriores que tentamos.

Tente testar a API contra vulnerabilidades de divulgação de informações IDOR, tentando obter detalhes de outros usuários com requisições GET. Se a API for vulnerável, podemos vazar detalhes de outros usuários e então usar essas informações para completar nossos ataques IDOR nas chamadas de função.
