---
tipo: projeto
notion_id: 1c3b843c69aa817f8936ef6304c436de
fonte_url: https://app.notion.com/p/1c3b843c69aa817f8936ef6304c436de
titulo_original: Regular, um, Expressions
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Regular Expressions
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
- pset7/um/test_um.py
- pset7/um/um.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Regular, um, Expressions

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### test_um.py

[`pset7/um/test_um.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset7/um/test_um.py) · `6f26f1c35db0`

```python
from um import count  # Import the count function from the um module

def test_count():
    # Test cases to validate the count function
    assert count("no Um! hi um? um. who") == 3
    assert count(", uM, ! mU") == 1
    assert count("wHat, um, yea") == 1
    assert count(" what! Um???") == 1
    assert count("UM who Is tHat") == 1
    assert count("UMM what!") == 0  # No match with "UMM"
    assert count("Hey UM?") == 1
    assert count("WHat U.m?") == 0  # No match with "U.m"
    assert count("WHo Is tHat U m!") == 0  # No match with "U m"

"""
These test cases cover scenarios where the count function is expected to correctly identify and count instances of the word "um" with various punctuation, 
capitalization, and spacing. They provide a comprehensive evaluation of the function's behavior in different contexts.
"""
```

^gh-832529c9fb3d31

### um.py

[`pset7/um/um.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset7/um/um.py) · `80d694dd77c0`

```python
# Import the regular expression module
import re

# Main function to prompt the user for input and display the count
def main():
    inp: str = input("Text: ")
    print(count(inp))

# Function to count occurrences of the word "um" at the beginning of a line or after whitespace
def count(s: str):
    # Use regular expression to find matches, ignoring case
    res: list[str] = re.findall(r"^um\b|(?<=\s)um\b", s, re.IGNORECASE)
    # Return the count of matches
    return len(res)

# Execute the main function if the script is run directly
if __name__ == "__main__":
    main()

"""
This Python script utilizes the re module to count occurrences of the word "um" at the beginning of a line or after a whitespace in a given text. 
The main function prompts the user for input, and the count function processes the text using a regular expression. 
The script then outputs the count of occurrences. The regular expression pattern looks for "um" at the start of a line (^um\b) or after a whitespace ((?<=\s)um\b),
with case-insensitivity (re.IGNORECASE). The count is obtained using re.findall, and the result is printed to the user.
"""
```

^gh-e0914b714aee16

### Material anterior da nota
<!-- fim-gds-git:fontes -->

It’s not uncommon, in English, at least, to say “um” when trying to, um, think of a word. The more you do it, though, the more noticeable it tends to be!

In a file called <code>um.py</code>, implement a function called <code>count</code> that expects a line of text as input as a <code>str</code> and returns, as an <code>int</code>, the number of times that “um” appears in that text, case-insensitively, as a word unto itself, not as a substring of some other word. For instance, given text like <code>hello, um, world</code>, the function should return <code>1</code>. Given text like <code>yummy</code>, though, the function should return <code>0</code>.

Structure <code>um.py</code> as follows, wherein you’re welcome to modify <code>main</code> and/or implement other functions as you see fit, but you may not import any other libraries. You’re welcome, but not required, to use <code>re</code> and/or <code>sys</code>.

```py
import re
import sys

def main():
    print(count(input("Text: ")))

def count(s):
    ...

...

if __name__ == "__main__":
    main()
```

Either before or after you implement <code>count</code> in <code>um.py</code>, additionally implement, in a file called <code>test_um.py</code>, <b>three or more</b> functions that collectively test your implementation of <code>count</code> thoroughly, each of whose names should begin with <code>test_</code> so that you can execute your tests with:

```py
pytest test_um.py
```

