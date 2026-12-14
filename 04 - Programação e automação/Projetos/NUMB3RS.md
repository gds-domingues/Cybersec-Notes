---
tipo: projeto
notion_id: 1c3b843c69aa8108a940e606aa51ecdc
fonte_url: https://app.notion.com/p/1c3b843c69aa8108a940e606aa51ecdc
titulo_original: NUMB3RS
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Regular Expressions
ultima_edicao_origem: '2025-03-27T17:39:22.979Z'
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
- pset7/numb3rs/numb3rs.py
- pset7/numb3rs/test_numb3rs.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# NUMB3RS

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### numb3rs.py

[`pset7/numb3rs/numb3rs.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset7/numb3rs/numb3rs.py) · `7ba04b243060`

```python
def main():
    # Get user input and print the result of the validation
    print(validate(input("IPv4 Address: ")))

def validate(ip):
    try:
        # Split the IP address into four octets
        w, x, y, z = ip.split('.')
        
        # Convert octets to integers
        w, x, y, z = int(w), int(x), int(y), int(z)
        
        # Check if each octet is within the valid range
        if w > 255 or x > 255 or y > 255 or z > 255:
            return False
        elif w == '' or x == '' or y == '' or z == '':
            return False  # Check for empty octets
        else:
            return True
    except ValueError:
        return False  # ValueError occurs if conversion to int fails

if __name__ == "__main__":
    main()

"""
The script correctly checks for the correct number of octets (four) and attempts to convert them to integers.
It checks if each octet is within the valid range (0-255).
The check for empty octets (w == '' or x == '' or y == '' or z == '') may not work as expected. If the input string has consecutive dots, 
the split method may produce empty strings. You might want to consider additional checks or use a more robust method for IPv4 validation.
Your script returns False for a ValueError, which occurs if conversion to an integer fails. This is reasonable for basic validation.
"""
```

^gh-871da664ad7749

### test_numb3rs.py

[`pset7/numb3rs/test_numb3rs.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset7/numb3rs/test_numb3rs.py) · `fd1b82eaf9ac`

```python
from numb3rs import validate  # Import the validate function from numb3rs module

# Test the ip ranges
def test_ipranges():
    # Valid IPv4 addresses
    assert validate("255.255.255.255")
    assert validate("192.168.1.1")
    assert validate("192.168.1.255")
    assert validate("0.0.0.0")

    # Invalid IPv4 addresses
    assert not validate("192.168.1")         # Missing octet
    assert not validate("192.168.1.256")     # Octet value exceeds 255
    assert not validate("192.168.1.255.1")   # Too many octets
    assert not validate("512.512.512.512")   # Octet value exceeds 255
    assert not validate("512.512.512.512.512")  # Too many octets
    assert not validate("cat")               # Non-numeric input

"""
This set of test cases covers a variety of scenarios, including valid and invalid IPv4 addresses, different octet values, and non-numeric inputs. 
These tests will help ensure that your validate function behaves as expected and handles various cases correctly.
"""
```

^gh-38eaaa9d7a75e6

### Material anterior da nota
<!-- fim-gds-git:fontes -->

