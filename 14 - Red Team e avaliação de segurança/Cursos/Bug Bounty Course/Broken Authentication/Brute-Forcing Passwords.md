---
tipo: curso
notion_id: 1c3b843c69aa8191a910e8aabc4f70cc
fonte_url: https://app.notion.com/p/1c3b843c69aa8191a910e8aabc4f70cc
titulo_original: Brute-Forcing Passwords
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
- tema/autenticacao
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Broken Authentication/Broken Authentication Notes/Brute-Forcing Passwords 1c3b843c69aa8191a910e8aabc4f70cc.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 06 - Identidade e acesso
papel_estudo: aula
curso: Bug Bounty Course
modulo: Broken Authentication
areas_relacionadas:
- area/identidade-e-acesso
---
# Brute-Forcing Passwords

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Broken Authentication|Bug Bounty Course]]  ·  [[06 - Identidade e acesso/Mapa - Identidade e acesso|Identidade e acesso]]

Tags: Brute-Force Attacks
Página: 4

### Quebrando Senhas com Força Bruta

Após identificar com sucesso usuários válidos, a autenticação baseada em senha depende exclusivamente da senha para autenticar o usuário. Como os usuários tendem a escolher senhas fáceis de lembrar, os atacantes podem ser capazes de adivinhá-las ou quebrá-las por força bruta.

Embora a força bruta de senhas não seja o foco deste módulo (sendo abordada com mais detalhes em outros módulos mencionados ao final desta seção), discutiremos um exemplo de quebra de senha em um formulário de login, pois é um dos exemplos mais comuns de autenticação quebrada.

### Quebra de Senhas com Força Bruta

Senhas permanecem um dos métodos de autenticação online mais comuns, mas estão repletas de problemas. Um problema proeminente é o uso de senhas reutilizadas, onde indivíduos usam a mesma senha em várias contas. Essa prática representa um risco significativo, pois, se uma conta for comprometida, os atacantes podem potencialmente acessar outras contas com as mesmas credenciais. Isso permite que um atacante que obteve uma lista de senhas a partir de um vazamento de senhas tente as mesmas senhas em outras aplicações web ("Password Spraying"). Outro problema é o uso de senhas fracas baseadas em frases típicas, palavras de dicionário ou padrões simples. Essas senhas são vulneráveis a ataques de força bruta, onde ferramentas automatizadas testam diferentes combinações sistematicamente até encontrar a correta, comprometendo a segurança da conta.

Ao acessar a aplicação web de exemplo, podemos ver as seguintes informações na página de login:

![[99 - Anexos/GDS Defence/attachments/f84f3e51-4e69-4465-ae92-11ff694530de/Untitled.png]]

O sucesso de um ataque de força bruta depende inteiramente do número de tentativas que um atacante pode realizar e da quantidade de tempo que o ataque leva. Portanto, garantir que uma boa lista de palavras seja usada para o ataque é crucial. Se uma aplicação web impõe uma política de senha, devemos garantir que nossa lista de palavras contenha apenas senhas que correspondam à política de senha implementada. Caso contrário, estaremos perdendo tempo valioso com senhas que os usuários não podem usar na aplicação web, pois a política de senha não as permite.

Por exemplo, a popular lista de senhas rockyou.txt contém mais de 14 milhões de senhas:

```bash
Gabriel D@htb[/htb]$ wc -l /opt/useful/SecLists/Passwords/Leaked-Databases/rockyou.txt
14344391 /opt/useful/SecLists/Passwords/Leaked-Databases/rockyou.txt
```

Agora, podemos usar o `grep` para corresponder apenas aquelas senhas que atendem à política de senha implementada pela nossa aplicação web alvo, reduzindo a lista de palavras para cerca de 150.000 senhas, uma redução de cerca de 99%:

```bash
Gabriel D@htb[/htb]$ grep '[[:upper:]]' /opt/useful/SecLists/Passwords/Leaked-Databases/rockyou.txt | grep '[[:lower:]]' | grep '[[:digit:]]' | grep -E '.{10}' > custom_wordlist.txt
Gabriel D@htb[/htb]$ wc -l custom_wordlist.txt
151647 custom_wordlist.txt
```

Para começar a quebra de senhas, precisamos de um usuário ou uma lista de usuários para atacar. Usando as técnicas abordadas na seção anterior, determinamos que `admin` é um nome de usuário válido, portanto, tentaremos quebrar a senha associada a ele.

No entanto, primeiro, vamos interceptar a solicitação de login para saber os nomes dos parâmetros POST e a mensagem de erro retornada na resposta:

![[99 - Anexos/GDS Defence/attachments/480d10df-aa5b-4778-a8bf-d39a2e261f93/Untitled.png]]

[](https://app.notion.comimage)

Ao fornecer um nome de usuário incorreto, a resposta de login contém a mensagem (substring) "Invalid username", portanto, podemos usar essa informação para construir nosso comando `ffuf` para quebrar a senha do usuário:

```bash
Gabriel D@htb[/htb]$ ffuf -w ./custom_wordlist.txt -u http://172.17.0.2/index.php -X POST -H "Content-Type: application/x-www-form-urlencoded" -d "username=admin&password=FUZZ" -fr "Invalid username"
```

**Resultado:**

```yaml
[Status: 302, Size: 0, Words: 1, Lines: 1, Duration: 4764ms]
    * FUZZ: Buttercup1
```

Após algum tempo, conseguimos obter com sucesso a senha do usuário `admin`, permitindo-nos fazer login na aplicação web:

![[99 - Anexos/GDS Defence/attachments/623565ff-d607-4059-9483-04e36333d054/Untitled.png]]

Para mais detalhes sobre como criar listas de palavras personalizadas e atacar autenticação baseada em senha, confira os módulos Cracking Passwords with Hashcat e Password Attacks. Mais detalhes sobre como quebrar diferentes variações de logins de aplicações web estão disponíveis no módulo Login Brute Forcing.
