---
tipo: curso
notion_id: 1c3b843c69aa811bb0efffc4541b959c
fonte_url: https://app.notion.com/p/1c3b843c69aa811bb0efffc4541b959c
titulo_original: Introduction to File Inclusion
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
- Introduction
ultima_edicao_origem: '2025-03-27T17:41:10.478Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/File Inclusion/File Inclusion Notes/Introduction to File Inclusion 1c3b843c69aa811bb0efffc4541b959c.md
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
# Introduction to File Inclusion

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#File Inclusion|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Introduction
Página: 1

Muitas linguagens modernas de back-end, como PHP, Javascript ou Java, utilizam parâmetros HTTP para especificar o que é mostrado na página web, o que permite construir páginas dinâmicas, reduzir o tamanho geral do script e simplificar o código. Nesses casos, os parâmetros são usados para especificar qual recurso é mostrado na página. Se essas funcionalidades não forem codificadas de forma segura, um atacante pode manipular esses parâmetros para exibir o conteúdo de qualquer arquivo local no servidor de hospedagem, levando a uma vulnerabilidade de Inclusão de Arquivo Local (LFI).

**Inclusão de Arquivo Local (LFI)**

1. **Localização Comum de LFI**: Um lugar comum onde encontramos LFI é nos motores de template. Para manter a consistência visual em um aplicativo web ao navegar entre páginas, um motor de template exibe uma página que mostra as partes estáticas comuns, como cabeçalho, barra de navegação e rodapé, e carrega dinamicamente outros conteúdos que mudam entre as páginas. Caso contrário, seria necessário modificar cada página no servidor quando alterações são feitas nas partes estáticas. É por isso que frequentemente vemos um parâmetro como `/index.php?page=about`, onde `index.php` define o conteúdo estático (por exemplo, cabeçalho/rodapé) e depois carrega apenas o conteúdo dinâmico especificado no parâmetro, que neste caso pode ser lido de um arquivo chamado `about.php`. Como temos controle sobre a parte `about` da requisição, é possível que a aplicação web busque outros arquivos e os exiba na página.

**Consequências das Vulnerabilidades de LFI**

- **Divulgação de Código Fonte**: Vazamento de código fonte pode permitir que os atacantes testem o código em busca de outras vulnerabilidades, expondo vulnerabilidades anteriormente desconhecidas.
- **Exposição de Dados Sensíveis**: O vazamento de dados sensíveis pode permitir que os atacantes enumerem o servidor remoto em busca de outras fraquezas, vazem credenciais e chaves que podem permitir acesso direto ao servidor remoto.
- **Execução Remota de Código**: Em condições específicas, LFI pode permitir que os atacantes executem código no servidor remoto, comprometendo o servidor back-end inteiro e quaisquer outros servidores conectados a ele.

**Exemplos de Código Vulnerável**

Para entender como tais vulnerabilidades ocorrem, vamos analisar alguns exemplos de código vulnerável à Inclusão de Arquivos:

**PHP**

```php
if (isset($_GET['language'])) {
    include($_GET['language']);
}
```

Neste exemplo, o parâmetro `language` é passado diretamente para a função `include()`. Qualquer caminho passado pelo parâmetro `language` será carregado na página, incluindo arquivos locais no servidor back-end. Esta vulnerabilidade não se limita à função `include()`, pois muitas outras funções PHP levariam à mesma vulnerabilidade se tivéssemos controle sobre o caminho passado para elas. Tais funções incluem `include_once()`, `require()`, `require_once()`, `file_get_contents()` e várias outras.

**NodeJS**

```jsx
if (req.query.language) {
    fs.readFile(path.join(__dirname, req.query.language), function (err, data) {
        res.write(data);
    });
}
```

Neste exemplo, o parâmetro passado na URL é usado pela função `readFile`, que então escreve o conteúdo do arquivo na resposta HTTP. Outro exemplo é a função `render()` no framework Express.js, que usa o parâmetro `language` para determinar de qual diretório deve puxar a página `about.html`.

**Java**

```
<c:if test="${not empty param.language}">
    <jsp:include file="<%= request.getParameter('language') %>" />
</c:if>
```

Neste exemplo JSP, a função `include` pode carregar um arquivo local ou uma URL especificada, enquanto a função `import` pode renderizar um arquivo local ou uma URL, como mostrado no exemplo.

**.NET**

```
@if (!string.IsNullOrEmpty(HttpContext.Request.Query['language'])) {
    <% Response.WriteFile("<% HttpContext.Request.Query['language'] %>"); %>
}
```

Neste exemplo, a função `Response.WriteFile` recebe um caminho de arquivo como entrada e escreve seu conteúdo na resposta. O caminho pode ser obtido de um parâmetro GET para carregamento de conteúdo dinâmico, como mostrado.

**Leitura vs Execução**

Os exemplos mostram que as vulnerabilidades de Inclusão de Arquivos podem ocorrer em qualquer servidor web e em qualquer framework de desenvolvimento, pois todos eles oferecem funcionalidades para carregar conteúdo dinâmico e lidar com templates de front-end. É importante observar que algumas funções apenas leem o conteúdo dos arquivos especificados, enquanto outras também executam esses arquivos. Além disso, algumas funções permitem especificar URLs remotas, enquanto outras funcionam apenas com arquivos locais do servidor back-end.

| Função | Leitura de Conteúdo | Execução | URL Remoto |
| --- | --- | --- | --- |
| **PHP** |  |  |  |
| include()/include_once() | ✅ | ✅ | ✅ |
| require()/require_once() | ✅ | ✅ | ❌ |
| file_get_contents() | ✅ | ❌ | ✅ |
| fopen()/file() | ✅ | ❌ | ❌ |
| **NodeJS** |  |  |  |
| fs.readFile() | ✅ | ❌ | ❌ |
| fs.sendFile() | ✅ | ❌ | ❌ |
| res.render() | ✅ | ✅ | ❌ |
| **Java** |  |  |  |
| include | ✅ | ❌ | ❌ |
| import | ✅ | ✅ | ✅ |
| **.NET** |  |  |  |
| @Html.Partial() | ✅ | ❌ | ❌ |
| @Html.RemotePartial() | ✅ | ❌ | ✅ |
| Response.WriteFile() | ✅ | ❌ | ❌ |
| include | ✅ | ✅ | ✅ |

Essa diferença é significativa, pois a execução de arquivos pode permitir a execução de código e, eventualmente, levar à execução de código, enquanto apenas a leitura do conteúdo do arquivo permitiria apenas a leitura do código fonte sem execução de código. Além disso, se tivermos acesso ao código fonte em um exercício de caixa branca ou em uma auditoria de código, conhecer essas ações nos ajuda a identificar potenciais vulnerabilidades de Inclusão de Arquivos, especialmente se houver entrada controlada pelo usuário passando por elas.

Em todos os casos, as vulnerabilidades de Inclusão de Arquivos são críticas e podem eventualmente comprometer todo o servidor back-end. Mesmo que só possamos ler o código fonte do aplicativo web, ainda podemos comprometer o aplicativo web, pois podemos revelar outras vulnerabilidades mencionadas anteriormente, e o código fonte também pode conter chaves de banco de dados, credenciais de administrador ou outras informações sensíveis.
