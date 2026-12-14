---
tipo: curso
notion_id: 1c3b843c69aa81628a2deb7c48e5a7fe
fonte_url: https://app.notion.com/p/1c3b843c69aa81628a2deb7c48e5a7fe
titulo_original: Vulnerable Password Reset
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
- Password Attacks
ultima_edicao_origem: '2025-03-27T17:41:29.708Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/autenticacao
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Broken Authentication/Broken Authentication Notes/Vulnerable Password Reset 1c3b843c69aa81628a2deb7c48e5a7fe.md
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
# Vulnerable Password Reset

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Broken Authentication|Bug Bounty Course]]  ·  [[06 - Identidade e acesso/Mapa - Identidade e acesso|Identidade e acesso]]

Tags: Password Attacks
Página: 9

### Explorando Falhas na Lógica de Reset de Senha

Já discutimos como realizar ataques de força bruta em tokens de reset de senha para assumir a conta de uma vítima. No entanto, mesmo que uma aplicação web utilize limitação de taxa e CAPTCHAs, falhas na lógica de negócios dentro da funcionalidade de reset de senha podem permitir a tomada de controle de outras contas de usuários.

### Perguntas de Segurança Previsíveis

Frequentemente, as aplicações web autenticam usuários que esqueceram suas senhas solicitando que respondam a uma ou mais perguntas de segurança. Durante o registro, os usuários fornecem respostas para perguntas de segurança predefinidas e genéricas, impossibilitando a entrada de respostas personalizadas. Assim, dentro da mesma aplicação web, as perguntas de segurança de todos os usuários serão as mesmas, permitindo que atacantes as abusem.

Supondo que encontramos essa funcionalidade em um site alvo, devemos tentar abusar dela para contornar a autenticação. Muitas vezes, o ponto fraco em uma funcionalidade de reset de senha baseada em perguntas é a previsibilidade das respostas. É comum encontrar perguntas como:

- "Qual é o nome de solteira da sua mãe?"
- "Em que cidade você nasceu?"

Embora essas perguntas pareçam estar ligadas ao usuário individual, muitas vezes podem ser obtidas por meio de OSINT ou adivinhadas, dado um número suficiente de tentativas, ou seja, a falta de proteção contra força bruta.

Por exemplo, suponha que uma aplicação web use uma pergunta de segurança como "Em que cidade você nasceu?":

![[99 - Anexos/GDS Defence/attachments/e12828ae-70f8-47fa-8505-d512e9d910a9/Untitled.png]]

Podemos tentar realizar um ataque de força bruta na resposta a essa pergunta usando uma lista de palavras apropriada. Existem várias listas contendo grandes cidades do mundo. Por exemplo, este arquivo CSV contém uma lista de mais de 25.000 cidades com mais de 15.000 habitantes ao redor do mundo. Este é um ótimo ponto de partida para realizar a força bruta da cidade em que um usuário nasceu.

Como o arquivo CSV contém o nome da cidade no primeiro campo, podemos criar nossa lista de palavras contendo apenas o nome da cidade em cada linha usando o seguinte comando:

```bash
Gabriel D@htb[/htb]$ cat world-cities.csv | cut -d ',' -f1 > city_wordlist.txt

Gabriel D@htb[/htb]$ wc -l city_wordlist.txt

26468 city_wordlist.txt
```

Isso resulta em um total de 26.468 cidades.

Para configurar nosso ataque de força bruta, primeiro precisamos especificar o usuário que queremos atacar:

![[99 - Anexos/GDS Defence/attachments/380198dd-4e47-4dae-915a-f62bf22d44c8/Untitled.png]]

Como exemplo, vamos atacar o usuário admin. Após especificar o nome de usuário, devemos responder à pergunta de segurança do usuário. O pedido correspondente se parece com isto:

![[99 - Anexos/GDS Defence/attachments/1c0fff6d-5ed7-4b4e-aadc-3e626e2c9fc5/Untitled.png]]

Imagem

Podemos configurar o comando `ffuf` correspondente a partir desse pedido para realizar a força bruta na resposta. Lembre-se de que precisamos especificar nosso cookie de sessão para associar nosso pedido ao nome de usuário admin que especificamos na etapa anterior:

