---
tipo: projeto
notion_id: 1c3b843c69aa81d09b0ccbe3848f14a0
fonte_url: https://app.notion.com/p/1c3b843c69aa81d09b0ccbe3848f14a0
titulo_original: Testing my twttr
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Unit Tests
ultima_edicao_origem: '2025-03-27T17:39:22.975Z'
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
- pset5/test_twttr/test_twttr.py
- pset5/test_twttr/twttr.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Testing my twttr

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### test_twttr.py

[`pset5/test_twttr/test_twttr.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset5/test_twttr/test_twttr.py) · `90b0cc9cd2c4`

```python
# Import the necessary module and function for testing
from twttr import shorten

# Test cases for the shorten function
def test_shorten():
    # Check the removal of vowels from a word
    assert shorten("testing") == "tstng"
    
    # Check the removal of vowels from a sentence
    assert shorten("this is my tweet!") == "ths s my twt!"
    
    # Check the removal of vowels from uppercase letters
    assert shorten("UPPERCASE") == "PPRCS"
    
    # Check a word with numbers and special characters
    assert shorten("s0meth1ng") == "s0mth1ng"

"""
 This code tests the shorten function from the twttr module with various input cases. 
 The assertions cover different scenarios to ensure that the function behaves as expected.
"""
```

^gh-29f630221256fd

### twttr.py

[`pset5/test_twttr/twttr.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset5/test_twttr/twttr.py) · `487e4749223a`

```python
def main():
    # Get user input for a word
    word = input("Input: ")
    
    # Call the shorten function to remove vowels from the word
    shortened_word = shorten(word)
    
    # Print the shortened word
    print("Output: " + shortened_word)

# Function to remove vowels from a word
def shorten(word):
    # Initialize an empty string to store the word without vowels
    word_without_vowels = ""
    
    # Iterate through each letter in the word
    for letter in word:
        # Check if the lowercase version of the letter is not a vowel
        if not letter.lower() in ['a', 'e', 'i', 'o', 'u']:
            # Add the letter to the word without vowels
            word_without_vowels += letter
    
    # Return the word without vowels
    return word_without_vowels

# Entry point to the script
if __name__ == "__main__":
    main()

"""
This script removes vowels from a given word and prints the shortened version of the word. 
The shorten function iterates through each letter in the word, 
and if the lowercase version of the letter is not a vowel, it adds the letter to the result. 
The main function gets user input, calls the shorten function, and prints the result.
"""
```

^gh-455bff2fd4199d

### Material anterior da nota
<!-- fim-gds-git:fontes -->

In a file called <code>twttr.py</code>, reimplement [Setting up my twttr](https://cs50.harvard.edu/python/2022/psets/2/twttr/) from [Problem Set 2](https://cs50.harvard.edu/python/2022/psets/2/), restructuring your code per the below, wherein <code>shorten</code> expects a <code>str</code> as input and returns that same <code>str</code> but with all vowels (A, E, I, O, and U) omitted, whether inputted in uppercase or lowercase.

```py
def main():
    ...

def shorten(word):
    ...

if __name__ == "__main__":
    main()
```

Then, in a file called <code>test_twttr.py</code>, implement <b>one or more</b> functions that collectively test your implementation of <code>shorten</code> thoroughly, each of whose names should begin with <code>test_</code> so that you can execute your tests with:

```bash
pytest test_twttr.py
```

Be sure to include

```py
import twttr
```

or

```py
from twttr import shorten
```

- atop <code>test_twttr.py</code> so that you can call <code>shorten</code> in your tests.
- Take care to <code>return</code>, not <code>print</code>, a <code>str</code> in <code>shorten</code>. Only <code>main</code> should call <code>print</code>.

Solved (twttr) code below:

```py
def main():
    word = input("Input: ")
    shortened_word = shorten(word)
    print("Output: " + shortened_word)

def shorten(word):
        word_vowels = ""
        for letter in word:
            if not letter.lower() in ['a', 'e', 'i', 'o', 'u']:
                word_vowels += letter
        return word_vowels

if __name__ == "__main__":
    main()
```

Solved (test\_twttr) code below:

```py
from twttr import shorten

def test_shorten():
    assert shorten("testing") == "tstng"
    assert shorten("this is my tweet!") == "ths s my twt!"
    assert shorten("UPPERCASE") == "PPRCS"
    assert shorten("s0meth1ng") == "s0mth1ng"
```

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-81d0-9b0c-cbe3848f14a0/c1241325-8940-426b-8dff-0e1931e11ea6?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=twttr.py", "notion-file-block://1c3b843c-69aa-81d0-9b0c-cbe3848f14a0/3481aeb3-e902-4331-8554-dfb8a7c644f0?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=test_twttr.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa81c1b836fae3c9e5e2dd"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa81329679c1e24648fd31"]
- **Exercise Number** — 1
- **Problem Set** — 5
- **Status** — Done
- **Tags** — ["Unit Tests"]
- **date:Deadline:end** — 2023-12-31
- **date:Deadline:is_datetime** — 0
- **date:Deadline:start** — 2023-12-18
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/5/test_twttr/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa81d09b0ccbe3848f14a0)
