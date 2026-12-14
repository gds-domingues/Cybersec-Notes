---
tipo: projeto
notion_id: 1c3b843c69aa815ea962f080eead054d
fonte_url: https://app.notion.com/p/1c3b843c69aa815ea962f080eead054d
titulo_original: Deep Thought
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Conditionals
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
- pset1/deep/deep.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Deep Thought

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### deep.py

[`pset1/deep/deep.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset1/deep/deep.py) · `d3e672f32104`

```python
# Get user input, convert to lowercase, and remove leading/trailing whitespaces
a = input("What is the answer to the great question of life, the universe, and everything? ").lower().strip()

# Check if the user input is equal to "42", "forty two", or "forty-two"
if a == "42" or a == "forty two" or a == "forty-two":
    # If true, print "yes"
    print("yes")
# If the input does not match any of the specified conditions
else:
    # Print "no"
    print("no")
"""
This code asks the user a question and checks
if the input is equal to different variations of the answer ("42", "forty two", or "forty-two"). 
If there is a match, it prints "yes"; otherwise, it prints "no"
"""
```

^gh-88f717b82f9e22

### Material anterior da nota
<!-- fim-gds-git:fontes -->

All right,” said the computer, and settled into silence again. The two men fidgeted. The tension was unbearable.

<quote>
“You’re really not going to like it,” observed Deep Thought.

“Tell us!”

“All right,” said Deep Thought. “The Answer to the Great Question…”

“Yes…!”

“Of Life, the Universe and Everything…” said Deep Thought.

“Yes…!”

“Is…” said Deep Thought, and paused.

“Yes…!”

“Is…”

“Yes…!!!…?”

“Forty-two,” said Deep Thought, with infinite majesty and calm.”

— <i>The Hitchhiker’s Guide to the Galaxy</i>, Douglas Adams
</quote>

In <code>deep.py</code>, implement a program that prompts the user for the answer to the Great Question of Life, the Universe and Everything, outputting <code>Yes</code> if the user inputs <code>42</code> or (case-insensitively) <code>forty-two</code> or <code>forty two</code>. Otherwise output <code>No</code>.

- No need to convert the user’s input to an <code>int</code> if you check for equality with <code>"42"</code>, a <code>str</code>, rather than <code>42</code>, an <code>int</code>!
- It’s okay if your output or the user’s wraps onto multiple lines.

Solved code below:

```py
# Gabriel Domingues Silva
# gabriel.domingues.silva@usp.br
# github.com/gds-domingues

a = input("What is the answer to the great question of life, the universe, and everything? ").lower().strip()
if a == "42" or a == "forty two" or a == "forty-two":
    print("yes")
else:
    print("no")
```

Explanation

This code receives user input as an answer to a specific question and checks whether the input matches predefined acceptable answers. Here's the breakdown:

```py
a = input("What is the answer to the great question of life, the universe, and everything? ").lower().strip()
```

- <code>input("What is the answer to the great question of life, the universe, and everything? ")</code>: Prompts the user with a question and waits for input.
- <code>.lower()</code>: Converts the input string to lowercase. This ensures that case sensitivity is not an issue when comparing the input.
- <code>.strip()</code>: Removes any leading or trailing whitespace from the input.

```py
if a == "42" or a == "forty two" or a == "forty-two":
    print("yes")
else:
    print("no")
```

- <code>if a == "42" or a == "forty two" or a == "forty-two":</code>: Checks if the user input stored in variable <code>a</code> matches any of the predefined acceptable answers:
  - <code>"42"</code>: Direct numerical answer.
  - <code>"forty two"</code>: Alphabetic phrase version of the number 42.
  - <code>"forty-two"</code>: Alphabetic phrase version of the number 42, but with a hyphen.
- <code>print("yes")</code>: If the input matches any of the acceptable answers, it prints "yes".
- <code>else: print("no")</code>: If the input does not match any of the acceptable answers, it prints "no".

In summary, this code asks the user for the answer to a specific question and then checks whether the input matches predefined valid answers. If the user input matches any of the accepted answers for the question about the meaning of life according to Douglas Adams' "The Hitchhiker's Guide to the Galaxy," it responds with "yes." Otherwise, it responds with "no."

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-815e-a962-f080eead054d/0079ddd8-136d-4478-8add-456e1c136331?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=deep.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa8188bb87cf2f5877946d"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa812aa4dbd461e05cce98"]
- **Exercise Number** — 1
- **Problem Set** — 1
- **Status** — Done
- **Tags** — ["Conditionals"]
- **date:Deadline:is_datetime** — 0
- **date:Deadline:start** — 2023-11-06
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/1/deep/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa815ea962f080eead054d)
