---
tipo: curso
notion_id: 1c3b843c69aa81e5a371dbd448bf7fc3
fonte_url: https://app.notion.com/p/1c3b843c69aa81e5a371dbd448bf7fc3
titulo_original: Introduction to Cryptography
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Security Engineer Introduction
- Introduction to Security Engineering
tags_originais: []
ultima_edicao_origem: '2025-03-27T17:39:00.305Z'
tags:
- area/arquitetura-e-engenharia-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/criptografia
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Security Engineer Introduction/Introduction to Security Engineering/Introduction to Cryptography 1c3b843c69aa81e5a371dbd448bf7fc3.md
cobertura_conteudo: completa
responsavel: gds_area_05
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
notion_ids_associados:
- 1c3b843c69aa817fb1a9de34e40c463a
- 1c3b843c69aa81a0b4b3d653c19f4ab8
fontes_associadas:
- https://app.notion.com/p/1c3b843c69aa817fb1a9de34e40c463a
- https://app.notion.com/p/1c3b843c69aa81a0b4b3d653c19f4ab8
caminhos_notion_associados:
- 'GDS Defence / Cursos / 30 Dias de CyberSec / Introduction to Security Engineering '
- GDS Defence / Conteúdo / Cursos / Cursos / Uma Semana de CyberSec / Dias / Básico de Engenharia de Segurança
areas_de_origem:
- 07 - Criptografia e confiança digital
cursos_associados:
- 30 Dias de CyberSec
- Uma Semana de CyberSec
papel_estudo: aula
curso: Security Engineer Introduction
modulo: Aulas e materiais
areas_relacionadas:
- area/criptografia-e-confianca-digital
---
# Introduction to Cryptography

