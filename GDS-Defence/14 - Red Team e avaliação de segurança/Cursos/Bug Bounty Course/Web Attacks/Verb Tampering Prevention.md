---
tipo: curso
notion_id: 1c3b843c69aa811db959c4b9c6c5a1cd
fonte_url: https://app.notion.com/p/1c3b843c69aa811db959c4b9c6c5a1cd
titulo_original: Verb Tampering Prevention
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
ultima_edicao_origem: '2025-03-27T17:41:10.472Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/protocolos-de-rede
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Web Attacks/Web Attacks Notes/Verb Tampering Prevention 1c3b843c69aa811db959c4b9c6c5a1cd.md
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
# Verb Tampering Prevention

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Web Attacks|Bug Bounty Course]]

Tags: HTTP Verb Tampering
Página: 5

### Protegendo-se Contra Vulnerabilidades de Manipulação de Verbos HTTP

Após explorar algumas formas de explorar vulnerabilidades de Manipulação de Verbos HTTP, vamos ver como podemos nos proteger contra esses tipos de ataques prevenindo a Manipulação de Verbos. As vulnerabilidades de Manipulação de Verbos geralmente são introduzidas por configurações inseguras e erros de codificação. Nesta seção, veremos exemplos de código e configurações vulneráveis e discutiremos como corrigi-los.

### Configuração Insegura

As vulnerabilidades de Manipulação de Verbos HTTP podem ocorrer na maioria dos servidores web modernos, incluindo Apache, Tomcat e ASP.NET. A vulnerabilidade geralmente acontece quando limitamos a autorização de uma página a um conjunto específico de verbos/métodos HTTP, o que deixa os outros métodos restantes desprotegidos.

**Exemplo de Configuração Vulnerável em Apache**

O seguinte é um exemplo de configuração vulnerável para um servidor web Apache, que pode ser encontrado no arquivo de configuração do site (por exemplo, `000-default.conf`) ou em um arquivo de configuração `.htaccess`:

```xml
<Directory "/var/www/html/admin">
    AuthType Basic
    AuthName "Admin Panel"
    AuthUserFile /etc/apache2/.htpasswd
    <Limit GET>
        Require valid-user
    </Limit>
</Directory>
```

Como podemos ver, esta configuração define as configurações de autorização para o diretório admin da web. No entanto, como a palavra-chave `<Limit GET>` está sendo usada, a configuração `Require valid-user` só se aplicará a solicitações GET, deixando a página acessível por meio de solicitações POST. Mesmo se GET e POST fossem especificados, isso deixaria a página acessível por outros métodos, como HEAD ou OPTIONS.

**Exemplo de Configuração Vulnerável em Tomcat**

O seguinte exemplo mostra a mesma vulnerabilidade para uma configuração de servidor Tomcat, que pode ser encontrada no arquivo `web.xml` para uma aplicação web Java específica:

```xml
<security-constraint>
    <web-resource-collection>
        <url-pattern>/admin/*</url-pattern>
        <http-method>GET</http-method>
    </web-resource-collection>
    <auth-constraint>
        <role-name>admin</role-name>
    </auth-constraint>
</security-constraint>
```

Podemos ver que a autorização está sendo limitada apenas ao método GET com `<http-method>`, o que deixa a página acessível por outros métodos HTTP.

**Exemplo de Configuração Vulnerável em ASP.NET**

Finalmente, o seguinte é um exemplo de configuração ASP.NET encontrado no arquivo `web.config` de uma aplicação web:

```xml
<system.web>
    <authorization>
        <allow verbs="GET" roles="admin">
            <deny verbs="GET" users="*">
        </deny>
        </allow>
    </authorization>
</system.web>
```

Mais uma vez, o escopo de `allow` e `deny` está limitado ao método GET, o que deixa a aplicação web acessível por outros métodos HTTP.

Os exemplos acima mostram que não é seguro limitar a configuração de autorização a um verbo HTTP específico. Portanto, devemos sempre evitar restringir a autorização a um método HTTP específico e sempre permitir/negar todos os verbos e métodos HTTP.

Se quisermos especificar um único método, podemos usar palavras-chave seguras, como `LimitExcept` no Apache, `http-method-omission` no Tomcat, e `add/remove` no ASP.NET, que cobrem todos os verbos, exceto os especificados.

Finalmente, para evitar ataques semelhantes, geralmente devemos considerar desativar/negar todas as solicitações HEAD, a menos que sejam especificamente necessárias pela aplicação web.

### Codificação Insegura

Enquanto identificar e corrigir configurações inseguras do servidor web é relativamente fácil, fazer o mesmo para código inseguro é muito mais desafiador. Isso ocorre porque, para identificar essa vulnerabilidade no código, precisamos encontrar inconsistências no uso dos parâmetros HTTP entre funções, já que em alguns casos, isso pode levar a funcionalidades e filtros desprotegidos.

Vamos considerar o seguinte código PHP do nosso exercício de Gerenciador de Arquivos:

```php
if (isset($_REQUEST['filename'])) {
    if (!preg_match('/[^A-Za-z0-9. _-]/', $_POST['filename'])) {
        system("touch " . $_REQUEST['filename']);
    } else {
        echo "Malicious Request Denied!";
    }
}
```

Se estivermos considerando apenas vulnerabilidades de Injeção de Comando, diríamos que este código está corretamente protegido. A função `preg_match` verifica adequadamente caracteres especiais indesejados e não permite que a entrada vá para o comando se caracteres especiais forem encontrados. No entanto, o erro fatal neste caso não é devido a Injeção de Comando, mas devido ao uso inconsistente dos métodos HTTP.

Observamos que o filtro `preg_match` verifica apenas caracteres especiais nos parâmetros POST com `$_POST['filename']`. No entanto, o comando final do sistema usa a variável `$_REQUEST['filename']`, que cobre tanto parâmetros GET quanto POST. Portanto, na seção anterior, quando enviamos nossa entrada maliciosa por meio de uma solicitação GET, ela não foi bloqueada pela função `preg_match`, pois os parâmetros POST estavam vazios e, portanto, não continham caracteres especiais. Quando chegamos à função do sistema, no entanto, ela usou qualquer parâmetro encontrado na solicitação, e nossos parâmetros GET foram usados no comando, levando eventualmente à Injeção de Comando.

Este exemplo básico mostra como inconsistências menores no uso dos métodos HTTP podem levar a vulnerabilidades críticas. Em uma aplicação web de produção, esses tipos de vulnerabilidades não serão tão óbvios. Provavelmente estarão espalhados pela aplicação web e não estarão em duas linhas consecutivas como temos aqui. Em vez disso, a aplicação web provavelmente terá uma função especial para verificar injeções e uma função diferente para criar arquivos. Essa separação de código torna difícil capturar essas inconsistências, e portanto, elas podem sobreviver até a produção.

Para evitar vulnerabilidades de Manipulação de Verbos HTTP em nosso código, devemos ser consistentes com o uso dos métodos HTTP e garantir que o mesmo método seja sempre usado para qualquer funcionalidade específica em toda a aplicação web. É sempre aconselhável expandir o escopo de teste em filtros de segurança testando todos os parâmetros da solicitação. Isso pode ser feito com as seguintes funções e variáveis:

| Linguagem | Função |
| --- | --- |
| PHP | `$_REQUEST['param']` |
| Java | `request.getParameter('param')` |
| C# | `Request['param']` |

Se nosso escopo nas funções relacionadas à segurança cobrir todos os métodos, devemos evitar tais vulnerabilidades ou contornos de filtro.
