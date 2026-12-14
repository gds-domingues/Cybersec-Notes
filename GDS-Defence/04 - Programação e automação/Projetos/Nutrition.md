---
tipo: projeto
notion_id: 1c3b843c69aa81958ab0dd6dd7cfc47d
fonte_url: https://app.notion.com/p/1c3b843c69aa81958ab0dd6dd7cfc47d
titulo_original: Nutrition
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Loops
ultima_edicao_origem: '2025-03-27T17:39:22.981Z'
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
- pset2/nutrition/nutrition.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Nutrition

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### nutrition.py

[`pset2/nutrition/nutrition.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset2/nutrition/nutrition.py) · `d8dd39445a37`

```python
# Get user input for a fruit item (case-insensitive and stripped of leading/trailing whitespaces)
fruit = input('Item: ').lower().strip()

# Dictionary of fruit names and their corresponding calorie values
calories = dict([('apple', 130),
                 ('avocado', 50),
                 ('banana', 110),
                 ('grapefruit', 60),
                 ('grapes', 90),
                 ('honeydew melon', 50),
                 ('kiwifruit', 90),
                 ('lemon', 15),
                 ('lime', 20),
                 ('nectarine', 60),
                 ('orange', 80),
                 ('peach', 60),
                 ('pear', 100),
                 ('plums', 70),
                 ('strawberries', 50),
                 ('sweet cherries', 100),
                 ('tangerine', 50),
                 ('watermelon', 80)])

# Iterate over the keys in the calories dictionary
for k in calories:
    # Check if the user input matches a fruit name in the dictionary
    if fruit == k:
        # If a match is found, print the corresponding calorie value
        print('Calories: ', calories[fruit])
    elif fruit != k:
        # If no match is found, continue to the next iteration
        continue
    else:
        # This else branch is redundant and will never be executed
        # It can be removed without affecting the functionality
        break

"""
This code checks if the user input (fruit) matches a key in the calories dictionary and prints the corresponding calorie value if a match is found. 
The use of continue in the loop ensures that it moves to the next iteration when no match is found. 
The else branch at the end of the loop is redundant and can be removed without affecting the functionality.
"""
```

^gh-388963c226e3eb

### Material anterior da nota
<!-- fim-gds-git:fontes -->

The U.S. Food & Drug Adminstration (FDA) offers [downloadable/printable posters](https://www.fda.gov/food/food-labeling-nutrition/nutrition-information-raw-fruits-vegetables-and-fish) that “show nutrition information for the 20 most frequently consumed raw fruits … in the United States. Retail stores are welcome to download the posters, print, display and/or distribute them to consumers in close proximity to the relevant foods in the stores.”

In a file called <code>nutrition.py</code>, implement a program that prompts <s>consumers</s> users to input a fruit (case-insensitively) and then outputs the number of calories in one portion of that fruit, per the [FDA’s poster for fruits](https://cs50.harvard.edu/python/2022/psets/2/nutrition/Nutrition-Information-for-Raw-Fruits---small-PDF-Poster.pdf), which is also [available as text](https://www.fda.gov/food/food-labeling-nutrition/raw-fruits-poster-text-version-accessible-version). Capitalization aside, assume that users will input fruits exactly as written in the poster (e.g., <code>strawberries</code>, not <code>strawberry</code>). Ignore any input that isn’t a fruit.

- Rather than use a conditional with 20 Boolean expressions, one for each fruit, better to use a <code>dict</code> to associate a fruit with its calories!
- If <code>k</code> is a <code>str</code> and <code>d</code> is a <code>dict</code>, you can check whether <code>k</code> is a key in <code>d</code> with code like:
  

  <code>if k **in** d:       ...</code>
  

Solved code below:

```py
fruit = input('Item: ').lower().strip()
calories = dict([('apple', 130),
                 ('avocado', 50),
                 ('banana', 110),
                 ('grapefruit', 60),
                 ('grapes', 90),
                 ('honeydew melon', 50),
                 ('kiwifruit', 90),
                 ('lemon', 15),
                 ('lime', 20),
                 ('nectarine', 60),
                 ('orange', 80),
                 ('peach', 60),
                 ('pear', 100),
                 ('plums', 70),
                 ('strawberries', 50),
                 ('sweet cherries', 100),
                 ('tangerine', 50),
                 ('watermelon', 80)])
for k in calories:
    if fruit == k:
        print('Calories: ', calories[fruit])
    elif fruit != k:
        continue
    else:
        break

```

Explanation:<br />This code snippet is designed to look up the calorie count for a given fruit entered by the user. Let's break it down step by step:

```py
fruit = input('Item: ').lower().strip()

```

- <code>input('Item: ')</code>: Prompts the user to input the name of a fruit.
- <code>.lower()</code>: Converts the input string to lowercase to ensure case-insensitive comparisons.
- <code>.strip()</code>: Removes leading and trailing whitespace from the input string.
- Stores the cleaned input in the variable <code>fruit</code>.

```py
calories = dict([('apple', 130),
                 # Dictionary containing fruit names as keys and their respective calorie counts as values
                 # ... (other fruits and calorie counts)
                 ('watermelon', 80)])

```

The <code>calories</code> dictionary holds pairs of fruit names as keys and their corresponding calorie counts as values.

```py
for k in calories:
    if fruit == k:
        print('Calories: ', calories[fruit])
    elif fruit != k:
        continue
    else:
        break

```

- <code>for k in calories:</code>: Iterates through each key in the <code>calories</code> dictionary.
- <code>if fruit == k:</code>: Checks if the user-inputted <code>fruit</code> matches the current key <code>k</code> in the loop.
  - If there's a match, it prints the corresponding calorie count for that fruit.
- <code>elif fruit != k:</code>: If the fruit doesn't match the current key <code>k</code>, it continues to the next iteration without performing any action.
- <code>else:</code>: If the fruit doesn't match any key in the dictionary, it breaks out of the loop. However, this part of the code is not reachable because the <code>elif</code> statement is effectively the inverse of the <code>if</code> condition.

### Example:

- If the user enters 'apple', the code will print 'Calories: 130' because it matches the 'apple' key in the <code>calories</code> dictionary.
- If the user enters a fruit not present in the dictionary, the code won't print anything specific regarding the calorie count because the loop won't find a matching key.

This code snippet effectively looks up the calorie count for a fruit entered by the user from a pre-defined dictionary and prints it if the fruit is found. If not found, it doesn't display any calorie count information.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-8195-8ab0-dd6dd7cfc47d/a8293a9b-6ce0-4f2f-a1de-71e1ee0a4d89?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=nutrition.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa8127808fe4b03f01fc77"]
- **Exercise Number** — 5
- **Problem Set** — 2
- **Status** — Done
- **Tags** — ["Loops"]
- **date:Deadline:is_datetime** — 0
- **date:Deadline:start** — 2023-11-17
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/2/nutrition/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa81958ab0dd6dd7cfc47d)
