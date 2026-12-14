# Cross-Site Scripting (XSS)

Tags: Front End Vulnerabillities
Página: 9

Vulnerabilidades de Injeção de HTML muitas vezes podem ser utilizadas também para realizar ataques de Cross-Site Scripting (XSS) ao injetar código JavaScript para ser executado no lado do cliente. Uma vez que podemos executar código na máquina da vítima, potencialmente podemos obter acesso à conta da vítima ou até mesmo à sua máquina. XSS é muito semelhante à Injeção de HTML na prática. No entanto, XSS envolve a injeção de código JavaScript para realizar ataques mais avançados no lado do cliente, em vez de simplesmente injetar código HTML. Existem três tipos principais de XSS:

| **Type** | **Description** |
| --- | --- |
| `Reflected XSS` | Occurs when user input is displayed on the page after processing (e.g., search result or error message). |
| `Stored XSS` | Occurs when user input is stored in the back end database and then displayed upon retrieval (e.g., posts or comments). |
| `DOM XSS` | Occurs when user input is directly shown in the browser and is written to an `HTML` DOM object (e.g., vulnerable username or page title). |

Podemos tentar injetar o seguinte código JavaScript de XSS DOM como payload, que deveria nos mostrar o valor do cookie para o usuário atual:

```jsx
#"><img src=/ onerror=alert(document.cookie)>
```

Depois de inserir nosso payload e clicar em ok, vemos que uma janela de alerta aparece com o valor do cookie dentro dela:

Este payload está acessando a árvore de documentos HTML e recuperando o valor do objeto cookie. Quando o navegador processa nossa entrada, ela será considerada um novo DOM, e nosso JavaScript será executado, exibindo o valor do cookie de volta para nós em um pop-up.

Um atacante pode aproveitar isso para roubar sessões de cookies e enviá-las para si mesmos e tentar usar o valor do cookie para autenticar na conta da vítima. O mesmo ataque pode ser usado para realizar vários tipos de outros ataques contra os usuários de um aplicativo da web. XSS é um tópico vasto que será abordado em detalhes em módulos posteriores.