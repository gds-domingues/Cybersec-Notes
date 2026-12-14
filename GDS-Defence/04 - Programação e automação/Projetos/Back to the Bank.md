---
tipo: projeto
notion_id: 1c3b843c69aa81329679c1e24648fd31
fonte_url: https://app.notion.com/p/1c3b843c69aa81329679c1e24648fd31
titulo_original: Back to the Bank
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Unit Tests
ultima_edicao_origem: '2025-03-27T17:39:22.981Z'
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
- pset5/test_bank/bank.py
- pset5/test_bank/test_bank.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Back to the Bank

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### bank.py

[`pset5/test_bank/bank.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset5/test_bank/bank.py) · `0dd4e7a98020`

```python
def main():
    # Get user input for greeting and convert it to lowercase
    greeting = input().lower()
    
    # Call the value function with the input and print the result
    a = value(greeting)
    print(a)

def value(greeting):
    # Check the prefix of the greeting and assign a numerical value accordingly
    if greeting.startswith("hello"):
        greeting = 0
        return greeting
    elif greeting.startswith("h"):
        greeting = 20
        return greeting
    else:
        greeting = 100
        return greeting

# Entry point to the script
if __name__ == "__main__":
    main()

"""
This script essentially categorizes user input based on its prefix. If the input starts with "hello," 
it assigns a value of 0; if it starts with "h," it assigns a value of 20; otherwise, it assigns a value of 100. 
The script then prints the resulting value.
"""
```

^gh-346ff252cd431e

### test_bank.py

[`pset5/test_bank/test_bank.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset5/test_bank/test_bank.py) · `8e5f30938060`

```python
# In test_bank.py

from bank import value

def test_value():
    # Test cases for the value function
    
    # Test when greeting starts with "Hello"
    assert value("Hello") == 0
    
    # Test when greeting starts with "H"
    assert value("How are you doing?") == 20
    
    # Test when greeting doesn't start with either "Hello" or "H"
    assert value("What's happening?") == 100

"""
In test module (test_bank.py), are using the assert statements to check if the value function produces the expected results for different input strings. 
Make sure you have a testing framework, like pytest, installed to run the tests.
"""
```

^gh-b2eb2cb79691fc

### Material anterior da nota
<!-- fim-gds-git:fontes -->

In a file called <code>bank.py</code>, reimplement [Home Federal Savings Bank](https://cs50.harvard.edu/python/2022/psets/1/bank/) from [Problem Set 1](https://cs50.harvard.edu/python/2022/psets/1/), restructuring your code per the below, wherein <code>value</code> expects a <code>str</code> as input and returns an <code>int</code>, namely <code>0</code> if that <code>str</code> starts with “hello”, <code>20</code> if that <code>str</code> starts with an “h” (but not “hello”), or <code>100</code> otherwise, treating the <code>str</code> case-insensitively. You can assume that the string passed to the <code>value</code> function will not contain any leading spaces. Only <code>main</code> should call <code>print</code>.

```py
def main():
    ...

def value(greeting):
    ...

if __name__ == "__main__":
    main()
```

Then, in a file called <code>test_bank.py</code>, implement <b>three or more</b> functions that collectively test your implementation of <code>value</code> thoroughly, each of whose names should begin with <code>test_</code> so that you can execute your tests with:

```py
pytest test_bank.py
```

Be sure to include

```py
import bank
```

or

```py
from bank import value
```

- atop <code>test_bank.py</code> so that you can call <code>value</code> in your tests.
- Take care to <code>return</code>, not <code>print</code>, an <code>int</code> in <code>value</code>. Only <code>main</code> should call <code>print</code>.

Solved code below (bank.py)

```py
def main():
    greeting = input()lower()
    a = value(greeting)
    print(a)

def value(greeting):
    if greeting.startswith("hello"):
        greeting = 0
        return  greeting
    elif greeting.startswith("h"):
         greeting = 20
         return greeting
    else:
        greeting = 100
        return greeting

if __name__ == "__main__":
    main()
```

Solved code below (test\_bank.py)

```py
from bank import value

def test_value():
    assert value("Hello") == 0
    assert value("How are you doing?") == 20
    assert value("What's happening?") == 100
```

This code appears to be a simple test suite for a function called <b><code>value</code></b> imported from a module named <b><code>bank</code></b>. Let's break it down:

1. <b><code>from bank import value</code></b>: This line imports the <b><code>value</code></b> function from the <b><code>bank</code></b> module. This assumes that there is a module named <b><code>bank</code></b> in the same directory or in a directory specified in the Python path.
2. <b><code>def test_value():</code></b>: This line defines a function named <b><code>test_value</code></b>. This function is likely intended to test the <b><code>value</code></b> function from the <b><code>bank</code></b> module.
3. The subsequent three lines contain <b><code>assert</code></b> statements. These statements are used to check if certain conditions are true. If the condition is false, an <b><code>AssertionError</code></b> is raised, indicating that something unexpected has happened.
   - <b><code>assert value("Hello") == 0</code></b>: This line asserts that the result of calling <b><code>value</code></b> with the argument "Hello" should be equal to 0.
   - <b><code>assert value("How are you doing?") == 20</code></b>: This line asserts that the result of calling <b><code>value</code></b> with the argument "How are you doing?" should be equal to 20.
   - <b><code>assert value("What's happening?") == 100</code></b>: This line asserts that the result of calling <b><code>value</code></b> with the argument "What's happening?" should be equal to 100.

If any of these assertions fail (i.e., the actual value returned by <b><code>value</code></b> is not equal to the expected value), an <b><code>AssertionError</code></b> will be raised, indicating a problem with the <b><code>value</code></b> function or the test cases.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-8132-9679-c1e24648fd31/0ba3fe13-e15f-43ad-947d-56beed9fba3a?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=bank.py", "notion-file-block://1c3b843c-69aa-8132-9679-c1e24648fd31/f15d586b-d56a-4e66-92b6-34625b0c1cd9?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=test_bank.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa81d09b0ccbe3848f14a0"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa816eb1d6d3ca61050e37"]
- **Exercise Number** — 2
- **Problem Set** — 5
- **Status** — Done
- **Tags** — ["Unit Tests"]
- **date:Deadline:is_datetime** — 0
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/5/test_bank/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa81329679c1e24648fd31)
