---
tipo: projeto
notion_id: 1c3b843c69aa816db445f3daaa1ab98c
fonte_url: https://app.notion.com/p/1c3b843c69aa816db445f3daaa1ab98c
titulo_original: Adieu
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Libraries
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
- pset4/adieu/adieu.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Adieu

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### adieu.py

[`pset4/adieu/adieu.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset4/adieu/adieu.py) · `60f4e2f87002`

```python
# Import the inflect module and alias it as 'inf'
import inflect as inf

# Function to print the plural form of a list of items
def print_plural(items):
    # Create an inflect engine
    p = inf.engine()
    # Join the items using the inflect engine to get their plural form
    plurals = p.join(items)
    # Print a farewell message with the plural form of the items
    print('Adieu, adieu, to', plurals)

# List to store user inputs
user_inputs = []

# Main function to continuously prompt the user for input
def main():
    while True:
        try:
            # Get user input and append it to the list
            item = input()
            user_inputs.append(item)
        except EOFError:
            # If an EOFError occurs (end of input), call the print_plural function and break out of the loop
            print_plural(user_inputs)
            break

# Call the main function when the script is executed
if __name__ == "__main__":
    main()

"""
This code continuously prompts the user for input, appends each input to a list, 
and prints a farewell message with the plural form of the collected items when an EOFError occurs (end of input). 
The inflect module is used to handle the pluralization of the items. 
The loop breaks and the farewell message is printed when the user triggers an EOFError (e.g., using Ctrl+D on Unix-based systems).
"""
```

^gh-35d8b65ad48f9a

### Material anterior da nota
<!-- fim-gds-git:fontes -->

In [The Sound of Music](<https://en.wikipedia.org/wiki/The_Sound_of_Music_(film)>), there’s a song sung largely in English, [So Long, Farewell](https://www.youtube.com/watch?v=Qy9_lfjQopU), with these [lyrics](https://www.lyrics.com/lyric/3998488/Julie+Andrews/So+Long%2C+Farewell), wherein “adieu” means “goodbye” in French:

> Adieu, adieu, to yieu and yieu and yieu

Of course, the line isn’t grammatically correct, since it would typically be written (with an [Oxford comma](https://en.wikipedia.org/wiki/Serial_comma)) as:

> Adieu, adieu, to yieu, yieu, and yieu

To be fair, “yieu” isn’t even a word; it just rhymes with “you”!

In a file called <code>adieu.py</code>, implement a program that prompts the user for names, one per line, until the user inputs control-d. Assume that the user will input at least one name. Then bid adieu to those names, separating two names with one <code>and</code>, three names with two commas and one <code>and</code>, and � names with �−1 commas and one <code>and</code>, as in the below:

Note that the <code>inflect</code> module comes with quite a few methods, per [pypi.org/project/inflect](https://pypi.org/project/inflect/). You can install it with:

```py
pip install inflect
```

Solved code below:

```py
import inflect as inf

def print_plural(items):

    p = inf.engine()
    plurals = p.join(items)
    print('Adieu, adieu, to', plurals)

user_inputs = []

def main():

    while True:
        try:
            item = input()
            user_inputs.append(item)
        except EOFError:
            print_plural(user_inputs)
            break

main()
```

Explanation:

1. <b>Import </b><b><code>inflect</code></b><b> Library:</b>
   - The code starts by importing the <b><code>inflect</code></b> library and aliasing it as <b><code>inf</code></b>.
2. <b>Define </b><b><code>print_plural</code></b><b> Function:</b>
   - A function named <b><code>print_plural</code></b> is defined, taking a list of items as input.
   - Inside the function:
     - An inflect engine (<b><code>p</code></b>) is created.
     - The <b><code>join</code></b> method of the inflect engine is used to create the plural forms of the items.
     - The farewell message with the pluralized list is printed.
3. <b>Create an Empty List:</b>
   - An empty list called <b><code>user_inputs</code></b> is created to store user input.
4. <b>Define </b><b><code>main</code></b><b> Function:</b>
   - The <b><code>main</code></b> function is defined to handle the main logic of the program.
   - Inside the function:
     - It runs an infinite loop (<b><code>while True</code></b>) to continuously take user input.
     - It uses a <b><code>try-except</code></b> block to handle the <b><code>EOFError</code></b> (end of input).
     - User input is taken using the <b><code>input</code></b> function, and the item is appended to the <b><code>user_inputs</code></b> list.
     - When an <b><code>EOFError</code></b> is encountered, the <b><code>print_plural</code></b> function is called with the user input list, and the loop is exited using <b><code>break</code></b>.
5. <b>Call </b><b><code>main</code></b><b> Function:</b>
   - The program is executed by calling the <b><code>main</code></b> function.

Overall, this program allows the user to input a list of items, and when the input is terminated (by an EOF signal, typically by pressing Ctrl+D), it prints a farewell message with the pluralized list of items.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-816d-b445-f3daaa1ab98c/76ce62ce-c98c-4127-a042-87f20ccc729b?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=adieu.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa81e0b713f647933f14a7"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa810c9004ee1a506afe92"]
- **Exercise Number** — 3
- **Problem Set** — 4
- **Status** — Done
- **Tags** — ["Libraries"]
- **date:Deadline:is_datetime** — 0
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/4/adieu/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa816db445f3daaa1ab98c)