[[05 - Arquitetura e engenharia de segurança/Cursos/Security Engineer Introduction/00 - Curso - Security Engineer Introduction#Aulas e materiais|Security Engineer Introduction]]  ·  [[07 - Criptografia e confiança digital/Mapa - Criptografia e confiança digital|Criptografia e confiança digital]]

Também em [[01 - Fundamentos de segurança/Cursos/30 Dias de CyberSec/00 - Curso - 30 Dias de CyberSec|30 Dias de CyberSec]] · [[01 - Fundamentos de segurança/Cursos/Uma Semana de CyberSec/00 - Curso - Uma Semana de CyberSec|Uma Semana de CyberSec]]

![[99 - Anexos/GDS Defence/attachments/7297ad84-6a4f-44fc-a44e-a78ee26c4ff6/Untitled.png]]

## Introduction

O propósito dessa sala é introduzir aos usuários os conceitos básicos de criptografia assim como:

- Symmetric encryption, assim como AES
- Asymmetric encryption, assim como RSA
- Diffie-Hellman Key Exchange
- Hashing
- PKI

Uma das cifras mais simples é a cifra de César, usada há mais de 2000 anos. A cifra de César desloca a letra por um número fixo de posições para a esquerda ou para a direita. Considere o caso de deslocamento de 3 para a direita para criptografar, conforme mostrado na figura abaixo.

![[99 - Anexos/GDS Defence/attachments/744cb77c-c5e6-4b28-aaa0-162392c997c3/Untitled.png]]

O destinatário precisa saber que o texto foi deslocado 3 posições para a direita para recuperar a mensagem original.

![[99 - Anexos/GDS Defence/attachments/920793e1-64c4-48d7-bd89-6fad0e752987/Untitled.png]]

Usando a mesma chave para encriptar “TRY HACK ME”, temos “WUB KDFN PH”

**Cifra de César e Espaço de Chaves**

A Cifra de César, conforme descrita anteriormente, opera com uma chave variando de 1 a 25. Cada valor de chave representa o número de posições que cada letra é deslocada. Por exemplo, com uma chave de 1, A se torna B, e Z se torna A. Uma chave de 25 desloca cada letra por 25 posições, transformando A em Z e B em A. Uma chave de 0 ou 26 resulta em nenhuma mudança, pois implica nenhum deslocamento ou uma rotação completa. A Cifra de César, portanto, possui um espaço de chaves de 25, oferecendo aos usuários 25 opções de chave diferentes.

**Descriptografando a Cifra de César**

Considere um cenário em que você intercepta uma mensagem criptografada usando a Cifra de César: “YMNX NX FQUMF GWFAT HTSYFHYNSL YFSLT MTYJQ RNPJ”. Descriptografar tal mensagem sem conhecimento da chave envolve uma abordagem de força bruta, tentando todas as chaves possíveis para identificar aquela que produz um resultado significativo.

**Exemplo de Descriptografia por Força Bruta**

No exemplo dado, a mensagem criptografada é descriptografada usando um método de força bruta. A mensagem interceptada, quando descriptografada com uma chave de 5, revela a mensagem significativa: “THIS IS ALPHA BRAVO CONTACTING TANGO HOTEL MIKE.”

![[99 - Anexos/GDS Defence/attachments/d6508c9d-3f3e-41e6-b7eb-2e7e693c74f8/Untitled.png]]

**Cifra de César: Substituição de Letras**

- A cifra de César substitui cada letra do alfabeto por outra.
- É uma forma simples de cifra de substituição.

**Cifra de Transposição: Reorganizando as Letras**

- A cifra de transposição altera a ordem das letras na mensagem.
- Ao contrário da cifra de César, não há substituição, apenas rearranjo.

**Exemplo Prático: Cifra de Transposição Simples**

- Mensagem original: "THIS IS ALPHA BRAVO CONTACTING TANGO HOTEL MIKE"
- Chave: 42351

**Passos para Criptografar:**

- As letras da mensagem são escritas em colunas.
- Colunas são rearranjadas com base na chave.
- A leitura é feita por linhas para obter o texto cifrado.

**Observações Importantes:**

- A escrita é por colunas, a leitura por linhas.
- Espaços em branco são ignorados no exemplo.

**Comparação com a Cifra de César:**

- Cifra de transposição reorganiza as letras, não as substitui.
- Cifra de César substitui as letras sem alterar sua ordem.

**Resultado:**

- O texto cifrado resultante, "NPCOTGHOTH...", é lido linha após linha.

Ao explorar essas técnicas, compreendemos como a cifra de César substitui letras, enquanto a cifra de transposição reorganiza a ordem das letras para garantir a segurança das mensagens criptografadas.

![[99 - Anexos/GDS Defence/attachments/c3882465-2fbe-4fb9-b894-5e0c61f9c520/Untitled.png]]

**Cifra de Substituição Simples: Monoalfabética**

- Cada letra é mapeada para uma nova letra.
- Exemplo: "a" pode ser mapeado para "x" e assim por diante.

**Desafio da Segurança na Criptografia**

- Uma cifra é considerada segura se recuperar a mensagem original (plaintext) for inviável.
- Necessidade de um problema difícil em termos matemáticos, ou seja, insolúvel em tempo polinomial.

**Segurança na Criptografia: Tempo de Quebra**

- Se uma mensagem criptografada puder ser quebrada em uma semana, a criptografia é considerada insegura.
- Se a quebra demorar 1 milhão de anos, a criptografia é considerada praticamente segura.

**Cifra de Substituição Monoalfabética**

- Cada letra é substituída por uma correspondente na cifra.
- Exemplo prático: Mapeamento "abcdefghijklmnopqrstuvwxyz" para "xpatvrzyjhecsdikbfwunqgmol".

**Vulnerabilidades da Cifra de Substituição**

- Fraqueza na frequência das letras: 'e', 't', e 'a' são mais comuns.
- Análise de frequência das primeiras letras revela padrões.
- Uso de palavras do dicionário facilita a quebra da cifra.

**Exemplo Prático de Quebra de Cifra**

- Cifra aparentemente segura: "Uyv sxd gyi siqvw x sinduxjd..."
- Utilização de ferramentas online como quipqiup revela a mensagem original rapidamente.

**Conclusão: Avaliação da Segurança**

- O exemplo demonstra a quebra rápida da cifra e a importância de escolher algoritmos mais robustos.
- Cifras vulneráveis, como a de substituição monoalfabética, não são adequadas para comunicações confidenciais.

![[99 - Anexos/GDS Defence/attachments/543b3d79-891e-4b73-8bf2-e792f8482e58/Untitled.png]]

## ***Answer the questions below***

<u>You have received the following encrypted message:</u>

<u>*“Xjnvw lc sluxjmw jsqm wjpmcqbg jg wqcxqmnvw; xjzjmmjd lc wjpm sluxjmw jsqm bqccqm zqy.” Zlwvzjxj Zpcvcol*</u>

<u>You can guess that it is a quote. Who said it?</u>

R:Miyamoto Musashi

![[99 - Anexos/GDS Defence/attachments/2be10b94-6f3a-44ea-8e98-1316dfb3e755/Untitled.png]]

## Symmetric Encryption

Vamos revisar alguns termos:

- Algoritmo Criptográfico ou Cifra: Este algoritmo define os processos de criptografia e descriptografia.
- Chave: O algoritmo criptográfico precisa de uma chave para converter o texto simples em texto cifrado e vice-versa.
- Texto simples é a mensagem original que desejamos criptografar.
- Texto cifrado é a mensagem em sua forma criptografada.

Um algoritmo de criptografia simétrica utiliza a mesma chave para criptografia e descriptografia. Portanto, as partes que estão se comunicando precisam concordar sobre uma chave secreta antes de poderem trocar mensagens.

Na figura a seguir, o remetente fornece o processo de criptografia com o texto simples e a chave para obter o texto cifrado. Geralmente, o texto cifrado é enviado por algum canal de comunicação.

![[99 - Anexos/GDS Defence/attachments/c6c98bb1-9643-4f51-8159-8032ed15bb02/Untitled.png]]

Na outra ponta, o destinatário, usando a mesma chave fornecida pelo remetente, realiza o processo de descriptografia para recuperar o texto simples original a partir do texto cifrado recebido. Sem o conhecimento da chave, o destinatário não conseguirá recuperar o texto simples.

![[99 - Anexos/GDS Defence/attachments/e0655fe5-bd10-4521-8178-d40291b79c20/Untitled.png]]

Em 1977, o National Institute of Standard and Technology (NIST) publicou o Padrão de Criptografia de Dados (DES). O DES é um algoritmo de criptografia simétrica que utiliza um tamanho de chave de 56 bits. Em 1997, um desafio para quebrar uma mensagem criptografada usando o DES foi resolvido. Como resultado, foi demonstrado que se tornara viável realizar uma busca de força bruta para encontrar a chave e decifrar uma mensagem criptografada com o DES. Em 1998, uma chave DES foi quebrada em 56 horas. Esses casos indicaram que o DES não podia mais ser considerado seguro.

O NIST publicou o Padrão Avançado de Criptografia (AES) em 2001. Assim como o DES, é um algoritmo de criptografia simétrica; no entanto, utiliza um tamanho de chave de 128, 192 ou 256 bits e ainda é considerado seguro e em uso hoje. O AES repete as seguintes quatro transformações várias vezes:

```
SubBytes(state): Essa transformação consulta cada byte em uma tabela de substituição dada (S-box) e o substitui pelo valor respectivo. O estado é de 16 bytes, ou seja, 128 bits, salvo em uma matriz 4 por 4.
ShiftRows(state): A segunda linha é deslocada por um lugar, a terceira linha é deslocada por dois lugares, e a quarta linha é deslocada por três lugares. Isso é mostrado na figura abaixo.
MixColumns(state): Cada coluna é multiplicada por uma matriz fixa (matriz 4 por 4).
AddRoundKey(state): Uma chave de rodada é adicionada ao estado usando a operação XOR.`
```

![[99 - Anexos/GDS Defence/attachments/ef6ea9f5-285f-4d34-88c2-50d9753659e2/Untitled.png]]

O número total de rodadas de transformação depende do tamanho da chave.

Não se preocupe se achar isso enigmático, porque é mesmo! Nosso objetivo não é aprender os detalhes de como o AES funciona, nem implementá-lo como uma biblioteca de programação; o propósito é apreciar a diferença na complexidade entre os antigos algoritmos de criptografia e os modernos. Se você estiver curioso para se aprofundar nos detalhes, pode consultar as especificações do AES, incluindo pseudocódigo e exemplos em seu padrão publicado, FIPS PUB 197.

Além do AES, muitos outros algoritmos de criptografia simétrica são considerados seguros. Aqui está uma lista de algoritmos de criptografia simétrica suportados pelo GPG (GnuPG) 2.37.7, por exemplo:

| Encryption Algorithm | Notes |
| --- | --- |
| AES, AES192, and AES256 | AES with a key size of 128, 192, and 256 bits |
| IDEA | International Data Encryption Algorithm (IDEA) |
| 3DES | Triple DES (Data Encryption Standard) and is based on DES. We should note that 3DES will be deprecated in 2023 and disallowed in 2024. |
| CAST5 | Also known as CAST-128. Some sources state that CASE stands for the names of its authors: Carlisle Adams and Stafford Tavares. |
| BLOWFISH | Designed by Bruce Schneier |
| TWOFISH | Designed by Bruce Schneier and derived from Blowfish |
| CAMELLIA128, CAMELLIA192, and CAMELLIA256 | Designed by Mitsubishi Electric and NTT in Japan. Its name is derived from the flower camellia japonica. |

Todos os algoritmos mencionados até agora são algoritmos de criptografia simétrica por cifra de bloco. Um algoritmo de cifra de bloco converte a entrada (texto simples) em blocos e criptografa cada bloco. Um bloco geralmente possui 128 bits. Na figura abaixo, desejamos criptografar o texto simples "TANGO HOTEL MIKE", totalizando 16 caracteres. O primeiro passo é representá-lo em binário. Se usarmos ASCII, "T" é 0x54 em formato hexadecimal, "A" é 0x41, e assim por diante. Cada dois dígitos hexadecimais constituem 8 bits e representam um byte. Um bloco de 128 bits é praticamente 16 bytes e é representado em uma matriz 4 por 4. O bloco de 128 bits é alimentado como uma unidade ao método de criptografia.

![[99 - Anexos/GDS Defence/attachments/e9790656-a8f5-474b-83ae-f27cd2257610/Untitled.png]]

O outro tipo de algoritmo de criptografia simétrica é o de cifras de fluxo, que criptografam o texto simples byte a byte. Considere o caso em que queremos criptografar a mensagem "TANGO HOTEL MIKE"; cada caractere precisa ser convertido para sua representação binária. Se usarmos ASCII, "T" é 0x54 em hexadecimal, enquanto "A" é 0x41, e assim por diante. O método de criptografia processará um byte de cada vez. Isso é representado na figura abaixo.

A criptografia simétrica resolve muitos problemas de segurança discutidos na sala de Princípios de Segurança. Digamos que Alice e Bob se encontraram e escolheram um algoritmo de criptografia e concordaram com uma chave específica. Assumimos que o algoritmo de criptografia selecionado é seguro e que a chave secreta é mantida em segredo. Vamos dar uma olhada no que podemos alcançar:

```vbnet
Confidencialidade: Se Eve interceptasse a mensagem criptografada, ela não seria capaz de recuperar o texto simples. Consequentemente, todas as mensagens trocadas entre Alice e Bob são confidenciais, desde que sejam enviadas criptografadas.
Integridade: Quando Bob recebe uma mensagem criptografada e a descriptografa com sucesso usando a chave acordada com Alice, Bob pode ter certeza de que ninguém poderia adulterar a mensagem durante a transmissão. Ao usar algoritmos de criptografia modernos e seguros, qualquer modificação mínima no texto cifrado impediria a descriptografia bem-sucedida ou levaria a um texto simples sem sentido.
Autenticidade: A capacidade de descriptografar o texto cifrado usando a chave secreta também comprova a autenticidade da mensagem, pois apenas Alice e Bob conhecem a chave secreta.
```

Estamos apenas começando, e sabemos como manter a confidencialidade, verificar a integridade e garantir a autenticidade das mensagens trocadas. Abordagens mais práticas e eficientes serão apresentadas em tarefas posteriores. A questão, por enquanto, é se isso é escalável.

Com Alice e Bob, precisávamos de uma chave. Se tivermos Alice, Bob e Charlie, precisamos de três chaves: uma para Alice e Bob, outra para Alice e Charlie e uma terceira para Bob e Charlie. No entanto, o número de chaves cresce rapidamente; a comunicação entre 100 usuários requer quase 5000 chaves secretas diferentes. (Se você estiver curioso sobre a matemática por trás disso, é 99 + 98 + 97 + ... + 1 = 4950).

Além disso, se um sistema for comprometido, será necessário criar novas chaves a serem usadas com os outros 99 usuários. Outro problema seria encontrar um canal seguro para trocar as chaves com todos os outros usuários. Obviamente, isso rapidamente sai de controle.

Na próxima tarefa, abordaremos a criptografia assimétrica. Um dos problemas resolvidos com a criptografia assimétrica é quando 100 usuários precisam compartilhar apenas 100 chaves para se comunicarem de forma segura. (Como explicado anteriormente, a criptografia simétrica exigiria cerca de 5000 chaves para garantir a comunicação para 100 usuários.)

Existem muitos programas disponíveis para criptografia simétrica. Vamos nos concentrar em dois, que são amplamente utilizados também para criptografia assimétrica:

```
GNU Privacy Guard
Projeto OpenSSL
```

GNU Privacy Guard

O GNU Privacy Guard, também conhecido como GnuPG ou GPG, implementa o padrão OpenPGP.

Podemos criptografar um arquivo usando o GnuPG (GPG) com o seguinte comando:

```bash
# GnuPG
gpg --symmetric --cipher-algo CIPHER message.txt   # onde CIPHER é o nome do algoritmo de criptografia
gpg --version   # Verificar os algoritmos suportados
gpg --armor --symmetric --cipher-algo CIPHER message.txt   # Criar saída em formato ASCII armoured

gpg --output original_message.txt --decrypt message.gpg   # Descriptografar usando o GnuPG

# OpenSSL Project
# O Projeto OpenSSL mantém o software OpenSSL.

# Criptografar usando OpenSSL
openssl aes-256-cbc -e -in message.txt -out encrypted_message

# Descriptografar o arquivo resultante
openssl aes-256-cbc -d -in encrypted_message -out original_message.txt

# Tornar a criptografia mais segura e resistente a ataques de força bruta
openssl aes-256-cbc -pbkdf2 -iter 10000 -e -in message.txt -out encrypted_message

# Descriptografar com iterações
openssl aes-256-cbc -pbkdf2 -iter 10000 -d -in encrypted_message -out original_message.txt

# Nas próximas perguntas, usaremos gpg e openssl na AttackBox para realizar a criptografia simétrica.
```

[[99 - Anexos/GDS Defence/attachments/5c387573-bdf3-4c0a-8f35-14872b7a2d76/introtocryptography(1).zip|introtocryptography(1).zip]]

## Answer the questions below

Decrypt the file `quote01` encrypted (using AES256) with the key `s!kR3T55` using `gpg`. What is the third word in the file?

R:waste

![[99 - Anexos/GDS Defence/attachments/714ce47f-9254-4f1f-b2e9-4c8c8c2be2b4/Untitled.png]]

Decrypt the file `quote02` encrypted (using AES256-CBC) with the key `s!kR3T55` using `openssl`. What is the third word in the file?

R: Science

Decrypt the file `quote03` encrypted (using CAMELLIA256) with the key `s!kR3T55` using `gpg`. What is the third word in the file?

R:Understand

## Asymmetric Encryption

A criptografia simétrica requer que os usuários encontrem um canal seguro para trocar chaves. Por canal seguro, estamos principalmente preocupados com a confidencialidade e integridade. Em outras palavras, precisamos de um canal onde nenhuma terceira parte possa interceptar e ler o tráfego; além disso, ninguém pode alterar as mensagens e dados enviados.

A criptografia assimétrica torna possível trocar mensagens criptografadas sem a necessidade de um canal seguro; precisamos apenas de um canal confiável. Por canal confiável, queremos dizer que estamos principalmente preocupados com a integridade do canal e não com a confidencialidade.

Ao usar um algoritmo de criptografia assimétrica, geramos um par de chaves: uma chave pública e uma chave privada. A chave pública é compartilhada com o mundo, ou mais especificamente, com as pessoas que desejam se comunicar conosco de forma segura. A chave privada deve ser armazenada com segurança, e nunca devemos permitir que alguém acesse. Além disso, não é viável derivar a chave privada mesmo conhecendo a chave pública.

Como funciona esse par de chaves?

Se uma mensagem é criptografada com uma chave, ela pode ser descriptografada com a outra. Em outras palavras:

- Se Alice criptografa uma mensagem usando a chave pública de Bob, ela só pode ser descriptografada usando a chave privada de Bob.
- Inversamente, se Bob criptografa uma mensagem usando sua chave privada, ela só pode ser descriptografada usando a chave pública de Bob.

Confidencialidade

Podemos usar a criptografia assimétrica para alcançar a confidencialidade, criptografando as mensagens usando a chave pública do destinatário. Nas duas figuras a seguir, podemos ver que:

Alice deseja garantir a confidencialidade em sua comunicação com Bob. Ela criptografa a mensagem usando a chave pública de Bob, e Bob as descriptografa usando sua chave privada. A chave pública de Bob é esperada estar publicada em um banco de dados público ou em seu site, por exemplo.

![[99 - Anexos/GDS Defence/attachments/6455f6d6-611a-4aa1-be0e-dbccb0045017/Untitled.png]]

Quando Bob deseja responder a Alice, ele criptografa suas mensagens usando a chave pública de Alice, e Alice pode descriptografá-las usando sua chave privada.

![[99 - Anexos/GDS Defence/attachments/92c7b341-ee66-41ee-8d20-f1d058721c53/Untitled.png]]

Em outras palavras, torna-se fácil comunicar-se com Alice e Bob, garantindo a confidencialidade das mensagens. A única exigência é que todas as partes tenham suas chaves públicas disponíveis para remetentes interessados.

Nota: Na prática, algoritmos de criptografia simétrica permitem operações mais rápidas do que a criptografia assimétrica; portanto, abordaremos mais tarde como podemos aproveitar o melhor dos dois mundos.

Integridade, Autenticidade e Irrefutabilidade

Além da confidencialidade, a criptografia assimétrica pode resolver questões de integridade, autenticidade e irrefutabilidade. Digamos que Bob queira fazer uma declaração e deseja que todos possam confirmar que essa declaração realmente veio dele. Bob precisa criptografar a mensagem usando sua chave privada; os destinatários podem descriptografá-la usando a chave pública de Bob. Se a mensagem for descriptografada com sucesso usando a chave pública de Bob, significa que a mensagem foi criptografada usando a chave privada de Bob. (Na prática, ele criptografaria um hash da mensagem original. Explicaremos isso mais tarde.)

Ser descriptografado com sucesso usando a chave pública de Bob leva a algumas conclusões interessantes.

![[99 - Anexos/GDS Defence/attachments/2dd25325-8b72-459a-8815-3eba2fc2dfc4/Untitled.png]]

O RSA recebeu seu nome de seus inventores, Rivest, Shamir e Adleman. Funciona da seguinte forma:

1. Escolha dois números primos aleatórios, p e q. Calcule N = p × q.
2. Escolha dois inteiros e e d tais que $e × d = 1 mod ϕ(N), onde ϕ(N) = N − p − q + 1$. Esta etapa nos permite gerar a chave pública (N,e) e a chave privada (N,d).
3. O remetente pode criptografar um valor x calculando y = xe mod N. (Módulo)
4. O destinatário pode descriptografar y calculando x = yd mod N. Note que yd = xed = xkϕ(N) + 1 = (xϕ(N))k × x = x. Esta etapa explica por que impomos uma restrição na escolha de e e d.

Não se preocupe se as equações matemáticas acima parecerem muito complicadas; você não precisa entender a matemática para usar o RSA, pois ela está prontamente disponível por meio de programas e bibliotecas de programação.

A segurança do RSA baseia-se na fatorização sendo um problema difícil. É fácil multiplicar p por q; no entanto, é demorado encontrar p e q dados N. Além disso, para que seja seguro, p e q devem ser números bastante grandes, por exemplo, cada um com 1024 bits (isso é um número com mais de 300 dígitos). É importante observar que o RSA depende da geração segura de números aleatórios, assim como outros algoritmos de criptografia assimétrica. Se um adversário puder adivinhar p e q, o sistema inteiro seria considerado inseguro.

Vamos considerar o seguinte exemplo prático.

1. Bob escolhe dois números primos: p = 157 e q = 199. Ele calcula N = 31243.
2. $Com ϕ(N) = N − p − q + 1 = 31243 − 157 − 199 + 1 = 30888$, Bob seleciona e = 163 e d = 379, onde e × d = 163 × 379 = 61777 e 61777 mod 30888 = 1. A chave pública é (31243,163) e a chave privada é (31243,379).
3. Digamos que o valor a ser criptografado seja x = 13, então Alice calcularia e enviaría y = xe mod N = 13163 mod 31243 = 16342.
4. Bob descriptografará o valor recebido calculando x = yd mod N = 16341379 mod 31243 = 13.

O exemplo anterior foi para entender melhor a matemática por trás disso. Para ver valores reais para p e q, vamos criar um par de chaves real usando uma ferramenta como openssl

```bash
user@TryHackMe$ openssl genrsa -out private-key.pem 2048user@TryHackMe$ openssl rsa -in private-key.pem -pubout -out public-key.pemwriting RSA key

user@TryHackMe$ cat public-key.pem-----BEGIN PUBLIC KEY-----
MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAymcAeYg1ohPQLHu7u9l1
UutN8bCP7r6czRX2zrQrpElYrm5mHERi1xweWEhTJ/0Q13FJcHLGtLbdQc0rGpOd
DnYJBuzrqXU2hC7E7dlqLsj63NPADqlOGYCGCWnm/HGM2WuVtDXqRitN4zeNKEWI
QmEctfucopZx5AVJ1vTn+qMv/0D6QU7Mm65MTSYg1SCRA0D0N9NLMj4rYlLOIr5q
5g3iunAE4tCROMcHf7fxWMuWdJTdtxTv7+4P5XGkWrWriO22JFHp9N22Fm96V9jH
7aASRkIZvQFmx+1dl7btZDhsm2ezU07LBabv9efj0gIwz6P3mTJVm+wxaDH6jiXB
dwIDAQAB
-----END PUBLIC KEY-----

user@TryHackMe$ openssl rsa -in private-key.pem -text -nooutPrivate-Key: (2048 bit, 2 primes)
modulus:
    00:ca:67:00:79:88:35:a2:13:d0:2c:7b:bb:bb:d9:
    75:52:eb:4d:f1:b0:8f:ee:be:9c:cd:15:f6:ce:b4:
    2b:a4:49:58:ae:6e:66:1c:44:62:d7:1c:1e:58:48:
    53:27:fd:10:d7:71:49:70:72:c6:b4:b6:dd:41:cd:
    2b:1a:93:9d:0e:76:09:06:ec:eb:a9:75:36:84:2e:
    c4:ed:d9:6a:2e:c8:fa:dc:d3:c0:0e:a9:4e:19:80:
    86:09:69:e6:fc:71:8c:d9:6b:95:b4:35:ea:46:2b:
    4d:e3:37:8d:28:45:88:42:61:1c:b5:fb:9c:a2:96:
    71:e4:05:49:d6:f4:e7:fa:a3:2f:ff:40:fa:41:4e:
    cc:9b:ae:4c:4d:26:20:d5:20:91:03:40:f4:37:d3:
    4b:32:3e:2b:62:52:ce:22:be:6a:e6:0d:e2:ba:70:
    04:e2:d0:91:38:c7:07:7f:b7:f1:58:cb:96:74:94:
    dd:b7:14:ef:ef:ee:0f:e5:71:a4:5a:b5:ab:88:ed:
    b6:24:51:e9:f4:dd:b6:16:6f:7a:57:d8:c7:ed:a0:
    12:46:42:19:bd:01:66:c7:ed:5d:97:b6:ed:64:38:
    6c:9b:67:b3:53:4e:cb:05:a6:ef:f5:e7:e3:d2:02:
    30:cf:a3:f7:99:32:55:9b:ec:31:68:31:fa:8e:25:
    c1:77
publicExponent: 65537 (0x10001)
privateExponent:
    10:fe:00:be:33:3f:3d:72:28:61:f3:a9:59:25:f2:
    81:99:9b:9b:94:d5:20:98:04:15:fb:a8:12:c6:71:
    7b:83:64:dc:90:0c:26:87:5f:3c:eb:f1:68:3b:fa:
    2f:3b:41:b4:b4:a0:13:be:af:0b:f0:e6:36:66:01:
    1e:64:12:25:6a:a7:6b:5b:6c:95:77:6f:b2:3d:32:
    ef:3c:f7:7b:22:08:5d:8d:b1:6c:09:ae:b2:d9:65:
    67:58:ea:b9:7a:d6:f6:51:df:e9:97:35:29:da:ec:
    d9:0c:8a:df:3c:a7:29:db:79:4b:95:ea:1a:84:42:
    df:7f:ca:29:2f:ba:62:02:37:05:c0:b0:c2:ff:42:
    6b:fb:e1:36:40:10:ae:11:0f:d8:87:2f:fe:10:2e:
    a4:60:de:ff:fe:c8:ab:0b:29:fa:6c:20:ec:87:33:
    46:c0:cd:96:36:cb:9b:ca:81:17:e5:c3:eb:34:b2:
    83:0f:52:cc:e9:68:bd:cb:d2:85:2f:fe:c4:47:76:
    df:94:69:ce:7b:8a:50:71:36:96:e6:35:fb:fb:b4:
    4a:ac:63:9b:9d:1b:bb:32:71:31:45:a2:25:33:cc:
    f7:a5:fb:9f:66:b1:4e:30:ce:9d:71:e8:fa:7d:5f:
    33:a0:c1:94:0a:b7:b7:f3:16:7e:4f:ad:89:3d:ba:
    51
prime1:
    00:e0:3d:87:b3:d3:1f:d2:c6:66:23:83:a5:95:d5:
    20:35:f8:d8:c0:94:cf:cc:d2:04:d4:e4:ef:cf:c2:
    94:00:10:cd:d1:4a:df:09:4e:7e:95:f8:70:08:b1:
    20:98:8a:e3:88:f7:cc:a8:32:62:32:68:f6:1f:c0:
    fb:c1:71:41:8c:21:a3:ff:20:e6:96:d0:6e:4b:66:
    61:08:d0:b7:26:48:27:62:a7:d3:ff:36:55:c8:e1:
    ab:91:48:90:fb:b5:b1:92:be:90:06:a8:40:1b:2a:
    2d:53:1e:87:fc:a7:8a:57:72:0b:e5:35:71:7b:dd:
    8c:e5:b5:ab:64:7c:37:c5:0d
prime2:
    00:e7:11:ac:50:f5:dc:16:cf:20:46:77:5d:ca:16:
    29:36:35:89:95:c0:f8:4b:42:ef:03:a0:f1:ce:2e:
    1b:da:55:a9:ff:5a:28:4d:78:c5:8a:e2:55:9b:94:
    b4:56:ec:ab:1b:dd:b8:07:be:dd:d5:0f:49:90:b3:
    ed:a2:d7:78:38:24:d5:9e:7d:a2:e8:8c:e0:2a:33:
    32:21:1f:0e:6b:aa:0b:b4:11:6a:bd:8f:d9:86:3f:
    ad:42:c8:bc:42:23:21:39:8d:0c:60:f2:ca:2a:00:
    0a:8e:de:fb:1a:3c:51:9d:f2:dc:0a:59:80:d6:a4:
    47:5c:02:a3:d0:30:1d:47:93
[...]
```

Executamos três comandos:

1. `openssl genrsa -out private-key.pem 2048`: Com o OpenSSL, utilizamos o comando `genrsa` para gerar uma chave privada RSA. Usando `out`, especificamos que a chave privada resultante é salva como `private-key.pem`. Adicionamos `2048` para especificar um tamanho de chave de 2048 bits.
2. `openssl rsa -in private-key.pem -pubout -out public-key.pem`: Usando o OpenSSL, especificamos que estamos utilizando o algoritmo RSA com a opção `rsa`. Indicamos que queríamos obter a chave pública usando `pubout`. Finalmente, configuramos a chave privada como entrada usando `in private-key.pem` e salvamos a saída usando `out public-key.pem`.
3. `openssl rsa -in private-key.pem -text -noout`: Estamos curiosos para ver as variáveis reais do RSA, então usamos `text -noout`. Os valores de p, q, N, e, e d são prime1, prime2, modulus, publicExponent e privateExponent, respectivamente.

Se já tivermos a chave pública do destinatário, podemos criptografar com o comando:

```bash
openssl pkeyutl -encrypt -in plaintext.txt -out ciphertext -inkey public-key.pem -pubin
```

O destinatário pode descriptografar usando o comando:

```bash
openssl pkeyutl -decrypt -in ciphertext -inkey private-key.pem -out decrypted.txt
```

### Answer the questions below

On the AttackBox, you can find the directory for this task located at `/root/Rooms/cryptographyintro/task03`; alternatively, you can use the task file from Task 2 to work on your own machine.

Bob has received the file `ciphertext_message` sent to him from Alice. You can find the key you need in the same folder. What is the first word of the original plaintext?

R:

Take a look at Bob’s private RSA key. What is the last byte of *p*?

R:

Take a look at Bob’s private RSA key. What is the last byte of *q*?

R:

## Diffie-Hellman Key Exchange

Alice e Bob podem se comunicar por meio de um canal inseguro. Por "inseguro", entendemos que há interceptadores que podem ler as mensagens trocadas nesse canal. Como Alice e Bob podem concordar sobre uma chave secreta em tal ambiente? Uma abordagem seria utilizar a troca de chaves de Diffie-Hellman.

Diffie-Hellman é um algoritmo de criptografia assimétrica. Ele permite a troca de um segredo por meio de um canal público. Vamos pular a explicação de aritmética modular e fornecer um exemplo numérico simples. Serão necessárias duas operações matemáticas: potência e módulo. xp, ou seja, x elevado à potência p, é x multiplicado por si mesmo p vezes. Além disso, x mod m, ou seja, x módulo m, é o resto da divisão de x por m.

- Alice e Bob concordam com q e g. Para que isso funcione, q deve ser um número primo, e g é um número menor que q que satisfaz certas condições. (Na aritmética modular, g é um gerador.) Neste exemplo, tomamos q = 29 e g = 3.
- Alice escolhe um número aleatório a menor que q. Ela calcula A = (ga) mod q. O número a deve ser mantido em segredo; no entanto, A é enviado para Bob. Vamos dizer que Alice escolhe o número a = 13 e calcula A = 313%29 = 19 e o envia para Bob.
- Bob escolhe um número aleatório b menor que q. Ele calcula B = (gb) mod q. Bob deve manter b em segredo; no entanto, ele envia B para Alice. Vamos considerar o caso em que Bob escolhe o número b = 15 e calcula B = 315%29 = 26. Ele procede a enviá-lo para Alice.
- Alice recebe B e calcula chave = Ba mod q. Exemplo numérico: chave = 2613 mod 29 = 10.
- Bob recebe A e calcula chave = Ab mod q. Exemplo numérico: chave = 1915 mod 29 = 10.

Podemos observar que Alice e Bob chegaram à mesma chave.

Embora um interceptador tenha aprendido os valores de q, g, A e B, eles não serão capazes de calcular a chave secreta que Alice e Bob trocaram. Os passos acima estão resumidos na figura abaixo.

![[99 - Anexos/GDS Defence/attachments/e6c8c2d6-5294-46aa-913a-49914295d868/Untitled.png]]

Embora os números que escolhemos facilitem encontrar a e b, mesmo sem usar um computador, exemplos do mundo real selecionariam um q com comprimento de 256 bits. Em números decimais, isso equivale a 115 com 75 zeros à direita (eu também não sei como ler isso, mas me disseram que é lido como 115 quatuorvigintilhões). Um q tão grande tornará impraticável encontrar a ou b, mesmo com o conhecimento de q, g, A e B.

Vamos dar uma olhada nos parâmetros reais do Diffie-Hellman. Podemos usar o openssl para gerá-los; precisamos especificar a opção dhparam para indicar que queremos gerar parâmetros Diffie-Hellman com o tamanho especificado em bits, como 2048 ou 4096.

No resultado do console abaixo, podemos visualizar o número primo P e o gerador G usando o comando openssl dhparam -in dhparams.pem -text -noout. (Isso é semelhante ao que fizemos com a chave privada RSA.)

```bash
user@TryHackMe$ openssl dhparam -out dhparams.pem 2048
Generating DH parameters, 2048 bit long safe prime
[...]
$ openssl dhparam -in dhparams.pem -text -noout
    DH Parameters: (2048 bit)
    P:   
        00:82:3b:9d:b5:29:31:f8:12:fe:21:e1:90:30:37:
        ac:d2:48:41:f7:d7:55:e5:d2:5d:dd:87:67:9e:bd:
        b3:97:df:05:a9:d2:d9:56:4f:66:b5:d9:d8:65:06:
        58:c3:8f:b3:0e:30:d2:9a:0b:c3:0a:56:8d:fc:0f:
        f2:e2:9e:4f:16:16:93:4e:b9:a4:c3:9c:09:2d:48:
        a2:ec:b6:97:92:63:a3:b4:75:36:3f:51:77:ca:ac:
        44:6d:99:eb:4d:4a:97:d5:4b:52:c8:07:f8:16:30:
        37:d3:b2:47:30:e6:4e:bc:6a:53:d1:9b:6a:4d:91:
        7a:4b:4f:af:3b:f0:ce:b9:ed:91:4d:8b:52:5a:3f:
        bb:6b:06:ae:32:95:7d:53:da:9b:ce:b0:ec:7d:81:
        25:05:d8:ce:ca:76:e7:d1:5a:31:13:d2:9f:62:b4:
        d5:ad:7d:cd:c9:ab:3d:28:e3:92:27:9f:f3:66:a0:
        be:61:49:cc:47:21:d8:e0:2c:e8:c6:35:4b:2f:ba:
        35:36:8f:bb:41:c6:89:b2:60:3c:62:bb:fe:bf:59:
        d3:7f:05:69:55:dc:61:1b:b4:bb:68:fa:65:1e:2e:
        46:2f:2d:21:62:d1:9f:a0:2b:aa:81:df:3a:f9:7d:
        0b:9d:0e:47:68:01:4f:6e:81:cc:4c:2a:91:fc:8c:
        f4:6f
    G:    2 (0x2)
```

O algoritmo de troca de chaves Diffie-Hellman permite que duas partes concordem sobre um segredo por meio de um canal inseguro. No entanto, a troca de chaves discutida está suscetível a um ataque de Homem do Meio (MitM); um invasor pode responder a Alice fingindo ser Bob e responder a Bob fingindo ser Alice. Abordaremos uma solução para esse problema na Tarefa 6.

### Answer the questions below

On the AttackBox, you can find the directory for this task located at `/root/Rooms/cryptographyintro/task04`; alternatively, you can use the task file from Task 2 to work on your own machine.

R:

A set of Diffie-Hellman parameters can be found in the file `dhparam.pem`. What is the size of the prime number in bits?

R:

What is the prime number’s last byte (least significant byte)?

R:

## Hashing

Uma função hash criptográfica é um algoritmo que recebe dados de tamanho arbitrário como entrada e retorna um valor de tamanho fixo, chamado de resumo da mensagem ou checksum, como saída. Por exemplo, o sha256sum calcula o resumo da mensagem SHA256 (Secure Hash Algorithm 256). SHA256, como o nome indica, retorna um checksum de tamanho 256 bits (32 bytes). Este checksum geralmente é escrito usando dígitos hexadecimais. Sabendo que um dígito hexadecimal representa 4 bits, o checksum de 256 bits pode ser representado por 64 dígitos hexadecimais.

No resultado do terminal abaixo, calculamos os valores de hash SHA256 para três arquivos de tamanhos diferentes: 4 bytes, 275 MB e 5,2 GB. Usando o sha256sum para calcular o resumo da mensagem para cada um dos três arquivos, obtemos três valores completamente diferentes que parecem aleatórios. Vale ressaltar que o comprimento do resumo da mensagem resultante ou checksum é o mesmo, não importa o quão pequeno ou grande seja o arquivo. Em particular, o arquivo abc.txt de quatro bytes e o arquivo de 5,2 GB resultaram em resumos de mensagem de comprimento igual, independentemente do tamanho do arquivo.

```bash
user@TryHackMe$ ls -lh
total 5.5G
-rw-r--r--. 1 strategos strategos    4  7月 21 12:46 abc.txt
-rw-r--r--. 1 strategos strategos 275M  2月 12 19:08 debian-hurd.img.tar.xz
-rw-r--r--. 1 strategos strategos 5.2G  4月 26 16:55 Win11_English_x64v1.iso
$ sha256sum *
c38bb113c89d8fec6475a9936411007c45563ecb7ce8acd5db7fb58c0872bda0  abc.txt
0317ff0150e0d64b70284b28c97bb788310585ea7ac46cc8139d5a3c850dea55  debian-hurd.img.tar.xz
4bc6c7e7c61af4b5d1b086c5d279947357cff45c2f82021bb58628c2503eb64e  Win11_English_x64v1.iso
```

Por que precisaríamos de uma função assim? Existem muitos usos, em particular:

- **Armazenamento de senhas:** Em vez de armazenar senhas em texto simples, é armazenado o hash da senha. Consequentemente, se ocorrer uma violação de dados, o invasor obterá uma lista de hashes de senhas em vez das senhas originais. (Na prática, as senhas também são "salgadas", como discutido em uma tarefa posterior.)
- **Detecção de modificações:** Qualquer modificação mínima no arquivo original levaria a uma mudança drástica no valor do hash, ou seja, no checksum.

No resultado do terminal a seguir, temos dois arquivos, text1.txt e text2.txt, que são quase idênticos, exceto por (literalmente) um bit ser diferente; as letras T e t são diferentes em um bit em sua representação ASCII. Mesmo que tenhamos invertido apenas um único bit, é evidente que os checksums SHA256 são completamente diferentes. Consequentemente, se usarmos um algoritmo de função hash seguro, podemos facilmente confirmar se ocorreram modificações. Isso pode ajudar a proteger contra tanto manipulações intencionais quanto erros na transferência de arquivos.

```bash
user@TryHackMe$ hexdump text1.txt -C
00000000  54 72 79 48 61 63 6b 4d  65 0a                    |TryHackMe.|
0000000a
$ hexdump text2.txt -C
00000000  74 72 79 48 61 63 6b 4d  65 0a                    |tryHackMe.|
0000000a
$ sha256sum text1.txt
f4616fd825a10ded9af58fbaee09f3e31751d15591f9323ea68b03a0e8ac3783  text1.txt
$ sha256sum text2.txt
9ffa3533ee33998aeb1df76026f8031c8af6ccabd8393eca002d5b7471a0b536  text2.txt
```

Alguns dos algoritmos de hash em uso e ainda considerados seguros são:

- SHA224, SHA256, SHA384, SHA512
- RIPEMD160

Algumas funções de hash mais antigas, como MD5 (Message Digest 5) e SHA-1, estão criptograficamente comprometidas. Quando dizemos comprometidas, queremos dizer que é possível gerar um arquivo diferente com o mesmo checksum de um determinado arquivo. Isso significa que podemos criar uma colisão de hash. Em outras palavras, um invasor pode criar uma nova mensagem com um checksum específico, e detectar a adulteração de arquivos ou mensagens não será possível.

O código de autenticação de mensagem baseado em hash (HMAC), em inglês, Hash-based message authentication code (HMAC), é um código de autenticação de mensagem (MAC) que utiliza uma chave criptográfica, além de uma função de hash.

De acordo com o RFC2104, o HMAC requer:

- Chave secreta
- Inner pad (ipad), uma string constante. (O RFC2104 utiliza o byte 0x36 repetido B vezes, onde o valor de B depende da função de hash escolhida.)
- Outer pad (opad), uma string constante. (O RFC2104 utiliza o byte 0x5C repetido B vezes.)

O cálculo do HMAC segue os seguintes passos, conforme mostrado na figura:

1. Anexar zeros à chave para que ela tenha comprimento B, ou seja, para que seu comprimento corresponda ao do ipad.
2. Usando a operação de OU exclusivo bit a bit (XOR), representada por ⊕, calcular key ⊕ ipad.
3. Anexar a mensagem à saída XOR do passo 2.
4. Aplicar a função de hash à sequência resultante de bytes (no passo 3).
5. Usando XOR, calcular key ⊕ opad.
6. Anexar a saída da função de hash do passo 4 à saída XOR do passo 5.
7. Aplicar a função de hash à sequência resultante de bytes (no passo 6) para obter o HMAC.

![[99 - Anexos/GDS Defence/attachments/ae4ff094-cde4-4c92-a42b-6128a6905569/Untitled.png]]

A figura acima representa os passos expressos na seguinte fórmula: H(K⊕opad, H(K⊕ipad, text)).

Para calcular o HMAC em um sistema Linux, você pode utilizar uma das ferramentas disponíveis, como hmac256 (ou sha224hmac, sha256hmac, sha384hmac e sha512hmac, onde a chave secreta é adicionada após a opção --key). Abaixo, mostramos um exemplo de cálculo do HMAC usando hmac256 e sha256hmac com duas chaves diferentes.

```bash
user@TryHackMe$ hmac256 s!Kr37 message.txt
3ec65b7e80c5bf2e623e52e0528f1c6a74f605b10616621ba1c22a89fb244e65  message.txt

user@TryHackMe$ hmac256 1234 message.txt
4b6a2783631180fca6128592e3d17fb5bff6b0e563ad8f1c6afc1050869e440f  message.txt

user@TryHackMe$ sha256hmac message.txt --key s!Kr37
3ec65b7e80c5bf2e623e52e0528f1c6a74f605b10616621ba1c22a89fb244e65  message.txt

user@TryHackMe$ sha256hmac message.txt --key 1234
4b6a2783631180fca6128592e3d17fb5bff6b0e563ad8f1c6afc1050869e440f  message.txt
```

### Answer the questions below

On the AttackBox, you can find the directory for this task located at `/root/Rooms/cryptographyintro/task05`; alternatively, you can use the task file from Task 2 to work on your own machine.

What is the SHA256 checksum of the file `order.json`?

R:
Open the file `order.json` and change the amount from `1000` to `9000`. What is the new SHA256 checksum?

R:

Using SHA256 and the key `3RfDFz82`, what is the HMAC of `order.txt`?

R:

## PKI and SSL/TLS

O uso de uma troca de chaves, como a troca de chaves de Diffie-Hellman, nos permite concordar sobre uma chave secreta sob os olhos e ouvidos de espionagens. Essa chave pode ser usada com um algoritmo de criptografia simétrica para garantir comunicação confidencial. No entanto, a troca de chaves que descrevemos anteriormente não é imune a ataques do tipo Homem do Meio (MitM). A razão para isso é que Alice não tem como garantir que está se comunicando com Bob, e Bob não tem como garantir que está se comunicando com Alice ao trocar a chave secreta.

Considere a figura abaixo. É um ataque contra a troca de chaves explicada na tarefa de Troca de Chaves de Diffie-Hellman. Os passos são os seguintes:

1. Alice e Bob concordam com q e g. Qualquer pessoa que estiver ouvindo no canal de comunicação pode ler esses dois valores, incluindo o atacante, Mallory.
2. Como ela normalmente faria, Alice escolhe uma variável aleatória a, calcula A ( A = (ga) mod q) e envia A para Bob. Mallory está aguardando esta etapa e escolheu uma variável aleatória m, calculando o respectivo M. Assim que Mallory recebe A, ela envia M para Bob, fingindo ser Alice.
3. Bob recebe M pensando que foi enviado por Alice. Bob já escolheu uma variável aleatória b e calculou o respectivo B; ele envia B para Alice. Da mesma forma, Mallory intercepta a mensagem, lê B e envia M para Alice.
4. Alice recebe M e calcula key = Ma mod q.
5. Bob recebe M e calcula key = Mb mod q.

Alice e Bob continuam a se comunicar, pensando que estão se comunicando diretamente, sem perceber que estão se comunicando com Mallory, que pode ler e modificar as mensagens antes de enviá-las ao destinatário pretendido.

![[99 - Anexos/GDS Defence/attachments/4b9ba14d-642c-4c07-b9e7-eb8e1a4ec817/Untitled.png]]

Essa suscetibilidade torna necessário algum mecanismo que permita confirmar a identidade da outra parte. Isso nos leva à Infraestrutura de Chave Pública (PKI).

Considere o caso em que você está navegando no site [example.org](http://example.org/) por meio de HTTPS. Como você pode ter certeza de que está de fato se comunicando com o(s) servidor(es) [example.org](http://example.org/)? Em outras palavras, como você pode ter certeza de que nenhum homem do meio interceptou os pacotes e os alterou antes de chegar até você? A resposta está no certificado do site.

A figura abaixo mostra a página que obtemos ao navegar em [example.org](http://example.org/). A maioria dos navegadores representa a conexão criptografada com algum tipo de ícone de cadeado. Esse ícone de cadeado indica que a conexão é segura via HTTPS com um certificado válido.

![[99 - Anexos/GDS Defence/attachments/2584cf42-23b7-47be-931e-a751d07c6ca3/Untitled.png]]

Até a data desta redação, [example.org](http://example.org/) utiliza um certificado assinado pela DigiCert Inc., como mostrado na figura abaixo. Em outras palavras, a DigiCert confirma que este certificado é válido (até uma determinada data).

![[99 - Anexos/GDS Defence/attachments/c194cc31-dced-42f1-a4fe-6df86bf3393b/Untitled.png]]

Para que um certificado seja assinado por uma autoridade de certificação, precisamos:

1. **Gerar uma Solicitação de Assinatura de Certificado (CSR):** Você cria um certificado e envia sua chave pública para ser assinada por uma terceira parte.
2. **Enviar seu CSR para uma Autoridade de Certificação (CA):** O objetivo é que a CA assine o seu certificado. A solução alternativa e geralmente insegura seria autenticar o próprio certificado.

Para que isso funcione, o destinatário deve reconhecer e confiar na CA que assinou o certificado. E, como esperaríamos, nosso navegador confia na DigiCert Inc como uma autoridade de certificação; caso contrário, teria emitido um aviso de segurança em vez de prosseguir para o site solicitado.

![[99 - Anexos/GDS Defence/attachments/a3cb975b-c5c4-4238-ab24-3a279674de81/Untitled.png]]

Você pode usar o OpenSSL para gerar uma solicitação de assinatura de certificado com o comando `openssl req -new -nodes -newkey rsa:4096 -keyout key.pem -out cert.csr`. Utilizamos as seguintes opções:

- `req -new`: cria uma nova solicitação de assinatura de certificado
- `nodes`: salva a chave privada sem uma senha
- `newkey`: gera uma nova chave privada
- `rsa:4096`: gera uma chave RSA com tamanho de 4096 bits
- `keyout`: especifica onde salvar a chave
- `out`: salva a solicitação de assinatura de certificado

Em seguida, você será solicitado a responder a uma série de perguntas, conforme mostrado na saída do console abaixo.

```bash
user@TryHackMe$ openssl req -new -nodes -newkey rsa:4096 -keyout key.pem -out cert.csr
[...]
-----
You are about to be asked to enter information that will be incorporated
into your certificate request.
What you are about to enter is what is called a Distinguished Name or a DN.
There are quite a few fields but you can leave some blank
For some fields there will be a default value,
If you enter '.', the field will be left blank.
-----
Country Name (2 letter code) [XX]:UK
State or Province Name (full name) []:London
Locality Name (eg, city) [Default City]:London
[...]
```

Uma vez que o arquivo CSR está pronto, você pode enviá-lo para uma Autoridade de Certificação (CA) de sua escolha para ser assinado e pronto para ser usado em seu servidor.

Quando o cliente, ou seja, o navegador, recebe um certificado assinado em que confia, ocorre o aperto de mão SSL/TLS. O objetivo seria concordar sobre os cifradores e a chave secreta.

Acabamos de descrever como a Infraestrutura de Chave Pública (PKI) se aplica à web e aos certificados SSL/TLS. Um terceiro confiável é necessário para que o sistema seja escalável.

Para fins de teste, criamos um certificado autoassinado. Por exemplo, o seguinte comando gerará um certificado autoassinado:

```bash
openssl req -x509 -newkey -nodes rsa:4096 -keyout key.pem -out cert.pem -sha256 -days 365
```

O `-x509` indica que queremos gerar um certificado autoassinado em vez de uma solicitação de certificado. O `-sha256` especifica o uso da função hash SHA-256. Ele será válido por um ano, pois adicionamos `-days 365`.

Para responder às perguntas abaixo, você precisa inspecionar o arquivo de certificado `cert.pem` no diretório `task06`. Você pode usar o seguinte comando para visualizar seu certificado:

```bash
openssl x509 -in cert.pem -text
```

### Answer the questions below

On the AttackBox, you can find the directory for this task located at `/root/Rooms/cryptographyintro/task06`; alternatively, you can use the task file from Task 2 to work on your own machine.

What is the size of the public key in bits?

R:

Till which year is this certificate valid?

R:

## Authenticating with Passwords

Vamos ver como a criptografia pode ajudar a aumentar a segurança de senhas. Com a PKI e o SSL/TLS, podemos nos comunicar com qualquer servidor e fornecer nossas credenciais de login, garantindo que ninguém possa ler nossas senhas enquanto elas se movem pela rede. Isso é um exemplo de proteção de dados em trânsito. Vamos explorar como podemos proteger senhas enquanto estão armazenadas em um banco de dados, ou seja, dados em repouso.

O método menos seguro seria salvar o nome de usuário e a senha em um banco de dados. Dessa forma, qualquer violação de dados exporia as senhas dos usuários. Nenhum esforço seria necessário além de ler o banco de dados que contém as senhas.

| Username | password |
| --- | --- |
| `alice` | `qwerty` |
| `bob` | `dragon` |
| `charlie` | `princess` |

A abordagem aprimorada seria salvar o nome de usuário e uma versão hash da senha em um banco de dados. Dessa forma, uma violação de dados exporia as versões hash das senhas. Como uma função de hash é irreversível, o atacante precisa continuar tentando senhas diferentes para encontrar aquela que resultaria no mesmo hash. A tabela abaixo mostra o MD5 das senhas. (Escolhemos MD5 apenas para manter o campo de senha pequeno para o exemplo; caso contrário, teríamos usado SHA256 ou algo mais seguro.)

Nesta tabela abaixo, os valores em "Password Hash" são os hashes MD5 correspondentes às senhas associadas aos respectivos usuários. Lembre-se de que o MD5 é considerado obsoleto e não seguro para aplicações criptográficas mais avançadas. Em ambientes reais, algoritmos de hash mais seguros, como SHA256 ou bcrypt, seriam preferidos.

| Username | Hash(Password) |
| --- | --- |
| `alice` | `d8578edf8458ce06fbc5bb76a58c5ca4` |
| `bob` | `8621ffdbc5698829397d97767ac13db3` |
| `charlie` | `8afa847f50a716e64932d995c8e7435a` |

A abordagem anterior parece segura; no entanto, a disponibilidade de tabelas arco-íris tornou essa abordagem insegura. Uma tabela arco-íris contém uma lista de senhas juntamente com seu valor de hash. Portanto, o atacante só precisa procurar o hash para recuperar a senha. Por exemplo, seria fácil procurar d8578edf8458ce06fbc5bb76a58c5ca4 para descobrir a senha original de Alice. Consequentemente, precisamos encontrar abordagens mais seguras para salvar senhas com segurança; podemos adicionar um "salt" (sal). Um salt é um valor aleatório que podemos anexar à senha antes de hashá-la. Um exemplo é mostrado abaixo.

Aqui, o "Password Salt" é um valor aleatório associado a cada usuário, e o "Password Hash" é o resultado da concatenação do "Password Salt" com a senha original e, em seguida, aplicando uma função de hash (neste caso, MD5). Isso torna as tabelas arco-íris muito menos eficazes, já que o atacante agora teria que gerar tabelas arco-íris únicas para cada combinação de senha e salt.

| Username | Hash(Password + Salt) | Salt |
| --- | --- | --- |
| `alice` | `8a43db01d06107fcad32f0bcfa651f2f` | `12742` |
| `bob` | `aab2b680e6a1cb43c79180b3d1a38beb` | `22861` |
| `charlie` | `3a40d108a068cdc8e7951b82d312129b` | `16056` |

### Answer the questions below

You were auditing a system when you discovered that the MD5 hash of the admin password is `3fc0a7acf087f549ac2b266baf94b8b1`. What is the original password?

R:

## Cryptography and Data - Example

Nesta tarefa, gostaríamos de explorar o que acontece quando fazemos login em um site via HTTPS.

1. O cliente solicita o certificado SSL/TLS do servidor.
2. O servidor envia o certificado SSL/TLS para o cliente.
3. O cliente confirma que o certificado é válido.

O papel da criptografia começa com a verificação do certificado. Para que um certificado seja considerado válido, ele precisa ser assinado. Assinar significa que o hash do certificado é criptografado com a chave privada de uma terceira parte confiável; o hash criptografado é anexado ao certificado.

Se a terceira parte for confiável, o cliente usará a chave pública da terceira parte para descriptografar o hash criptografado e compará-lo com o hash do certificado. No entanto, se a terceira parte não for reconhecida, a conexão não prosseguirá automaticamente.

Depois que o cliente confirma que o certificado é válido, é iniciado um aperto de mão SSL/TLS. Este aperto de mão permite que o cliente e o servidor concordem sobre a chave secreta e o algoritmo de criptografia simétrica, entre outras coisas. A partir deste ponto, toda a comunicação da sessão relacionada será criptografada usando criptografia simétrica.

O passo final seria fornecer as credenciais de login. O cliente usa a sessão SSL/TLS criptografada para enviá-las ao servidor. O servidor recebe o nome de usuário e a senha e precisa confirmar que correspondem.

Seguindo as diretrizes de segurança, esperamos que o servidor salve uma versão hash da senha após anexar um "salt" (sal) aleatório a ela. Dessa forma, se o banco de dados for comprometido, as senhas serão difíceis de recuperar.

## Conclusion

A criptografia é um tópico amplo. Neste contexto, procuramos focar nos conceitos principais que ajudariam você a compreender os termos comumente usados na criptografia. Este conhecimento é fundamental para entender as opções de configuração de sistemas que utilizam criptografia e hash.

![[99 - Anexos/GDS Defence/attachments/c84ec768-e012-4d7d-80a6-b212f6e19e72/Untitled.png]]
