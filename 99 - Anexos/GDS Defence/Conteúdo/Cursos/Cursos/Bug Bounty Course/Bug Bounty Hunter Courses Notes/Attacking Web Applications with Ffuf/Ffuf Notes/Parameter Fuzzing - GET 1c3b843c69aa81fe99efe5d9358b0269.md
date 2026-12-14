# Parameter Fuzzing - GET

Tags: Parameter Fuzzing
Página: 10

Se executarmos uma varredura recursiva com ffuf em admin.academy.htb, deveríamos encontrar 

![Untitled](../../../../../../../../attachments/09bd3939-c91a-4e4b-8ba5-328fbe6817da/Untitled.png)

Se tentarmos acessar esta página, veremos o seguinte:

[http://admin.academy.htb:PORT/admin/admin.php](http://admin.academy.htb:PORT/admin/admin.php)

Isso indica que deve haver algo que identifica os usuários para verificar se têm acesso para ler a bandeira. Não fizemos login, nem temos qualquer cookie que possa ser verificado no backend. Portanto, talvez haja uma chave que possamos passar para a página para ler a bandeira. Tais chaves geralmente são passadas como parâmetro, usando uma requisição HTTP GET ou POST. Esta seção discutirá como fazer fuzzing para esses parâmetros até identificarmos um parâmetro que possa ser aceito pela página.

Dica: Fazer fuzzing em parâmetros pode expor parâmetros não publicados que são acessíveis publicamente. Tais parâmetros tendem a ser menos testados e menos seguros, então é importante testá-los para as vulnerabilidades web que discutimos em outros módulos.

**Fuzzing de Requisição GET**

Assim como fizemos fuzzing em várias partes de um site, usaremos o ffuf para enumerar parâmetros. Vamos começar fazendo fuzzing para requisições GET, que geralmente são passadas imediatamente após a URL, com um símbolo ?, como:

http://admin.academy.htb:PORT/admin/admin.php?param1=chave.

Portanto, tudo o que precisamos fazer é substituir param1 no exemplo acima por FUZZ e executar nossa varredura novamente. Antes de começarmos, no entanto, precisamos escolher uma wordlist apropriada. Novamente, o SecLists tem exatamente isso em /opt/useful/SecLists/Discovery/Web-Content/burp-parameter-names.txt. Com isso, podemos executar nossa varredura.

Mais uma vez, receberemos muitos resultados, então filtraremos o tamanho padrão da resposta que estamos recebendo.

**Fuzzing de Parâmetros - GET**

```
Gabriel D@htb[/htb]$ ffuf -w /opt/useful/SecLists/Discovery/Web-Content/burp-parameter-names.txt:FUZZ -u http://admin.academy.htb:PORT/admin/admin.php?FUZZ=key -fs xxx
```

```
        /'___\  /'___\           /'___\
       /\ \__/ /\ \__/  __  __  /\ \__/
       \ \ ,__\\ \ ,__\/\ \/\ \ \ \ ,__\
        \ \ \_/ \ \ \_/\ \ \_\ \ \ \ \_/
         \ \_\   \ \_\  \ \____/  \ \_\
          \/_/    \/_/   \/___/    \/_/

       v1.1.0-git
________________________________________________

 :: Método           : GET
 :: URL              : http://admin.academy.htb:PORT/admin/admin.php?FUZZ=key
 :: Wordlist         : FUZZ: /opt/useful/SecLists/Discovery/Web-Content/burp-parameter-names.txt
 :: Seguir redirecionamentos : false
 :: Calibração       : false
 :: Tempo limite     : 10
 :: Threads          : 40
 :: Matcher          : Status de resposta: 200,204,301,302,307,401,403
 :: Filtro           : Tamanho da resposta: xxx
________________________________________________

<...CORTADO...>                    [Status: xxx, Tamanho: xxx, Palavras: xxx, Linhas: xxx]
```

Obtemos um retorno positivo. Vamos tentar visitar a página e adicionar este parâmetro GET, e ver se agora conseguimos ler a bandeira:

![Untitled](../../../../../../../../attachments/aa4d70b7-031f-42e3-8182-70d980ffb8e3/Untitled.png)

Como podemos ver, o único retorno que obtivemos foi marcado como obsoleto e parece não estar mais em uso.