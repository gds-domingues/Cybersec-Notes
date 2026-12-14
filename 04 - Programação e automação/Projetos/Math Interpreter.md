---
tipo: projeto
notion_id: 1c3b843c69aa817b8d88e587cec9b05f
fonte_url: https://app.notion.com/p/1c3b843c69aa817b8d88e587cec9b05f
titulo_original: Math Interpreter
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Conditionals
ultima_edicao_origem: '2025-03-27T17:39:22.977Z'
tags:
- area/programacao-e-automacao
- tipo/projeto
- origem/github
- github/codigo
- origem/gds-defence
- tecnologia/python
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_04
estado_pendencia: sem_pendencias_identificadas
pendencias: []
codigo_github_projeto: CS50P-Solutions
codigo_github_arquivos:
- pset1/interpreter/interpreter.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Math Interpreter

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### interpreter.py

[`pset1/interpreter/interpreter.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset1/interpreter/interpreter.py) · `688fd44ead31`

```python
# Get user input for a mathematical expression
e = input("Expression: ")

# Split the expression into three parts (x, operator, z) based on spaces
x, y, z = e.split(" ")

# Convert x and z to float type for numerical operations
x = float(x)
z = float(z)

# Check the operator and perform the corresponding mathematical operation
if y == "+":
    # If the operator is addition, print the result of x + z
    print(x + z)
elif y == "-":
    # If the operator is subtraction, print the result of x - z
    print(x - z)
elif y == "*":
    # If the operator is multiplication, print the result of x * z
    print(x * z)
else:
    # If the operator is not addition, subtraction, or multiplication, assume division and print the result of x / z
    print(x / z)
"""
This code takes a mathematical expression as input (in the form of "x operator z"), 
splits it into its components, converts the numeric parts to float, and then performs the corresponding operation based on the operator. 
If the operator is not one of "+", "-", or "*", it assumes division ("/"). The result is then printed.
"""
```

^gh-aa659cc4aeeacb

### Material anterior da nota
<!-- fim-gds-git:fontes -->

Python already supports math, whereby <i>you</i> can write code to add, subtract, multiply, or divide values and even variables. But let’s write a program that enables <i>users</i> to do math, even without knowing Python.

In a file called <code>interpreter.py</code>, implement a program that prompts the user for an arithmetic expression and then calculates and outputs the result as a floating-point value formatted to one decimal place. Assume that the user’s input will be formatted as <code>x y z</code>, with one space between <code>x</code> and <code>y</code> and one space between <code>y</code> and <code>z</code>, wherein:

- <code>x</code> is an integer
- <code>y</code> is <code>+</code>, <code>, </code>, or <code>/</code>
- <code>z</code> is an integer

For instance, if the user inputs <code>1 + 1</code>, your program should output <code>2.0</code>. Assume that, if <code>y</code> is <code>/</code>, then <code>z</code> will not be <code>0</code>.

Note that, just as <code>python</code> itself is an interpreter for Python, so will your <code>interpreter.py</code> be an interpreter for math!

Recall that a <code>str</code> comes with quite a few methods, per [docs.python.org/3/library/stdtypes.html#string-methods](https://docs.python.org/3/library/stdtypes.html#string-methods), including <code>split</code>, which separates a <code>str</code> into a sequence of values, all of which can be assigned to variables at once. For instance, if <code>expression</code> is a <code>str</code> like <code>1 + 1</code>, then

<code>x, y, z **=** expression.**split**(" ")</code>

will assign <code>1</code> to <code>x</code>, <code>+</code> to <code>y</code>, and <code>1</code> to <code>z</code>.

Solve code below:

```py
e = input("Expression: ")
x, y, z = e.split(" ")
x = float(x)
z = float(z)

if y == "+":
    print(x+z)
elif y == "-":
    print(x-z)
elif y == "*":
    print(x*z)
else:
    print(x/z)

```

Explanation

This code takes an arithmetic expression in the form of <code>number operator number</code> as input from the user and performs the specified operation. Let's break it down:

```py
e = input("Expression: ")
x, y, z = e.split(" ")
x = float(x)
z = float(z)

```

- <code>input("Expression: ")</code>: Prompts the user to enter an expression.
- <code>e.split(" ")</code>: Splits the input string <code>e</code> into three parts based on spaces, assigning them to variables <code>x</code>, <code>y</code>, and <code>z</code>.
- <code>x = float(x)</code> and <code>z = float(z)</code>: Converts the strings <code>x</code> and <code>z</code> into floating-point numbers to enable mathematical operations.

Now, the code performs the arithmetic operation based on the operator provided in the input:

```py
if y == "+":
    print(x+z)
elif y == "-":
    print(x-z)
elif y == "*":
    print(x*z)
else:
    print(x/z)

```

- <code>if y == "+":</code>: Checks if the variable <code>y</code> contains the <code>+</code> operator. If true, it adds <code>x</code> and <code>z</code> and prints the result.
- <code>elif y == "-":</code>: Checks if <code>y</code> contains the \`\` operator. If true, it subtracts <code>z</code> from <code>x</code> and prints the result.
- <code>elif y == "*":</code>: Checks if <code>y</code> contains the \`\` operator. If true, it multiplies <code>x</code> and <code>z</code> and prints the result.
- <code>else:</code>: If none of the above conditions match (i.e., if <code>y</code> contains <code>/</code> or any other operator), it performs division of <code>x</code> by <code>z</code> and prints the result.

In summary, this code segment allows the user to input an arithmetic expression in the format of <code>number operator number</code>, where the operator can be <code>+</code>, <code>-</code>, <code>*</code>, or <code>/</code>. It then carries out the specified arithmetic operation and displays the result.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-817b-8d88-e587cec9b05f/7fc148e2-4826-420b-9461-890e48ef6f43?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=interpreter.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa811fbeb7d0d47efca8ba"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa81f8993ece552267145d"]
- **Exercise Number** — 4
- **Problem Set** — 1
- **Status** — Done
- **Tags** — ["Conditionals"]
- **date:Deadline:is_datetime** — 0
- **date:Deadline:start** — 2023-12-09
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/1/interpreter/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa817b8d88e587cec9b05f)
