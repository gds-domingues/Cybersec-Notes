---
tipo: projeto
notion_id: 1c3b843c69aa816eb1d6d3ca61050e37
fonte_url: https://app.notion.com/p/1c3b843c69aa816eb1d6d3ca61050e37
titulo_original: Re-requesting a Vanity Plate
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Unit Tests
ultima_edicao_origem: '2025-03-27T17:39:22.983Z'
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
- pset5/test_plates/plates.py
- pset5/test_plates/test_plates.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Re-requesting a Vanity Plate

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### plates.py

[`pset5/test_plates/plates.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset5/test_plates/plates.py) · `2661951e834c`

```python
def main():
    # Get user input for the license plate
    plate = input("Plate: ")
    
    # Check if the license plate is valid and print the result
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

# Function to check if a license plate is valid
def is_valid(s):
    return (
        has_valid_length(s) and
        starts_with_letters(s) and
        has_valid_characters(s) and
        numbers_at_end(s) or
        cs50(s) or
        ect88(s)
    )

# Function to check if the length of the license plate is within a valid range
def has_valid_length(s):
    return 2 <= len(s) <= 6

# Function to check if the license plate starts with letters
def starts_with_letters(s):
    return s[:2].isalpha()

# Function to check if the license plate has valid characters
def has_valid_characters(s):
    return s[2:].isalnum()

# Function to check if numbers are at the end of the license plate
def numbers_at_end(s):
    if s[-1].isdigit() and s[0].isdigit():
        return False

    for char in s[1:]:
        if char.isdigit():
            return False

    return True

# Function to check if the license plate is equal to "CS50"
def cs50(s):
    return s == "CS50"

# Function to check if the license plate is equal to "ECTO88"
def ect88(s):
    return s == "ECTO88"

# Entry point to the script
if __name__ == "__main__":
    main()

"""
This script checks the validity of a license plate based on its length, starting characters, presence of valid characters, 
absence of numbers at the beginning and end, and specific values ("CS50" or "ECTO88"). 
The is_valid function combines these checks, and the main function gets user input and prints whether the provided license plate is valid or not.
"""
```

^gh-3b3c3cba488ff0

### test_plates.py

[`pset5/test_plates/test_plates.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset5/test_plates/test_plates.py) · `7e569f8c83d5`

```python
# Import the necessary module and function for testing
from plates import is_valid

# Test cases for the is_valid function
def test_is_valid():
    # Check valid license plate ("CS50")
    assert is_valid("CS50")
    
    # Check invalid license plates
    assert not is_valid("H")        # Invalid length
    assert not is_valid("AI2.14")   # Invalid characters
    assert not is_valid("thistoolong")  # Invalid length
    assert not is_valid("AAA22A")   # Invalid characters
    assert not is_valid("CS05")     # Invalid length
    assert not is_valid("57EED")    # Invalid characters
    assert not is_valid("32")       # Invalid length

"""
it tests the is_valid function from the plates module with various input cases. 
The assertions cover different scenarios to ensure that the function behaves as expected. 
"""
```

^gh-903fa8a9f8a68d

### Material anterior da nota
<!-- fim-gds-git:fontes -->

In a file called <code>plates.py</code>, reimplement [Vanity Plates](https://cs50.harvard.edu/python/2022/psets/2/plates/) from [Problem Set 2](https://cs50.harvard.edu/python/2022/psets/2/), restructuring your code per the below, wherein <code>is_valid</code> still expects a <code>str</code> as input and returns <code>True</code> if that <code>str</code> meets all requirements and <code>False</code> if it does not, but <code>main</code> is only called if the value of <code>__name__</code> is <code>"__main__"</code>:

```py
def main():
    ...

def is_valid(s):
    ...

if __name__ == "__main__":
    main()
```

Then, in a file called <code>test_plates.py</code>, implement <b>four or more</b> functions that collectively test your implementation of <code>is_valid</code> thoroughly, each of whose names should begin with <code>test_</code> so that you can execute your tests with:

```py
pytest test_plates.py
```

Be sure to include

```py
import plates
```

or

```py
from plates import is_valid
```

- atop <code>test_plates.py</code> so that you can call <code>is_valid</code> in your tests.
- Take care to <code>return</code>, not <code>print</code>, a <code>bool</code> in <code>is_valid</code>. Only <code>main</code> should call <code>print</code>.

Solved code below (plates.py):

![[04 - Programação e automação/Projetos/Vanity Plates#^gds-versao-notion-placa]]

Solved code below (test\_plates.py):

```py
from plates import is_valid

def test_is_valid():
    assert is_valid("CS50")
    assert not is_valid("H")
    assert not is_valid("AI2.14")
    assert not is_valid("thistoolong")
    assert not is_valid("AAA22A")
    assert not is_valid("CS05")
    assert not is_valid("57EED")
    assert not is_valid("32")
```

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-816e-b1d6-d3ca61050e37/8001c634-85da-45b5-a464-5079b95d3a4d?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=plates.py", "notion-file-block://1c3b843c-69aa-816e-b1d6-d3ca61050e37/0fccc91e-6c45-4241-a41d-b041114199f0?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=test_plates.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa81329679c1e24648fd31"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa817696c0d38534f1c758"]
- **Exercise Number** — 3
- **Problem Set** — 5
- **Status** — Done
- **Tags** — ["Unit Tests"]
- **date:Deadline:is_datetime** — 0
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/5/test_plates/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa816eb1d6d3ca61050e37)
