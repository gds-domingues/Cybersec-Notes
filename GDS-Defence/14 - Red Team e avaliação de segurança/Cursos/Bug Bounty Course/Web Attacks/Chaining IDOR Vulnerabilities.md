---
tipo: curso
notion_id: 1c3b843c69aa81849dc7f4dedacd249c
fonte_url: https://app.notion.com/p/1c3b843c69aa81849dc7f4dedacd249c
titulo_original: Chaining IDOR Vulnerabilities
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
ultima_edicao_origem: '2025-03-27T17:41:10.473Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/seguranca-web
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Web Attacks/Web Attacks Notes/Chaining IDOR Vulnerabilities 1c3b843c69aa81849dc7f4dedacd249c.md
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
# Chaining IDOR Vulnerabilities

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Web Attacks|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Insecure Direct Object References (IDOR)
Página: 11

### Explorando Vulnerabilidades IDOR em APIs: Divulgação de Informações e Modificação de Detalhes

Normalmente, uma requisição GET para o endpoint da API deve retornar os detalhes do usuário solicitado. Vamos tentar fazer isso para ver se conseguimos recuperar os detalhes do nosso usuário. Também notamos que após a página carregar, ela busca os detalhes do usuário com uma requisição GET para o mesmo endpoint:

![[99 - Anexos/GDS Defence/attachments/0734663a-14a3-4fa0-af9b-5ebd6a106d85/Untitled.png]]

Como mencionado anteriormente, a única forma de autorização em nossas requisições HTTP é o cookie `role=employee`, já que a requisição HTTP não contém outra forma de autorização específica do usuário, como um token JWT, por exemplo. Mesmo se um token existisse, a menos que estivesse sendo comparado ativamente com os detalhes do objeto solicitado por um sistema de controle de acesso no back-end, ainda poderíamos recuperar os detalhes de outros usuários.

### Divulgação de Informações

Vamos enviar uma requisição GET com outro `uid`:

![[99 - Anexos/GDS Defence/attachments/d68dcdf1-8e81-4a7d-b4ea-dc40226210db/Untitled.png]]

Como podemos ver, isso retornou os detalhes de outro usuário, com seu próprio `uuid` e `role`, confirmando uma vulnerabilidade de **Divulgação de Informações IDOR**:

```json
{
    "uid": "2",
    "uuid": "4a9bd19b3b8676199592a346051f950c",
    "role": "employee",
    "full_name": "Iona Franklyn",
    "email": "i_franklyn@employees.htb",
    "about": "It takes 20 years to build a reputation and few minutes of cyber-incident to ruin it."
}
```

Isso nos fornece novos detalhes, principalmente o `uuid`, que não pudemos calcular antes, e assim não pudemos alterar os detalhes de outros usuários.

### Modificando Detalhes de Outros Usuários

Agora, com o `uuid` do usuário em mãos, podemos alterar os detalhes desse usuário enviando uma requisição PUT para `/profile/api.php/profile/2` com os detalhes acima, junto com quaisquer modificações que fizemos:

![[99 - Anexos/GDS Defence/attachments/6acf1b2d-a876-420f-b511-b1c839c2f880/Untitled.png]]

Dessa vez, não recebemos mensagens de erro de controle de acesso e, quando tentamos fazer uma requisição GET para os detalhes do usuário novamente, vemos que realmente atualizamos seus detalhes:

![[99 - Anexos/GDS Defence/attachments/cb2ed1bc-037b-4415-80ba-d3a830157173/Untitled.png]]

Além de nos permitir visualizar detalhes potencialmente sensíveis, a capacidade de modificar os detalhes de outro usuário também nos permite realizar vários outros ataques. Um tipo de ataque é modificar o endereço de email de um usuário e, em seguida, solicitar um link de redefinição de senha, que será enviado para o endereço de email que especificamos, permitindo-nos assumir o controle da conta deles. Outro ataque potencial é colocar um payload XSS no campo 'about', que seria executado quando o usuário visitar sua página de Editar perfil, permitindo-nos atacar o usuário de diferentes maneiras.

### Encadeando Duas Vulnerabilidades IDOR

Como identificamos uma vulnerabilidade de Divulgação de Informações IDOR, também podemos enumerar todos os usuários e procurar outros papéis, idealmente um papel de administrador. Tente escrever um script para enumerar todos os usuários, da mesma forma que fizemos anteriormente.

Uma vez que enumeramos todos os usuários, encontraremos um usuário administrador com os seguintes detalhes:

```json
{
    "uid": "X",
    "uuid": "a36fa9e66e85f2dd6f5e13cad45248ae",
    "role": "web_admin",
    "full_name": "administrator",
    "email": "webadmin@employees.htb",
    "about": "HTB{FLAG}"
}
```

Podemos modificar os detalhes do administrador e, em seguida, realizar um dos ataques acima para assumir a conta dele. No entanto, como agora sabemos o nome do papel de administrador (`web_admin`), podemos defini-lo para nosso usuário para que possamos criar novos usuários ou deletar usuários atuais. Para fazer isso, interceptaremos a requisição quando clicarmos no botão Atualizar perfil e alteraremos nosso papel para `web_admin`:

![[99 - Anexos/GDS Defence/attachments/bebb981e-3fa1-4c87-8e2d-998f417cb559/Untitled.png]]

Dessa vez, não recebemos a mensagem de erro `Invalid role`, nem recebemos mensagens de erro de controle de acesso, significando que não há medidas de controle de acesso no back-end para quais papéis podemos definir para nosso usuário. Se fizermos uma requisição GET para nossos detalhes, veremos que nosso papel foi realmente definido como `web_admin`:

```json
{
    "uid": "1",
    "uuid": "40f5888b67c748df7efba008e7c2f9d2",
    "role": "web_admin",
    "full_name": "Amy Lindon",
    "email": "a_lindon@employees.htb",
    "about": "A Release is like a boat. 80% of the holes plugged is not good enough."
}
```

Agora, podemos atualizar a página para atualizar nosso cookie ou definir manualmente como `Cookie: role=web_admin`, e então interceptar a requisição de Atualização para criar um novo usuário e ver se seríamos autorizados a fazer isso:

![[99 - Anexos/GDS Defence/attachments/2873ff50-55f6-451b-9fed-a70b0155bac9/Untitled.png]]

Não recebemos uma mensagem de erro desta vez. Se fizermos uma requisição GET para o novo usuário, veremos que ele foi criado com sucesso:

![[99 - Anexos/GDS Defence/attachments/9d827fb8-2dd2-4579-afb1-fa97626e55f5/Untitled.png]]

Ao combinar as informações obtidas da vulnerabilidade de Divulgação de Informações IDOR com um ataque de **Chamadas de Função Inseguras IDOR** em um endpoint da API, conseguimos modificar os detalhes de outros usuários e criar/deletar usuários enquanto contornamos várias verificações de controle de acesso em vigor. Muitas vezes, as informações que vazamos por meio de vulnerabilidades IDOR podem ser utilizadas em outros ataques, como IDOR ou XSS, levando a ataques mais sofisticados ou contornando mecanismos de segurança existentes.

Com nosso novo papel, também podemos realizar atribuições em massa para alterar campos específicos para todos os usuários, como colocar payloads XSS em seus perfis ou alterar seu e-mail para um e-mail que escolhemos. Tente escrever um script que altere o e-mail de todos os usuários para um e-mail de sua escolha. Você pode fazer isso recuperando seus `uuids` e, em seguida, enviando uma requisição PUT para cada um com o novo e-mail.
