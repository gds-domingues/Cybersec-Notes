---
tipo: curso
notion_id: 1c3b843c69aa81b5ad0be61f91d177c5
fonte_url: https://app.notion.com/p/1c3b843c69aa81b5ad0be61f91d177c5
titulo_original: Intro to XXE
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
- XML External Entity (XXE) Injection
ultima_edicao_origem: '2025-03-27T17:41:10.474Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- tema/seguranca-web
- estudo/aula
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Web Attacks/Web Attacks Notes/Intro to XXE 1c3b843c69aa81b5ad0be61f91d177c5.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
areas_de_origem:
- 08 - Segurança de aplicações e produtos
papel_estudo: aula
curso: Bug Bounty Course
modulo: Web Attacks
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Intro to XXE

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Web Attacks|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: XML External Entity (XXE) Injection
Página: 13

### Vulnerabilidades de Injeção de Entidades XML (XXE): Conceitos e Riscos

As vulnerabilidades de Injeção de Entidades XML (XXE) ocorrem quando dados XML são recebidos de uma entrada controlada pelo usuário sem a devida sanitização ou parsing seguro, o que pode permitir o uso de recursos XML para realizar ações maliciosas. Vulnerabilidades XXE podem causar danos consideráveis a uma aplicação web e ao seu servidor back-end, desde a divulgação de arquivos sensíveis até a interrupção do servidor back-end, razão pela qual é considerada um dos Top 10 Riscos de Segurança Web pela OWASP.

### XML

**XML** (Extensible Markup Language) é uma linguagem de marcação comum (semelhante ao HTML e SGML) projetada para transferência e armazenamento flexível de dados e documentos em vários tipos de aplicações. XML não é focado na exibição de dados, mas principalmente no armazenamento dos dados dos documentos e na representação das estruturas de dados. Documentos XML são formados por árvores de elementos, onde cada elemento é essencialmente denotado por uma tag, e o primeiro elemento é chamado de elemento raiz, enquanto outros elementos são elementos filhos.

Aqui está um exemplo básico de um documento XML representando a estrutura de um e-mail:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<email>
  <date>01-01-2022</date>
  <time>10:00 am UTC</time>
  <sender>john@inlanefreight.com</sender>
  <recipients>
    <to>HR@inlanefreight.com</to>
    <cc>
        <to>billing@inlanefreight.com</to>
        <to>payslips@inlanefreight.com</to>
    </cc>
  </recipients>
  <body>
  Hello,
      Kindly share with me the invoice for the payment made on January 1, 2022.
  Regards,
  John
  </body>
</email>
```

O exemplo acima mostra alguns dos principais elementos de um documento XML, como:

- **Tag**: As chaves de um documento XML, geralmente envoltas por caracteres (`</>`). Por exemplo: `<date>`.
- **Entity**: Variáveis XML, geralmente envoltas por caracteres (`&/;`). Por exemplo: `&lt;`.
- **Element**: O elemento raiz ou qualquer um de seus elementos filhos, e seu valor é armazenado entre uma tag de início e uma tag de fim. Por exemplo: `<date>01-01-2022</date>`.
- **Attribute**: Especificações opcionais para qualquer elemento que são armazenadas nas tags e podem ser usadas pelo parser XML. Por exemplo: `version="1.0"/encoding="UTF-8"`.
- **Declaration**: Normalmente a primeira linha de um documento XML e define a versão XML e a codificação a ser usada ao analisá-lo. Por exemplo: `<?xml version="1.0" encoding="UTF-8"?>`.

Além disso, alguns caracteres são usados como parte da estrutura de um documento XML, como `<`, `>`, `&`, ou `"`. Portanto, se precisarmos usá-los em um documento XML, devemos substituí-los por suas referências de entidade correspondentes (por exemplo, `&lt;`, `&gt;`, `&amp;`, `&quot;`). Finalmente, podemos escrever comentários em documentos XML entre `<!--` e `-->`, semelhante aos documentos HTML.

### XML DTD

**XML Document Type Definition (DTD)** permite a validação de um documento XML contra uma estrutura de documento predefinida. A estrutura de documento predefinida pode ser definida no próprio documento ou em um arquivo externo. O seguinte é um exemplo de DTD para o documento XML que vimos anteriormente:

```xml
<!DOCTYPE email [
  <!ELEMENT email (date, time, sender, recipients, body)>
  <!ELEMENT recipients (to, cc?)>
  <!ELEMENT cc (to*)>
  <!ELEMENT date (#PCDATA)>
  <!ELEMENT time (#PCDATA)>
  <!ELEMENT sender (#PCDATA)>
  <!ELEMENT to  (#PCDATA)>
  <!ELEMENT body (#PCDATA)>
]>
```

Como podemos ver, o DTD está declarando o elemento raiz `email` com a declaração de tipo ELEMENT e, em seguida, denotando seus elementos filhos. Depois disso, cada um dos elementos filhos também é declarado, onde alguns deles também possuem elementos filhos, enquanto outros podem conter apenas dados brutos (conforme indicado por PCDATA).

O DTD acima pode ser colocado dentro do próprio documento XML, logo após a Declaração XML na primeira linha. Caso contrário, pode ser armazenado em um arquivo externo (por exemplo, `email.dtd`), e então referenciado dentro do documento XML com a palavra-chave SYSTEM, da seguinte forma:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE email SYSTEM "email.dtd">
```

Também é possível referenciar um DTD através de uma URL, da seguinte forma:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE email SYSTEM "http://inlanefreight.com/email.dtd">
```

Isso é relativamente semelhante a como documentos HTML definem e referenciam scripts JavaScript e CSS.

### Entidades XML

Podemos também definir entidades personalizadas (ou seja, variáveis XML) em DTDs XML, para permitir a refatoração de variáveis e reduzir dados repetitivos. Isso pode ser feito com o uso da palavra-chave ENTITY, que é seguida pelo nome da entidade e seu valor, da seguinte forma:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE email [
  <!ENTITY company "Inlane Freight">
]>
```

Uma vez que definimos uma entidade, ela pode ser referenciada em um documento XML entre um e comercial (`&`) e um ponto e vírgula (`;`) (por exemplo, `&company;`). Sempre que uma entidade é referenciada, ela será substituída pelo seu valor pelo parser XML. No entanto, o mais interessante é que podemos referenciar Entidades XML Externas com a palavra-chave SYSTEM, que é seguida pelo caminho da entidade externa, da seguinte forma:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE email [
  <!ENTITY company SYSTEM "http://localhost/company.txt">
  <!ENTITY signature SYSTEM "file:///var/www/html/signature.txt">
]>
```

Nota: Também podemos usar a palavra-chave PUBLIC em vez de SYSTEM para carregar recursos externos, que é usada com entidades e padrões publicamente declarados, como um código de idioma (`lang="en"`). Neste módulo, usaremos SYSTEM, mas devemos ser capazes de usar ambos na maioria dos casos.

Isso funciona de maneira semelhante às entidades XML internas definidas dentro dos documentos. Quando referenciamos uma entidade externa (por exemplo, `&signature;`), o parser substituirá a entidade pelo seu valor armazenado no arquivo externo (por exemplo, `signature.txt`). Quando o arquivo XML é analisado no lado do servidor, em casos como APIs SOAP (XML) ou formulários web, uma entidade pode referenciar um arquivo armazenado no servidor back-end, que eventualmente pode ser revelado para nós ao referenciarmos a entidade.

Na próxima seção, veremos como podemos usar Entidades XML Externas para ler arquivos locais ou até realizar ações mais maliciosas.
