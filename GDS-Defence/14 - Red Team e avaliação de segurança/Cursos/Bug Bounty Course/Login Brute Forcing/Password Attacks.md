---
tipo: curso
notion_id: 1c3b843c69aa813cba8dc940c1053a11
fonte_url: https://app.notion.com/p/1c3b843c69aa813cba8dc940c1053a11
titulo_original: Password Attacks
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Login Brute Forcing
- Login Brute Notes
tags_originais:
- Basic HTTP Auth Brute Forcing
ultima_edicao_origem: '2025-03-27T17:41:19.109Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/autenticacao
- tema/protocolos-de-rede
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Login Brute Forcing/Login Brute Notes/Password Attacks 1c3b843c69aa813cba8dc940c1053a11.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
aliases:
- Password Attacks - 40c1053a11
notion_ids_consolidados:
- 1c3b843c69aa813cba8dc940c1053a11
- 1c3b843c69aa8194a51bf7c633590f89
fontes_notion_consolidadas:
- https://app.notion.com/p/1c3b843c69aa813cba8dc940c1053a11
- https://app.notion.com/p/1c3b843c69aa8194a51bf7c633590f89
fontes_exportacao_consolidadas:
- 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Login Brute Forcing/Login Brute Notes/Password Attacks 1c3b843c69aa813cba8dc940c1053a11.md
notas_consolidadas:
- 06 - Identidade e acesso/Autenticação/Password Attacks - 40c1053a11.md
- 14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/Login Brute Forcing/Password Attacks.md
areas_de_origem:
- 06 - Identidade e acesso
papel_estudo: aula
curso: Bug Bounty Course
modulo: Login Brute Forcing
areas_relacionadas:
- area/identidade-e-acesso
---
# Password Attacks

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Login Brute Forcing|Bug Bounty Course]]  ·  [[06 - Identidade e acesso/Mapa - Identidade e acesso|Identidade e acesso]]

Tags: Basic HTTP Auth Brute Forcing
Página: 2

### Ataques de Força Bruta e Dicionário em Autenticação HTTP

Durante nosso teste de penetração em caixa preta, encontramos um host incomum na rede e o investigamos mais de perto. Descobrimos um servidor web rodando em uma porta não padrão. Muitos servidores web ou conteúdos individuais em servidores web ainda utilizam o esquema Basic HTTP AUTH. No nosso caso, encontramos um servidor web com esse caminho, o que despertou nossa curiosidade.

A especificação HTTP fornece dois mecanismos paralelos de autenticação:

1. **Autenticação HTTP Básica**: Usada para autenticar o usuário no servidor HTTP.
2. **Autenticação de Servidor Proxy**: Usada para autenticar o usuário em um servidor proxy intermediário.

Esses dois mecanismos funcionam de maneira semelhante, pois utilizam solicitações, códigos de status de resposta e cabeçalhos de resposta. No entanto, existem diferenças nos códigos de status e nos nomes dos cabeçalhos utilizados.

### Autenticação HTTP Básica

O esquema de Autenticação HTTP Básica usa ID de usuário e senha para autenticação. O cliente envia uma solicitação sem informações de autenticação na primeira solicitação. A resposta do servidor contém o cabeçalho `WWW-Authenticate`, que solicita ao cliente que forneça as credenciais. Este cabeçalho também define detalhes sobre como a autenticação deve ser realizada. O cliente é solicitado a enviar as informações de autenticação. Na sua resposta, o servidor transmite o chamado **realm**, uma string de caracteres que informa ao cliente quem está solicitando os dados. O cliente usa o método Base64 para codificar o identificador e a senha. Essa string codificada é transmitida ao servidor no cabeçalho `Authorization`.

**Exemplo de URL**:

![[99 - Anexos/GDS Defence/attachments/f44b4d5f-01d0-44d8-a809-cfa03d08104a/Untitled.png]]

Como não temos credenciais, nem outras portas disponíveis, e sem serviços ou informações sobre o servidor web para usar ou atacar, a única opção restante é utilizar **força bruta** para descobrir a senha.

### Tipos de Ataques de Senha

Existem vários tipos de ataques de senha, como:

- **Ataque por Dicionário**
- **Força Bruta**
- **Interceptação de Tráfego**
- **Man In The Middle**
- **Key Logging**
- **Engenharia Social**

Vamos focar principalmente em **Ataques de Força Bruta** e **Ataques por Dicionário**. Ambos os ataques visam encontrar a senha forçando o serviço.

### Ataque de Força Bruta

Um **Ataque de Força Bruta** não depende de uma lista de senhas comuns, mas funciona tentando todas as combinações possíveis de caracteres para o comprimento especificado. Por exemplo, se especificarmos o comprimento da senha como 4, ele testará todas as chaves de `aaaa` a `zzzz`, forçando literalmente todos os caracteres para encontrar uma senha válida.

No entanto, mesmo se usarmos apenas caracteres ingleses em minúsculas, isso teria quase meio milhão de permutações - `26x26x26x26 = 456,976` - o que é um número enorme, mesmo com um comprimento de senha de 4 caracteres.

À medida que o comprimento da senha aumenta, e começamos a testar com maiúsculas, números e caracteres especiais, o tempo necessário para forçar essas senhas pode levar milhões de anos.

Tudo isso mostra que confiar completamente em ataques de força bruta não é ideal, e isso é especialmente verdadeiro para ataques de força bruta que ocorrem pela rede, como no `hydra`.

Por isso, devemos considerar métodos que possam aumentar nossas chances de adivinhar a senha correta, como os **Ataques por Dicionário**.

### Ataque por Dicionário

Um **Ataque por Dicionário** tenta adivinhar senhas com a ajuda de listas. O objetivo é usar uma lista de senhas conhecidas para adivinhar uma senha desconhecida. Este método é útil sempre que se possa supor que senhas com combinações razoáveis de caracteres são usadas.

Felizmente, existe um grande número de listas de senhas, consistindo nas senhas mais comumente usadas encontradas em testes e vazamentos de bancos de dados.

Podemos conferir o repositório **SecLists** para listas de palavras, que possui uma grande variedade de listas para diferentes tipos de ataques. Podemos encontrar listas de senhas na nossa PwnBox em `/opt/useful/SecLists/Passwords/` e listas de nomes de usuários em `/opt/useful/SecLists/Usernames/`.

### Métodos de Ataques de Força Bruta

Existem várias metodologias para realizar ataques de força bruta de login:

| Tipo de Ataque | Descrição |
| --- | --- |
| **Ataque de Força Bruta Online** | Ataque a uma aplicação ao vivo pela rede, como HTTP, HTTPS, SSH, FTP e outros. |
| **Ataque de Força Bruta Offline** | Também conhecido como Cracking de Senha Offline, onde você tenta quebrar um hash de senha criptografada. |
| **Ataque de Força Bruta Reversa** | Também conhecido como brute-forcing de nome de usuário, onde você tenta uma única senha comum com uma lista de nomes de usuário em um determinado serviço. |
| **Ataque de Força Bruta Híbrido** | Ataque a um usuário criando uma lista de senhas personalizada, baseada em informações conhecidas sobre o usuário ou o serviço. |
