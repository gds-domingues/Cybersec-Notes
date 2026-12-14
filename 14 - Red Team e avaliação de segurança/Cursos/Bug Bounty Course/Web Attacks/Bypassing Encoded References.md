---
tipo: curso
notion_id: 1c3b843c69aa8178b30df705c6a115ef
fonte_url: https://app.notion.com/p/1c3b843c69aa8178b30df705c6a115ef
titulo_original: Bypassing Encoded References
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
ultima_edicao_origem: '2025-03-27T17:41:10.472Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/seguranca-web
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Web Attacks/Web Attacks Notes/Bypassing Encoded References 1c3b843c69aa8178b30df705c6a115ef.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Bug Bounty Course
modulo: Web Attacks
---
# Bypassing Encoded References

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Web Attacks|Bug Bounty Course]]

Tags: Insecure Direct Object References (IDOR)
Página: 9

### Explorando Referências Codificadas em Vulnerabilidades IDOR

Na seção anterior, vimos um exemplo de IDOR que usa IDs de funcionários em texto claro, facilitando a enumeração. Em alguns casos, as aplicações web codificam ou criptografam suas referências de objetos, tornando a enumeração mais difícil, mas ainda pode ser possível.

Vamos voltar ao aplicativo de gerenciamento de funcionários para testar a funcionalidade de Contratos:

![[99 - Anexos/GDS Defence/attachments/9433e4d7-2153-4d27-a079-db4ceff87c4a/Untitled.png]]

Se clicarmos no arquivo `Employment_contract.pdf`, ele começa a ser baixado. A requisição interceptada no Burp aparece da seguinte forma:

![[99 - Anexos/GDS Defence/attachments/3cf93ed1-9d47-4e6e-b47f-1dbebc5d30d1/Untitled.png]]

Vemos que está enviando uma requisição POST para `download.php` com os seguintes dados:

```php
contract=cdd96d3cc73d1dbdaffa03cc6cd7339b
```

Usar um script `download.php` para baixar arquivos é uma prática comum para evitar links diretos para arquivos, o que pode ser explorável com vários ataques web. Neste caso, a aplicação web não está enviando a referência direta em texto claro, mas parece estar criptografando-a em um formato md5. Hashes são funções unidirecionais, então não podemos decodificá-los para ver seus valores originais.

Podemos tentar fazer o hash de vários valores, como `uid`, `username`, `filename` e muitos outros, e ver se algum dos hashes md5 coincide com o valor acima. Se encontrarmos uma correspondência, podemos replicá-la para outros usuários e coletar seus arquivos. Por exemplo, vamos tentar comparar o hash md5 do nosso `uid` e ver se coincide com o hash acima:

### Bypass de Referências Codificadas

```bash
$ echo -n 1 | md5sum

c4ca4238a0b923820dcc509a6f75849b -
```

Infelizmente, os hashes não coincidem. Podemos tentar isso com vários outros campos, mas nenhum deles corresponde ao nosso hash. Em casos avançados, também podemos utilizar Burp Comparer e fuzzar vários valores, comparando cada um com nosso hash para ver se encontramos alguma correspondência. Neste caso, o hash md5 pode ser para um valor único ou uma combinação de valores, o que seria muito difícil de prever, tornando essa referência direta uma Referência Segura a Objetos Diretos. No entanto, há uma falha fatal nesta aplicação web.

### Divulgação de Funções

Como a maioria das aplicações web modernas são desenvolvidas usando frameworks JavaScript, como Angular, React ou Vue.js, muitos desenvolvedores web podem cometer o erro de realizar funções sensíveis no front-end, o que as expõe aos atacantes. Por exemplo, se o hash acima estivesse sendo calculado no front-end, podemos estudar a função e então replicar o que ela está fazendo para calcular o mesmo hash. Felizmente para nós, esse é precisamente o caso nesta aplicação web.

Se olharmos para o link no código fonte, vemos que está chamando uma função JavaScript com `javascript:downloadContract('1')`. Olhando para a função `downloadContract()` no código fonte, vemos o seguinte:

```jsx
function downloadContract(uid) {
    $.redirect("/download.php", {
        contract: CryptoJS.MD5(btoa(uid)).toString(),
    }, "POST", "_self");
}
```

