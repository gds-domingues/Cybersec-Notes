---
tipo: projeto
notion_id: 1c3b843c69aa811fbeb7d0d47efca8ba
fonte_url: https://app.notion.com/p/1c3b843c69aa811fbeb7d0d47efca8ba
titulo_original: Home Federal Savings Bank
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Conditionals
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
- pset1/bank/bank.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Home Federal Savings Bank

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### bank.py

[`pset1/bank/bank.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset1/bank/bank.py) · `d6cca5acb9ed`

```python
# Get user input and remove leading/trailing whitespaces, then convert to lowercase
user = input("Greeting: ").strip().lower()

# Check if the user input starts with "hello"
if user.startswith("hello"):
    # If true, print "$0"
    print("$0")
# Check if the user input starts with "h" (but not "hello" as it was checked before)
elif user.startswith("h"):
    # If true, print "$20"
    print("$20")
# If none of the above conditions are met
else:
    # Print "$100"
    print("$100")
"""
the code provides different responses based on the user's input. 
If the input starts with "hello," it prints "$0". If it starts with just "h," it prints "$20". 
Otherwise, it prints "$100"
"""
```

^gh-3d5366e1a91a45

### Material anterior da nota
<!-- fim-gds-git:fontes -->

In [season 7, episode 24](https://en.wikipedia.org/wiki/The_Invitations) of [Seinfeld](https://en.wikipedia.org/wiki/Seinfeld), [Kramer](https://en.wikipedia.org/wiki/Cosmo_Kramer) visits a bank that promises to give \$100 to anyone who isn’t greeted with a “hello.” Kramer is instead greeted with a “hey,” which he insists isn’t a “hello,” and so he asks for \$100. The bank’s manager proposes a compromise: “You got a greeting that starts with an ‘h,’ how does \$20 sound?” Kramer accepts.

In a file called <code>bank.py</code>, implement a program that prompts the user for a greeting. If the greeting starts with “hello”, output <code>$0</code>. If the greeting starts with an “h” (but not “hello”), output <code>$20</code>. Otherwise, output <code>$100</code>. Ignore any leading whitespace in the user’s greeting, and treat the user’s greeting case-insensitively.

- Recall that a <code>str</code> comes with quite a few methods, per [docs.python.org/3/library/stdtypes.html#string-methods](https://docs.python.org/3/library/stdtypes.html#string-methods).
- Be sure to give \$0 not only for “hello” but also “hello there”, “hello, Newman”, and the like.

Solved code below:

```py

    user = input("Greeting: ").strip().lower()

    if user.startswith("hello"):
        print("$0")
    elif user.startswith("h"):
        print("$20")
    else:
        print("$100")

```

Explanation:

```py
user = input("Greeting: ").strip().lower()

```

- <code>input("Greeting: ")</code>: Prompts the user for input with the message "Greeting: ".
- <code>.strip().lower()</code>: Methods chained to the input:
  - <code>.strip()</code>: Removes leading and trailing whitespace from the input string.
  - <code>.lower()</code>: Converts the input string to lowercase. This ensures the comparison of greetings is case-insensitive.

```py
if user.startswith("hello"):
    print("$0")
elif user.startswith("h"):
    print("$20")
else:
    print("$100")

```

- <code>if user.startswith("hello"):</code>
  - Checks if the user's input starts with the string "hello".
  - If it does, it prints "\$0".
- <code>elif user.startswith("h"):</code>
  - If the user's input does not start with "hello" but starts with the letter "h",
  - It prints "\$20".
- <code>else:</code>
  - If the user's input doesn't match the conditions above (neither starts with "hello" nor "h"),
  - It prints "\$100".

In summary, this code segment takes user input, treats it as a greeting, and based on the format of the greeting, assigns a specific value:

- If the greeting starts with "hello", it prints "\$0".
- If the greeting starts with the letter "h" but not "hello", it prints "\$20".
- If the greeting doesn't fit either condition, it prints "\$100".

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-811f-beb7-d0d47efca8ba/f0c2ba49-33aa-4ac8-b901-6067836961bf?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=bank.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa812aa4dbd461e05cce98"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa817b8d88e587cec9b05f"]
- **Exercise Number** — 2
- **Problem Set** — 1
- **Status** — Done
- **Tags** — ["Conditionals"]
- **date:Deadline:is_datetime** — 0
- **date:Deadline:start** — 2023-12-07
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/1/bank/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa811fbeb7d0d47efca8ba)
