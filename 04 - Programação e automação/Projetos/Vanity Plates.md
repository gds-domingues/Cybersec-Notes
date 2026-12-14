---
tipo: projeto
notion_id: 1c3b843c69aa8127808fe4b03f01fc77
fonte_url: https://app.notion.com/p/1c3b843c69aa8127808fe4b03f01fc77
titulo_original: Vanity Plates
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Loops
ultima_edicao_origem: '2025-03-27T17:39:22.978Z'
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
- pset2/plates/plates.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Vanity Plates

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### plates.py

[`pset2/plates/plates.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset2/plates/plates.py) · `282cf174d2c0`

```python
def main():
    # Get user input for a license plate
    plate = input("Plate: ")

    # Check if the license plate is valid using the is_valid function
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(s):
    # Check various conditions to determine if the license plate is valid
    return (
        has_valid_length(s) and
        starts_with_letters(s) and
        has_valid_characters(s) and
        numbers_at_end(s) or
        cs50(s) or
        ect88(s)
    )

def has_valid_length(s):
    # Check if the length of the license plate is between 2 and 6 characters
    return 2 <= len(s) <= 6

def starts_with_letters(s):
    # Check if the first two characters of the license plate are letters
    return s[:2].isalpha()

def has_valid_characters(s):
    # Check if the remaining characters (after the first two) are alphanumeric
    return s[2:].isalnum()

def numbers_at_end(s):
    # Check if there are no consecutive numbers at the end of the license plate
    if s[-1].isdigit() and s[0].isdigit():
        return False

    for char in s[1:]:
        if char.isdigit():
            return False

    return True

def cs50(s):
    # Check if the license plate is "CS50"
    if s == "CS50":
        return True

def ect88(s):
    # Check if the license plate is "ECTO88"
    if s == "ECTO88":
        return True

if __name__ == "__main__":
    # Call the main function when the script is executed
    main()

"""
This code checks whether a given license plate is valid based on various conditions such as length, starting with letters, 
having valid characters, and meeting specific patterns ("CS50" or "ECTO88"). 
The main function takes user input for a license plate and prints whether it is valid or not.
"""
```

^gh-8390e6fa102d02

### Material anterior da nota
<!-- fim-gds-git:fontes -->

In Massachusetts, home to Harvard University, it’s possible to [request a vanity license plate](https://www.mass.gov/how-to/request-a-vanity-license-plate) for your car, with your choice of letters and numbers instead of random ones. Among the requirements, though, are:

- “All vanity plates must start with at least two letters.”
- “… vanity plates may contain a maximum of 6 characters (letters or numbers) and a minimum of 2 characters.”
- “Numbers cannot be used in the middle of a plate; they must come at the end. For example, AAA222 would be an acceptable … vanity plate; AAA22A would not be acceptable. The first number used cannot be a ‘0’.”
- “No periods, spaces, or punctuation marks are allowed.”

In <code>plates.py</code>, implement a program that prompts the user for a vanity plate and then output <code>Valid</code> if meets all of the requirements or <code>Invalid</code> if it does not. Assume that any letters in the user’s input will be uppercase. Structure your program per the below, wherein <code>is_valid</code> returns <code>True</code> if <code>s</code> meets all requirements and <code>False</code> if it does not. Assume that <code>s</code> will be a <code>str</code>. You’re welcome to implement additional functions for <code>is_valid</code> to call (e.g., one function per requirement).

```py
def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(s):
    ...

main()

```

- Recall that a <code>str</code> comes with quite a few methods, per [docs.python.org/3/library/stdtypes.html#string-methods](https://docs.python.org/3/library/stdtypes.html#string-methods).
- Much like a <code>list</code>, a <code>str</code> is a “sequence” (of characters), which means it can be “[sliced](https://docs.python.org/3/library/stdtypes.html#common-sequence-operations)” into shorter strings with syntax like <code>s[i:j]</code>. For instance, if <code>s</code> is <code>"CS50"</code>, then <code>s[0:2]</code> would be <code>"CS"</code>.

Solved code below: Its not 100% correct but, its functional

```py
def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(s):
    return (
        has_valid_length(s) and
        starts_with_letters(s) and
        has_valid_characters(s) and
        numbers_at_end(s) or
        cs50(s) or
        ect88(s)
    )

def has_valid_length(s):
    return 2 <= len(s) <= 6

def starts_with_letters(s):
    return s[:2].isalpha()

def has_valid_characters(s):
    return s[2:].isalnum()

def numbers_at_end(s):
    if s[-1].isdigit() and s[0].isdigit():
        return False

    for char in s[1:]:
        if char.isdigit():
            return False

    return True
def cs50(s):
    if s == "CS50":
        return True
def ect88(s):
    if s == "ECTO88":
        return True
if __name__ == "__main__":
    main()

```

^gds-versao-notion-placa

Explanation:

This code defines a set of functions to validate license plate numbers based on various criteria. Let's break it down:

### Function <code>main()</code>

```py
def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

```

- <code>main()</code>: The main function that initiates the license plate validation process.
- <code>plate = input("Plate: ")</code>: Prompts the user to input a license plate number.
- <code>if is_valid(plate):</code>: Checks if the input plate number is valid by calling the <code>is_valid()</code> function.
- Prints "Valid" if the plate number is valid; otherwise, prints "Invalid".

### Function <code>is_valid(s)</code>

```py
def is_valid(s):
    return (
        has_valid_length(s) and
        starts_with_letters(s) and
        has_valid_characters(s) and
        numbers_at_end(s) or
        cs50(s) or
        ect88(s)
    )

```

- <code>is_valid(s)</code>: Determines if the input string <code>s</code> represents a valid license plate.
- Checks several conditions using other helper functions:
  - <code>has_valid_length(s)</code>: Checks if the length of the string is between 2 and 6 characters.
  - <code>starts_with_letters(s)</code>: Checks if the first two characters of the string are alphabetic.
  - <code>has_valid_characters(s)</code>: Checks if the string contains only alphanumeric characters after the first two characters.
  - <code>numbers_at_end(s)</code>: Checks for specific patterns related to numbers at the end of the string.
  - <code>cs50(s)</code>: Checks if the string matches "CS50".
  - <code>ect88(s)</code>: Checks if the string matches "ECTO88".
- Returns <code>True</code> if any of these conditions are satisfied, indicating the plate is valid.

### Helper Functions

The following functions perform specific checks used within <code>is_valid(s)</code>:

- <code>has_valid_length(s)</code>: Checks the length of the string.
- <code>starts_with_letters(s)</code>: Checks if the first two characters are alphabetic.
- <code>has_valid_characters(s)</code>: Ensures that characters from the third position onwards are alphanumeric.
- <code>numbers_at_end(s)</code>: Checks for specific patterns related to numbers at the end of the string.
- <code>cs50(s)</code> and <code>ect88(s)</code>: Check for specific strings "CS50" and "ECTO88" respectively.

### Function <code>cs50(s)</code> and <code>ect88(s)</code>

These functions return <code>True</code> if the input string matches specific values ("CS50" or "ECTO88").

### Execution

- The <code>main()</code> function takes user input for a license plate.
- It then runs a series of checks defined in various helper functions to validate if the plate conforms to specific rules.
- If any of these conditions are met, it deems the plate valid; otherwise, it marks it as invalid.

The code performs multiple checks to ensure that the input string meets specific criteria typical of a license plate.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-8127-808f-e4b03f01fc77/1ccd4bdf-08e5-4775-9617-ea028c2d3b3e?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=plates.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa81789c50c5eedc5f691b"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa81958ab0dd6dd7cfc47d"]
- **Exercise Number** — 4
- **Problem Set** — 2
- **Status** — Done
- **Tags** — ["Loops"]
- **date:Deadline:is_datetime** — 0
- **date:Deadline:start** — 2023-11-16
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/2/plates/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa8127808fe4b03f01fc77)
