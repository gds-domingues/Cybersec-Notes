---
tipo: curso
notion_id: 1c3b843c69aa813d8ba5feaac12c3e8a
fonte_url: https://app.notion.com/p/1c3b843c69aa813d8ba5feaac12c3e8a
titulo_original: Intro to Command Injections
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Command Injections
- Command Injection Notes
tags_originais:
- Introduction
ultima_edicao_origem: '2025-03-27T17:42:17.478Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Command Injections/Command Injection Notes/Intro to Command Injections 1c3b843c69aa813d8ba5feaac12c3e8a.md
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
modulo: Command Injections
areas_relacionadas:
- area/seguranca-de-aplicacoes-e-produtos
---
# Intro to Command Injections

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Command Injections|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Introduction
Página: 1

**Vulnerabilidade de Injeção de Comando**

A vulnerabilidade de injeção de comando é uma das mais críticas, permitindo a execução direta de comandos do sistema no servidor de hospedagem, o que pode levar à comprometer toda a rede. Se uma aplicação web usa a entrada do usuário para executar um comando de sistema no servidor de back-end para recuperar e retornar uma saída específica, podemos injetar um payload malicioso para subverter o comando pretendido e executar nossos próprios comandos.

### O que são Injeções

As vulnerabilidades de injeção são consideradas o terceiro risco na lista das 10 principais vulnerabilidades da OWASP, devido ao seu alto impacto e à sua frequência. A injeção ocorre quando a entrada controlada pelo usuário é interpretada como parte da consulta web ou do código sendo executado, o que pode levar a resultados diferentes dos pretendidos e úteis para o atacante.

Existem vários tipos de injeções encontradas em aplicações web, dependendo do tipo de consulta web sendo executada. Os seguintes são alguns dos tipos mais comuns de injeções:

| **Injeção** | **Descrição** |
| --- | --- |
| **Injeção de Comando OS** | Ocorre quando a entrada do usuário é diretamente usada como parte de um comando do sistema operacional. |
| **Injeção de Código** | Ocorre quando a entrada do usuário é diretamente usada em uma função que avalia código. |
| **Injeções SQL** | Ocorre quando a entrada do usuário é diretamente usada como parte de uma consulta SQL. |
| **Cross-Site Scripting/HTML Injection** | Ocorre quando a entrada do usuário é exibida diretamente em uma página web. |

Além desses, existem outros tipos de injeções, como injeção LDAP, injeção NoSQL, injeção de cabeçalhos HTTP, injeção XPath, injeção IMAP, injeção ORM, entre outros. Sempre que a entrada do usuário é usada em uma consulta sem a devida sanitização, pode ser possível escapar dos limites da string de entrada do usuário para a consulta pai e manipulá-la para alterar seu propósito pretendido. Novas tecnologias web introduzidas em aplicações web podem levar à introdução de novos tipos de injeções.

### Injeções de Comando OS

No caso de injeções de comando OS, a entrada do usuário que controlamos deve ser diretamente ou indiretamente inserida (ou de alguma forma afetar) uma consulta web que executa comandos do sistema. Todas as linguagens de programação web têm funções diferentes que permitem ao desenvolvedor executar comandos do sistema operacional diretamente no servidor de back-end quando necessário. Isso pode ser usado para vários propósitos, como instalar plugins ou executar certas aplicações.

**Exemplo em PHP:**

Um exemplo de código PHP vulnerável a injeções de comando:

```php
<?php
if (isset($_GET['filename'])) {
    system("touch /tmp/" . $_GET['filename'] . ".pdf");
}
?>
```

Neste exemplo, uma aplicação web pode ter uma funcionalidade que permite aos usuários criar um novo documento .pdf no diretório /tmp com um nome fornecido pelo usuário. No entanto, como a entrada do usuário do parâmetro `filename` na solicitação GET é usada diretamente com o comando `touch` (sem ser sanitizada ou escapada), a aplicação web torna-se vulnerável a injeção de comando OS. Essa falha pode ser explorada para executar comandos arbitrários no servidor de back-end.

**Exemplo em NodeJS:**

Isso não é exclusivo do PHP e pode ocorrer em qualquer framework ou linguagem de desenvolvimento web. Por exemplo, se uma aplicação web for desenvolvida em NodeJS, um desenvolvedor pode usar `child_process.exec` ou `child_process.spawn` para o mesmo propósito. O exemplo abaixo realiza uma funcionalidade semelhante ao discutido acima:

```jsx
app.get("/createfile", function(req, res){
    child_process.exec(`touch /tmp/${req.query.filename}.txt`);
})
```

Este código também é vulnerável a uma injeção de comando, pois usa o parâmetro `filename` da solicitação GET como parte do comando sem sanitizá-lo primeiro. Aplicações web PHP e NodeJS podem ser exploradas usando os mesmos métodos de injeção de comando.

Outras linguagens de programação para desenvolvimento web têm funções semelhantes usadas para os mesmos propósitos e, se vulneráveis, podem ser exploradas pelos mesmos métodos de injeção de comando. Além disso, as vulnerabilidades de injeção de comando não são exclusivas de aplicações web, mas também podem afetar outros binários e clientes robustos se eles passarem entrada não sanitizada para uma função que executa comandos do sistema, podendo ser explorados pelos mesmos métodos de injeção de comando.

A seção seguinte abordará diferentes métodos para detectar e explorar vulnerabilidades de injeção de comando em aplicações web.
