---
tipo: curso
notion_id: 1c3b843c69aa818dace1d7a61b69e9dc
fonte_url: https://app.notion.com/p/1c3b843c69aa818dace1d7a61b69e9dc
titulo_original: PHP Filters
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
ultima_edicao_origem: '2025-03-27T17:41:10.476Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/File Inclusion/File Inclusion Notes/PHP Filters 1c3b843c69aa818dace1d7a61b69e9dc.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 04 - Programação e automação
papel_estudo: aula
curso: Bug Bounty Course
modulo: File Inclusion
areas_relacionadas:
- area/programacao-e-automacao
---
# PHP Filters

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#File Inclusion|Bug Bounty Course]]  ·  [[04 - Programação e automação/Mapa - Programação e automação|Programação e automação]]

Tags: File Disclosure
Página: 4

## Exploração de Vulnerabilidades de Inclusão de Arquivos Local (LFI) em Aplicações PHP

Muitas aplicações web populares são desenvolvidas em PHP, assim como diversas aplicações web personalizadas construídas com diferentes frameworks PHP, como Laravel ou Symfony. Se identificarmos uma vulnerabilidade LFI em aplicações web PHP, podemos utilizar diferentes Wrappers PHP para estender nossa exploração de LFI e até mesmo alcançar a execução remota de código.

Os Wrappers PHP permitem acessar diferentes fluxos de E/S no nível da aplicação, como entrada/saída padrão, descritores de arquivo e fluxos de memória. Isso é muito útil para desenvolvedores PHP. No entanto, como testadores de penetração web, podemos usar esses wrappers para estender nossos ataques de exploração e ler arquivos de código PHP ou até executar comandos do sistema. Isso é benéfico não apenas para ataques LFI, mas também para outros ataques web como XXE, conforme abordado no módulo de Web Attacks.

Nesta seção, veremos como filtros básicos do PHP são usados para ler código PHP e, na próxima seção, veremos como diferentes wrappers PHP podem ajudar a obter execução remota de código através de vulnerabilidades LFI.

### Filtros de Entrada

Os Filtros PHP são um tipo de wrapper PHP, onde podemos passar diferentes tipos de entrada e tê-la filtrada pelo filtro que especificamos. Para usar os fluxos de wrapper PHP, podemos usar o esquema `php://` em nossa string, e podemos acessar o wrapper de filtro PHP com `php://filter/`.

O wrapper de filtro possui vários parâmetros, mas os principais que requeremos para nosso ataque são `resource` e `read`. O parâmetro `resource` é necessário para wrappers de filtro, e com ele podemos especificar o fluxo no qual gostaríamos de aplicar o filtro (por exemplo, um arquivo local), enquanto o parâmetro `read` pode aplicar diferentes filtros à entrada do recurso, então podemos usá-lo para especificar qual filtro queremos aplicar ao nosso recurso.

Existem quatro tipos diferentes de filtros disponíveis para uso, que são Filtros de String, Filtros de Conversão, Filtros de Compressão e Filtros de Criptografia. Você pode ler mais sobre cada filtro em seu link respectivo, mas o filtro que é útil para ataques LFI é o `convert.base64-encode`, sob Filtros de Conversão.

### Fuzzing para Arquivos PHP

O primeiro passo seria fazer fuzzing para diferentes páginas PHP disponíveis com uma ferramenta como ffuf ou gobuster, como abordado no módulo Attacking Web Applications with Ffuf:

```
ffuf -w /opt/useful/SecLists/Discovery/Web-Content/directory-list-2.3-small.txt:FUZZ -u http://<SERVER_IP>:<PORT>/FUZZ.php
```

index [Status: 200, Size: 2652, Words: 690, Lines: 64]
config [Status: 302, Size: 0, Words: 1, Lines: 1]

Dica: Ao contrário do uso normal da aplicação web, não estamos restritos a páginas com código de resposta HTTP 200, pois temos acesso à inclusão de arquivos locais, então devemos escanear todos os códigos, incluindo `301`, `302` e `403`, e devemos ser capazes de ler seu código-fonte também.

