---
tipo: curso
notion_id: 1c3b843c69aa8148ae73ebeedfda5246
fonte_url: https://app.notion.com/p/1c3b843c69aa8148ae73ebeedfda5246
titulo_original: Hydra Modules
caminho_original:
- GDS Defence
- Conteúdo
- Cursos
- Cursos
- Bug Bounty Course
- Bug Bounty Hunter Courses Notes
- Login Brute Forcing
- Login Brute Notes
tags_originais:
- Web Forms Brute Forcing
ultima_edicao_origem: '2025-03-27T17:41:19.110Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Login Brute Forcing/Login Brute Notes/Hydra Modules 1c3b843c69aa8148ae73ebeedfda5246.md
cobertura_conteudo: completa
responsavel: gds_area_14
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
papel_estudo: aula
curso: Bug Bounty Course
modulo: Login Brute Forcing
---
# Hydra Modules

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Login Brute Forcing|Bug Bounty Course]]

Tags: Web Forms Brute Forcing
Página: 5

### Ataque a Formulários de Login com Hydra

Durante nossa avaliação de penetração, encontramos um formulário de login para administradores no servidor web. É interessante tentar obter acesso sem gerar muito tráfego de rede. Com os painéis de administração, podemos gerenciar servidores, seus serviços e configurações. Muitos painéis de administração também implementaram recursos ou elementos, como o shell b374k, que podem permitir a execução de comandos do sistema operacional diretamente.

### Formulário de Login

![[99 - Anexos/GDS Defence/attachments/d2e39f0c-0f8a-4109-aedb-3251ed2ab8c7/Untitled.png]]

Para causar o menor tráfego de rede possível, é recomendável tentar as 10 credenciais mais populares de administradores, como `admin:admin`.

Se nenhuma dessas credenciais funcionar, podemos recorrer a outro método de ataque amplamente difundido chamado **password spraying**. Este método é baseado na reutilização de senhas já encontradas, adivinhadas ou descriptografadas em várias contas. Como fomos redirecionados para este painel de administração, o mesmo usuário pode ter acesso aqui.

### Força Bruta em Formulários

O Hydra oferece muitos tipos diferentes de requisições que podemos usar para forçar diversos serviços. Se usarmos `hydra -h`, podemos listar os serviços suportados:

```
Gabriel D@htb[/htb]$ hydra -h | grep "Supported services" | tr ":" "\n" | tr " " "\n" | column -e
```

**Serviços suportados:**

```
http[s]-{head|get|post}
http[s]-post-form
```

Para este cenário, os módulos HTTP que nos interessam são:

1. **http[s]-{head|get|post}**: Serve para autenticação HTTP básica.
2. **http[s]-post-form**: Usado para formulários de login, como `.php` ou `.aspx`.

Como a extensão do arquivo é ".php", devemos tentar o módulo `http[s]-post-form`. Para decidir qual módulo usar, precisamos determinar se a aplicação web usa um formulário GET ou POST. Podemos testar tentando fazer login e prestar atenção na URL. Se reconhecermos que qualquer entrada foi inserida na URL, a aplicação web usa um formulário GET. Caso contrário, usa um formulário POST.

![[99 - Anexos/GDS Defence/attachments/fc6a7b8b-1e24-46fd-8550-0bbd2dd482df/Untitled.png]]

### Identificação do Tipo de Formulário

Ao tentar fazer login com quaisquer credenciais e não ver nenhuma de nossa entrada na URL, e a URL não mudar, sabemos que a aplicação web usa um formulário POST.

Baseado no esquema da URL, podemos determinar se é um formulário HTTP ou HTTPS. Se a URL do alvo mostrar `http`, devemos usar o módulo `http-post-form`.

### Uso do Módulo http-post-form

Para saber como usar o módulo `http-post-form`, podemos usar a flag `-U` para listar os parâmetros que ele requer e exemplos de uso:

```
Gabriel D@htb[/htb]$ hydra http-post-form -U
```

**Sintaxe:**

```
<url>:<form parameters>:<condition string>[:<optional>[:<optional>]]
```

1. **URL**: O caminho da página no servidor para fazer GET ou POST.
2. **POST/GET Parameters**: Variáveis POST/GET para nome de usuário/senha substituídas pelos placeholders `^USER^` e `^PASS^`.
3. **Condition String**: String que verifica se o login foi bem-sucedido ou não (por padrão, a condição de login inválido).

**Exemplo:**

```
"/login.php:user=^USER^&pass=^PASS^:incorrect"
```

Para o nosso caso, precisamos fornecer três parâmetros separados por `:`:

1. **Caminho da URL**, que contém o formulário de login.
2. **Parâmetros POST para nome de usuário/senha**.
3. **String de falha/sucesso do login**, que permite ao Hydra reconhecer se a tentativa de login foi bem-sucedida ou não.

### Encontrando a String de Falha/Sucesso

Para permitir que o Hydra distinga entre credenciais enviadas com sucesso e tentativas falhadas, devemos especificar uma string única do código-fonte da página que estamos usando para login. O Hydra examinará o código HTML da página de resposta após cada tentativa, procurando a string fornecida.

Podemos especificar dois tipos diferentes de análise que atuam como um valor Booleano:

- **Falha (FALSO)**: `F=html_content`
- **Sucesso (VERDADEIRO)**: `S=html_content`

Se fornecermos uma string de falha, o Hydra continuará procurando até que a string não seja encontrada na resposta. Outra maneira é fornecer uma string de sucesso, e o Hydra continuará procurando até que a string seja encontrada na resposta.

![[99 - Anexos/GDS Defence/attachments/d9a72f81-cb62-4dc0-b893-4a2103f59cd0/Untitled.png]]

Como não conseguimos fazer login para ver qual seria a resposta de um login bem-sucedido, podemos apenas fornecer uma string que aparece na página de login, mas não após o login. Vamos procurar uma string única que só apareça na página de login, como o botão de login.

Podemos clicar em `[Ctrl + U]` no Firefox para mostrar o código-fonte HTML da página e procurar por "login":

**Código HTML:**

```html
<form name='login' autocomplete='off' class='form' action='' method='post'>
```

Encontramos o botão de login no código HTML. Não precisamos fornecer a string inteira, então usaremos `<form name='login`, que deve ser distinta o suficiente e provavelmente não existirá após um login bem-sucedido.

**Sintaxe para o http-post-form:**

```
"/login.php:user=^USER^&pass=^PASS^:F=<form name='login'"
```

4o mini
