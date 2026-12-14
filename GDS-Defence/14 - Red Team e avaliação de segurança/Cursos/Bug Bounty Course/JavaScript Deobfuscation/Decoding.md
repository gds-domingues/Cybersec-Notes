---
tipo: curso
notion_id: 1c3b843c69aa8100a696e30d2505483e
fonte_url: https://app.notion.com/p/1c3b843c69aa8100a696e30d2505483e
titulo_original: Decoding
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- JavaScript Deobfuscation
- Java Deobfuscation Notes
tags_originais:
- Examples
ultima_edicao_origem: '2025-03-27T17:42:17.388Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/JavaScript Deobfuscation/Java Deobfuscation Notes/Decoding 1c3b843c69aa8100a696e30d2505483e.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Bug Bounty Course
modulo: JavaScript Deobfuscation
---
# Decoding

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#JavaScript Deobfuscation|Bug Bounty Course]]

Tags: Examples
Página: 9

Depois de fazer o exercício na seção anterior, obtivemos um bloco estranho de texto que parece estar codificado:
Decodificação

```
Gabriel D@htb[/htb]$ curl http:/SERVER_IP:PORT/serial.php -X POST -d "param1=sample"

ZG8gdGhlIGV4ZXJjaXNlLCBkb24ndCBjb3B5IGFuZCBwYXN0ZSA7KQo=
```

**Este é outro aspecto importante da ofuscação que mencionamos em** *More Obfuscation* **na seção** *Advanced Obfuscation*. **Muitas técnicas podem ofuscar ainda mais o código e torná-lo menos legível para humanos e menos detectável por sistemas. Por essa razão, frequentemente encontramos códigos ofuscados contendo blocos de texto codificados que são decodificados durante a execução. Vamos cobrir 3 dos métodos de codificação de texto mais comumente usados:**

- **base64**
- **hex**
- **rot13**

**Base64**

**A codificação base64 geralmente é usada para reduzir o uso de caracteres especiais, pois qualquer caractere codificado em base64 seria representado em caracteres alfanuméricos, além de** `+` **e** `/` **apenas. Independentemente da entrada, mesmo que esteja em formato binário, a string resultante codificada em base64 usaria apenas esses caracteres.**

**Identificando Base64**

**Strings codificadas em base64 são facilmente identificadas, pois contêm apenas caracteres alfanuméricos. No entanto, a característica mais distintiva do base64 é seu preenchimento usando caracteres** `=`. **O comprimento das strings codificadas em base64 deve ser múltiplo de 4. Se a saída resultante tiver apenas 3 caracteres, por exemplo, um** `=` **extra é adicionado como preenchimento e assim por diante.**

**Codificando em Base64**

**Para codificar qualquer texto em base64 no Linux, podemos usar o comando** `echo` **e encadeá-lo com** `| base64`: **Decodificação**

```
Gabriel D@htb[/htb]$ echo <https://www.hackthebox.eu/> | base64

aHR0cHM6Ly93d3cuaGFja3RoZWJveC5ldS8K
```

**Decodificando Base64**

**Se quisermos decodificar qualquer string codificada em base64, podemos usar o comando** `base64 -d`, **como segue:** **Decodificação**

```
Gabriel D@htb[/htb]$ echo aHR0cHM6Ly93d3cuaGFja3RoZWJveC5ldS8K | base64 -d

<https://www.hackthebox.eu/>
```

**Hex**

**Outro método comum de codificação é a codificação hexadecimal, que codifica cada caractere na sua ordem hexadecimal na tabela ASCII. Por exemplo, a é 61 em hexadecimal, b é 62, c é 63, e assim por diante. Você pode encontrar a tabela ASCII completa no Linux usando o comando** `man ascii`.

**Identificando Hex**

**Qualquer string codificada em hexadecimal será composta apenas de caracteres hexadecimais, que são 16 caracteres: 0-9 e a-f. Isso torna a identificação de strings codificadas em hexadecimal tão fácil quanto a identificação de strings codificadas em base64.**

**Codificando em Hex**

**Para codificar qualquer string em hexadecimal no Linux, podemos usar o comando** `xxd -p`: **Decodificação**

```
Gabriel D@htb[/htb]$ echo <https://www.hackthebox.eu/> | xxd -p

68747470733a2f2f7777772e6861636b746865626f782e65752f0a
```

**Decodificando Hex**

**Para decodificar uma string codificada em hexadecimal, podemos usar o comando** `xxd -p -r`: **Decodificação**

```
Gabriel D@htb[/htb]$ echo 68747470733a2f2f7777772e6861636b746865626f782e65752f0a | xxd -p -r

<https://www.hackthebox.eu/>
```

**Caesar/Rot13**

**Outro método comum - e muito antigo - de codificação é a cifra de César, que desloca cada letra por um número fixo. Por exemplo, deslocar por 1 caractere faz com que a se torne b, e b se torne c, e assim por diante. Muitas variações da cifra de César usam um número diferente de deslocamentos, sendo o mais comum o** `rot13`, **que desloca cada caractere 13 vezes para frente.**

**Identificando Caesar/Rot13**

**Embora esse método de codificação faça qualquer texto parecer aleatório, ainda é possível identificá-lo porque cada caractere é mapeado para um caractere específico. Por exemplo, em rot13,** `http://www` **se torna** `uggc://jjj`, **o que ainda mantém algumas semelhanças e pode ser reconhecido como tal.**

**Codificando em Rot13**

**Não há um comando específico no Linux para fazer a codificação rot13. No entanto, é bastante fácil criar nosso próprio comando para fazer o deslocamento de caracteres:** **Decodificação**

```
Gabriel D@htb[/htb]$ echo <https://www.hackthebox.eu/> | tr 'A-Za-z' 'N-ZA-Mn-za-m'

uggcf://jjj.unpxgurobk.rh/
```

**Decodificando Rot13**

**Podemos usar o mesmo comando anterior para decodificar rot13 também:** **Decodificação**

```
Gabriel D@htb[/htb]$ echo uggcf://jjj.unpxgurobk.rh/ | tr 'A-Za-z' 'N-ZA-Mn-za-m'

<https://www.hackthebox.eu/>
```

**Outra opção para codificar/decodificar rot13 seria usar uma ferramenta online, como rot13.**

**Outros Tipos de Codificação**

**Existem centenas de outros métodos de codificação que podemos encontrar online. Embora estes sejam os mais comuns, às vezes nos deparamos com outros métodos de codificação, que podem exigir alguma experiência para identificar e decodificar.**

**Se você enfrentar algum tipo similar de codificação, primeiro tente determinar o tipo de codificação e, em seguida, procure ferramentas online para decodificá-lo.**

**Algumas ferramentas podem nos ajudar a determinar automaticamente o tipo de codificação, como** *Cipher Identifier*. **Tente as strings codificadas acima com o** *Cipher Identifier*, **para ver se ele pode identificar corretamente o método de codificação.**

**Além da codificação, muitas ferramentas de ofuscação utilizam criptografia, que é a codificação de uma string usando uma chave, o que pode tornar o código ofuscado muito difícil de reverter e desofuscar, especialmente se a chave de descriptografia não estiver armazenada dentro do próprio script.**
