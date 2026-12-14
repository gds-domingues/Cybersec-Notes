# Preventing XSLT Injection

Tags: XSLT Injection
Página: 18

### Prevenção de Vulnerabilidades de Injeção XSLT

Após discutir como identificar e explorar vulnerabilidades de injeção XSLT nas seções anteriores, concluiremos este módulo discutindo como preveni-las.

### Prevenção

Semelhante a todas as vulnerabilidades de injeção discutidas neste módulo, a injeção XSLT pode ser evitada garantindo que a entrada do usuário não seja inserida nos dados XSL antes do processamento pelo processador XSLT. No entanto, se a saída precisar refletir valores fornecidos pelo usuário, pode ser necessário adicionar dados fornecidos pelo usuário ao documento XSL antes do processamento. Nesse caso, é essencial implementar uma sanitização e validação de entrada adequadas para evitar vulnerabilidades de injeção XSLT. Isso pode impedir que os atacantes injetem elementos XSLT adicionais, embora a implementação possa depender do formato da saída.

Por exemplo, se o processador XSLT gerar uma resposta HTML, codificar em HTML a entrada do usuário antes de inseri-la nos dados XSL pode prevenir vulnerabilidades de injeção XSLT. Como a codificação HTML converte todas as instâncias de `<` para `&lt;` e `>` para `&gt;`, um atacante não deve ser capaz de injetar elementos XSLT adicionais, evitando assim uma vulnerabilidade de injeção XSLT.

Medidas adicionais de hardening, como executar o processador XSLT como um processo com privilégios baixos, impedir o uso de funções externas desativando funções PHP dentro do XSLT e manter a biblioteca XSLT atualizada, podem mitigar o impacto de possíveis vulnerabilidades de injeção XSLT.