# Operadores Matemáticos

Multi-select: Matemática

Agora, vamos abordar os operadores matemáticos e como eles podem ser aplicados em Python. Assim como uma calculadora, temos operações como adição, subtração, multiplicação e divisão; com Python, podemos programar nossa própria calculadora. Afinal, programar é apenas escrever regras para o computador seguir, dado certos dados de entrada e condições. A tabela abaixo mostra as diferentes operações.

| Operador | Símbolo | Exemplo |
| --- | --- | --- |
| Adição | + | 1 + 1 = 2 |
| Subtração | - | 5 - 1 = 4 |
| Multiplicação | * | 10 * 10 = 100 |
| Divisão | / | 10 / 2 = 5 |
| Módulo | % | 10 % 2 = 0 |
| Exponenciação | ** | 5 ** 2 = 25 (5²) |

Agora que conhecemos os operadores matemáticos básicos, vamos passar para os operadores de comparação; eles têm um papel importante em Python e serão ainda mais explorados quando abordarmos loops e instruções condicionais (if). Esses operadores são usados para avaliar uma condição específica do programa em um determinado estado.

| Operador | Símbolo |
| --- | --- |
| Maior que | > |
| Menor que | < |
| Igual a | == |
| Diferente de | != |
| Maior ou igual a | >= |
| Menor ou igual a | <= |

---

**Explicação Didática:**

1. **Operadores Matemáticos em Python:** Esses operadores funcionam como em uma calculadora, mas em vez de clicar em botões, você escreve o código que executa a operação.
    - **Exemplo de uso**: `3 + 2` para somar, `4 * 5` para multiplicar, etc.
    - **Operador de módulo (%)**: Usado para encontrar o resto da divisão. Por exemplo, `10 % 3` resulta em `1`, pois 10 dividido por 3 tem um resto de 1.
2. **Operadores de Comparação:** Estes são usados para comparar valores, resultando em um valor booleano (`True` ou `False`), fundamental para tomadas de decisão e fluxos de controle.
    - **Exemplo de uso**: `5 > 3` resulta em `True`, indicando que 5 é maior que 3.
    - Operadores como `==` e `!=` são especialmente úteis em verificações de igualdade e desigualdade.

Esses conceitos são fundamentais e formarão a base para expressões condicionais e estruturas de repetição em Python, permitindo que você crie scripts que se adaptem a diferentes cenários.

# Exercício

**Comparação e Operações Matemáticas**

**Objetivo:** Escreva um programa que solicite ao usuário três números e realize as seguintes operações e verificações:

1. Calcule a média dos três números e exiba o resultado.
2. Verifique se a média é maior que o primeiro número inserido e exiba uma mensagem indicando se é "maior" ou "menor".
3. Verifique se a média é um número par ou ímpar, usando o operador de módulo (`%`), e exiba o resultado.

**Exemplo de Saída Esperada:**

```
Digite o primeiro número: 10
Digite o segundo número: 15
Digite o terceiro número: 20

Média dos três números: 15.0
A média é maior que o primeiro número.
A média é um número ímpar.
```

---

**Dicas para Resolver o Exercício:**

1. Use o operador `+` para somar os números e `/` para calcular a média.
2. Use o operador `>` para comparar a média com o primeiro número.
3. Use o operador `%` para verificar se a média é par (`média % 2 == 0`) ou ímpar (`média % 2 != 0`).