# Default Credentials

Tags: Password Attacks
Página: 8

### Testando Credenciais Padrão

Muitas aplicações web são configuradas com credenciais padrão para permitir o acesso após a instalação. No entanto, essas credenciais devem ser alteradas após a configuração inicial da aplicação web; caso contrário, elas fornecem um meio fácil para atacantes obterem acesso autenticado. Portanto, testar credenciais padrão é uma parte essencial dos testes de autenticação no Guia de Testes de Segurança de Aplicações Web da OWASP. De acordo com a OWASP, credenciais padrão comuns incluem admin e password.

### Testando Credenciais Padrão

Muitas plataformas fornecem listas de credenciais padrão para uma ampla variedade de aplicações web. Um exemplo é o banco de dados web mantido pelo CIRT.net. Por exemplo, se identificarmos um dispositivo Cisco durante um teste de penetração, podemos procurar no banco de dados por credenciais padrão para dispositivos Cisco:

[https://www.cirt.net/passwords](https://www.cirt.net/passwords)

![Untitled](../../../../../../../../attachments/ef2cb1be-8e62-44e3-ad0b-d2e32670751f/Untitled.png)

Outros recursos incluem o SecLists Default Credentials e o repositório SCADA no GitHub, que contém uma lista de senhas padrão para uma variedade de fornecedores diferentes.

Uma busca direcionada na internet é uma maneira diferente de obter credenciais padrão para uma aplicação web. Suponha que nos deparamos com uma aplicação BookStack durante um engajamento:

[http://bookstack.htb](http://bookstack.htb/)

![Untitled](../../../../../../../../attachments/66ab523f-b602-4988-aed2-c4f8f17d3599/Untitled.png)

Podemos tentar procurar por credenciais padrão pesquisando algo como "bookstack default credentials":

[https://google.com/](https://google.com/)

![Untitled](../../../../../../../../attachments/ea0be996-e68c-46bf-b0c8-30a2df89bdd2/Untitled.png)

Como podemos ver, os resultados contêm as instruções de instalação para o BookStack, que afirmam que as credenciais padrão de admin são `admin@admin.com:password`.