- Recall that the <code>re</code> module comes with quite a few functions, per [docs.python.org/3/library/re.html](https://docs.python.org/3/library/re.html), including <code>findall</code>.
- Recall that regular expressions support quite a few special characters, per [docs.python.org/3/library/re.html#regular-expression-syntax](https://docs.python.org/3/library/re.html#regular-expression-syntax).
- Because backslashes in regular expressions could be mistaken for escape sequences (like <code>\n</code>), best to use [Python’s raw string notation for regular expression patterns](https://docs.python.org/3/library/re.html#module-re). Just as format strings are prefixed with <code>f</code>, so are raw strings prefixed with <code>r</code>. For instance, instead of <code>"harvard\.edu"</code>, use <code>r"harvard\.edu"</code>.
- Note that <code>\b</code> is “defined as the boundary between a <code>\w</code> and a <code>\W</code> character (or vice versa), or between <code>\w</code> at the beginning/end of the string,” per [docs.python.org/3/library/re.html#regular-expression-syntax](https://docs.python.org/3/library/re.html#regular-expression-syntax).
- You might find [regex101.com](https://regex101.com/) or [regexr.com](https://regexr.com/) helpful for testing regular expressions (and visualizing matches).
- See [thefreedictionary.com/words-containing-um](https://www.thefreedictionary.com/words-containing-um) for some words that contain “um”.

Solved code below (um.py):

```py
import re

def main():
    inp: str = input("Text: ")
    print(count(inp))

def count(s: str):
    res: list[str] = re.findall(r"^um\b|(?<=\s)um\b", s, re.IGNORECASE)
    return len(res)

if __name__ == "__main__":
    main()
```

test\_um.py:

```py
from um import count

def test_count():
    assert count("no Um! hi um? um. who") == 3
    assert count(", uM, ! mU") == 1
    assert count("wHat, um, yea") == 1
    assert count(" what! Um???") == 1
    assert count("UM who Is tHat") == 1
    assert count("UMM what!") == 0
    assert count("Hey UM?") == 1
    assert count("WHat U.m?") == 0
    assert count("WHo Is tHat U m!") == 0
```

Explanation:

This Python code is a simple program that counts the occurrences of the word "um" in a given text. Let's break down the code:

1. <b>Importing the </b><b><code>re</code></b><b> module:</b>
   ```py
   import re
   ```

   

   The <b><code>re</code></b> module provides support for regular expressions, which are used in this code to find specific patterns within the input text.
   

2. <b>Defining the </b><b><code>main</code></b><b> function:</b>
   ```py
   def main():
       inp: str = input("Text: ")
       print(count(inp))
   ```

   

   The <b><code>main</code></b> function is responsible for taking user input, calling the <b><code>count</code></b> function with the input text, and printing the result.
   

3. <b>Defining the </b><b><code>count</code></b><b> function:</b>
   ```py
   def count(s: str):
       res: list[str] = re.findall(r"^um\b|(?<=\s)um\b", s, re.IGNORECASE)
       return len(res)
   ```

   - <b><code>count</code></b> function takes a string <b><code>s</code></b> as its parameter.
   - It uses the <b><code>re.findall</code></b> function to find all occurrences of the word "um" in the input string <b><code>s</code></b>. The regular expression <b><code>r"^um\b|(?<=\s)um\b"</code></b> is used for this purpose.
     - <b><code>r"^um\b"</code></b> matches "um" at the beginning of the string.
     - <b><code>(?<=\s)um\b</code></b> matches "um" preceded by a whitespace character (space, tab, etc.).
   - The <b><code>re.IGNORECASE</code></b> flag is used to make the pattern matching case-insensitive.
   - The result is stored in the <b><code>res</code></b> variable, which is a list of strings.
   - The function returns the length of the list <b><code>res</code></b>, which represents the count of occurrences of "um" in the input string.
4. <b>Executing the program if it's the main module:</b>
   ```py
   if __name__ == "__main__":
       main()
   ```

   

   This block checks whether the script is being run as the main module (not imported as a module into another script). If it is the main module, it calls the <b><code>main</code></b> function to start the program.
   

In summary, this script prompts the user to input a text, searches for occurrences of the word "um" (case-insensitive) at the beginning of the string or after a whitespace character, and then prints the count of such occurrences.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-817f-8936-ef6304c436de/bf2d705e-522d-4656-a24e-0299cfeba661?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=um.py", "notion-file-block://1c3b843c-69aa-817f-8936-ef6304c436de/5a3afb35-237a-4284-9b99-03f437120728?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=test_um.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa812db8dcdeec2fc1426c"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa81b4a40fda5956e5cccf"]
- **Exercise Number** — 4
- **Problem Set** — 7
- **Status** — Done
- **Tags** — ["Regular Expressions"]
- **date:Deadline:is_datetime** — 0
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/7/um/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa817f8936ef6304c436de)
