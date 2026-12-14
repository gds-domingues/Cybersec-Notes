---
tipo: curso
notion_id: 1c3b843c69aa81b08804e1de81e1425f
fonte_url: https://app.notion.com/p/1c3b843c69aa81b08804e1de81e1425f
titulo_original: Basic Bypasses
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- File Inclusion
- File Inclusion Notes
tags_originais:
- File Disclosure
ultima_edicao_origem: '2025-03-27T17:41:10.477Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/File Inclusion/File Inclusion Notes/Basic Bypasses 1c3b843c69aa81b08804e1de81e1425f.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Bug Bounty Course
modulo: File Inclusion
---
# Basic Bypasses

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#File Inclusion|Bug Bounty Course]]

Tags: File Disclosure
Página: 3

Na seção anterior, vimos vários tipos de ataques que podemos usar para diferentes tipos de vulnerabilidades de LFI. Em muitos casos, podemos estar enfrentando uma aplicação web que aplica várias proteções contra inclusão de arquivos, então nossas cargas úteis de LFI normais não funcionariam. No entanto, a menos que a aplicação web esteja devidamente protegida contra entradas maliciosas de LFI, podemos ser capazes de contornar as proteções e alcançar a inclusão de arquivos.

**Filtros de Travessia de Caminho Não Recursivos**
Um dos filtros mais básicos contra LFI é um filtro de busca e substituição, onde simplesmente remove substrings de (../) para evitar travessias de caminho. Por exemplo:

```php
$language = str_replace('../', '', $_GET['language']);
```

O código acima supostamente impede a travessia de caminho e, portanto, torna o LFI inútil. Se tentarmos as cargas úteis de LFI que tentamos na seção anterior, obteremos o seguinte:

```bash
http://<IP_DO_SERVIDOR>:<PORT>/index.php?language=../../../../etc/passwd
```

Vemos que todas as substrings ../ foram removidas, resultando em um caminho final sendo ./languages/etc/passwd. No entanto, esse filtro é muito inseguro, pois não está removendo recursivamente a substring ../, pois é executado uma única vez na string de entrada e não aplica o filtro na string de saída. Por exemplo, se usarmos ....// como nossa carga útil, o filtro removeria ../ e a string de saída seria ../, o que significa que ainda podemos realizar a travessia de caminho. Vamos tentar aplicar essa lógica para incluir /etc/passwd novamente:

```perl
http://<IP_DO_SERVIDOR>:<PORT>/index.php?language=....//....//....//....//etc/passwd
```

Como podemos ver, a inclusão foi bem-sucedida desta vez, e conseguimos ler /etc/passwd com sucesso. A substring ....// não é o único bypass que podemos usar, pois podemos usar ..././ ou ..../ e várias outras cargas úteis recursivas de LFI. Além disso, em alguns casos, escapar o caractere de barra (/), pode funcionar para evitar filtros de travessia de caminho (por exemplo, ..../), ou adicionar barras extras (por exemplo, ....////).

**Codificação**
Alguns filtros web podem prevenir filtros de entrada que incluem certos caracteres relacionados a LFI, como um ponto . ou uma barra / usada para travessias de caminho. No entanto, alguns desses filtros podem ser contornados por meio da codificação URL da nossa entrada, de modo que não inclua mais esses caracteres proibidos, mas ainda seja decodificada de volta para nossa string de travessia de caminho assim que alcançar a função vulnerável. Os filtros principais do PHP nas versões 5.3.4 e anteriores eram especificamente vulneráveis a esse bypass, mas mesmo em versões mais recentes podemos encontrar filtros personalizados que podem ser contornados através da codificação URL.

Se a aplicação web alvo não permitir . e / na nossa entrada, podemos codificar URL ../ em %2e%2e%2f, o que pode contornar o filtro. Para isso, podemos usar qualquer utilitário de codificação URL online ou usar a ferramenta Burp Suite Decoder, como segue: burp_url_encode

Nota: Para que isso funcione, devemos codificar URL todos os caracteres, incluindo os pontos. Alguns codificadores URL podem não codificar pontos, pois são considerados parte do esquema URL.

Vamos tentar usar essa carga útil de LFI codificada contra nossa aplicação web vulnerável que filtra strings ../:

```perl
<SERVER_IP>:<PORT>/index.php?language=%2e%2e%2f%2e%2e%2f%2e%2e%2f%2e%2e%2f%65%74%63%2f%70%61%73%73%77%64
```

Como podemos ver, também conseguimos contornar o filtro e usar a travessia de caminho para ler /etc/passwd. Além disso, também podemos usar o Burp Decoder para codificar a string codificada mais uma vez para ter uma string codificada dupla, o que pode contornar outros tipos de filtros.

Você pode se referir ao módulo de Injeções de Comando para saber mais sobre como contornar vários caracteres proibidos, pois as mesmas técnicas podem ser usadas com LFI também.

**Caminhos Aprovados**
Algumas aplicações web também podem usar Expressões Regulares para garantir que o arquivo incluído esteja em um caminho específico. Por exemplo, a aplicação web com a qual estamos lidando pode aceitar apenas caminhos que estejam no diretório ./languages, como segue:

