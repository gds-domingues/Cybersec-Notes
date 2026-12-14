---
tipo: projeto
notion_id: 1c3b843c69aa8187b915c254586cb90e
fonte_url: https://app.notion.com/p/1c3b843c69aa8187b915c254586cb90e
titulo_original: CS50 Shirtificate
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Objected-Oriented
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
- pset8/shirtificate/shirtificate.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# CS50 Shirtificate

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### shirtificate.py

[`pset8/shirtificate/shirtificate.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset8/shirtificate/shirtificate.py) · `27d762458bdc`

```python
# Import the CS50Shirtificate class from the 'fpdf' module for creating PDF documents
from fpdf import FPDF

class CS50Shirtificate(FPDF):
    def header(self):
        # Add a header to every page
        self.set_font("Arial", "B", 12)
        self.cell(0, 10, "CS50 Shirtificate", 0, 1, 'C')

    def create_shirtificate(self, name):
        # Method to create a CS50 shirtificate with the given name

        # Set page settings
        self.add_page("P", "A4")
        self.set_auto_page_break(auto=True, margin=15)
        self.set_font("Arial", size=12)

        # Add shirt image
        self.image("shirtificate.png", x=50, y=50, w=110)

        # Add user's name on top of the shirt in white text
        self.set_text_color(255, 255, 255)
        self.set_font("Arial", size=20)
        self.cell(0, 10, name, 0, 1, 'C')

        # Reset text color
        self.set_text_color(0, 0, 0)

    def save_pdf(self, filename):
        # Method to save the PDF to the specified filename
        self.output(filename)

def main():
    # Main function to execute the program

    # Get user's name
    user_name = input("Enter your name: ")

    # Create CS50Shirtificate instance
    pdf = CS50Shirtificate()

    # Create the shirtificate with the user's name
    pdf.create_shirtificate(user_name)

    # Save the PDF to shirtificate.pdf
    pdf.save_pdf("shirtificate.pdf")

if __name__ == "__main__":
    main()  # Execute the main function if the script is run as the main program

"""
The code imports the CS50Shirtificate class from the 'fpdf' module, which extends the FPDF class for creating PDF documents.
The CS50Shirtificate class contains three methods:
header(self): Adds a header to every page of the PDF with the title "CS50 Shirtificate."
create_shirtificate(self, name): Creates a shirtificate page with the user's name, adding an image of a shirt and placing the name on top of it.
save_pdf(self, filename): Saves the generated PDF to the specified filename.
The main() function prompts the user to enter their name, creates an instance of the CS50Shirtificate class, generates a shirtificate with the entered name, and saves the PDF as "shirtificate.pdf" using the save_pdf method.
The __name__ == "__main__" block ensures that the main() function is executed when the script is run as the main program.
"""
```

^gh-ddc62cc605a9b6

### Material anterior da nota
<!-- fim-gds-git:fontes -->

Suppose that you’d like to implement a CS50 “shirtificate,” a PDF with an image of an [I took CS50](https://cs50.harvardshop.com/collections/print/products/i-took-cs50-unisex-t-shirt) t-shirt, [shirtificate.png](https://cs50.harvard.edu/python/2022/psets/8/shirtificate/shirtificate.png), customized with a user’s own name.

In a file called <code>shirtificate.py</code>, implement a program that prompts the user for their name and outputs, using [fpdf2](https://pypi.org/project/fpdf2/), a CS50 shirtificate in a file called <code>shirtificate.pdf</code> similar to [this one for John Harvard](https://cs50.harvard.edu/python/2022/psets/8/shirtificate/jharvard.pdf), with these specifications:

- The [orientation](https://py-pdf.github.io/fpdf2/PageFormatAndOrientation.html) of the PDF should be Portrait.
- The [format](https://py-pdf.github.io/fpdf2/PageFormatAndOrientation.html) of the PDF should be A4, which is 210mm wide by 297mm tall.
- The top of the PDF should say “CS50 Shirtificate” as [text](https://py-pdf.github.io/fpdf2/Text.html), centered horizontally.
- The shirt’s [image](https://py-pdf.github.io/fpdf2/Images.html) should be centered horizontally.
- The user’s name should be on top of the shirt, in white [text](https://py-pdf.github.io/fpdf2/TextStyling.html).

All other details we leave to you. You’re even welcome to add borders, colors, and [lines](https://py-pdf.github.io/fpdf2/Shapes.html#lines). Your shirtificate needn’t match John Harvard’s precisely. And no need to wrap long names across multiple lines.

Before writing any code, do read through fpdf2’s [tutorial](https://py-pdf.github.io/fpdf2/Tutorial.html) to learn how to use it. Then skim fpdf2’s [API](https://py-pdf.github.io/fpdf2/fpdf/) (application programming interface) to see all of its functions and parameters therefor.

No need to submit any PDFs with your code. But, if you would like, you’re welcome (but not expected) to share a shirtificate with your name on it in any of [CS50’s communities](https://cs50.harvard.edu/python/communities)!

- Note that fpdf2 comes with a <code>class</code> called <code>FPDF</code>, which has quite a few methods, per [py-pdf.github.io/fpdf2/fpdf/#fpdf.FPDF](https://py-pdf.github.io/fpdf2/fpdf/#fpdf.FPDF). You can install it with:
  

  <code>pip install fpdf2</code>
  

- Note that you can extend <code>FPDF</code> and instantiate your own subclass thereof in order to add a header to every page of a PDF, per [py-pdf.github.io/fpdf2/Tutorial.html#tuto-2-header-footer-page-break-and-image](https://py-pdf.github.io/fpdf2/Tutorial.html#tuto-2-header-footer-page-break-and-image). Or you can add it as text yourself.
- Note that you can disable automatic page breaks, which might otherwise cause your PDF to overflow from one page to two, with <code>set_auto_page_break</code>, per [py-pdf.github.io/fpdf2/Margins.html](https://py-pdf.github.io/fpdf2/Margins.html).
- Note that a [cell](https://py-pdf.github.io/fpdf2/Text.html#cell)’s height can be negative, to move it upward.
- You can open <code>shirtificate.pdf</code>, once outputted, by clicking it in VS Code’s file explorer.

Solved code below:<br />

```javascript
from fpdf import FPDF

class CS50Shirtificate(FPDF):
    def header(self):
        # Add a header to every page
        self.set_font("Arial", "B", 12)
        self.cell(0, 10, "CS50 Shirtificate", 0, 1, 'C')

    def create_shirtificate(self, name):
        # Set page settings
        self.add_page("P", "A4")
        self.set_auto_page_break(auto=True, margin=15)
        self.set_font("Arial", size=12)

        # Add shirt image
        self.image("shirtificate.png", x=50, y=50, w=110)

        # Add user's name on top of the shirt in white text
        self.set_text_color(255, 255, 255)
        self.set_font("Arial", size=20)
        self.cell(0, 10, name, 0, 1, 'C')

        # Reset text color
        self.set_text_color(0, 0, 0)

    def save_pdf(self, filename):
        # Save the PDF to the specified filename
        self.output(filename)

def main():
    # Get user's name
    user_name = input("Enter your name: ")

    # Create CS50Shirtificate instance
    pdf = CS50Shirtificate()

    # Create the shirtificate with the user's name
    pdf.create_shirtificate(user_name)

    # Save the PDF to shirtificate.pdf
    pdf.save_pdf("shirtificate.pdf")

if __name__ == "__main__":
    main()
```

Explanation:

This Python script uses the FPDF (FPDF2) library to create a simple certificate (referred to as a "Shirtificate") and save it as a PDF file. Here's a breakdown of the code:

- <b>Importing Libraries:</b>
  - <b><code>from fpdf import FPDF</code></b>: Imports the FPDF class from the FPDF library.
- <b>Defining the </b><b><code>CS50Shirtificate</code></b><b> Class:</b>
  - Inherits from the FPDF class.
  - Overrides the <b><code>header</code></b> method to add a header to every page with the title "CS50 Shirtificate."
  - Defines a method <b><code>create_shirtificate</code></b> to generate the certificate with a specified name.
  - Defines a method <b><code>save_pdf</code></b> to save the PDF to a specified filename.
- <b>Inside </b><b><code>create_shirtificate</code></b><b> Method:</b>
  - Sets page settings using <b><code>add_page</code></b> and <b><code>set_auto_page_break</code></b>.
  - Adds a shirt image using <b><code>image</code></b>.
  - Sets text color to white and font size to 20 to display the user's name on top of the shirt using <b><code>cell</code></b>.
  - Resets text color to black.
- <b>Inside </b><b><code>save_pdf</code></b><b> Method:</b>
  - Saves the PDF using the <b><code>output</code></b> method with the specified filename.
- <b><code>main</code></b><b> Function:</b>
  - Prompts the user to enter their name.
  - Creates an instance of <b><code>CS50Shirtificate</code></b>.
  - Calls the <b><code>create_shirtificate</code></b> method with the user's name.
  - Saves the PDF as "shirtificate.pdf".
- <b>Execution Check:</b>
  - The <b><code>main</code></b> function is executed only if the script is run directly (<b><code>__name__ == "__main__"</code></b>).

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-8187-b915-c254586cb90e/770e35ce-8e72-423d-8c75-a192ffed0f9a?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=shirtificate.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa817bae23f2cdf2fc12f4"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa81e691e4cf73f4417afa"]
- **Exercise Number** — 3
- **Problem Set** — 8
- **Status** — Done
- **Tags** — ["Objected-Oriented"]
- **date:Deadline:is_datetime** — 0
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/8/shirtificate/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa8187b915c254586cb90e)
