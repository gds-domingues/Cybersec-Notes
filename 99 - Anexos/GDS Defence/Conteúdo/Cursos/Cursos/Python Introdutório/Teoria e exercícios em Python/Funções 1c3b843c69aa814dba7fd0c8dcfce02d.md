# Funções

À medida que os programas começam a ficar maiores e mais complexos, parte do seu código pode se tornar repetitivo, com a necessidade de escrever o mesmo código para fazer os mesmos cálculos. É aqui que entram as funções. Uma função é um bloco de código que pode ser chamado em diferentes partes do seu programa.

Você pode ter uma função para calcular a distância entre dois pontos em um mapa ou para exibir texto formatado com base em certas condições. Usar funções elimina o código repetitivo, pois a função pode ser usada várias vezes ao longo de um programa.

```python
def sayHello(name):
    print("Olá " + name + "! Prazer em conhecê-lo.")

sayHello("ben") # A saída é: Olá Ben! Prazer em conhecê-lo.
```

Há alguns componentes importantes que podemos observar nesta função:

- A palavra-chave `def` indica o início de uma função.
- A função é seguida por um nome que o programador define (e é um parâmetro da função). No nosso exemplo, é `sayHello`.
- Após o nome da função, há um par de parênteses `()` que contém valores de entrada, dados que podemos passar para a função. No exemplo, é `name`.
- Dois pontos `:` marcam o final do cabeçalho da função.
- Na função, observe a indentação. Semelhante às instruções `if`, qualquer coisa após os dois pontos e que esteja indentada é considerada parte da função.

Uma função também pode retornar um resultado, veja o bloco de código abaixo:

```python
def calcCost(item):
    if item == "sweets":
        return 3.99
    elif item == "oranges":
        return 1.99
    else:
        return 0.99

spent = 10
spent = spent + calcCost("sweets")
print("Você gastou: " + str(spent))
```

Se chamarmos a função `calcCost` e passarmos "sweets" como o parâmetro `item`, a função retornará um número decimal (float). No código acima, usamos uma variável chamada `spent` e somamos o custo de "sweets" por meio da função `calcCost`; ao chamar `calcCost`, ela retornará o número `3.99`.

---

**Explicação Didática:**

1. **Definindo Funções:** A palavra-chave `def` inicia uma função, seguida pelo nome da função e parênteses que contêm parâmetros (se houver). Os dois pontos `:` indicam o início do bloco de código da função.
2. **Parâmetros e Argumentos:** Parâmetros são variáveis na definição da função que aceitam valores de entrada. No exemplo `sayHello(name)`, `name` é o parâmetro.
3. **Retorno de Valores:** Funções podem retornar valores usando a palavra-chave `return`. Isso permite que a função envie um resultado para o ponto onde foi chamada, como no exemplo `calcCost`, que retorna um custo com base no item.
4. **Utilidade das Funções:** Elas ajudam a organizar o código, reduzir repetição e aumentar a reutilização, permitindo que um mesmo bloco de código seja chamado diversas vezes com diferentes valores de entrada.

# Exercício

Crie um programa que:

1. Defina uma função chamada `calcularDesconto(preco, desconto)` que receba dois parâmetros: `preco` e `desconto` (percentual). A função deve calcular e retornar o preço final após aplicar o desconto.
2. Defina uma função chamada `exibirMensagem(nome, valor)` que receba dois parâmetros: `nome` e `valor`. A função deve exibir uma mensagem personalizada, como `"Olá, [nome]! O valor final após o desconto é: R$ [valor]"`.
3. No código principal:
    - Solicite ao usuário o preço original de um produto.
    - Solicite o percentual de desconto a ser aplicado.
    - Use `calcularDesconto` para calcular o preço final.
    - Use `exibirMensagem` para mostrar uma mensagem ao usuário com o nome e o valor final.

**Exemplo de Saída Esperada:**

```
Digite o seu nome: Maria
Digite o preço do produto: 100
Digite o percentual de desconto: 20
Olá, Maria! O valor final após o desconto é: R$ 80.0
```

Esse exercício permitirá que você pratique a criação de funções com parâmetros e retorno de valores, bem como a exibição de mensagens personalizadas.