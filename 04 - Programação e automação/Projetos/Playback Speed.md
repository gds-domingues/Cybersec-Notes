---
tipo: projeto
notion_id: 1c3b843c69aa81218410c6677c726184
fonte_url: https://app.notion.com/p/1c3b843c69aa81218410c6677c726184
titulo_original: Playback Speed
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- basics
ultima_edicao_origem: '2025-03-27T17:39:22.974Z'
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
- pset0/playback/playback.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Playback Speed

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### playback.py

[`pset0/playback/playback.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset0/playback/playback.py) · `657548fd0e00`

```python
# Get user input
x = input()

# Replace spaces with '...' in the input string
v = x.replace(' ', '...')

# Print the modified string
print(v)

"""
This code takes user input, replaces spaces with three dots ('...'), 
and then prints the modified string. It's a concise way to replace 
spaces in the input string with a specific sequence.
"""
```

^gh-8483cb3c4f349b

### Material anterior da nota
<!-- fim-gds-git:fontes -->

Some people have a habit of <s>lecturing</s> speaking rather quickly, and it’d be nice to slow them down, a la YouTube’s 0.75 playback speed, or even by having them pause between words.

In a file called <code>playback.py</code>, implement a program in Python that prompts the user for input and then outputs that same input, replacing each space with <code>...</code> (i.e., three periods).

- Recall that <code>input</code> returns a <code>str</code>, per [docs.python.org/3/library/functions.html#input](https://docs.python.org/3/library/functions.html#input).
- Recall that a <code>str</code> comes with quite a few methods, per [docs.python.org/3/library/stdtypes.html#string-methods](https://docs.python.org/3/library/stdtypes.html#string-methods).

Solved code below:

```py
x = input()
v = x.replace(' ', '...')
print(v)

```

Explanation:

1. <b><code>x = input()</code></b>: This line prompts the user to enter some input. Whatever the user types in the console is stored as a string in the variable <code>x</code>.
2. <b><code>v = x.replace(' ', '...')</code></b>: The <code>.replace()</code> method is used on the string stored in <code>x</code>. It finds all occurrences of the specified substring <code>' '</code> (a space) and replaces each occurrence with the replacement string <code>'...'</code>.
   - <code>x.replace(' ', '...')</code> looks through the string stored in <code>x</code> and replaces every space character with '...'. For instance, if <code>x</code> was <code>"Hello World"</code>, after this line, <code>v</code> would contain <code>"Hello...World"</code>. All spaces have been replaced with '...'.
3. <b><code>print(v)</code></b>: Prints the modified string <code>v</code>. This output is displayed in the console.

In summary, this code snippet takes user input, replaces all spaces in that input with '...', and then prints the modified string with spaces replaced by '...'. It demonstrates string manipulation using the <code>.replace()</code> method in Python.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-8121-8410-c6677c726184/69947d6f-940c-4deb-b621-cb912191effe?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=playback.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa81639011ecb1f4790b47"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa81c4bf75f9b52f2760c8"]
- **Exercise Number** — 2
- **Problem Set** — 0
- **Status** — Done
- **Tags** — ["basics"]
- **date:Deadline:is_datetime** — 0
- **date:Deadline:start** — 2023-10-31
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/0/playback/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa81218410c6677c726184)
