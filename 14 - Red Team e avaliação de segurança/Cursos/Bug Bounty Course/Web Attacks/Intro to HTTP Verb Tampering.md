---
tipo: curso
notion_id: 1c3b843c69aa814087a9c16c5aa1ba08
fonte_url: https://app.notion.com/p/1c3b843c69aa814087a9c16c5aa1ba08
titulo_original: Intro to HTTP Verb Tampering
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
- HTTP Verb Tampering
ultima_edicao_origem: '2025-03-27T17:41:10.473Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/protocolos-de-rede
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Web Attacks/Web Attacks Notes/Intro to HTTP Verb Tampering 1c3b843c69aa814087a9c16c5aa1ba08.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
areas_de_origem:
- 02 - Redes e telecomunicações
papel_estudo: aula
curso: Bug Bounty Course
modulo: Web Attacks
areas_relacionadas:
- area/redes-e-telecomunicacoes
---
# Intro to HTTP Verb Tampering

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Web Attacks|Bug Bounty Course]]  ·  [[02 - Redes e telecomunicações/Mapa - Redes e telecomunicações|Redes e telecomunicações]]

Tags: HTTP Verb Tampering
Página: 2

### Introdução à Manipulação de Verbos HTTP

O protocolo HTTP funciona aceitando vários métodos HTTP como verbos no início de uma solicitação HTTP. Dependendo da configuração do servidor web, as aplicações web podem ser configuradas para aceitar certos métodos HTTP para suas diversas funcionalidades e realizar uma ação específica com base no tipo de solicitação.

Embora os programadores considerem principalmente os dois métodos HTTP mais utilizados, GET e POST, qualquer cliente pode enviar outros métodos em suas solicitações HTTP e observar como o servidor web lida com esses métodos. Suponha que tanto a aplicação web quanto o servidor web back-end estejam configurados para aceitar apenas solicitações GET e POST. Nesse caso, enviar uma solicitação diferente resultará na exibição de uma página de erro do servidor web, o que não é uma vulnerabilidade grave em si (além de proporcionar uma má experiência ao usuário e potencialmente levar à divulgação de informações). Por outro lado, se as configurações do servidor web não forem restritas para aceitar apenas os métodos HTTP necessários (por exemplo, GET/POST), e a aplicação web não estiver desenvolvida para lidar com outros tipos de solicitações HTTP (por exemplo, HEAD, PUT), então poderemos explorar essa configuração insegura para obter acesso a funcionalidades às quais não temos acesso ou até mesmo contornar certos controles de segurança.

### Manipulação de Verbos HTTP

Para entender a Manipulação de Verbos HTTP, precisamos primeiro conhecer os diferentes métodos aceitos pelo protocolo HTTP. O HTTP tem 9 verbos diferentes que podem ser aceitos como métodos HTTP pelos servidores web. Além dos métodos GET e POST, os seguintes são alguns dos verbos HTTP comumente usados:

| Verbo | Descrição |
| --- | --- |
| HEAD | Idêntico a uma solicitação GET, mas sua resposta contém apenas os cabeçalhos, sem o corpo da resposta |
| PUT | Grava a carga útil da solicitação no local especificado |
| DELETE | Deleta o recurso no local especificado |
| OPTIONS | Mostra diferentes opções aceitas por um servidor web, como verbos HTTP aceitos |
| PATCH | Aplica modificações parciais ao recurso no local especificado |

Como você pode imaginar, alguns dos métodos acima podem executar funcionalidades muito sensíveis, como gravar (PUT) ou excluir (DELETE) arquivos no diretório raiz da web no servidor back-end. Como discutido no módulo de Solicitações Web, se um servidor web não estiver configurado com segurança para gerenciar esses métodos, podemos usá-los para obter controle sobre o servidor back-end. No entanto, o que torna os ataques de Manipulação de Verbos HTTP mais comuns (e, portanto, mais críticos) é que eles são causados por uma má configuração tanto no servidor web back-end quanto na aplicação web, qualquer uma das quais pode causar a vulnerabilidade.

### Configurações Inseguras

As configurações inseguras do servidor web causam o primeiro tipo de vulnerabilidades de Manipulação de Verbos HTTP. A configuração de autenticação de um servidor web pode ser limitada a métodos HTTP específicos, o que deixaria alguns métodos HTTP acessíveis sem autenticação. Por exemplo, um administrador de sistema pode usar a seguinte configuração para exigir autenticação em uma determinada página web:

```xml
<Limit GET POST>
    Require valid-user
</Limit>
```

Como podemos ver, embora a configuração especifique os métodos GET e POST para o método de autenticação, um atacante ainda pode usar um método HTTP diferente (como HEAD) para contornar esse mecanismo de autenticação completamente, como veremos na próxima seção. Isso eventualmente leva a um contorno de autenticação e permite que os atacantes acessem páginas e domínios aos quais não deveriam ter acesso.

### Codificação Insegura

Práticas de codificação insegura causam o outro tipo de vulnerabilidades de Manipulação de Verbos HTTP (embora alguns possam não considerar isso como Manipulação de Verbos). Isso pode ocorrer quando um desenvolvedor web aplica filtros específicos para mitigar vulnerabilidades particulares, mas não cobre todos os métodos HTTP com esse filtro. Por exemplo, se uma página web for encontrada vulnerável a uma vulnerabilidade de SQL Injection, e o desenvolvedor back-end mitigar a vulnerabilidade de SQL Injection aplicando os seguintes filtros de sanitização de entrada:

```php
$pattern = "/^[A-Za-z\s]+$/";

if(preg_match($pattern, $_GET["code"])) {
    $query = "Select * from ports where port_code like '%" . $_REQUEST["code"] . "%'";
    ...SNIP...
}
```

Podemos ver que o filtro de sanitização está sendo testado apenas no parâmetro GET. Se as solicitações GET não contiverem caracteres ruins, então a consulta seria executada. No entanto, quando a consulta é executada, os parâmetros `$_REQUEST["code"]` também estão sendo usados, o que pode incluir parâmetros POST, levando a uma inconsistência no uso dos Verbos HTTP. Nesse caso, um atacante pode usar uma solicitação POST para realizar SQL Injection, onde os parâmetros GET estariam vazios (não incluiriam caracteres ruins). A solicitação passaria pelo filtro de segurança, o que tornaria a função ainda vulnerável a SQL Injection.

Embora ambos os tipos de vulnerabilidades sejam encontrados em público, o segundo é muito mais comum, pois é devido a erros cometidos na codificação, enquanto o primeiro geralmente é evitado por configurações seguras de servidores web, conforme a documentação frequentemente alerta contra isso. Nas seções seguintes, veremos exemplos de ambos os tipos e como explorá-los.
