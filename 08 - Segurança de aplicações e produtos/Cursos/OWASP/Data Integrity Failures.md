---
tipo: curso
notion_id: 1c3b843c69aa817ba5c1c104e3402eea
fonte_url: https://app.notion.com/p/1c3b843c69aa817ba5c1c104e3402eea
titulo_original: Data Integrity Failures
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- OWASP
- Tópicos
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:22.929Z'
tags:
- area/seguranca-de-aplicacoes-e-produtos
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/OWASP/Tópicos/Data Integrity Failures 1c3b843c69aa817ba5c1c104e3402eea.md
cobertura_conteudo: completa
responsavel: gds_area_08
estado_pendencia: sem_pendencias_identificadas
pendencias: []
notion_ids_associados:
- 1c3b843c69aa81ad8f83c4248279de2c
- 1c3b843c69aa813b8599e59419e14798
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa81ad8f83c4248279de2c
- https://app.notion.com/p/1c3b843c69aa813b8599e59419e14798
caminhos_notion_associados:
- GDS Defence / Conteúdo / Cursos / Cursos / Uma Semana de CyberSec / Dias / Básico de Pentest Web / OWASP Top 10
- GDS Defence / Cursos / 30 Dias de CyberSec / OWASP Top 10
cursos_associados:
- 30 Dias de CyberSec
- Uma Semana de CyberSec
papel_estudo: aula
curso: OWASP
modulo: Aulas e materiais
---
# Data Integrity Failures

