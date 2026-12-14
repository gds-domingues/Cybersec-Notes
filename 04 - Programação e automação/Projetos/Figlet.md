---
tipo: projeto
notion_id: 1c3b843c69aa81e0b713f647933f14a7
fonte_url: https://app.notion.com/p/1c3b843c69aa81e0b713f647933f14a7
titulo_original: Figlet
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Libraries
ultima_edicao_origem: '2025-03-27T17:39:22.977Z'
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
- pset4/figlet/figlet.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Figlet

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### figlet.py

[`pset4/figlet/figlet.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset4/figlet/figlet.py) · `f91a44b26dea`

```python
import sys
import random
from pyfiglet import Figlet

# Function to get a random font from the available fonts in pyfiglet
def get_random_font():
    figlet = Figlet()
    fonts = figlet.getFonts()
    return random.choice(fonts)

# Main function to handle command-line arguments and generate Figlet text
def main():
    # Check the number of command-line arguments
    if len(sys.argv) == 1:
        # If no arguments provided, get a random font
        font_name = get_random_font()
    elif len(sys.argv) == 3 and (sys.argv[1] == '-f' or sys.argv[1] == '--font'):
        # If two arguments provided with '-f' or '--font' flag, set the font to the specified value
        font_name = sys.argv[2]
    else:
        # If incorrect number or format of arguments, print usage message and exit
        sys.exit("Usage: python figlet.py [-f FONT_NAME]")

    # Create a Figlet object with the specified font
    figlet = Figlet(font=font_name)
    
    # Get user input for text to be transformed into Figlet art
    text = input("Enter text: ")
    
    # Generate Figlet art for the input text
    output = figlet.renderText(text)
    
    # Print the generated Figlet art
    print(output)

# Entry point to the script
if __name__ == "__main__":
    main()

"""
This script uses the pyfiglet library to generate Figlet text. 
The user can optionally specify a font using the -f or --font flag in the command line, 
or a random font will be chosen if no arguments are provided. 
The generated Figlet art is then printed.
"""
```

^gh-cae6d5b24861c0

### Material anterior da nota
<!-- fim-gds-git:fontes -->

[FIGlet](https://en.wikipedia.org/wiki/FIGlet), named after [Frank, Ian, and Glen’s letters](http://www.figlet.org/faq.html), is a program from the early 1990s for making large letters out of ordinary text, a form of [ASCII art](https://en.wikipedia.org/wiki/ASCII_art):

<code>_ _ _          _   _     _
| (_) | _____  | |_| |__ (_)___
| | | |/ / _ \ | __| '_ \| / __|
| | |   <  __/ | |_| | | | \__ \
|_|_|_|\_\___|  \__|_| |_|_|___/</code>

Among the fonts supported by FIGlet are those at [figlet.org/examples.html](http://www.figlet.org/examples.html).

FIGlet has since been ported to Python as a module called [pyfiglet](https://pypi.org/project/pyfiglet/0.7/).

In a file called <code>figlet.py</code>, implement a program that:

- Expects zero or two command-line arguments:
  - Zero if the user would like to output text in a random font.
  - Two if the user would like to output text in a specific font, in which case the first of the two should be <code>f</code> or <code>-font</code>, and the second of the two should be the name of the font.
- Prompts the user for a <code>str</code> of text.
- Outputs that text in the desired font.

If the user provides two command-line arguments and the first is not <code>-f</code> or <code>--font</code> or the second is not the name of a font, the program should exit via <code>sys.exit</code> with an error message.

Hints

<ul>
<li>
You can install <code>pyfiglet</code> with: 

<code>pip install pyfiglet</code>
</li>
<li>
The documentation for pyfiglet isn’t very clear, but you can use the module as follows:    

<code>from pyfiglet import Figlet

figlet = Figlet()</code>

You can then get a <code>list</code> of available fonts with code like this:

<code>figlet.getFonts()</code>

You can set the font with code like this, wherein <code>f</code> is the font’s name as a <code>str</code>:

<code>figlet.setFont(font=f)</code>

And you can output text in that font with code like this, wherein <code>s</code> is that text as a <code>str</code>:

<code>print(figlet.renderText(s))</code>
</li>
<li>
Note that the <code>random</code> module comes with quite a few functions, per [docs.python.org/3/library/random.html](https://docs.python.org/3/library/random.html).
</li>
</ul>

Solved code below:<br />

```py
import sys
import random
from pyfiglet import Figlet

def get_random_font():
    figlet = Figlet()
    fonts = figlet.getFonts()
    return random.choice(fonts)

def main():
    if len(sys.argv) == 1:
        font_name = get_random_font()
    elif len(sys.argv) == 3 and (sys.argv[1] == '-f' or sys.argv[1] == '--font'):
        font_name = sys.argv[2]
    else:
        sys.exit("Usage: python figlet.py [-f FONT_NAME]")

    figlet = Figlet(font=font_name)
    text = input("Enter text: ")
    output = figlet.renderText(text)
    print(output)

if __name__ == "__main__":
    main()
```

Explanation<b>:</b>

Import

```py
import sys
import random
from pyfiglet import Figlet
```

- <code>sys</code>: Module providing access to some variables used or maintained by the interpreter and interaction with the system environment.
- <code>random</code>: Used for generating random numbers and selecting a random font in the code.
- <code>Figlet</code> from <code>pyfiglet</code>: The class used to create instances of Figlet objects, which handle text rendering in different font styles.

Function ‘get\_random\_font’:

```py
def get_random_font():
    figlet = Figlet()
    fonts = figlet.getFonts()
    return random.choice(fonts)
```

<code>get_random_font()</code> is a function that creates a Figlet instance, gets the list of available fonts using <code>figlet.getFonts()</code>, and returns a randomly selected font from that list using<code>random.choice(fonts)</code>.

Main:

```py
def main():
    if len(sys.argv) == 1:
        font_name = get_random_font()
    elif len(sys.argv) == 3 and (sys.argv[1] == '-f' or sys.argv[1] == '--font'):
        font_name = sys.argv[2]
    else:
        sys.exit("Usage: python figlet.py [-f FONT_NAME]")

    figlet = Figlet(font=font_name)
    text = input("Enter text: ")
    output = figlet.renderText(text)
    print(output)
```

1. <code>main()</code> is the main function that controls the program flow.It checks the command-line arguments (<code>sys.argv</code>):If no arguments are passed (<code>len(sys.argv) == 1</code>), it calls <code>get_random_font()</code> to get a random font.If two arguments are passed and the first one is <code>f</code> or <code>-font</code> (<code>len(sys.argv) == 3</code> and <code>(sys.argv[1] == '-f' or sys.argv[1] == '--font')</code>), it assigns the second argument as the font name.Otherwise, it exits the program with an error message indicating the correct usage if the arguments don't match the expected pattern.It creates a <code>Figlet</code> object with the chosen font (either random or specified).Prompts the user to enter text.Uses <code>figlet.renderText(text)</code> to render the entered text in the specified font.Prints the rendered text.

This program essentially allows the user to either specify a font through command-line arguments or, if none are provided, it selects a random font to render the text entered by the user using the <code>pyfiglet</code> library.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-81e0-b713-f647933f14a7/a90b8e40-1ad1-47f1-84f9-12db9cf15390?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=figlet.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa81edb525f07106a65991"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa816db445f3daaa1ab98c"]
- **Exercise Number** — 2
- **Problem Set** — 4
- **Status** — Done
- **Tags** — ["Libraries"]
- **date:Deadline:is_datetime** — 0
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/4/figlet/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa81e0b713f647933f14a7)