```bash
Gabriel D@htb[/htb]$ ffuf -w ./city_wordlist.txt -u http://pwreset.htb/security_question.php -X POST -H "Content-Type: application/x-www-form-urlencoded" -b "PHPSESSID=39b54j201u3rhu4tab1pvdb4pv" -d "security_response=FUZZ" -fr "Resposta incorreta."

<SNIP>

[Status: 302, Size: 0, Words: 1, Lines: 1, Duration: 0ms]
    * FUZZ: Houston
```

Depois de obter a resposta de segurança, podemos redefinir a senha do usuário admin e assumir totalmente a conta:

![[99 - Anexos/GDS Defence/attachments/93b08c55-95ab-45ce-847c-5fb7d68453c9/Untitled.png]]

Podemos reduzir a lista de cidades se tivermos informações adicionais sobre nosso alvo para diminuir o tempo necessário para nosso ataque de força bruta na pergunta de segurança. Por exemplo, se soubermos que o usuário alvo é da Alemanha, poderíamos criar uma lista de palavras contendo apenas cidades alemãs, reduzindo o número para cerca de mil cidades:

```bash
Gabriel D@htb[/htb]$ cat world-cities.csv | grep Germany | cut -d ',' -f1 > german_cities.txt

Gabriel D@htb[/htb]$ wc -l german_cities.txt

1117 german_cities.txt
```

### Manipulando a Solicitação de Reset

Outro exemplo de uma lógica de reset de senha falha ocorre quando um usuário pode manipular um parâmetro potencialmente oculto para redefinir a senha de uma conta diferente.

Por exemplo, considere o seguinte fluxo de reset de senha, que é semelhante ao discutido acima. Primeiro, especificamos o nome de usuário:

![[99 - Anexos/GDS Defence/attachments/a5764263-59eb-4e02-bdd5-7356a6927899/Untitled.png]]

Vamos usar nossa conta de demonstração `htb-stdnt`, o que resulta na seguinte solicitação:

```
POST /reset.php HTTP/1.1
Host: pwreset.htb
Content-Length: 18
Content-Type: application/x-www-form-urlencoded
Cookie: PHPSESSID=39b54j201u3rhu4tab1pvdb4pv

username=htb-stdnt
```

Depois, precisamos fornecer a resposta à pergunta de segurança:

![[99 - Anexos/GDS Defence/attachments/4c7b93f4-5e03-4d60-a43d-421e2c30e786/Untitled.png]]

Fornecendo a resposta de segurança "London" resulta na seguinte solicitação:

```
POST /security_question.php HTTP/1.1
Host: pwreset.htb
Content-Length: 43
Content-Type: application/x-www-form-urlencoded
Cookie: PHPSESSID=39b54j201u3rhu4tab1pvdb4pv

security_response=London&username=htb-stdnt
```

Como podemos ver, o nome de usuário está contido no formulário como um parâmetro oculto e enviado juntamente com a resposta de segurança. Finalmente, podemos redefinir a senha do usuário:

![[99 - Anexos/GDS Defence/attachments/a8ef1d0a-01e1-4ed5-8558-de088e31e2ae/Untitled.png]]

A solicitação final se parece com isto:

```
POST /reset_password.php HTTP/1.1
Host: pwreset.htb
Content-Length: 36
Content-Type: application/x-www-form-urlencoded
Cookie: PHPSESSID=39b54j201u3rhu4tab1pvdb4pv

password=P@$$w0rd&username=htb-stdnt
```

Como na solicitação anterior, a solicitação contém o nome de usuário em um parâmetro POST separado. Se a aplicação web não verificar corretamente se os nomes de usuário nas duas solicitações correspondem, podemos pular a pergunta de segurança ou fornecer a resposta à nossa pergunta de segurança e então definir a senha de uma conta completamente diferente. Por exemplo, podemos alterar a senha do usuário admin manipulando o parâmetro de nome de usuário da solicitação de reset de senha:

```
POST /reset_password.php HTTP/1.1
Host: pwreset.htb
Content-Length: 32
Content-Type: application/x-www-form-urlencoded
Cookie: PHPSESSID=39b54j201u3rhu4tab1pvdb4pv

password=P@$$w0rd&username=admin
```

Para prevenir essa vulnerabilidade, é essencial manter um estado consistente durante todo o processo de reset de senha. Redefinir a senha de uma conta é um processo sensível onde pequenos defeitos de implementação ou bugs lógicos podem permitir que um atacante assuma contas de outros usuários. Assim, devemos investigar a funcionalidade de reset de senha de qualquer aplicação web de perto e ficar atentos a possíveis problemas de segurança.
