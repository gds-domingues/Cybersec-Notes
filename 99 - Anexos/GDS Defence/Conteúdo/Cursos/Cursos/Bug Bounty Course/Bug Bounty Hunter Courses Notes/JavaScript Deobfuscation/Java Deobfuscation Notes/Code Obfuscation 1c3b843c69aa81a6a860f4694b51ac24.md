# Code Obfuscation

Tags: Obfuscation
Página: 3

**Antes de começarmos a aprender sobre deobfuscação, devemos primeiro entender a obfuscação de código. Sem entender como o código é obfuscado, pode ser difícil desobfuscar com sucesso o código, especialmente se ele foi obfuscado usando um obfuscador personalizado.**

**O que é obfuscação**

A obfuscação é uma técnica usada para tornar um script mais difícil de ser lido por humanos, mas permite que ele funcione da mesma forma do ponto de vista técnico, embora o desempenho possa ser mais lento. Isso geralmente é alcançado automaticamente usando uma ferramenta de obfuscação, que recebe o código como entrada e tenta reescrevê-lo de uma maneira muito mais difícil de ser lida, dependendo de seu design.

![Screenshot_2024-07-08_15-16-57.png](../../../../../../../../attachments/e56df319-276b-4e6e-a77f-ecedf47c15e6/Screenshot_2024-07-08_15-16-57.png)

Por exemplo, obfuscadores de código frequentemente transformam o código em um dicionário de todas as palavras e símbolos usados dentro do código e depois tentam reconstruir o código original durante a execução, referindo-se a cada palavra e símbolo do dicionário. O seguinte é um exemplo de um código JavaScript simples sendo obfuscado:

*Codes written in many languages are published and executed without being compiled in interpreted languages, such as Python, PHP, and JavaScript. While Python and PHP usually reside on the server-side and hence are hidden from end-users, JavaScript is usually used within browsers at the client-side, and the code is sent to the user and executed in cleartext. This is why obfuscation is very often used with JavaScript.*

**Casos de Uso**

Existem muitas razões pelas quais os desenvolvedores podem considerar obfuscar seu código. Uma razão comum é ocultar o código original e suas funções para impedir que ele seja reutilizado ou copiado sem permissão do desenvolvedor, tornando mais difícil a engenharia reversa da funcionalidade original do código. Outro motivo é fornecer uma camada de segurança ao lidar com autenticação ou criptografia para evitar ataques às vulnerabilidades que podem ser encontradas no código.

É importante observar que fazer autenticação ou criptografia no lado do cliente não é recomendado, pois o código fica mais vulnerável a ataques dessa forma.

No entanto, o uso mais comum da obfuscação é para ações maliciosas. É comum que atacantes e atores maliciosos obfusquem seus scripts maliciosos para evitar que sistemas de Detecção e Prevenção de Intrusões detectem seus scripts. Na próxima seção, aprenderemos como obfuscar um código JavaScript simples e tentar executá-lo antes e depois da obfuscação para observar quaisquer diferenças.