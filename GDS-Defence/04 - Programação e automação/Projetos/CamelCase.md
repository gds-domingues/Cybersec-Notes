---
tipo: projeto
notion_id: 1c3b843c69aa8179bcc2c39613bdf6b5
fonte_url: https://app.notion.com/p/1c3b843c69aa8179bcc2c39613bdf6b5
titulo_original: CamelCase
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Loops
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
- pset2/camel/camel.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# CamelCase

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### camel.py

[`pset2/camel/camel.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset2/camel/camel.py) · `00c7b55054e2`

```python
# Get user input for a variable name in camel case
camel_case_input = input("Enter a variable name in camel case: ")

# Initialize an empty string for the snake case version
snake_case_output = ''

# Iterate through each character in the camel case input
for char in camel_case_input:
    # Check if the character is uppercase
    if char.isupper():
        # If uppercase, add an underscore and the lowercase version of the character to the snake case output
        snake_case_output += '_' + char.lower()
    else:
        # If not uppercase, simply add the character to the snake case output
        snake_case_output += char

# Print the resulting snake case version
print(f"The snake case version is: {snake_case_output}")
"""
This code takes a variable name in camel case as input, converts it to snake case, and then prints the snake case version. 
It adds underscores before each uppercase letter and converts the uppercase letter to lowercase.
"""
```

^gh-a02927e827233a

### Material anterior da nota
<!-- fim-gds-git:fontes -->

In some languages, it’s common to use [camel case](https://en.wikipedia.org/wiki/Camel_case) (otherwise known as “mixed case”) for variables’ names when those names comprise multiple words, whereby the first letter of the first word is lowercase but the first letter of each subsequent word is uppercase.

For instance, whereas a variable for a user’s name might be called <code>name</code>, a variable for a user’s first name might be called <code>firstName</code>, and a variable for a user’s preferred first name (e.g., nickname) might be called <code>preferredFirstName</code>.

Python, by contrast, [recommends](https://peps.python.org/pep-0008/#function-and-variable-names) [snake case](https://en.wikipedia.org/wiki/Snake_case), whereby words are instead separated by underscores (<code>_</code>), with all letters in lowercase. For instance, those same variables would be called <code>name</code>, <code>first_name</code>, and <code>preferred_first_name</code>, respectively, in Python.

In a file called <code>camel.py</code>, implement a program that prompts the user for the name of a variable in camel case and outputs the corresponding name in snake case.

Assume that the user’s input will indeed be in camel case.

- Recall that a <code>str</code> comes with quite a few methods, per [docs.python.org/3/library/stdtypes.html#string-methods](https://docs.python.org/3/library/stdtypes.html#string-methods).
- Much like a <code>list</code>, a <code>str</code> is “iterable,” which means you can iterate over each of its characters in a loop. For instance, if <code>s</code> is a <code>str</code>, you could print each of its characters, one at a time, with code like:

Solved code below:

```py
camel_case_input = input("Enter a variable name in camel case: ")

snake_case_output = ''
for char in camel_case_input:

    if char.isupper():
        snake_case_output += '_' + char.lower()
    else:
        snake_case_output += char

print(f"The snake case version is: {snake_case_output}")

```

Explanation:

This code takes a variable name in camel case as input and converts it into snake case. Here's the breakdown:

```py
camel_case_input = input("Enter a variable name in camel case: ")

```

- <code>input("Enter a variable name in camel case: ")</code>: Prompts the user to enter a variable name in camel case.
- The entered variable name is stored in the variable <code>camel_case_input</code>.

```py
snake_case_output = ''
for char in camel_case_input:
    if char.isupper():
        snake_case_output += '_' + char.lower()
    else:
        snake_case_output += char

```

- <code>snake_case_output = ''</code>: Initializes an empty string to store the converted snake case variable name.
- <code>for char in camel_case_input:</code>: Loops through each character in the input camel case variable name.
- <code>if char.isupper():</code>: Checks if the character is uppercase.
  - If it is, it appends an underscore <code>'_'</code> followed by the lowercase version of the uppercase character to <code>snake_case_output</code>.
  - If it's not uppercase, it appends the character directly to <code>snake_case_output</code>.

```py
print(f"The snake case version is: {snake_case_output}")

```

- <code>print(f"The snake case version is: {snake_case_output}")</code>: Prints the converted snake case version of the variable name.

This code essentially converts a camel case variable name into snake case by inserting underscores (\_) before each uppercase letter and converting it to lowercase. For example, <code>myVariableName</code> in camel case becomes <code>my_variable_name</code> in snake case.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-8179-bcc2-c39613bdf6b5/a2e15146-c6b1-4810-8f6c-742dbcd2aefa?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=camel.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa81f8993ece552267145d"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa811dbf15df43bc62fe97"]
- **Exercise Number** — 1
- **Problem Set** — 2
- **Status** — Done
- **Tags** — ["Loops"]
- **date:Deadline:is_datetime** — 0
- **date:Deadline:start** — 2023-11-13
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/2/camel/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa8179bcc2c39613bdf6b5)
