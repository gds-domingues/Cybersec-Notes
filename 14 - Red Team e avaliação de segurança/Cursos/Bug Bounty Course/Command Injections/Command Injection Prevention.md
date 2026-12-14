---
tipo: curso
notion_id: 1c3b843c69aa817bae42fa6ed5e23233
fonte_url: https://app.notion.com/p/1c3b843c69aa817bae42fa6ed5e23233
titulo_original: Command Injection Prevention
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
- Prevention
ultima_edicao_origem: '2025-03-27T17:42:17.478Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/curso
- origem/gds-defence
- estudo/aula
- tema/seguranca-web
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Cursos/Cursos/Bug Bounty Course/Bug Bounty Hunter Courses Notes/Command Injections/Command Injection Notes/Command Injection Prevention 1c3b843c69aa817bae42fa6ed5e23233.md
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
# Command Injection Prevention

[[14 - Red Team e avaliação de segurança/Cursos/Bug Bounty Course/00 - Curso - Bug Bounty Course#Command Injections|Bug Bounty Course]]  ·  [[08 - Segurança de aplicações e produtos/Mapa - Segurança de aplicações e produtos|Segurança de aplicações e produtos]]

Tags: Prevention
Página: 11

### **Prevenindo Vulnerabilidades de Injeção de Comando**

Agora que temos uma compreensão sólida de como ocorrem as vulnerabilidades de injeção de comando e como certas mitigacões, como filtros de caracteres e comandos, podem ser contornadas, vamos discutir métodos para prevenir essas vulnerabilidades em nossas aplicações web e configurar corretamente o servidor web para evitar esses problemas.

### **Comandos do Sistema**

Devemos sempre evitar usar funções que executam comandos do sistema, especialmente se estivermos usando a entrada do usuário com elas. Mesmo quando não estamos inserindo diretamente a entrada do usuário nessas funções, um usuário pode conseguir influenciá-las indiretamente, o que pode eventualmente levar a uma vulnerabilidade de injeção de comando.

Em vez de usar funções de execução de comandos do sistema, devemos usar funções internas que realizam a funcionalidade necessária, já que as linguagens de back-end geralmente possuem implementações seguras desses tipos de funcionalidades. Por exemplo, se quisermos testar se um determinado host está ativo com PHP, podemos usar a função `fsockopen`, que não deve ser explorável para executar comandos do sistema arbitrários.

Se precisarmos executar um comando do sistema e não encontrarmos uma função interna que possa realizar a mesma funcionalidade, nunca devemos usar diretamente a entrada do usuário com essas funções, mas sempre validar e sanitizar a entrada do usuário no back-end. Além disso, devemos tentar limitar o uso dessas funções o máximo possível e usá-las apenas quando não houver alternativa interna para a funcionalidade que precisamos.

### **Validação de Entrada**

Seja utilizando funções internas ou funções de execução de comandos do sistema, devemos sempre validar e depois sanitizar a entrada do usuário. A validação de entrada é feita para garantir que ela corresponda ao formato esperado, de modo que a solicitação seja negada se não corresponder. Em nossa aplicação web de exemplo, vimos que houve uma tentativa de validação de entrada no front-end, mas a validação deve ser feita tanto no front-end quanto no back-end.

Em PHP, como em muitas outras linguagens de desenvolvimento web, há filtros internos para uma variedade de formatos padrão, como e-mails, URLs e até mesmo IPs, que podem ser usados com a função `filter_var`, como segue:

```php
if (filter_var($_GET['ip'], FILTER_VALIDATE_IP)) {
    // chamar função
} else {
    // negar solicitação
}
```

Se quisermos validar um formato não padrão diferente, podemos usar uma Expressão Regular (regex) com a função `preg_match`. O mesmo pode ser feito com JavaScript para o front-end e back-end (NodeJS), como segue:

```jsx
if(/^(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)$/.test(ip)){
    // chamar função
}
else{
    // negar solicitação
}
```

Assim como no PHP, com NodeJS também podemos usar bibliotecas para validar vários formatos padrão, como `is-ip`, que podemos instalar com npm e depois usar a função `isIp(ip)` em nosso código. Você pode ler os manuais de outras linguagens, como .NET ou Java, para descobrir como validar a entrada do usuário em cada linguagem respectiva.

### **Sanitização de Entrada**

A parte mais crítica para prevenir qualquer vulnerabilidade de injeção é a sanitização da entrada, que significa remover quaisquer caracteres especiais desnecessários da entrada do usuário. A sanitização da entrada é sempre realizada após a validação da entrada. Mesmo após validar que a entrada fornecida está no formato adequado, ainda devemos realizar a sanitização e remover quaisquer caracteres especiais não exigidos pelo formato específico, já que há casos em que a validação da entrada pode falhar (por exemplo, uma regex inadequada).

Em nosso código de exemplo, vimos que, ao lidarmos com filtros de caracteres e comandos, estava sendo feita uma lista negra de certas palavras e procurando por elas na entrada do usuário. Geralmente, essa abordagem não é boa o suficiente para prevenir injeções, e devemos usar funções internas para remover quaisquer caracteres especiais. Podemos usar `preg_replace` para remover caracteres especiais da entrada do usuário, como segue:

```php
$ip = preg_replace('/[^A-Za-z0-9.]/', '', $_GET['ip']);
```

Como podemos ver, a regex acima permite apenas caracteres alfanuméricos (A-Za-z0-9) e permite um caractere ponto (.) conforme necessário para IPs. Quaisquer outros caracteres serão removidos da string. O mesmo pode ser feito com JavaScript, como segue:

```jsx
var ip = ip.replace(/[^A-Za-z0-9.]/g, '');
```

Também podemos usar a biblioteca DOMPurify para um back-end NodeJS, como segue:

```jsx
import DOMPurify from 'dompurify';
var ip = DOMPurify.sanitize(ip);
```

Em certos casos, podemos querer permitir todos os caracteres especiais (por exemplo, comentários de usuários), então podemos usar a mesma função `filter_var` que usamos com a validação de entrada e usar o filtro `escapeshellcmd` para escapar quaisquer caracteres especiais, de modo que não possam causar injeções. Para NodeJS, podemos simplesmente usar a função `escape(ip)`. No entanto, como vimos neste módulo, escapar caracteres especiais geralmente não é considerado uma prática segura, pois muitas vezes pode ser contornado através de várias técnicas.

Para mais informações sobre validação e sanitização de entrada para prevenir injeções de comando, você pode consultar o módulo **Secure Coding 101: JavaScript**, que cobre como auditar o código-fonte de uma aplicação web para identificar vulnerabilidades de injeção de comando e depois trabalhar para corrigir essas vulnerabilidades adequadamente.

### **Configuração do Servidor**

Finalmente, devemos garantir que nosso servidor de back-end esteja configurado de forma segura para reduzir o impacto caso o servidor web seja comprometido. Algumas das configurações que podemos implementar são:

- Usar o Firewall de Aplicações Web interno do servidor web (por exemplo, no Apache `mod_security`), além de um WAF externo (por exemplo, Cloudflare, Fortinet, Imperva, etc.)
- Seguir o Princípio do Menor Privilégio (PoLP) executando o servidor web como um usuário de baixo privilégio (por exemplo, `www-data`)
- Prevenir a execução de certas funções pelo servidor web (por exemplo, em PHP `disable_functions=system,...`)
- Limitar o escopo acessível pela aplicação web à sua pasta (por exemplo, em PHP `open_basedir = '/var/www/html'`)
- Rejeitar solicitações duplamente codificadas e caracteres não-ASCII em URLs
- Evitar o uso de bibliotecas e módulos sensíveis/desatualizados (por exemplo, PHP CGI)

No final, mesmo após todas essas mitigacões de segurança e configurações, devemos realizar as técnicas de teste de penetração que aprendemos neste módulo para verificar se qualquer funcionalidade da aplicação web ainda pode ser vulnerável à injeção de comando. Como algumas aplicações web têm milhões de linhas de código, qualquer erro em qualquer linha de código pode ser suficiente para introduzir uma vulnerabilidade. Portanto, devemos tentar proteger a aplicação web complementando as melhores práticas de codificação segura com testes de penetração minuciosos.
