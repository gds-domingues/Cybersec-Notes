---
tipo: projeto
notion_id: 1c3b843c69aa8113bd36ef23edc4ff07
fonte_url: https://app.notion.com/p/1c3b843c69aa8113bd36ef23edc4ff07
titulo_original: CS50 P-Shirt
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- File I/O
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
- pset6/shirt/shirt.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# CS50 P-Shirt

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### shirt.py

[`pset6/shirt/shirt.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset6/shirt/shirt.py) · `41222a6f99f7`

```python
from PIL import Image, ImageOps
import sys, os

def main():
    # Check the number and validity of command-line arguments
    arguments_check()
    
    # Check file extensions
    extention_check()
    
    # Resize and compose images
    shirt_resize()

def arguments_check():
    # Check the number and validity of command-line arguments
    if len(sys.argv) != 3:
        sys.exit('Usage: python script.py input_image.jpg output_image.jpg shirt.png')
    elif not os.path.isfile(sys.argv[1]):
        sys.exit("Invalid input image path")

def shirt_resize():
    try:
        # Open the shirt and input images
        shirt = Image.open('shirt.png')
        image = Image.open(sys.argv[1])

        # Resize the input image to match the shirt size
        image = ImageOps.fit(image, shirt.size)

        # Paste the shirt onto the input image
        image.paste(shirt, (0, 0), shirt)

        # Save the composed image
        image.save(sys.argv[2])

    except FileNotFoundError:
        sys.exit('File not found')

def extention_check():
    # Check file extensions
    input_extension = os.path.splitext(sys.argv[1])[1]
    output_extension = os.path.splitext(sys.argv[2])[1]

    if input_extension != output_extension:
        sys.exit('Files must have the same extension')
        
if __name__ == "__main__":
    main()

"""
This script ensures that the correct number of command-line arguments is provided, 
checks the validity of the file paths, verifies that the input and output files have the same extension, 
and then resizes and composes the images.
"""
```

^gh-06b58da6a279b2

### Material anterior da nota
<!-- fim-gds-git:fontes -->

After finishing CS50 itself, students on campus at Harvard traditionally receive their very own [I took CS50](https://cs50.harvardshop.com/collections/print/products/i-took-cs50-unisex-t-shirt) t-shirt. No need to buy one online, but like to try one on virtually?

In a file called <code>shirt.py</code>, implement a program that expects exactly two command-line arguments:

- in <code>sys.argv[1]</code>, the name (or path) of a JPEG or PNG to read (i.e., open) as input
- in <code>sys.argv[2]</code>, the name (or path) of a JPEG or PNG to write (i.e., save) as output

The program should then overlay [shirt.png](https://cs50.harvard.edu/python/2022/psets/6/shirt/shirt.png) (which has a transparent background) on the input after resizing and cropping the input to be the same size, saving the result as its output.

Open the input with <code>Image.open</code>, per [pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.open](https://pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.open), resize and crop the input with <code>ImageOps.fit</code>, per [pillow.readthedocs.io/en/stable/reference/ImageOps.html#PIL.ImageOps.fit](https://pillow.readthedocs.io/en/stable/reference/ImageOps.html#PIL.ImageOps.fit), using default values for <code>method</code>, <code>bleed</code>, and <code>centering</code>, overlay the shirt with <code>Image.paste</code>, per [pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.Image.paste](https://pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.Image.paste), and save the result with <code>Image.save</code>, per [pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.Image.save](https://pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.Image.save).

The program should instead exit via <code>sys.exit</code>:

- if the user does not specify exactly two command-line arguments,
- if the input’s and output’s names do not end in <code>.jpg</code>, <code>.jpeg</code>, or <code>.png</code>, case-insensitively,
- if the input’s name does not have the same extension as the output’s name, or
- if the specified input does not exist.

Assume that the input will be a photo of someone posing in just the right way, like [these demos](https://cs50.harvard.edu/python/2022/psets/6/shirt/#demos), so that, when they’re resized and cropped, the shirt appears to fit perfectly.

If you’d like to run your program on a photo of yourself, first drag the photo over to VS Code’s file explorer, into the same folder as <code>shirt.py</code>. No need to submit any photos with your code. But, if you would like, you’re welcome (but not expected) to share a photo of yourself wearing your virtual shirt in any of [CS50’s communities](https://cs50.harvard.edu/python/communities)!

- Note that you can determine a file’s extension with <code>os.path.splitext</code>, per [docs.python.org/3/library/os.path.html#os.path.splitext](https://docs.python.org/3/library/os.path.html#os.path.splitext).
- Note that <code>open</code> can <code>raise</code> a <code>FileNotFoundError</code>, per [docs.python.org/3/library/exceptions.html#FileNotFoundError](https://docs.python.org/3/library/exceptions.html#FileNotFoundError).
- Note that the <code>Pillow</code> package comes with quite a few classes and methods, per [pypi.org/project/Pillow](https://pypi.org/project/Pillow/). You might find its [handbook](https://pillow.readthedocs.io/en/stable/handbook/) and [reference](https://pillow.readthedocs.io/en/stable/reference/) helpful to skim. You can install the package with:
- You can open an image (e.g., <code>shirt.png</code>) with code like:

```py
shirt = Image.open("shirt.png")
```

You can get the width and height, respectively, of that image as a <code>tuple</code> with code like:

```py
size = shirt.size
```

And you can overlay that image on top of another (e.g., <code>photo</code>) with code like

```py
photo.paste(shirt, shirt)
```

wherein the first <code>shirt</code> represents the image to overlay and the second <code>shirt</code> represents a “mask” indicating which pixels in <code>photo</code> to update.

- Note that you can open an image (e.g., <code>shirt.png</code>) in VS Code by running

```py
code shirt.png
```

or by double-clicking its icon in VS Code’s file explorer.

Solved code below:

```py
def main():
    arguments_check()
    extention_check()
    shirt_resize()

def arguments_check():
    if len(sys.argv) > 3:
        sys.exit('Too many arguments')
    elif len(sys.argv) < 3:
        sys.exit('Too few arguments')
    elif not os.path.isfile(sys.argv[1]):
        sys.exit("Invalid Path")

def shirt_resize():
    try:
        shirt = Image.open('shirt.png')
        image = Image.open(sys.argv[1])

        image = ImageOps.fit(image, shirt.size)
        image.paste(shirt,shirt)

        image.save(sys.argv[2])

    except FileNotFoundError:
        sys.exit('File not found')

def extention_check():
    a, b = os.path.splitext(sys.argv[1])
    c, d = os.path.splitext(sys.argv[2])
    if b != d:
        sys.exit('Files must have same extention')
        
if __name__ == "__main__":
    main()
```

Explanation:

This Python script performs certain checks and manipulations related to image files. Let's break down the code:

1. <b><code>main()</code></b> function: This is the main entry point for the script. It calls three functions - <b><code>arguments_check()</code></b>, <b><code>extention_check()</code></b>, and <b><code>shirt_resize()</code></b> - in a sequence.
2. <b><code>arguments_check()</code></b> function: This function checks the command line arguments passed to the script using <b><code>sys.argv</code></b>. It exits the script with an error message in case of the following conditions:
   - If there are more than 3 arguments, it exits with a message indicating too many arguments.
   - If there are fewer than 3 arguments, it exits with a message indicating too few arguments.
   - If the first argument (assumed to be a file path) does not correspond to an existing file, it exits with a message indicating an invalid path.
3. <b><code>shirt_resize()</code></b> function: This function attempts to open two image files - 'shirt.png' and the first command line argument (assumed to be an image file). It then resizes the second image to the size of the 'shirt.png' image using <b><code>ImageOps.fit</code></b>. After that, it pastes the 'shirt.png' image onto the resized image. Finally, it saves the resulting image to the path specified in the second command line argument.
4. <b><code>extention_check()</code></b> function: This function checks whether the file extensions of the first and second command line arguments match. If they do not match, it exits with a message indicating that the files must have the same extension.
5. <b><code>if __name__ == "__main__":</code></b> block: This block ensures that the <b><code>main()</code></b> function is only called when the script is run directly (not imported as a module). This is a common Python idiom to separate the script's code from code that may be used if the script is imported as a module.

In summary, the script is designed to take two command line arguments (file paths), resize the first image to the size of a 'shirt.png' image, paste the 'shirt.png' image onto the resized image, and save the resulting image to a specified path. It performs checks to ensure the correct number of arguments, valid file paths, and matching file extensions. If any of these conditions are not met, the script exits with an appropriate error message.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-8113-bd36-ef23edc4ff07/8269e022-e7f1-4503-9d9f-8faabad1477e?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=shirt.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa812783a5dd2484ed856f"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa8108a940e606aa51ecdc"]
- **Exercise Number** — 4
- **Problem Set** — 6
- **Status** — Done
- **Tags** — ["File I/O"]
- **date:Deadline:is_datetime** — 0
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/6/shirt/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa8113bd36ef23edc4ff07)
