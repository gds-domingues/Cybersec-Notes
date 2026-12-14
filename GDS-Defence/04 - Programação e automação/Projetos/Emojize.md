---
tipo: projeto
notion_id: 1c3b843c69aa81edb525f07106a65991
fonte_url: https://app.notion.com/p/1c3b843c69aa81edb525f07106a65991
titulo_original: Emojize
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Libraries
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
- pset4/emojize/emojize.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Emojize

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### emojize.py

[`pset4/emojize/emojize.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset4/emojize/emojize.py) · `b25f5f557dad`

```python
import emoji

# Function to convert emoticons to emoji using the emoji library
def emojize(emo):
    # Use the emoji.emojize() function to convert emoticons to emoji
    # The 'language' parameter is set to 'alias' to use emoji aliases
    test = emoji.emojize(emo, language='alias')
    return test

# Get user input for an emoticon
emoticon = input("Input: ")

# Call the emojize function and print the result
print(emojize(emoticon))

"""
This code uses the emoji library to convert emoticons to emoji. 
The emojize function takes an emoticon as input, converts it using emoji aliases, and then prints the resulting emoji. 
The user is prompted to input an emoticon, and the script displays the corresponding emoji.
"""
```

^gh-3f7824265c37b0

### Material anterior da nota
<!-- fim-gds-git:fontes -->

Because emoji aren’t quite as easy to type as text, at least on <br />laptops and desktops, some programs support “codes,” whereby you can <br />type, for instance,

```txt
:thumbs_up:
```

, which will be automatically converted to

![](https://twemoji.maxcdn.com/v/14.0.2/72x72/1f44d.png)

. Some programs additionally support aliases, whereby you can more succinctly type, for instance,

```txt
:thumbsup:
```

, which will also be automatically converted to

![](https://twemoji.maxcdn.com/v/14.0.2/72x72/1f44d.png)

.

See [carpedm20.github.io/emoji/all.html?enableList=enable\_list\_alias](https://carpedm20.github.io/emoji/all.html?enableList=enable_list_alias) for a list of codes with aliases.

In a file called <code>emojize.py</code>, implement a program that prompts the user for a <code>str</code> in English and then outputs the “emojized” version of that <code>str</code>, converting any codes (or aliases) therein to their corresponding emoji.

Hints

<ul>
<li>
Note that the <code>emoji</code> module comes with two functions, per [pypi.org/project/emoji](https://pypi.org/project/emoji/), one of which is <code>emojize</code>, which takes an optional, named parameter called <code>language</code>. You can install it with: 

<code>pip install emoji</code>
</li>
</ul>

Solved code below:

```py
import emoji

def emojize(emo):
    test = emoji.emojize(emo, language='alias')
    return test

emoticon = input("Input: ")

print(emojize(emoticon))
```

Explanation:

Let's break down the code step by step:

1. <code>import emoji</code>: This line imports the <code>emoji</code> library, which enables working with emojis in Python. This library allows you to convert emoji aliases and Unicode codes to actual emojis and vice versa.
2. <code>def emojize(emo):</code>: This line defines a function named <code>emojize</code> that takes a single argument <code>emo</code>.
3. <code>test = emoji.emojize(emo, language='alias')</code>: Inside the <code>emojize</code> function, it uses the <code>emoji.emojize()</code> function to convert the input <code>emo</code> into its corresponding emoji representation. The <code>language='alias'</code> parameter specifies that it should interpret emoji aliases if any are present in the input.
4. <code>return test</code>: The function returns the result of the conversion, stored in the variable <code>test</code>.
5. <code>emoticon = input("Input: ")</code>: This line prompts the user to enter an emoticon or emoji.
6. <code>print(emojize(emoticon))</code>: It calls the <code>emojize()</code> function with the user-inputted emoticon/emoji and prints the converted emoji.

In summary, this script defines a function <code>emojize</code> that converts emoji aliases or Unicode codes into their corresponding emojis using the <code>emoji</code> library. It then prompts the user for an emoticon, processes it through the <code>emojize()</code> function, and prints the resulting emoji.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-81ed-b525-f07106a65991/6b1fb166-0369-4ce6-9d98-304b2fd353e2?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=emojize.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa8168af3cf976b34f9a62"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa81e0b713f647933f14a7"]
- **Exercise Number** — 1
- **Problem Set** — 4
- **Status** — Done
- **Tags** — ["Libraries"]
- **date:Deadline:is_datetime** — 0
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/4/emojize/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa81edb525f07106a65991)
