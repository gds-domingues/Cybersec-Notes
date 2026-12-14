# Lógica e Operadores Booleanos

Multi-select: Matemática

Operadores lógicos permitem fazer atribuições e comparações, sendo utilizados em testes condicionais (como em declarações `if`).

| **Operação Lógica** | **Operador** | **Exemplo** |
| --- | --- | --- |
| Equivalência | `==` | `if x == 5` |
| Menor que | `<` | `if x < 5` |
| Menor ou igual a | `<=` | `if x <= 5` |
| Maior que | `>` | `if x > 5` |
| Maior ou igual a | `>=` | `if x >= 5` |

Operadores booleanos são usados para conectar e comparar relações entre afirmações. Assim como em uma declaração `if`, as condições podem ser verdadeiras ou falsas.

| **Operação Booleana** | **Operador** | **Exemplo** |
| --- | --- | --- |
| Ambas as condições devem ser verdadeiras | `AND` | `if x >= 5 AND x <= 100` |
| Apenas uma condição precisa ser verdadeira | `OR` | `if x == 1 OR x == 10` |
| Se uma condição é o oposto de um argumento | `NOT` | `if NOT y` |

Vamos ver alguns exemplos de código Python:

```python
a = 1
if a == 1 or a > 10:
    print("a é 1 ou está acima de 10")

name = "bob"
hungry = True
if name == "bob" and hungry == True:
    print("bob está com fome")
elif name == "bob" and not hungry:
    print("bob não está com fome")
else: # Se todas as outras condições if não forem atendidas
    print("Não sei quem é ou se está com fome")
```

---

**Explicação Didática:**

1. **Operadores Lógicos:** São usados para comparar valores. Operadores como `==`, `<`, `<=`, `>`, `>=` ajudam a verificar a relação entre variáveis e valores. Por exemplo, `if x == 5` verifica se `x` é igual a 5.
2. **Operadores Booleanos:** Permitem combinar condições:
    - **AND:** Ambas as condições devem ser verdadeiras para que a expressão seja `True`. Exemplo: `if x >= 5 and x <= 100` verifica se `x` está entre 5 e 100.
    - **OR:** Apenas uma condição precisa ser verdadeira para que a expressão seja `True`. Exemplo: `if x == 1 or x == 10` retorna `True` se `x` for 1 ou 10.
    - **NOT:** Inverte o valor lógico. Exemplo: `if not hungry` é verdadeiro quando `hungry` é `False`.
3. **Estrutura Condicional:** O código Python exemplifica o uso de operadores booleanos em uma estrutura `if-elif-else`, permitindo testar várias condições e definir diferentes resultados para cada caso.

# Exercício

**Testando Operadores Lógicos e Booleanos**

**Objetivo:** Crie um programa que solicite ao usuário dois números e uma palavra, e então use operadores lógicos e booleanos para verificar condições e exibir mensagens.

1. Solicite ao usuário que insira um número e armazene-o na variável `x`.
2. Solicite ao usuário que insira outro número e armazene-o na variável `y`.
3. Solicite ao usuário que insira uma palavra e armazene-a na variável `palavra`.

Com esses dados, verifique as seguintes condições e exiba mensagens apropriadas:

- Se `x` for maior que 10 **e** `y` for menor que 20, exiba a mensagem: `"x é maior que 10 e y é menor que 20"`.
- Se `x` for igual a `y` **ou** `palavra` for igual a `"Python"`, exiba: `"x é igual a y ou a palavra é Python"`.
- Se `x` for diferente de `y`, **e** `palavra` **não** for igual a `"Python"`, exiba: `"x e y são diferentes, e a palavra não é Python"`.

**Exemplo de Saída Esperada:**

```
Digite um número para x: 15
Digite um número para y: 18
Digite uma palavra: código

x é maior que 10 e y é menor que 20
x e y são diferentes, e a palavra não é Python
```

Esse exercício permite que você pratique operadores lógicos e booleanos de forma rápida, aplicando o que foi aprendido para criar condições e exibir resultados específicos.