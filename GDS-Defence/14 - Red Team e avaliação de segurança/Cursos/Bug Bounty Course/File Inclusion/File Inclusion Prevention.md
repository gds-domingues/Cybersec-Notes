---
tipo: curso
notion_id: 1c3b843c69aa81f9be39ec1772b197b8
fonte_url: https://app.notion.com/p/1c3b843c69aa81f9be39ec1772b197b8
titulo_original: File Inclusion Prevention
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
- Prevention
ultima_edicao_origem: '2025-03-27T17:41:10.477Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/File Inclusion/File Inclusion Notes/File Inclusion Prevention 1c3b843c69aa81f9be39ec1772b197b8.md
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
modulo: File Inclusion
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# File Inclusion Prevention

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#File Inclusion|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Prevention
Página: 10

**Prevenção e Endurecimento Contra Vulnerabilidades de Inclusão de Arquivos**

Este módulo discutiu várias formas de detectar e explorar vulnerabilidades de inclusão de arquivos, junto com diferentes técnicas de contorno de segurança e execução remota de código que podemos utilizar. Com esse entendimento de como identificar vulnerabilidades de inclusão de arquivos através dos testes de penetração, devemos agora aprender como corrigir essas vulnerabilidades e endurecer nossos sistemas para reduzir as chances de ocorrência e minimizar o impacto se elas ocorrerem.

---

**Prevenção de Inclusão de Arquivos**

A medida mais eficaz para reduzir as vulnerabilidades de inclusão de arquivos é evitar passar qualquer entrada controlada pelo usuário para funções ou APIs de inclusão de arquivos. A página deve ser capaz de carregar dinamicamente ativos no back-end, sem qualquer interação do usuário. Além disso, na primeira seção deste módulo, discutimos diferentes funções que podem ser utilizadas para incluir outros arquivos em uma página e mencionamos os privilégios que cada função possui. Sempre que qualquer uma dessas funções for usada, devemos garantir que nenhuma entrada do usuário esteja diretamente indo para elas. Claro, essa lista de funções não é abrangente, então devemos considerar qualquer função que possa ler arquivos.

Em alguns casos, isso pode não ser viável, pois pode exigir a alteração de toda a arquitetura de uma aplicação web existente. Nesses casos, devemos utilizar uma lista de permissões limitada de entradas de usuário permitidas e corresponder cada entrada ao arquivo a ser carregado, enquanto temos um valor padrão para todas as outras entradas. Se estivermos lidando com uma aplicação web existente, podemos criar uma lista de permissões que contenha todos os caminhos existentes usados na interface do usuário e, em seguida, utilizar essa lista para corresponder a entrada do usuário. Tal lista de permissões pode ter várias formas, como uma tabela de banco de dados que corresponde IDs a arquivos, um script de correspondência de casos que corresponde nomes a arquivos ou até mesmo um mapa estático em JSON com nomes e arquivos que podem ser correspondidos.

Uma vez implementado, a entrada do usuário não irá diretamente para a função, mas os arquivos correspondentes serão usados na função, o que evita vulnerabilidades de inclusão de arquivos.

---

**Prevenção de Traversal de Diretórios**

Se os atacantes puderem controlar o diretório, eles podem escapar da aplicação web e atacar algo com o qual estão mais familiarizados ou usar uma cadeia de ataque universal. Como discutimos ao longo do módulo, a travessia de diretórios pode potencialmente permitir que os atacantes façam o seguinte:

- Ler `/etc/passwd` e potencialmente encontrar chaves SSH ou saber nomes de usuários válidos para um ataque de spray de senha
- Encontrar outros serviços na máquina, como Tomcat, e ler o arquivo `tomcat-users.xml`
- Descobrir cookies de sessão PHP válidos e realizar sequestro de sessão
- Ler a configuração atual da aplicação web e o código-fonte

A melhor maneira de prevenir a travessia de diretórios é usar a ferramenta incorporada da linguagem de programação (ou framework) para extrair apenas o nome do arquivo. Por exemplo, o PHP tem `basename()`, que lerá o caminho e retornará apenas a parte do nome do arquivo. Se apenas um nome de arquivo for fornecido, ele retornará apenas o nome do arquivo. Se apenas o caminho for fornecido, ele tratará o que vem após a última barra `/` como o nome do arquivo. A desvantagem desse método é que, se a aplicação precisar acessar qualquer diretório, não conseguirá.