```php
if(preg_match('/^\.\/languages\/.+$/', $_GET['language'])) {
    include($_GET['language']);
} else {
    echo 'Caminho ilegal especificado!';
}
```

Para encontrar o caminho aprovado, podemos examinar as solicitações enviadas pelos formulários existentes e ver qual caminho eles usam para a funcionalidade normal da web. Além disso, podemos fuzzar diretórios web sob o mesmo caminho e tentar diferentes até encontrarmos uma correspondência. Para contornar isso, podemos usar a travessia de caminho e começar nossa carga útil com o caminho aprovado e, em seguida, usar ../ para voltar ao diretório raiz e ler o arquivo que especificarmos, como segue:

```ruby
<SERVER_IP>:<PORT>/index.php?language=./languages/../../../../etc/passwd
```

Algumas aplicações web podem aplicar esse filtro junto com um dos filtros anteriores, então podemos combinar ambas as técnicas começando nossa carga útil com o caminho aprovado e, em seguida, codificar URL nossa carga útil ou usar carga útil recursiva.

Nota: Todas as técnicas mencionadas até agora devem funcionar com qualquer vulnerabilidade LFI, independentemente da linguagem de desenvolvimento ou framework de back-end.

**Extensão Anexada**
Conforme discutido na seção anterior, algumas aplicações web adicionam uma extensão à nossa string de entrada (por exemplo, .php), para garantir que o arquivo incluído esteja na extensão esperada. Com versões modernas do PHP, podemos não conseguir contornar isso e seremos restritos a apenas ler arquivos nessa extensão, o que ainda pode ser útil, como veremos na próxima seção (por exemplo, para ler o código-fonte).

Existem algumas outras técnicas que podemos usar, mas elas são obsoletas com versões modernas do PHP e funcionam apenas com versões do PHP anteriores a 5.3/5.4. No entanto, ainda pode ser benéfico mencioná-las, pois algumas aplicações web podem ainda estar rodando em servidores antigos, e essas técnicas podem ser os únicos bypasses possíveis.

**Truncamento de Caminho**
Nas versões anteriores do PHP, strings definidas tinham um comprimento máximo de 4096 caracteres, provavelmente devido à limitação dos sistemas de 32 bits. Se uma string mais longa for passada, ela será simplesmente truncada, e quaisquer caracteres após o comprimento máximo serão ignorados. Além disso, o PHP também costumava remover barras finais e pontos únicos nos nomes dos caminhos, então se chamarmos (/etc/passwd/.) o /. também seria truncado, e o PHP chamaria (/etc/passwd). O PHP, e sistemas Linux em geral, também desconsideram múltiplas barras no caminho (por exemplo, ////etc/passwd é o mesmo que /etc/passwd). Da mesma forma, um atalho de diretório atual (.) no meio do caminho também seria desconsiderado (por exemplo, /etc/./passwd).

Se combinarmos ambas as limitações do PHP, podemos criar strings muito longas que se avaliam a um caminho correto. Sempre que atingirmos a limitação de 4096 caracteres, a extensão anexada (.php) seria truncada, e teríamos um caminho sem uma extensão anexada. Finalmente, também é importante notar que também precisaríamos começar o caminho com um diretório inexistente para que essa técnica funcione.

Um exemplo de tal carga útil seria o seguinte:

```bash
?language=non_existing_directory/../../../etc/passwd/./././.[./ REPETIDO ~2048 vezes]
```

Claro, não temos que digitar manualmente ./ 2048 vezes (total de 4096 caracteres), mas podemos automatizar a criação dessa string com o seguinte comando:

```bash
Gabriel D@htb[/htb]$ echo -n "non_existing_directory/../../../etc/passwd/" && for i in {1..2048}; do echo -n "./"; done
non_existing_directory/../../../etc/passwd/./././<SNIP>././././
```

Também podemos aumentar a contagem de ../, pois adicionar mais ainda nos colocaria no diretório raiz, como explicado na seção anterior. No entanto, se usarmos esse método, devemos calcular o comprimento total da string para garantir que apenas .php seja truncado e não nosso arquivo solicitado no final da string (/etc/passwd). É por isso que seria mais fácil usar o primeiro método.

**Bytes Nulos**
Versões do PHP anteriores à 5.5 eram vulneráveis à injeção de bytes nulos, o que significa que adicionar um byte nulo (%00) ao final da string terminaria a string e não consideraria nada depois dela. Isso se deve à forma como strings são armazenadas em memória de baixo nível, onde strings na memória devem usar um byte nulo para indicar o final da string, como visto em Assembly, C ou C++.

Para explorar essa vulnerabilidade, podemos terminar nossa carga útil com um byte nulo (por exemplo, /etc/passwd%00), de modo que o caminho final passado para include() seria (/etc/passwd%00.php). Desta forma, mesmo que .php seja anexado à nossa string, qualquer coisa após o byte nulo seria truncada, e então o caminho usado seria na verdade /etc/passwd, levando-nos a contornar a extensão anexada.
