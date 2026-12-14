---
tipo: projeto
notion_id: 1c3b843c69aa81789c50c5eedc5f691b
fonte_url: https://app.notion.com/p/1c3b843c69aa81789c50c5eedc5f691b
titulo_original: Just Setting up my Twttr
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Loops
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
- pset2/twttr/twttr.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Just Setting up my Twttr

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### twttr.py

[`pset2/twttr/twttr.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset2/twttr/twttr.py) · `fa3ff9873fbc`

```python
# Get user input
Input = input("Input: ")

# Initialize an empty list to store characters without vowels
string = []

# Iterate through each character in the input
for c in Input:
    # Check if the character is not a vowel (both lowercase and uppercase)
    if c != 'a' and c != 'e' and c != 'i' and c != 'o' and c != 'u' and c != 'A' and c != 'E' and c != 'I' and c != 'O' and c != 'U':
        # If not a vowel, append it to the list
        string.append(c)

# Join the list of characters into a string
final = "".join(string)

# Print the resulting string without vowels
print("Output:", final)

"""
This code removes vowels from the user-provided input and prints the resulting string without vowels. 
It iterates through each character in the input, checks if it is a vowel, and appends non-vowel characters to the list. 
Finally, it joins the list into a string and prints the output.
"""
```

^gh-0686ac84c3fe53

### Material anterior da nota
<!-- fim-gds-git:fontes -->

When texting or tweeting, it’s not uncommon to shorten words to save time or space, as by omitting vowels, much like Twitter was originally called <i>twttr</i>. In a file called <code>twttr.py</code>, implement a program that prompts the user for a <code>str</code> of text and then outputs that same text but with all vowels (A, E, I, O, and U) omitted, whether inputted in uppercase or lowercase.

- Recall that a <code>str</code> comes with quite a few methods, per [docs.python.org/3/library/stdtypes.html#string-methods](https://docs.python.org/3/library/stdtypes.html#string-methods).
- Much like a <code>list</code>, a <code>str</code> is “iterable,” which means you can iterate over each of its characters in a loop. For instance, if <code>s</code> is a <code>str</code>, you could print each of its characters, one at a time, with code like:
  ```py
  for c in s:
      print(c, end="")

  ```

Solved code below (don't sure if its the real solution but, it works)

```py
Input = input("Input: ")
string = []
for c in Input:
    if c != 'a' and c != 'e' and c != 'i' and c != 'o' and c != 'u' and c != 'A' and c != 'E' and c != 'I' and c != 'O' and c != 'U':
        string.append(c)
final = "".join(string)
print("Output", final)

```

Explanation:<br />This Python code filters out vowels from the user-inputted string and outputs the modified string without any vowels. Here's the breakdown:

- <code>Input = input("Input: ")</code>: Prompts the user to input a string and stores it in the variable <code>Input</code>.
- <code>string = []</code>: Initializes an empty list <code>string</code> to store characters without vowels.
- <code>for c in Input:</code>: Iterates through each character <code>c</code> in the input string <code>Input</code>.
- <code>if c != 'a' and c != 'e'...</code>: Checks if the character <code>c</code> is not a vowel (both lowercase and uppercase).
  - If the character is not a vowel, it appends it to the <code>string</code> list.
- <code>final = "".join(string)</code>: Joins the characters in the <code>string</code> list together to form a single string called <code>final</code>. This creates a string containing only the non-vowel characters from the user input.
- <code>print("Output", final)</code>: Prints the modified string <code>final</code>, which contains the input string without any vowels.
- If the user enters <code>"Hello World"</code>, the output will be <code>"Hll Wrld"</code> because all the vowels ('e', 'o', 'o') are removed from the original string.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-8178-9c50-c5eedc5f691b/5535c9b8-783f-4af1-a45c-9064012b32d3?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=twttr.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa811dbf15df43bc62fe97"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa8127808fe4b03f01fc77"]
- **Exercise Number** — 3
- **Problem Set** — 2
- **Status** — Done
- **Tags** — ["Loops"]
- **date:Deadline:is_datetime** — 0
- **date:Deadline:start** — 2023-11-15
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/2/twttr/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa81789c50c5eedc5f691b)
