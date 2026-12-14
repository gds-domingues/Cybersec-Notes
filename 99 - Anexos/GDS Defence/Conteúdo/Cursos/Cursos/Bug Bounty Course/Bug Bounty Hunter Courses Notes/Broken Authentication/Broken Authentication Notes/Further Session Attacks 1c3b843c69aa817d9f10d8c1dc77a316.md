# Further Session Attacks

Tags: Session Attacks
Página: 13

### Ataques Avançados em Tokens de Sessão: Fixação de Sessão e Tempo de Expiração Inadequado

Após discutirmos como atacar tokens de sessão, agora abordaremos dois vetores de ataque relacionados ao manuseio inadequado de tokens de sessão em aplicações web.

Ataques mais avançados, como o Session Puzzling, são cobertos no módulo Abusing HTTP Misconfigurations.

### Fixação de Sessão (Session Fixation)

A Fixação de Sessão é um ataque que permite que um invasor obtenha uma sessão válida de uma vítima. Uma aplicação web vulnerável à fixação de sessão não atribui um novo token de sessão após uma autenticação bem-sucedida. Se um invasor consegue forçar a vítima a usar um token de sessão escolhido pelo invasor, a fixação de sessão permite que o invasor roube a sessão da vítima e acesse a conta dela.

Por exemplo, suponha que uma aplicação web vulnerável à fixação de sessão use um token de sessão no cookie HTTP de sessão. Além disso, a aplicação web define o cookie de sessão do usuário para um valor fornecido no parâmetro GET `sid`. Nessas circunstâncias, um ataque de fixação de sessão pode ser realizado da seguinte forma:

1. **Obtendo um Token de Sessão Válido:**
    - Um invasor obtém um token de sessão válido autenticando-se na aplicação web. Suponhamos que o token de sessão seja `a1b2c3d4e5f6`.
    - Em seguida, o invasor invalida sua sessão fazendo logout.
2. **Enganando a Vítima:**
    - O invasor engana a vítima para usar o token de sessão conhecido enviando o seguinte link: `http://vulnerable.htb/?sid=a1b2c3d4e5f6`.
    - Quando a vítima clica neste link, a aplicação web define o cookie de sessão para o valor fornecido, ou seja, a resposta se parece com isto:
        
        ```less
        HTTP/1.1 200 OK
        [...]
        Set-Cookie: session=a1b2c3d4e5f6
        [...]
        ```
        
3. **Autenticando-se:**
    - A vítima autentica-se na aplicação web vulnerável. O navegador da vítima já armazena o cookie de sessão fornecido pelo invasor, então ele é enviado juntamente com a solicitação de login.
    - A vítima usa o token de sessão fornecido pelo invasor, pois a aplicação web não atribui um novo token.
4. **Sequestrando a Sessão:**
    - Como o invasor conhece o token de sessão da vítima (`a1b2c3d4e5f6`), ele pode sequestrar a sessão da vítima.

Para evitar ataques de fixação de sessão, uma aplicação web deve atribuir um novo token de sessão gerado aleatoriamente após uma autenticação bem-sucedida.

### Tempo de Expiração Inadequado de Sessão

Por fim, uma aplicação web deve definir um tempo de expiração adequado para um token de sessão. Após o intervalo de tempo definido no tempo de expiração da sessão ter passado, a sessão expira, e o token de sessão não é mais aceito. Se uma aplicação web não definir um tempo de expiração para a sessão, o token de sessão seria válido indefinidamente, permitindo que um atacante use uma sessão sequestrada efetivamente para sempre.

Para a segurança de uma aplicação web, o tempo de expiração da sessão deve ser definido adequadamente. Como cada aplicação web tem diferentes requisitos de negócios, não há um valor universal de tempo de expiração de sessão. Por exemplo, uma aplicação web que lida com dados de saúde sensíveis provavelmente deve definir um tempo de expiração da sessão na faixa de minutos. Em contraste, uma aplicação web de mídia social pode definir um tempo de expiração de sessão de várias horas.