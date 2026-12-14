---
tipo: projeto
notion_id: 1c3b843c69aa81c4bf75f9b52f2760c8
fonte_url: https://app.notion.com/p/1c3b843c69aa81c4bf75f9b52f2760c8
titulo_original: Making Faces
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- basics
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
- pset0/faces/faces.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Making Faces

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### faces.py

[`pset0/faces/faces.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset0/faces/faces.py) · `5ea1b36cb93d`

```python
# Define a function named 'convert' that replaces ':)' with '🙂' and ':(' with '🙁'
def convert(a):
    a = a.replace(':)', '🙂')
    a = a.replace(':(', '🙁')
    return a

# Get user input
x = input()

# Call the 'convert' function to replace emoticons and update the string
x = convert(x)

# Print the updated string
print(x)
"""
This code defines a function named convert that replaces specific 
emoticons with corresponding Unicode emojis. It then takes user input, 
calls the convert function to replace the emoticons, and finally prints the updated string. 
The comments provide an explanation for each step in the process.
"""
```

^gh-c151c46e8fc478

### Material anterior da nota
<!-- fim-gds-git:fontes -->

Before there were emoji, there were [emoticons](https://en.wikipedia.org/wiki/List_of_emoticons), whereby text like <code>:)</code> was a happy face and text like <code>:(</code> was a sad face. Nowadays, programs tend to convert emoticons to emoji automatically!

In a file called

```py
faces.py

```

implement a function called

```txt
convert
```

that accepts a

```txt
str
```

as input and returns that same input with any

```txt
:)
```

converted to:

\![https://twemoji.maxcdn.com/v/14.0.2/72x72/1f642.png](https://twemoji.maxcdn.com/v/14.0.2/72x72/1f642.png)

(otherwise known as a [slightly smiling face](https://emojipedia.org/slightly-smiling-face/)) and any

```txt
:(
```

converted to:

\![https://twemoji.maxcdn.com/v/14.0.2/72x72/1f641.png](https://twemoji.maxcdn.com/v/14.0.2/72x72/1f641.png)

(otherwise known as a [slightly frowning face](https://emojipedia.org/slightly-frowning-face/)). All other text should be returned unchanged.

Then, in that same file, implement a function called <code>main</code> that prompts the user for input, calls <code>convert</code> on that input, and prints the result. You’re welcome, but not required, to prompt the user explicitly, as by passing a <code>str</code> of your own as an argument to <code>input</code>. Be sure to call <code>main</code> at the bottom of your file.

- Recall that <code>input</code> returns a <code>str</code>, per [docs.python.org/3/library/functions.html#input](https://docs.python.org/3/library/functions.html#input).
- Recall that a <code>str</code> comes with quite a few methods, per [docs.python.org/3/library/stdtypes.html#string-methods](https://docs.python.org/3/library/stdtypes.html#string-methods).
- An emoji is actually just a character, so you can quote it like any <code>str</code>, a la <code>""</code>. And you can copy and paste the emoji from this page into your own code as needed.
  

  Solved code below:
  

  ```py
  def convert(a):
      a = a.replace(':)', '🙂')
      a = a.replace(':(', '🙁')
      return a
  x = input()
  x = convert(x)
  print(x)

  ```

Explanation:

This code defines a function <code>convert(a)</code> that replaces specific emoticons within a string and then utilizes this function to modify user input.

Let's break it down:

- <code>def convert(a):</code> defines a function named <code>convert</code> that takes a string <code>a</code> as an argument.
- <code>a = a.replace(':)', '🙂')</code> replaces all occurrences of the string ':)' in <code>a</code> with the emoji '🙂' (smiling face).
- <code>a = a.replace(':(', '🙁')</code> replaces all occurrences of the string ':(' in <code>a</code> with the emoji '🙁' (sad face).
- <code>return a</code> returns the modified string <code>a</code> after the replacements.

After defining the <code>convert()</code> function, the code continues:

- <code>x = input()</code> prompts the user to input a string, which is then stored in the variable <code>x</code>.
- <code>x = convert(x)</code> passes the user input <code>x</code> through the <code>convert()</code> function, which replaces ':)' with '🙂' and ':(' with '🙁' in the input string. The modified string is then reassigned to <code>x</code>.
- <code>print(x)</code> prints the modified string <code>x</code>, which now contains emojis instead of the ':)' and ':(' strings.

This code demonstrates a simple function that replaces specific emoticons with corresponding emojis in a given string and applies this function to modify user input before printing the transformed string.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-81c4-bf75-f9b52f2760c8/d7012211-7af3-4015-afcf-d4ae5da6914a?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=faces.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa81218410c6677c726184"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa81bbb369e23ef3d04583"]
- **Exercise Number** — 3
- **Problem Set** — 0
- **Status** — Done
- **Tags** — ["basics"]
- **date:Deadline:is_datetime** — 0
- **date:Deadline:start** — 2023-11-01
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/0/faces/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa81c4bf75f9b52f2760c8)