In Season 5, Episode 23 of [NUMB3RS](<https://en.wikipedia.org/wiki/Numbers_(TV_series)>), a supposed [IP address](https://en.wikipedia.org/wiki/IP_address) appears on screen, <code>275.3.6.28</code>, which isn’t actually a valid [IPv4](https://en.wikipedia.org/wiki/IPv4) (or [IPv6](https://en.wikipedia.org/wiki/IPv6)) address.

An IPv4 address is a numeric identifier that a device (or, on TV, hacker) uses to communicate on the internet, akin to a postal address in the real world, typically formatted in [dot-decimal notation](https://en.wikipedia.org/wiki/Dot-decimal_notation) as <code>#.#.#.#</code>. But each <code>#</code> should be a number between <code>0</code> and <code>255</code>, inclusive. Suffice it to say <code>275</code> is not in that range! If only NUMB3RS had validated the address in that scene!

In a file called <code>numb3rs.py</code>, implement a function called <code>validate</code> that expects an IPv4 address as input as a <code>str</code> and then returns <code>True</code> or <code>False</code>, respectively, if that input is a valid IPv4 address or not.

Structure <code>numb3rs.py</code> as follows, wherein you’re welcome to modify <code>main</code> and/or implement other functions as you see fit, but you may not import any other libraries. You’re welcome, but not required, to use <code>re</code> and/or <code>sys</code>.

```py
import re
import sys

def main():
    print(validate(input("IPv4 Address: ")))

def validate(ip):
    ...

...

if __name__ == "__main__":
    main()
```

Either before or after you implement <code>validate</code> in <code>numb3rs.py</code>, additionally implement, in a file called <code>test_numb3rs.py</code>, <b>two or more</b> functions that collectively test your implementation of <code>validate</code> thoroughly, each of whose names should begin with <code>test_</code> so that you can execute your tests with:

```py
pytest test_numb3rs.py
```

- Recall that the <code>re</code> module comes with quite a few functions, per [docs.python.org/3/library/re.html](https://docs.python.org/3/library/re.html), including <code>search</code>.
- Recall that regular expressions support quite a few special characters, per [docs.python.org/3/library/re.html#regular-expression-syntax](https://docs.python.org/3/library/re.html#regular-expression-syntax).
- Because backslashes in regular expressions could be mistaken for escape sequences (like <code>\n</code>), best to use [Python’s raw string notation for regular expression patterns](https://docs.python.org/3/library/re.html#module-re), else <code>pytest</code> will warn with <code>DeprecationWarning: invalid escape sequence</code>. Just as format strings are prefixed with <code>f</code>, so are raw strings prefixed with <code>r</code>. For instance, instead of <code>"harvard\.edu"</code>, use <code>r"harvard\.edu"</code>.
- Note that <code>re.search</code>, if passed a pattern with “capturing groups” (i.e., parentheses), returns a “match object,” per [docs.python.org/3/library/re.html#match-objects](https://docs.python.org/3/library/re.html#match-objects), wherein matches are 1-indexed, which you can access individually with <code>group</code>, per [docs.python.org/3/library/re.html#re.Match.group](https://docs.python.org/3/library/re.html#re.Match.group), or collectively with <code>groups</code>, per [docs.python.org/3/library/re.html#re.Match.groups](https://docs.python.org/3/library/re.html#re.Match.groups).

Solved code below (numb3rs.py):

```py
def main():
    print(validate(input("IPv4 Address: ")))

def validate(ip):
    try:
        w, x, y, z = ip.split('.')
        w, x, y, z = int(w), int(x), int(y), int(z)
        if w> 255 or x > 255 or y > 255 or z > 255:
            return False
        elif w == '' or x == '' or y == '' or z == '':
            return False
        else:
            return True
    except ValueError:
        return False

if __name__ == "__main__":
    main()
```

test\_numb3rs.py:

```py
from numb3rs import validate

# // Test the ip ranges
def test_ipranges():
    assert validate("255.255.255.255")
    assert validate("192.168.1.1")
    assert validate("192.168.1.255")
    assert validate("0.0.0.0")
    assert not validate("192.168.1")
    assert not validate("192.168.1.256")
    assert not validate("192.168.1.255.1")
    assert not validate("512.512.512.512")
    assert not validate("512.512.512.512.512")
    assert not validate("cat")
```

Explanation:

This Python code defines a simple program to validate an IPv4 address. The main function prompts the user to input an IPv4 address and then calls the <b><code>validate</code></b> function to check if the entered address is valid or not.

Here's a breakdown of the code:

1. The <b><code>validate</code></b> function takes an IPv4 address as a string (<b><code>ip</code></b>) and attempts to split it into four parts using the dot ('.') as a delimiter.
2. If the split is successful, it attempts to convert each part to an integer. If any part cannot be converted to an integer (raising a <b><code>ValueError</code></b>), the function returns <b><code>False</code></b> indicating an invalid IPv4 address.
3. If the conversion is successful, it checks whether each part is within the valid range (0 to 255). If any part is outside this range, the function returns <b><code>False</code></b>.
4. Additionally, it checks if any part of the address is an empty string (<b><code>''</code></b>). If so, it also returns <b><code>False</code></b>.
5. If all the checks pass, the function returns <b><code>True</code></b>, indicating that the IPv4 address is valid.

In the <b><code>main</code></b> function:

1. The user is prompted to input an IPv4 address using the <b><code>input</code></b> function.
2. The entered address is then passed to the <b><code>validate</code></b> function, and the result is printed.

The <b><code>if __name__ == "__main__":</code></b> block ensures that the <b><code>main</code></b> function is only called if the script is executed directly (not imported as a module).

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-8108-a940-e606aa51ecdc/34555475-d0a3-4ea3-a756-2333913d98db?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=numb3rs.py", "notion-file-block://1c3b843c-69aa-8108-a940-e606aa51ecdc/b6813141-7e5b-466b-86d9-51e92701fa35?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=test_numb3rs.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa8113bd36ef23edc4ff07"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa81b2820ef2906d957f45"]
- **Exercise Number** — 1
- **Problem Set** — 7
- **Status** — Done
- **Tags** — ["Regular Expressions"]
- **date:Deadline:is_datetime** — 0
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/7/numb3rs/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa8108a940e606aa51ecdc)
