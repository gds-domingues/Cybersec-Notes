---
tipo: projeto
notion_id: 1c3b843c69aa81b4a40fda5956e5cccf
fonte_url: https://app.notion.com/p/1c3b843c69aa81b4a40fda5956e5cccf
titulo_original: Response Validation
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Regular Expressions
ultima_edicao_origem: '2025-03-27T17:39:22.979Z'
tags:
- area/seguranca-de-aplicacoes-e-produtos
- tipo/projeto
- origem/github
- github/codigo
- origem/gds-defence
- tecnologia/python
estado_importacao: parcial
cobertura_conteudo: a_revisar
responsavel: gds_area_08
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- A fonte está marcada como rascunho/importação incompleta; confirmar a versão de origem e a cobertura antes de fechar.
codigo_github_projeto: CS50P-Solutions
codigo_github_arquivos:
- pset7/response/response.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Response Validation

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### response.py

[`pset7/response/response.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset7/response/response.py) · `b835ac85e479`

```python
import validators

def main():
    # Get user input and print the result of the email validation
    print(validate(input("Enter your email: ").strip()))

def validate(address):
    # Use the validators.email function to check if the address is valid
    return "Valid" if validators.email(address) else "Invalid"

if __name__ == "__main__":
    main()

"""
The script utilizes the validators library to validate email addresses, prompting the user to input an email and then determining its validity. 
The validate function checks if the entered string adheres to the standard email format using the validators.email function. 
The result, either "Valid" or "Invalid," is then displayed to the user. This approach offers a simple and effective means of basic email validation in Python.
"""
```

^gh-c44ed6fcbfaf94

### Material anterior da nota
<!-- fim-gds-git:fontes -->

When creating a [Google Form](https://www.google.com/forms/about/) that prompts users for a short answer (or paragraph), it’s possible to enable [response validation](https://support.google.com/docs/answer/3378864) and require that the user’s input match a [regular expression](https://support.google.com/a/answer/1371415). For instance, you could require that a user input an email address with a regex like [this one](https://html.spec.whatwg.org/multipage/input.html#valid-e-mail-address):

```py
^[a-zA-Z0-9.!#$%&'*+\/=?^_`{|}~-]+@[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*$
```

Or you could more easily use Google’s built-in support for validating an email address, per the screenshot below, much like you could use a library in your own code:


In a file called <code>response.py</code>, using either [validator-collection](https://pypi.org/project/validator-collection/) or [validators](https://github.com/kvesteri/validators) from PyPI, implement a program that prompts the user for an email address via <code>input</code> and then prints <code>Valid</code> or <code>Invalid</code>, respectively, if the input is a syntatically valid email address. You may not use <code>re</code>. And do not validate whether the email address’s domain name actually exists.

- Note that you can install validator-collection with:
  

  <code>pip install validator-collection</code>
  

  

  Click <b>Homepage</b> to find your way to the library’s documentation.
  

- Note that you can install validators with:
  

  <code>pip install validators</code>
  

  

  Click <b>Homepage</b> to find your way to the library’s documentation.
  

  

  Solved code below:
  

  ```py
  import validators

  def main():
      print(validate(input("Enter your email ").strip()))

  def validate(address: str):
      return "Valid" if validators.email(address) else "Invalid"

  if __name__ == "__main__":
      main()
  ```

  

  Explanation:
  

  

  This Python code uses the <b><code>validators</code></b> library to check if a given email address is valid. Let's break down the code:
  

  ### <b>1. Importing the </b><b><code>validators</code></b><b> Module:</b>

  ```py
  import validators
  ```

  

  This line imports the <b><code>validators</code></b> module, which is an external library providing various validation functions, including email validation.
  

  ### <b>2. </b><b><code>main</code></b><b> Function:</b>

  ```py
  def main():
      print(validate(input("Enter your email ").strip()))
  ```

  

  The <b><code>main</code></b> function is the entry point of the script. It prompts the user to enter an email address, strips any leading or trailing whitespaces, calls the <b><code>validate</code></b> function with the provided email address, and then prints the result.
  

  ### <b>3. </b><b><code>validate</code></b><b> Function:</b>

  ```py
  def validate(address: str):
      return "Valid" if validators.email(address) else "Invalid"
  ```

  

  The <b><code>validate</code></b> function takes an email address as a parameter and uses the <b><code>validators.email</code></b> function to check if the given email address is valid. The <b><code>validators.email</code></b> function returns <b><code>True</code></b> if the email address is valid and <b><code>False</code></b> otherwise. The function then returns a string indicating whether the email is "Valid" or "Invalid."
  

  ### <b>4. Executing the Program:</b>

  ```py
  if __name__ == "__main__":
      main()
  ```

  

  This block checks whether the script is being run as the main module and, if so, executes the <b><code>main</code></b> function.
  

  

  In summary, the script prompts the user to input an email address, validates it using the <b><code>validators.email</code></b> function from the <b><code>validators</code></b> library, and prints whether the email address is valid or invalid. The use of the <b><code>validators</code></b> library simplifies the email validation process by providing a pre-built function for this specific task.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-81b4-a40f-da5956e5cccf/1b186b02-530b-4d55-9f39-3b239f72fd60?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=response.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa817f8936ef6304c436de"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa818db92cc898508032c3"]
- **Exercise Number** — 5
- **Problem Set** — 7
- **Status** — Done
- **Tags** — ["Regular Expressions"]
- **date:Deadline:is_datetime** — 0
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/7/response/

Área: [[Mapa - Segurança de aplicações e produtos]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa81b4a40fda5956e5cccf)

## Anexos da exportação GDS Defense

![[ 99 - Anexos/GDS Defence/attachments/05b70c2b-7078-4e28-8c74-f27da1ffb69c/Untitled.png]]
