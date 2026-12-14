---
tipo: projeto
notion_id: 1c3b843c69aa8135822be1361dd7de06
fonte_url: https://app.notion.com/p/1c3b843c69aa8135822be1361dd7de06
titulo_original: Grocery List
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Exceptions
ultima_edicao_origem: '2025-03-27T17:39:22.973Z'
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
- pset3/grocery/grocery.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Grocery List

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### grocery.py

[`pset3/grocery/grocery.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset3/grocery/grocery.py) · `859396aaed72`

```python
# Initialize an empty dictionary to store products and their counts
products = {}

try:
    # Infinite loop to continuously read input until an EOFError occurs
    while True:
        # Get user input for a product and convert it to lowercase
        item = input().lower()

        # Check if the product is already in the dictionary
        if item in products:
            # If yes, increment the count
            products[item] += 1
        else:
            # If not, add the product to the dictionary with a count of 1
            products[item] = 1

# Catch EOFError to handle the end of input
except EOFError:
    # Sort the items in the dictionary based on their keys
    sorted_items = sorted(products.items())

    # Iterate through the sorted items and print the counts and product names in uppercase
    for key, value in sorted_items:
        print(f"{value} {key.upper()}")

"""
This code continuously reads user input for product names, keeps track of the count of each product in a dictionary, 
and prints the sorted counts along with the corresponding product names in uppercase when an EOFError occurs. 
The input is case-insensitive, as all product names are converted to lowercase.
"""
```

^gh-b25845d09858f1

### Material anterior da nota
<!-- fim-gds-git:fontes -->

Suppose that you’re in the habit of making a list of items you need from the grocery store.<br />In a file called <code>grocery.py</code>, implement a program that prompts the user for items, one per line, until the user inputs control-d (which is a common way of ending one’s input to a program). Then output the user’s grocery list in all uppercase, sorted alphabetically by item, prefixing each line with the number of times the user inputted that item. No need to pluralize the items. Treat the user’s input case-insensitively.<b>Hints</b><br />• Note that you can detect when the user has inputted control-d by catching an [<code>EOFError</code>](https://docs.python.org/3/library/exceptions.html#EOFError) with code like:<code>
</code><br />• Odds are you’ll want to store your grocery list as a <code>dict</code>.<br />• Note that a <code>dict</code> comes with quite a few methods, per [docs.python.org/3/library/stdtypes.html#mapping-types-dict](https://docs.python.org/3/library/stdtypes.html#mapping-types-dict), among them <code>get</code>, and supports operations like:

```py
try:
    item = input()
except EOFError:
    ...
```

```py
d[key]

and

if key in d:
    ...
```

wherein <code>d</code> is a <code>dict</code> and <code>key</code> is a <code>str</code>.<br />• Be sure to avoid or catch any [<code>KeyError</code>](https://docs.python.org/3/library/exceptions.html#KeyError).

<b><br />Solved code below:</b>

```py
products = {}
try:
    while True:

        item = input().lower()

        if item in products:
           products[item] += 1

        else:
            products[item] = 1

except EOFError:
        sorted_items = sorted(products.items())
        for key, value in sorted_items:
            print(f"{value} {key.upper()}")
```

Explanation:

1. <b><code>products = {}</code></b>: Initializes an empty dictionary called <b><code>products</code></b> to store items and their counts.
2. <b><code>while True:</code></b>: Initiates an infinite loop to continuously accept user input.
3. <b><code>item = input("Enter an item: ")</code></b>: Prompts the user to enter an item, and stores the input in the variable <b><code>item</code></b>.
4. <b><code>if item in products:</code></b>: Checks if the entered item is already in the <b><code>products</code></b> dictionary.
5. If the item exists (<b><code>if</code></b> block):
   - <b><code>products[item] += 1</code></b>: Increments the count associated with the item by 1.
6. If the item does not exist (<b><code>else</code></b> block):
   - <b><code>products[item] = 1</code></b>: Adds the item to the dictionary with an initial count of 1.
7. <b><code>sorted_items = sorted(products.items())</code></b>: Creates a list of tuples <b><code>(key, value)</code></b> sorted based on the keys (items) of the dictionary <b><code>products</code></b>.
8. <b><code>for key, value in sorted_items:</code></b>: Iterates over the sorted items and prints each item and its count in alphabetical order with uppercase letters.
9. <b><code>except EOFError:</code></b>: Catches the <b><code>EOFError</code></b> exception, which occurs when the input is ended (for example, by pressing Ctrl+D on the keyboard).
10. <b><code>print("Data input ended.")</code></b>: Prints a message indicating that the data input has ended.

This code allows the user to input items, and it keeps track of the count for each item in the <b><code>products</code></b> dictionary. After each input, it prints the items in alphabetical order with uppercase letters. The program continues to run until the user ends the input.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-8135-822b-e1361dd7de06/1bbe41d7-0363-4fad-a7e8-512f36dd5d7f?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=grocery.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa8183b318dc7e6e5be25f"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa8168af3cf976b34f9a62", "https://app.notion.com/p/1c3b843c69aa812fa7b2c3813e3b6ab6"]
- **Exercise Number** — 3
- **Problem Set** — 3
- **Status** — Done
- **Tags** — ["Exceptions"]
- **date:Deadline:is_datetime** — 0
- **date:Deadline:start** — 2023-12-13
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/3/grocery/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa8135822be1361dd7de06)
