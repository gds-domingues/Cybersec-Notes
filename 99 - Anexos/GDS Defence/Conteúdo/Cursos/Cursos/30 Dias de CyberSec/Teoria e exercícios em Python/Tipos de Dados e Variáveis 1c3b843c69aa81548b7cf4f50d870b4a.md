# Tipos de Dados e Variáveis

Multi-select: Matemática

Variáveis permitem que você armazene e atualize dados em um programa de computador. Você tem um nome de variável e armazena dados nesse nome.

```python
food = "ice cream"
money = 2000
```

No exemplo acima, temos 2 variáveis. A variável chamada `food` armazena a string (palavras) "ice cream", enquanto outra variável chamada `money` armazena um número (2000).

Variáveis são poderosas, pois você pode alterá-las ao longo do seu programa. No exemplo a seguir, a variável `age` é definida inicialmente como 30, e então aumentamos o valor dela em 1, fazendo com que o valor final de `age` seja 31. Sinta-se à vontade para copiar e colar o código no editor, executar e ver o resultado.

```python
age = 30
age = age + 1
print(age)
```

Observe que, na linha 2, temos uma forma de atualizar uma variável. À esquerda, temos o nome da variável já criada, `age`, seguido pelo operador `=`. À direita, temos o valor para o qual estamos definindo a variável; no nosso caso, a variável `age` (que está atualmente definida como 30) está sendo aumentada em 1.

Vamos falar sobre Tipos de Dados, que se refere ao tipo de dado que está sendo armazenado em uma variável. Você pode armazenar texto, números e outros tipos. Os tipos de dados mais comuns são:

- **String** - Usado para combinações de caracteres, como letras ou símbolos.
- **Integer** - Números inteiros.
- **Float** - Números que contêm pontos decimais ou para representar frações.
- **Boolean** - Usado para dados restritos às opções `True` ou `False`.
- **List** - Série de diferentes tipos de dados armazenados em uma coleção.

---

**Explicação Didática:**

1. **Definindo Variáveis:** Em Python, você pode dar um nome a um pedaço de dado com o qual quer trabalhar, como `food` ou `money`. Esse nome permite acessar e modificar o dado ao longo do programa.
2. **Atualizando Variáveis:** O exemplo `age = age + 1` mostra como atualizar o valor de uma variável com base em seu valor anterior. Esse tipo de operação é útil para manter contagens, atualizar valores automaticamente e gerenciar dados.
3. **Tipos de Dados Importantes:**
    - **String**: Texto, como nomes ou qualquer sequência de caracteres.
    - **Integer**: Números inteiros, úteis para contagens e cálculos inteiros.
    - **Float**: Números com decimais, para valores fracionários ou medidas mais precisas.
    - **Boolean**: Valores `True` ou `False`, usados para decisões e condições no programa.
    - **List**: Uma coleção que pode armazenar múltiplos valores, permitindo que você agrupe dados relacionados em um só lugar.

Compreender variáveis e tipos de dados é essencial para manipular e estruturar informações em qualquer programa Python.

### Tipos de Dados

- **String**: Representa o texto (como "Title" e "Seen By").
- **Float**: Números decimais, utilizados em "Rating".
- **Integer**: Números inteiros, utilizados em "Times Viewed".
- **Boolean**: Valores True ou False, em "Favorite".
- **List**: Conjunto de valores separados por vírgula, em "Seen By".

| **Title** | **Rating** | **Times Viewed** | **Favorite** | **Seen By** |
| --- | --- | --- | --- | --- |
| Star Wars | 9.8 | 13 | True | Alice, Bob |
| Matrix | 8.5 | 23 | False | Charlie |
| Indiana Jones | 6.1 | 3 | False | Daniel, Evie |

# Exercício

**Trabalhando com Variáveis e Tipos de Dados**

**Objetivo:** Pratique a criação, atualização e exibição de variáveis em Python.

1. Crie três variáveis com os seguintes dados:
    - Uma variável `nome` para armazenar o nome de uma pessoa (como uma string).
    - Uma variável `idade` para armazenar a idade da pessoa (como um número inteiro).
    - Uma variável `altura` para armazenar a altura da pessoa em metros (como um número decimal ou float).
2. Aumente a idade da pessoa em 1 ano e atualize a variável `idade`.
3. Crie uma variável `is_adult` que armazena um valor booleano (`True` ou `False`) dependendo se a pessoa tem 18 anos ou mais.
4. Exiba todas as variáveis com a função `print()`, mostrando uma mensagem clara para cada dado, como no exemplo:
    
    ```
    Nome: Maria
    Idade: 21
    Altura: 1.68
    É adulto: True
    ```
    

**Dicas:**

- Use o operador `+` para atualizar a variável `idade`.
- Para definir `is_adult`, utilize uma expressão condicional para verificar se a idade é maior ou igual a 18.

Esse exercício revisa a criação de variáveis, operações com tipos de dados e condicionais para tipos booleanos, consolidando o aprendizado em 10 minutos ou menos.