---
tipo: curso
notion_id: 1c3b843c69aa81c8aaf6ef3fe2b3da04
fonte_url: https://app.notion.com/p/1c3b843c69aa81c8aaf6ef3fe2b3da04
titulo_original: Enumerating Users
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Broken Authentication
- Broken Authentication Notes
tags_originais:
- Brute-Force Attacks
ultima_edicao_origem: '2025-03-27T17:41:29.708Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Broken Authentication/Broken Authentication Notes/Enumerating Users 1c3b843c69aa81c8aaf6ef3fe2b3da04.md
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
modulo: Broken Authentication
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Enumerating Users

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Broken Authentication|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Brute-Force Attacks
Página: 3

### Vulnerabilidades de Enumeração de Usuários

As vulnerabilidades de enumeração de usuários ocorrem quando uma aplicação web responde de maneira diferente a entradas válidas e inválidas para pontos de autenticação. Essas vulnerabilidades são comuns em funções que dependem do nome de usuário, como login, registro de usuário e redefinição de senha.

Os desenvolvedores frequentemente ignoram vetores de enumeração de usuários, assumindo que informações como nomes de usuário não são confidenciais. No entanto, os nomes de usuário podem ser considerados confidenciais se forem o principal identificador necessário para autenticação em aplicações web. Além disso, os usuários tendem a usar o mesmo nome de usuário em vários serviços além das aplicações web, incluindo FTP, RDP e SSH. Como muitas aplicações web permitem a identificação de nomes de usuário, podemos enumerar nomes de usuário válidos e usá-los para ataques adicionais à autenticação. Isso geralmente é possível porque as aplicações web costumam considerar o nome de usuário ou o endereço de e-mail do usuário como o identificador principal.

### Teoria da Enumeração de Usuários

A proteção contra ataques de enumeração de usuários pode impactar a experiência do usuário. Uma aplicação web que revela se um nome de usuário existe pode ajudar um usuário legítimo a identificar que ele falhou ao digitar o nome de usuário corretamente. No entanto, o mesmo se aplica a um atacante tentando determinar nomes de usuários válidos. Mesmo aplicações bem conhecidas e maduras, como o WordPress, permitem a enumeração de usuários por padrão. Por exemplo, se tentarmos fazer login no WordPress com um nome de usuário inválido, recebemos a seguinte mensagem de erro:

![[99 - Anexos/GDS Defence/attachments/45e4afe2-8300-4f5a-9117-ac39310d6964/Untitled.png]]

[](http://wordpress.htb/)

Por outro lado, um nome de usuário válido resulta em uma mensagem de erro diferente:

![[99 - Anexos/GDS Defence/attachments/ba4d0a51-c99b-4056-a19c-d20b44fe560d/Untitled.png]]

[](http://wordpress.htb/)

Como podemos ver, a enumeração de usuários pode ser um risco de segurança que uma aplicação web aceita deliberadamente para fornecer um serviço. Outro exemplo é uma aplicação de chat que permite aos usuários procurar outros usuários pelo nome de usuário. Embora essa funcionalidade possa ser usada para enumerar todos os usuários na plataforma, ela também é essencial para o serviço oferecido pela aplicação web. Assim, a enumeração de usuários nem sempre é uma vulnerabilidade de segurança, mas deve ser evitada se possível como uma medida de defesa em profundidade. Por exemplo, na nossa aplicação web de exemplo, a enumeração de usuários pode ser evitada não usando o nome de usuário durante o login, mas sim um endereço de e-mail.

### Enumerando Usuários via Mensagens de Erro Diferentes

Para obter uma lista de usuários válidos, um atacante normalmente requer uma lista de nomes de usuário para testar. Nomes de usuário geralmente são muito menos complicados do que senhas e raramente contêm caracteres especiais, a menos que sejam endereços de e-mail. Uma lista de usuários comuns permite a um atacante restringir o escopo de um ataque de força bruta ou realizar ataques direcionados (usando OSINT) contra funcionários de suporte ou usuários. Além disso, uma senha comum pode ser facilmente aplicada contra contas válidas, frequentemente levando a um compromisso bem-sucedido da conta. Outras maneiras de obter nomes de usuário são rastrear uma aplicação web ou usar informações públicas, como perfis de empresas em redes sociais. Um bom ponto de partida é a coleção de listas de palavras SecLists.

Quando tentamos fazer login no laboratório com um nome de usuário inválido, como `abc`, vemos a seguinte mensagem de erro:

![[99 - Anexos/GDS Defence/attachments/ab784777-8024-4c3b-b832-e7d39490842c/Untitled.png]]

Por outro lado, ao tentar fazer login com um usuário registrado, como `htb-stdnt`, e uma senha inválida, vemos um erro diferente:

![[99 - Anexos/GDS Defence/attachments/8bb6732b-b516-4469-963d-507240b9c59c/Untitled.png]]

Podemos explorar essa diferença nas mensagens de erro retornadas e usar a lista de palavras `xato-net-10-million-usernames.txt` da SecLists para enumerar usuários válidos com o `ffuf`. Especificamos a lista de palavras com o parâmetro `-w`, os dados POST com o parâmetro `-d` e a palavra-chave `FUZZ` no nome de usuário para fuzzificar usuários válidos. Finalmente, podemos filtrar usuários inválidos removendo respostas que contêm a string "Unknown user":

```bash
ffuf -w /opt/useful/SecLists/Usernames/xato-net-10-million-usernames.txt -u http://172.17.0.2/index.php -X POST -H "Content-Type: application/x-www-form-urlencoded" -d "username=FUZZ&password=invalid" -fr "Unknown user"
```

**Resultado:**

```yaml
[Status: 200, Size: 3271, Words: 754, Lines: 103, Duration: 310ms]
    * FUZZ: consuelo
```

Identificamos com sucesso o nome de usuário válido `consuelo`. Agora, podemos prosseguir tentando forçar a senha do usuário, como discutiremos na seção seguinte.

### Enumeração de Usuários via Ataques de Canal Lateral

Embora as diferenças na resposta da aplicação web sejam a maneira mais simples e óbvia de enumerar nomes de usuários válidos, também podemos enumerar nomes de usuários válidos através de canais laterais. Ataques de canal lateral não visam diretamente a resposta da aplicação web, mas sim informações adicionais que podem ser obtidas ou inferidas a partir da resposta. Um exemplo de canal lateral é o tempo de resposta, ou seja, o tempo que leva para a resposta da aplicação web chegar até nós. Suponha que uma aplicação web faça buscas no banco de dados apenas para nomes de usuários válidos. Nesse caso, podemos medir uma diferença no tempo de resposta e enumerar nomes de usuários válidos dessa maneira, mesmo que a resposta seja a mesma. A enumeração de usuários baseada no tempo de resposta é abordada no módulo de Ataques Whitebox.
