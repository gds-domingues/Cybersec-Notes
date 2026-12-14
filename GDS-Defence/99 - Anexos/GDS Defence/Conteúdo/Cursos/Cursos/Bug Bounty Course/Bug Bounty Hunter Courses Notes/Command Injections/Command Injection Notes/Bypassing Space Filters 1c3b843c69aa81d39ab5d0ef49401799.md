# Bypassing Space Filters

Tags: Filter Evasion
Página: 6

Há várias maneiras de detectar tentativas de injeção e múltiplos métodos para contornar essas detecções. Vamos demonstrar o conceito de detecção e como o contorno funciona usando o Linux como exemplo. Aprenderemos a utilizar esses contornos e, eventualmente, como preveni-los. Após compreendermos bem como funcionam, podemos explorar diversas fontes na internet para descobrir outros tipos de contornos e aprender como mitigá-los.

### Contornando Operadores Bloqueados

Veremos que a maioria dos operadores de injeção está, de fato, bloqueada. No entanto, o caractere de nova linha geralmente não está bloqueado, pois pode ser necessário no próprio payload. Sabemos que o caractere de nova linha funciona para adicionar nossos comandos tanto no Linux quanto no Windows. Vamos tentar usá-lo como nosso operador de injeção:

![Untitled](../../../../../../../../attachments/39902ad8-d0bc-4ed6-892b-4615135fadae/Untitled.png)

**Operador de Nova Linha**

Como podemos ver, mesmo que nosso payload inclua um caractere de nova linha, nossa solicitação não foi negada, e obtivemos a saída do comando `ping`, o que significa que esse caractere não está bloqueado e podemos usá-lo como nosso operador de injeção. Vamos começar discutindo como contornar um caractere comumente bloqueado: o caractere de espaço.

### Contornando Espaços Bloqueados

Agora que temos um operador de injeção funcionando, vamos modificar nosso payload original e enviá-lo novamente como `(127.0.0.1%0a whoami)`:

![Untitled](../../../../../../../../attachments/a87e84e0-ac3f-44ca-9f4b-1f11e201419d/Untitled.png)

**Filtro de Espaço**

Como podemos ver, ainda recebemos uma mensagem de erro "entrada inválida", o que significa que ainda temos outros filtros para contornar. Então, como fizemos antes, vamos adicionar o próximo caractere (que é um espaço) e ver se ele causou a negação da solicitação:

![Untitled](../../../../../../../../attachments/4897e186-36d8-4a18-a837-5aa1d5785ace/Untitled.png)

**Filtro de Espaço**

Como podemos observar, o caractere de espaço também está bloqueado. O espaço é um caractere comumente bloqueado, especialmente se a entrada não deve conter espaços, como um IP, por exemplo. No entanto, existem muitas maneiras de adicionar um caractere de espaço sem realmente usar o caractere de espaço!

### Usando Tabs

Usar tabs (`%09`) em vez de espaços é uma técnica que pode funcionar, pois tanto o Linux quanto o Windows aceitam comandos com tabs entre os argumentos, e eles são executados da mesma forma. Então, vamos tentar usar um tab em vez do caractere de espaço `(127.0.0.1%0a%09)` e ver se nossa solicitação é aceita:

![Untitled](../../../../../../../../attachments/bc95c1a5-bdce-4a01-8ffe-d69cc1d1b6d4/Untitled.png)

**Filtro de Espaço**

Como podemos ver, contornamos com sucesso o filtro de caractere de espaço usando um tab. Vamos ver outro método de substituição de caracteres de espaço.

### Usando `$IFS`

Usar a variável de ambiente `$IFS` do Linux também pode funcionar, pois seu valor padrão é um espaço e um tab, o que funcionaria entre os argumentos do comando. Portanto, se usarmos `${IFS}` onde os espaços deveriam estar, a variável deve ser automaticamente substituída por um espaço e nosso comando deve funcionar.

Vamos usar `${IFS}` e ver se funciona `(127.0.0.1%0a${IFS})`:

![Untitled](../../../../../../../../attachments/ecfc5ec6-3d2b-46f1-98f9-629f6894407b/Untitled.png)

**Filtro de Espaço**

Vemos que nossa solicitação não foi negada desta vez, e contornamos o filtro de espaço novamente.

### Usando Expansão de Chaves

Há muitos outros métodos que podemos usar para contornar filtros de espaço. Por exemplo, podemos usar o recurso de Expansão de Chaves do Bash, que adiciona automaticamente espaços entre os argumentos envolvidos entre chaves, da seguinte forma:

**Contornando Filtros de Espaço**

```bash
Gabriel D@htb[/htb]$ {ls,-la}

total 0
drwxr-xr-x 1 21y4d 21y4d   0 Jul 13 07:37 .
drwxr-xr-x 1 21y4d 21y4d   0 Jul 13 13:01 ..
```

Como podemos ver, o comando foi executado com sucesso sem ter espaços nele. Podemos utilizar o mesmo método em contornos de filtros de injeção de comando, usando a expansão de chaves em nossos argumentos de comando, como `(127.0.0.1%0a{ls,-la})`. Para descobrir mais contornos de filtro de espaço, consulte a página PayloadsAllTheThings sobre como escrever comandos sem espaços.

### Exercício

Tente procurar outros métodos para contornar filtros de espaço e use-os com o aplicativo web Host Checker para aprender como funcionam.