Se você criar sua própria função para fazer isso, é possível que você não esteja considerando um caso extremo estranho. Por exemplo, no seu terminal bash, vá para seu diretório home (`cd ~`) e execute o comando `cat .?/.*/.?/etc/passwd`. Você verá que o Bash permite o uso de caracteres curinga `?` e `*` como um `..`. Agora digite `php -a` para entrar no interpretador de linha de comando PHP e execute `echo file_get_contents('.?/.*/.?/etc/passwd');`. Você verá que o PHP não tem o mesmo comportamento com os curingas; se você substituir `?` e `*` por `.` o comando funcionará como esperado. Isso demonstra que há casos extremos com nossa função acima; se tivermos o PHP executando bash com a função `system()`, o atacante poderá contornar nossa prevenção de travessia de diretórios. Se usarmos funções nativas do framework em que estamos, há uma chance de que outros usuários possam pegar casos extremos como este e corrigi-los antes que sejam explorados em nossa aplicação web.

Além disso, podemos sanitizar a entrada do usuário para remover recursivamente qualquer tentativa de travessia de diretórios, conforme segue:

```php
while(substr_count($input, '../', 0)) {
    $input = str_replace('../', '', $input);
};
```

Como podemos ver, este código remove recursivamente substrings `../`, então mesmo se a string resultante contiver `../`, ela ainda seria removida, o que evitaria alguns dos contornos que tentamos neste módulo.

---

**Configuração do Servidor Web**

Várias configurações também podem ser utilizadas para reduzir o impacto das vulnerabilidades de inclusão de arquivos caso elas ocorram. Por exemplo, devemos desativar globalmente a inclusão de arquivos remotos. No PHP, isso pode ser feito definindo `allow_url_fopen` e `allow_url_include` como `Off`.

Também é frequentemente possível restringir aplicações web ao seu diretório raiz da web, impedindo-as de acessar arquivos não relacionados à web. A maneira mais comum de fazer isso hoje em dia é executando a aplicação dentro do Docker. No entanto, se isso não for uma opção, muitas linguagens frequentemente têm uma maneira de impedir o acesso a arquivos fora do diretório web. No PHP, isso pode ser feito adicionando `open_basedir = /var/www` no arquivo `php.ini`. Além disso, você deve garantir que módulos potencialmente perigosos estejam desativados, como o módulo PHP Expect `mod_userdir`.

Se essas configurações forem aplicadas, devem impedir o acesso a arquivos fora da pasta da aplicação web, então mesmo que uma vulnerabilidade de LFI seja identificada, seu impacto será reduzido.

---

**Firewall de Aplicações Web (WAF)**

A maneira universal de endurecer aplicações é utilizar um Firewall de Aplicações Web (WAF), como o ModSecurity. Ao lidar com WAFs, a coisa mais importante a evitar é falsos positivos e bloqueio de requisições não maliciosas. O ModSecurity minimiza falsos positivos oferecendo um modo permissivo, que apenas reporta o que ele teria bloqueado. Isso permite que os defensores ajustem as regras para garantir que nenhuma requisição legítima seja bloqueada. Mesmo que a organização nunca queira colocar o WAF em "modo de bloqueio", apenas tê-lo em modo permissivo pode ser um sinal de alerta precoce de que sua aplicação está sendo atacada.

Finalmente, é importante lembrar que o objetivo de endurecer é dar à aplicação uma camada externa mais forte, para que quando um ataque aconteça, os defensores tenham tempo para reagir. De acordo com o Relatório FireEye M-Trends de 2020, o tempo médio que uma empresa leva para detectar hackers era de 30 dias. Com o endurecimento adequado, os atacantes deixarão muitos mais sinais, e a organização poderá detectar esses eventos ainda mais rapidamente.

É importante entender que o objetivo do endurecimento não é tornar seu sistema inquebrável, o que significa que você não pode negligenciar a observação de logs em um sistema endurecido porque ele é "seguro". Sistemas endurecidos devem ser continuamente testados, especialmente após o lançamento de um zero-day para uma aplicação relacionada ao seu sistema (ex: Apache Struts, RAILS, Django, etc.). Na maioria dos casos, o zero-day funcionará, mas graças ao endurecimento, pode gerar logs únicos, o que tornou possível confirmar se a exploração foi usada contra o sistema ou não.