[[08 - Segurança de aplicações e produtos/Cursos/OWASP/00 - Curso - OWASP#Aulas e materiais|OWASP]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]] · [[01 - Fundamentos de segurança/Cursos/Uma Semana de CyberSec/00 - Curso - Uma Semana de CyberSec|Uma Semana de CyberSec]]

Assunto: Software and Data Integrity Failures
Aula: 18
Status: Done
Tipo: Teórico

# Falhas de Integridade de Dados

Vamos pensar em como as aplicações web mantêm sessões. Normalmente, quando um usuário faz login em uma aplicação, ele recebe algum tipo de **token de sessão**, que precisa ser armazenado no navegador enquanto a sessão durar. Esse token será repetido em cada requisição subsequente, para que a aplicação web saiba quem somos. Esses tokens de sessão podem aparecer de diversas formas, mas geralmente são atribuídos por meio de **cookies**. Cookies são pares de chave-valor que uma aplicação web armazena no navegador do usuário e que serão repetidos automaticamente em cada requisição para o site que os emitiu.

![[99 - Anexos/GDS Defence/attachments/42d1d633-4c75-4749-b949-789688a24baa/image.png]]

## Cookies

Por exemplo, se você estivesse criando uma aplicação de webmail, poderia atribuir um cookie a cada usuário após o login, contendo o nome de usuário. Em requisições subsequentes, o navegador sempre enviaria o nome de usuário no cookie, para que sua aplicação soubesse qual usuário está se conectando. **Essa seria uma péssima ideia em termos de segurança**, pois, como mencionado, os cookies são armazenados no navegador do usuário. Se o usuário manipular o cookie e alterar o nome de usuário, ele poderia potencialmente se passar por outra pessoa e ler os e-mails dela! Essa aplicação sofreria de uma **falha de integridade de dados**, pois confia em dados que podem ser manipulados por um atacante.

## Solução para manter a integridade dos dados

Uma solução para isso seria usar algum mecanismo de integridade para garantir que o cookie não foi alterado pelo usuário. Para evitar reinventar a roda, poderíamos utilizar algumas implementações de tokens que permitem garantir a integridade e lidar com toda a criptografia para fornecer prova de integridade sem que você precise se preocupar com isso. Uma dessas implementações são os **JSON Web Tokens (JWT)**.

Os **JWTs** são tokens muito simples que permitem armazenar pares de chave-valor com uma verificação de integridade como parte do token. A ideia é que você pode gerar tokens para seus usuários, com a certeza de que eles não conseguirão alterar os pares de chave-valor e passar na verificação de integridade. A estrutura de um token JWT é composta por 3 partes:

![[99 - Anexos/GDS Defence/attachments/ec4fc196-5649-479d-ae43-13bca2338977/image.png]]

## JSON Web Tokens (JWT)

1. O **header** contém metadados que indicam que isso é um JWT, e o algoritmo de assinatura utilizado, como o **HS256**.
2. O **payload** contém os pares de chave-valor com os dados que a aplicação web deseja que o cliente armazene.
3. A **assinatura** é similar a um hash, usada para verificar a integridade do payload. Se você alterar o payload, a aplicação web consegue verificar que a assinatura não corresponderá ao payload e saberá que o JWT foi manipulado. Diferentemente de um simples hash, essa assinatura envolve o uso de uma chave secreta que só o servidor conhece, o que significa que, se você alterar o payload, não será capaz de gerar uma assinatura correspondente sem conhecer a chave secreta.

Observe que cada uma das três partes do token é simplesmente texto em **Base64**. Você pode usar essa [ferramenta online](https://www.base64decode.org/) para codificar/decodificar Base64. Tente decodificar o header e o payload do seguinte token:

`eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJ1c2VybmFtZSI6Imd1ZXN0IiwiZXhwIjoxNjY1MDc2ODM2fQ.C8Z3gJ7wPgVLvEUonaieJWBJBYt5xOph2CpIhlxqdUw`

Nota: A assinatura contém dados binários, então, mesmo que você a decodifique, não será possível interpretá-la facilmente.

### JWT e o Algoritmo None

Uma vulnerabilidade de falha de integridade de dados estava presente em algumas bibliotecas que implementam JWTs há algum tempo. Como vimos, o JWT implementa uma assinatura para validar a integridade dos dados no payload. As bibliotecas vulneráveis permitiam que atacantes **burlassem a validação da assinatura** alterando duas coisas em um JWT:

1. Modificar a seção **header** do token para que o campo `alg` (algoritmo) contenha o valor **none**.
2. Remover a parte da assinatura.

Usando o JWT anterior como exemplo, se quisermos alterar o payload para que o nome de usuário se torne "admin" e não seja realizada nenhuma verificação de assinatura, teríamos que decodificar o header e o payload, modificá-los conforme necessário e codificá-los novamente. Observe como removemos a parte da assinatura, mas mantivemos o ponto final.

![[99 - Anexos/GDS Defence/attachments/38627826-4947-4726-8049-b7308391ea44/image.png]]

### JWT Algoritmo None

Parece simples, não é? Vamos revisar o processo que um atacante teria que seguir em um cenário de exemplo. Acesse o endereço **http://MACHINE_IP:8089/** e siga as instruções nas perguntas abaixo.

---

Essa explicação ilustra como as falhas de integridade de dados, especialmente ao lidar com cookies e JWTs, podem ser exploradas por atacantes se medidas de segurança adequadas, como verificação de integridade e uso correto de algoritmos de assinatura, não forem implementadas.

## Responda as perguntas abaixo:

### Tente logar na aplicação como usuário guest. Qual a senha da conta?

Ao tentarmos logar como guest na aplicação, ela nos retorna a seguinte mensagem:

![[99 - Anexos/GDS Defence/attachments/0dcbf00d-0e38-4cad-b3d9-ab6f8ec2dd20/image.png]]

Portanto, a senha que procuramos é ***guest*** 

Ao logarmos como guest, nos deparamos com a seguinte mensagem:

![[99 - Anexos/GDS Defence/attachments/91d3b3e4-0a4c-4ff2-a5d5-6ca671ba62a7/image.png]]

Então podemos prosseguir com as instruções dadas anteriormente. Inicialmente pressionamos SHIFT + F12 para abrirmos o console de desenvolvedor:

![[99 - Anexos/GDS Defence/attachments/3e4e429b-5fd6-4920-b63b-019c79cba219/image.png]]

Em seguida vamos procurar pelos cookies.

### Qual o nome do cookie do site que contém o JWT token?

Para isso, acessamos a aba storage do console e abrimos a aba de cookies para encontrarmos o nome do nosso token:

![[99 - Anexos/GDS Defence/attachments/470ae19e-187d-4bd3-bf7a-6adfaeba95c2/image.png]]

> Use seus conhecimentos adquiridos nessa aula para modificar o JWT token para que o sistema pense que você é o usuário admin.
> 

### Qual a flag apresentada para o usuário admin?

Como temos o valor do cookie, vamos usar algum site para decodar o cookie de base64 para algo que possamos ler, portanto copie o valor do cookie e coloque no site para decodifica-lo

como já vimos, o cookie é composto por 3 partes, portanto precisamos dividir as partes corretamente, portanto teremos algo assim:

![[99 - Anexos/GDS Defence/attachments/2f60632b-3480-4d48-ba16-301a1ebf06e0/image.png]]

Vamos fazer algumas alterações nesse texto e encoda-lo novamente para utilizarmos como cookie e logarmos como admin.

Primeiro mudamos nosso “username”:”admin” e também vamos mudar o “HS256” para “none”, em seguida encodamos o cookie novamente:

![[99 - Anexos/GDS Defence/attachments/66819a0d-5fbb-4a9c-b748-b21dd9601137/image.png]]

Agora voltamos ao site e colocamos o novo cookie  alterado e daremos um reload na página

(não se esqueça de colocar o resto do cookie que não foi decodificado no cookie final)

![[99 - Anexos/GDS Defence/attachments/d1b10575-7537-410b-ab97-3d4a7ee86960/image.png]]

Com isso, temos a nossa flag:

![[99 - Anexos/GDS Defence/attachments/c57f11ca-e90c-4347-b244-fdad67d0fa57/image.png]]