Mesmo após ler os códigos-fonte de qualquer arquivo identificado, podemos escaneá-los para outros arquivos PHP referenciados e, em seguida, lê-los também, até capturarmos a maior parte do código-fonte da aplicação web ou termos uma imagem precisa do que ela faz. Também é possível começar lendo `index.php` e escaneá-lo para mais referências e assim por diante, mas o fuzzing para arquivos PHP pode revelar alguns arquivos que de outra forma não seriam encontrados dessa forma.

### Inclusão PHP Padrão

Nas seções anteriores, se você tentou incluir qualquer arquivo PHP através de LFI, você teria notado que o arquivo PHP incluído é executado e, eventualmente, é renderizado como uma página HTML normal. Por exemplo, vamos tentar incluir a página `config.php` (extensão `.php` anexada pela aplicação web):

![[99 - Anexos/GDS Defence/attachments/bd7eb844-ce32-480a-ac12-f37e7d24a30d/Untitled.png]]

Como podemos ver, obtemos um resultado vazio no lugar de nossa string LFI, uma vez que o `config.php` provavelmente apenas configura a configuração da web e não renderiza nenhuma saída HTML.

Isso pode ser útil em certos casos, como acessar páginas PHP locais que não temos acesso (ou seja, SSRF), mas na maioria dos casos, estaríamos mais interessados em ler o código-fonte PHP através de LFI, pois códigos-fonte tendem a revelar informações importantes sobre a aplicação web. É aqui que o filtro base64 do PHP se torna útil, pois podemos usá-lo para codificar em base64 o arquivo PHP, e então obteríamos o código-fonte codificado em vez de executá-lo e renderizá-lo. Isso é especialmente útil para casos em que estamos lidando com LFI com extensões PHP anexadas, porque podemos estar restritos a incluir apenas arquivos PHP, como discutido na seção anterior.

Nota: O mesmo se aplica a linguagens de aplicações web além do PHP, desde que a função vulnerável possa executar arquivos. Caso contrário, obteremos diretamente o código-fonte e não precisaríamos usar filtros/funcionalidades extras para ler o código-fonte. Consulte a tabela de funções na seção 1 para ver quais funções têm quais privilégios.

### Divulgação de Código-Fonte

Uma vez que tenhamos uma lista de arquivos PHP potenciais que queremos ler, podemos começar a divulgar seus códigos-fonte com o filtro base64 PHP. Vamos tentar ler o código-fonte de `config.php` usando o filtro base64, especificando `convert.base64-encode` para o parâmetro `read` e `config` para o parâmetro `resource`, da seguinte forma:

```
php://filter/read=convert.base64-encode/resource=config
```

![[99 - Anexos/GDS Defence/attachments/820d8d52-065d-4e44-add0-264109e6aedc/Untitled.png]]

Nota: Intencionalmente deixamos o arquivo do recurso no final de nossa string, pois a extensão `.php` é automaticamente anexada ao final de nossa string de entrada, o que faria com que o recurso especificado fosse `config.php`.

Como podemos ver, ao contrário de nossa tentativa com LFI normal, o uso do filtro base64 retornou uma string codificada em vez do resultado vazio que vimos anteriormente. Agora podemos decodificar essa string para obter o conteúdo do código-fonte de `config.php`, da seguinte forma:

```
shCopy code
echo 'PD9waHAK...SNIP...KICB9Ciov' | base64 -d

```

...SNIP...

```php
phpCopy code
if ($_SERVER['REQUEST_METHOD'] == 'GET' && realpath(__FILE__) == realpath($_SERVER['SCRIPT_FILENAME'])) {
  header('HTTP/1.0 403 Forbidden', TRUE, 403);
  die(header('location: /index.php'));
}

```

Dica: Ao copiar a string codificada em base64, certifique-se de copiar a string inteira ou ela não será completamente decodificada. Você pode visualizar o código-fonte da página para garantir que copie a string inteira.

Agora podemos investigar esse arquivo em busca de informações sensíveis como credenciais ou chaves de banco de dados e começar a identificar mais referências e divulgar seus códigos-fonte.
