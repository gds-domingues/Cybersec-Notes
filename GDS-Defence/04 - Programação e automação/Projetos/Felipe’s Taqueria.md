---
tipo: projeto
notion_id: 1c3b843c69aa8183b318dc7e6e5be25f
fonte_url: https://app.notion.com/p/1c3b843c69aa8183b318dc7e6e5be25f
titulo_original: Felipe’s Taqueria
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Exceptions
ultima_edicao_origem: '2025-03-27T17:39:22.980Z'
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
- pset3/taqueria/taqueria.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Felipe’s Taqueria

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### taqueria.py

[`pset3/taqueria/taqueria.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset3/taqueria/taqueria.py) · `cc9d8b707fa3`

```python
# Dictionary of products and their prices
products = {
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}

# Initialize a variable to keep track of the total cost
total = 0

try:
    # Infinite loop to continuously prompt the user for items
    while True:
        try:
            # Get user input for an item and capitalize the first letter of each word
            item = input('Item: ').title()
        except EOFError:
            # Break out of the loop if an EOFError occurs
            break

        # Check if the item is in the products dictionary
        if item in products:
            # Retrieve the price of the item from the dictionary
            price = products[item]
            # Add the price to the total cost
            total += price
            # Print the current total cost formatted as currency
            print(f"${total:.2f}")
        else:
            # If the item is not found, print a message and continue to the next iteration
            print("Item not found")
            continue

# Catch KeyboardInterrupt to handle manual interruption (Ctrl+C)
except KeyboardInterrupt:
    pass

"""
This code simulates a point-of-sale system where the user can input items, 
and the program calculates and displays the running total based on the prices of the items in the products dictionary. 
The input is case-sensitive, and the KeyboardInterrupt exception is caught to allow the user to interrupt the program using Ctrl+C.
"""
```

^gh-e67a6aac557d11

### Material anterior da nota
<!-- fim-gds-git:fontes -->

One of the most popular places to eat in [Harvard Square](https://en.wikipedia.org/wiki/Harvard_Square) is [Felipe’s Taqueria](https://www.felipesboston.com/), which offers a [menu](https://www.felipesboston.com/menu) of entrees, per the <code>dict</code> below, wherein the value of each key is a price in dollars:

```py
{
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}
```

In a file called <code>taqueria.py</code>,<br /> implement a program that enables a user to place an order, prompting <br />them for items, one per line, until the user inputs control-d (which is a<br /> common way of ending one’s input to a program). After each inputted <br />item, display the total cost of all items inputted thus far, prefixed <br />with a dollar sign (<code>$</code>)<br /> and formatted to two decimal places. Treat the user’s input case <br />insensitively. Ignore any input that isn’t an item. Assume that every <br />item on the menu will be [titlecased](https://docs.python.org/3/library/stdtypes.html#str.title).

Hints

<ul>
<li>
Note that you can detect when the user has inputted control-d by catching an [<code>EOFError</code>](https://docs.python.org/3/library/exceptions.html#EOFError) with code like: 

<code>try:
    item = input()
except EOFError:
    ...</code>

You might want to print a new line so that the user’s cursor (and<br /> subsequent prompt) doesn’t remain on the same line as your program’s <br />own prompt.
</li>
<li>
Inputting control-d does not require inputting Enter as well, and so the user’s<br />cursor (and subsequent prompt) might thus remain on the same line as<br />your program’s own prompt. You can move the user’s cursor to a new line<br />by printing <code>\n</code> yourself!
</li>
<li>
Note that a <code>dict</code> comes with quite a few methods, per [docs.python.org/3/library/stdtypes.html#mapping-types-dict](https://docs.python.org/3/library/stdtypes.html#mapping-types-dict), among them <code>get</code>, and supports operations like:  

<code>d[key]</code>

and

<code>if key in d:
    ...</code>

wherein <code>d</code> is a <code>dict</code> and <code>key</code> is a <code>str</code>.
</li>
<li>
Be sure to avoid or catch any [<code>KeyError</code>](https://docs.python.org/3/library/exceptions.html#KeyError).
</li>
</ul>

Solved code below:

```py
products = {
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}

total = 0

try:
    while True:
        try:
            item = input('Item: ').title()
        except EOFError:
            break

        if item in products:
            price = products[item]
            total += price
            print(f"${total:.2f}")
        else:
            print("Item not found")
            continue

except KeyboardInterrupt:
    pass
```

Explanation:

This code represents a simple program that acts as a menu system for a list of food items and their corresponding prices. Let's break it down step by step:

- <b><code>products</code></b>: It's a dictionary where food items are keys, and their prices are the corresponding values.
- <b><code>total = 0</code></b>: Initializes a variable <code>total</code> to keep track of the running total of the items selected by the user.
- <b>Outer </b><b><code>try-except</code></b><b> block:</b>
  - <b><code>while True:</code></b>: Creates an infinite loop to repeatedly prompt the user for input.
  - <b>Inner </b><b><code>try-except</code></b><b> block:</b>
    - <b><code>item = input('Item: ').title()</code></b>: Asks the user for the name of an item, converting the input to title case (capitalizing the first letter of each word).
    - <b><code>except EOFError:</code></b>: Catches the end-of-file error (commonly triggered by Ctrl+D or Ctrl+Z depending on the operating system), breaking the outer loop and ending the program if encountered.
  - <b><code>if item in products:</code></b>: Checks if the entered item exists in the <code>products</code> dictionary.
    - If the item exists, it retrieves its price from the dictionary, adds the price to the running total, and prints the updated total with a dollar sign and two decimal places (<code>f"${total:.2f}"</code>).
    - If the item is not found in the <code>products</code> dictionary, it prints "Item not found" and continues the loop.
- <b><code>except KeyboardInterrupt:</code></b>: Catches the keyboard interrupt (Ctrl+C), allowing the program to gracefully exit without displaying an error message when the user tries to interrupt the loop.

This program effectively acts as a simple food ordering system. It continuously prompts the user for food items, adds the price of selected items to a running total, and displays the total cost whenever a valid item is entered. The loop continues until the user triggers an EOFError (usually by entering Ctrl+D/Ctrl+Z) or a KeyboardInterrupt (Ctrl+C) to exit the program.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-8183-b318-dc7e6e5be25f/bdc15495-ff46-443a-96d1-115d86fa5ba7?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=taqueria.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa812fa7b2c3813e3b6ab6"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa8135822be1361dd7de06"]
- **Exercise Number** — 2
- **Problem Set** — 3
- **Status** — Done
- **Tags** — ["Exceptions"]
- **date:Deadline:is_datetime** — 0
- **date:Deadline:start** — 2023-12-12
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/3/taqueria/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa8183b318dc7e6e5be25f)