Esta função parece estar enviando uma requisição POST com o parâmetro `contract`, que é o que vimos acima. O valor que está enviando é um hash md5 usando a biblioteca CryptoJS, o que também corresponde à requisição que vimos anteriormente. Então, a única coisa que resta ver é qual valor está sendo hashado.

Neste caso, o valor sendo hashado é `btoa(uid)`, que é a string codificada em base64 da variável `uid`, que é um argumento de entrada para a função. Voltando ao link anterior onde a função foi chamada, vemos que está chamando `downloadContract('1')`. Então, o valor final usado na requisição POST é a string codificada em base64 de `1`, que foi então hashada com md5.

Podemos testar isso codificando em base64 nosso `uid=1`, e então hashando-o com md5, da seguinte forma:

```bash
$ echo -n 1 | base64 -w 0 | md5sum

cdd96d3cc73d1dbdaffa03cc6cd7339b -
```

Dica: Estamos usando a flag `-n` com `echo`, e a flag `-w 0` com `base64`, para evitar adicionar quebras de linha, a fim de calcular o hash md5 do mesmo valor, sem hash de quebras de linha, pois isso mudaria o hash md5 final.

Como podemos ver, esse hash corresponde ao hash na nossa requisição, o que significa que conseguimos reverter a técnica de hashing usada nas referências de objetos, transformando-as em IDORs. Com isso, podemos começar a enumerar os contratos de outros funcionários usando o mesmo método de hashing que usamos acima. Antes de continuar, tente escrever um script semelhante ao que usamos na seção anterior para enumerar todos os contratos.

### Enumeração em Massa

Mais uma vez, vamos escrever um script bash simples para recuperar todos os contratos de funcionários. Mais frequentemente, este é o método mais fácil e eficiente de enumerar dados e arquivos através de vulnerabilidades IDOR. Em casos mais avançados, podemos utilizar ferramentas como Burp Intruder ou ZAP Fuzzer, mas um simples script bash deve ser o melhor curso para nosso exercício.

Podemos começar calculando o hash para cada um dos primeiros dez funcionários usando o mesmo comando anterior enquanto usamos `tr -d` para remover os caracteres `-` finais, como segue:

```bash
$ for i in {1..10}; do echo -n $i | base64 -w 0 | md5sum | tr -d ' -'; done

cdd96d3cc73d1dbdaffa03cc6cd7339b
0b7e7dee87b1c3b98e72131173dfbbbf
0b24df25fe628797b3a50ae0724d2730
f7947d50da7a043693a592b4db43b0a1
8b9af1f7f76daf0f02bd9c48c4a2e3d0
006d1236aee3f92b8322299796ba1989
b523ff8d1ced96cef9c86492e790c2fb
d477819d240e7d3dd9499ed8d23e7158
3e57e65a34ffcb2e93cb545d024f5bde
5d4aace023dc088767b4e08c79415dcd
```

Em seguida, podemos fazer uma requisição POST para `download.php` com cada um dos hashes acima como o valor do parâmetro `contract`, o que nos dará nosso script final:

```bash
#!/bin/bash

for i in {1..10}; do
    for hash in $(echo -n $i | base64 -w 0 | md5sum | tr -d ' -'); do
        curl -sOJ -X POST -d "contract=$hash" http://SERVER_IP:PORT/download.php
    done
done
```

Com isso, podemos executar o script, e ele deverá baixar todos os contratos para os funcionários 1-10:

```bash
$ bash ./exploit.sh
$ ls -1

contract_006d1236aee3f92b8322299796ba1989.pdf
contract_0b24df25fe628797b3a50ae0724d2730.pdf
contract_0b7e7dee87b1c3b98e72131173dfbbbf.pdf
contract_3e57e65a34ffcb2e93cb545d024f5bde.pdf
contract_5d4aace023dc088767b4e08c79415dcd.pdf
contract_8b9af1f7f76daf0f02bd9c48c4a2e3d0.pdf
contract_b523ff8d1ced96cef9c86492e790c2fb.pdf
contract_cdd96d3cc73d1dbdaffa03cc6cd7339b.pdf
contract_d477819d240e7d3dd9499ed8d23e7158.pdf
contract_f7947d50da7a043693a592b4db43b0a1.pdf
```

Como podemos ver, ao reverter a técnica de hashing usada nas referências de objetos, agora podemos explorar com sucesso a vulnerabilidade IDOR para recuperar todos os contratos de outros usuários.
