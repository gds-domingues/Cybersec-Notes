---
tipo: projeto
notion_id: 1c3b843c69aa81639011ecb1f4790b47
fonte_url: https://app.notion.com/p/1c3b843c69aa81639011ecb1f4790b47
titulo_original: Indoor Voice
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- basics
ultima_edicao_origem: '2025-03-27T17:39:22.984Z'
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
- pset0/indoor/indoor.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Indoor Voice

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### indoor.py

[`pset0/indoor/indoor.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset0/indoor/indoor.py) · `db648fa25eb7`

```python
# Get user input
x = input()

# Convert the input string to lowercase
l = x.lower()

# Print the lowercase version of the string
print(l)

"""
This code takes user input, converts it to lowercase using the lower()
method, and then prints the lowercase version of the string. 
The comments explain each step in the process.
"""
```

^gh-f5601eb9f0f010

### Material anterior da nota
<!-- fim-gds-git:fontes -->

WRITING IN ALL CAPS IS LIKE YELLING.

Best to use your “indoor voice” sometimes, writing entirely in lowercase.

In a file called <code>indoor.py</code>, implement a program in Python that prompts the user for input and then outputs that same input in lowercase. Punctuation and whitespace should be outputted unchanged. You’re welcome, but not required, to prompt the user explicitly, as by passing a <code>str</code> of your own as an argument to <code>input</code>.

Solved code below:

```py
x = input()
l = x.lower()
print(l)
```

Explanation:

1. <b><code>x = input()</code></b>: Waits for user input. Whatever the user types in the console is stored as a string in the variable <code>x</code>.
2. <b><code>l = x.lower()</code></b>: The <code>.lower()</code> method is used on the string stored in <code>x</code>. It returns a lowercase version of the string and assigns it to the variable <code>l</code>. This means if the user input was in uppercase or a mix of cases, it will be converted to an all-lowercase format.
3. <b><code>print(l)</code></b>: Prints the lowercase version of the user input that was stored in the variable <code>l</code>. This output is displayed in the console.

In summary, this code snippet takes a user input, converts it to lowercase, and prints the lowercase version of the input string. This is often done to standardize input, making it easier to compare or manipulate strings without worrying about case sensitivity.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-8163-9011-ecb1f4790b47/ed8533e7-0fea-41c5-8bf9-6393030351f0?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=indoor.py"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa81218410c6677c726184"]
- **Exercise Number** — 1
- **Problem Set** — 0
- **Status** — Done
- **Tags** — ["basics"]
- **date:Deadline:is_datetime** — 0
- **date:Deadline:start** — 2023-10-30
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/0/indoor/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa81639011ecb1f4790b47)
