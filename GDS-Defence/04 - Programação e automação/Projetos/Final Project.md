---
tipo: projeto
notion_id: 1c3b843c69aa81e691e4cf73f4417afa
fonte_url: https://app.notion.com/p/1c3b843c69aa81e691e4cf73f4417afa
titulo_original: Final Project
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Final Project
ultima_edicao_origem: '2025-03-27T17:39:22.972Z'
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
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
codigo_github_projeto: CS50P-Solutions
codigo_github_arquivos:
- pset9/project/project.py
- pset9/project/test_project.py
codigo_github_estado: incorporacao
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Final Project

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### project.py

[`pset9/project/project.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset9/project/project.py) · `6dc4b0a2e7fe`

Mesma revisão de conteúdo em [[07 - Criptografia e confiança digital/Criptografia aplicada/Cryptography - Encrypt Decrypt Text Project|EncryptDecryptText]]. A fonte compartilhada aparece abaixo.

![[07 - Criptografia e confiança digital/Criptografia aplicada/Cryptography - Encrypt Decrypt Text Project#^gh-90613a6d7a3f4f]]

### test_project.py

[`pset9/project/test_project.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset9/project/test_project.py) · `e1b7123d187c`

Mesma revisão de conteúdo em [[07 - Criptografia e confiança digital/Criptografia aplicada/Cryptography - Encrypt Decrypt Text Project|EncryptDecryptText]]. A fonte compartilhada aparece abaixo.

![[07 - Criptografia e confiança digital/Criptografia aplicada/Cryptography - Encrypt Decrypt Text Project#^gh-b5834d987af48d]]

### Material anterior da nota
<!-- fim-gds-git:fontes -->

Once you have solved each of the course’s problem sets, it’s time to implement your final project, a Python program of your very own! The design and implementation of your project is entirely up to you, albeit subject to these requirements:

- Your project must be implemented in Python.
- Your project must have a <code>main</code> function and three or more additional functions. At least three of those additional functions must be accompanied by tests that can be executed with <code>pytest</code>.
  - Your <code>main</code> function must be in a file called <code>project.py</code>, which should be in the “root” (i.e., top-level folder) of your project.
  - Your 3 required custom functions other than <code>main</code> must also be in <code>project.py</code> and defined at the same indentation level as <code>main</code> (i.e., not nested under any classes or functions).
  - Your test functions must be in a file called <code>test_project.py</code>, which should also be in the “root” of your project. Be sure they have the same name as your custom functions, prepended with <code>test_</code> (<code>test_custom_function</code>, for example, where <code>custom_function</code> is a function you’ve implemented in <code>project.py</code>).
  - You are welcome to implement additional classes and functions as you see fit beyond the minimum requirement.
- Implementing your project should entail more time and effort than is required by each of the course’s problem sets.
- Any <code>pip</code>installable libraries that your project requires must be listed, one per line, in a file called <code>requirements.txt</code> in the root of your project.

[p](http://project.py/)roject.py

```py
def main():
    ...

def function_1():
    ...

def function_2():
    ...

def function_n():
    ...

if __name__ == "__main__":
    main()
```

test\_project.py

```py
def test_function_1():
    ...

def test_function_2():
    ...

def test_function_n():
    ...
```

You are welcome, but not required, to collaborate with one or two classmates on your project. ([You might want to collaborate with Live Share](https://code.visualstudio.com/learn/collaboration/live-share)!) But a two- or three-person should entail twice or thrice the time and effort required by a one-person project.

Note that CS50’s staff audits submissions to CS50P including this final project. Students found to be in violation of [<b>the Academic Honesty policy</b>](https://cs50.harvard.edu/python/2022/#honesty) will be removed from the course and deemed ineligible for a certificate. Students who have already completed CS50P, if found to be in violation, will have their CS50 Certificate (and edX Certificate, if applicable) revoked.

## Getting Started

Creating an entire project may seem daunting. Here are some questions that you should think about as you start:

- What will your software do? What features will it have? How will it be executed?
- What new skills will you need to acquire? What topics will you need to research?
- If working with one or two classmates, who will do what?
- In the world of software, most everything takes longer to implement than you expect. And so it’s not uncommon to accomplish less in a fixed amount of time than you hope. What might you consider to be a good outcome for your project? A better outcome? The best outcome?

Consider making goal milestones to keep you on track.

## How to Submit

<b>You must complete all three steps!</b>

### Step 1 of 3

Create a short video (that’s no more than 3 minutes in length) in which you present your project to the world, as with slides, screenshots, voiceover, and/or live action. Your video should somehow include your project’s title, your name, your city and country, and any other details that you’d like to convey to viewers. See [howtogeek.com/205742/how-to-record-your-windows-mac-linux-android-or-ios-screen](https://www.howtogeek.com/205742/how-to-record-your-windows-mac-linux-android-or-ios-screen/) for tips on how to make a “screencast,” though you’re welcome to use an actual camera. Upload your video to YouTube (or, if blocked in your country, a similar site) and take note of its URL; it’s fine to flag it as “unlisted,” but don’t flag it as “private.”

Submit [this form](https://forms.cs50.io/5e2dd8e8-3c8b-4eb2-b77d-085836253f26)!

### Step 2 of 3

Create a <code>README.md</code> text file (named exactly that!) in your <code>~/project</code> folder that explains your project. This file should include your Project title, the URL of your video (created in step 1 above) and a description of your project. You may use the below as a template.

<code>    # YOUR PROJECT TITLE
    #### Video Demo:  <URL HERE>
    #### Description:
    TODO</code>

If unfamiliar with Markdown syntax, you might find GitHub’s [Basic Writing and Formatting Syntax](https://docs.github.com/en/free-pro-team@latest/github/writing-on-github/basic-writing-and-formatting-syntax) helpful. If you are using the CS50 Codespace and are prompted to “Open in CS50 Lab”, you can simply press <code>cancel</code> to open in the Editor. You can also preview your <code>.md</code> file by clicking the ‘preview’ icon as explained here: [Markdown Preview in vscode](https://code.visualstudio.com/docs/languages/markdown#_markdown-preview). Standard software project <code>README</code>s can often run into the thousands or tens of thousands of words in length; yours need not be that long, but should at least be several hundred words that describe things in detail!

Your <code>README.md</code> file should be minimally multiple paragraphs in length, and should explain what your project is, what each of the files you wrote for the project contains and does, and if you debated certain design choices, explaining why you made them. Ensure you allocate sufficient time and energy to writing a <code>README.md</code> that documents your project thoroughly. Be proud of it! If it is too short, the system will reject it.

Execute the <code>submit50</code> command below from within your <code>~/project</code> directory (or from whichever directory contains <code>README.md</code> file and your project’s code, which must also be submitted). If your project does not meet all the requirements above, it may be rejected, so be sure you have satisfied all of the bullet points atop this specification and written a thorough <code>README</code>:

<code>submit50 cs50/problems/2022/python/project</code>

If you encounter issues because your project is too large, try to ZIP all of the contents of that directory (except for <code>README.md</code>) and then submit that instead. If still too large, try removing certain configuration files, reducing the size of your submission below 100MB, or try to upload directly [using GitHub’s web interface](https://docs.github.com/en/free-pro-team@latest/github/managing-files-in-a-repository/adding-a-file-to-a-repository) by visiting [github.com/me50/USERNAME](https://github.com/me50/USERNAME) (where <code>USERNAME</code> is your own GitHub username) and manually dragging and dropping folders, ensuring that when uploading you are doing so to your <code>cs50/problems/2022/python/project</code> branch, otherwise the system will not be able to check it!

### Step 3 of 3

That’s it! Your project should be graded within a few minutes. Be sure to visit your gradebook at [cs50.me/cs50p](https://cs50.me/cs50p) a few minutes after you submit. It’s only by loading your Gradebook that the system can check to see whether you have completed the course, and that is also what triggers the (instant) generation of your free CS50 Certificate and the (within 30 days) generation of the Verified Certificate from edX, if you’ve completed all of the other assignments.

This was CS50P!

Project below:<br />

Versão anterior do curso, preservada na nota de criptografia.

![[07 - Criptografia e confiança digital/Criptografia aplicada/Cryptography - Encrypt Decrypt Text Project#^gds-versao-notion-criptografia]]

project\_test:

```py
import os
import pytest
from project import (
    caesar_encrypt,
    caesar_decrypt,
    sha256_encrypt,
    encrypt_with_private_key,
    decrypt_with_private_key,
    generate_rsa_key_pair,
    rsa_encrypt,
    decrypt_with_rsa_private_key,
    save_private_key_to_file,
    load_private_key_from_file,
    save_encrypted_text_to_file,
)

def test_caesar_encrypt_decrypt():
    text = "Hello, World!"
    rotation = 3
    encrypted_text = caesar_encrypt(text, rotation)
    decrypted_text = caesar_decrypt(encrypted_text, rotation)
    assert decrypted_text == text

def test_sha256_encrypt():
    text = "Hello, World!"
    encrypted_text = sha256_encrypt(text)
    # As SHA-256 is a one-way hash, we can't decrypt it, so just check for non-empty string
    assert encrypted_text

def test_encrypt_decrypt_with_private_key():
    private_key = b'01234567890123456789012345678901'  # Replace with your Fernet key
    text = "Hello, World!"
    encrypted_text = encrypt_with_private_key(text, private_key)
    decrypted_text = decrypt_with_private_key(encrypted_text, private_key)
    assert decrypted_text == text

def test_rsa_encrypt_decrypt():
    text = "Hello, World!"
    private_key, public_key = generate_rsa_key_pair()
    encrypted_text = rsa_encrypt(text, public_key)
    decrypted_text = decrypt_with_rsa_private_key(encrypted_text, private_key)
    assert decrypted_text == text

def test_save_load_private_key():
    private_key = b'01234567890123456789012345678901'  # Replace with your Fernet key
    save_private_key_to_file(private_key)
    loaded_private_key = load_private_key_from_file()
    assert loaded_private_key == private_key

def test_save_load_encrypted_text():
    private_key = b'01234567890123456789012345678901'  # Replace with your Fernet key
    text = "Hello, World!"
    encrypted_text = encrypt_with_private_key(text, private_key)
    save_encrypted_text_to_file(encrypted_text)
    with open("encrypted_message.txt", "rb") as file:
        loaded_encrypted_text = file.read()
    assert loaded_encrypted_text == encrypted_text

# Add more tests as needed

if __name__ == "__main__":
    pytest.main()
```

Explanation:<br />

1. <b>Import Statements:</b>
   ```py
   import sys
   import os
   from cryptography.hazmat.primitives import serialization
   from cryptography.hazmat.primitives.asymmetric import rsa
   from cryptography.hazmat.primitives import hashes
   from cryptography.hazmat.primitives.asymmetric import padding
   from cryptography.fernet import Fernet
   import base64
   import hashlib
   ```

   

   These are import statements bringing in necessary modules and libraries for the code. Key libraries include <b><code>cryptography</code></b> for cryptographic operations and <b><code>Fernet</code></b> for symmetric encryption.
   

2. <b>Global Variabl</b>PRIVATE\_KEY\_FILE = "private\_key.txt"<br />ENCRYPTED\_FILE = "encrypted\_message.txt"
   ```py

   ```

   

   These are global variables defining file names for saving the private key and encrypted text.
   

3. <b>RSA Key Pair Generation:</b>
   ```py
   def generate_rsa_key_pair():
       # Generate an RSA key pair
       private_key = rsa.generate_private_key(
           public_exponent=65537,
           key_size=2048,
       )

       # Get the public key
       public_key = private_key.public_key()

       # Serialize the keys
       private_key_bytes = private_key.private_bytes(
           encoding=serialization.Encoding.PEM,
           format=serialization.PrivateFormat.PKCS8,
           encryption_algorithm=serialization.NoEncryption()
       )

       public_key_bytes = public_key.public_bytes(
           encoding=serialization.Encoding.PEM,
           format=serialization.PublicFormat.SubjectPublicKeyInfo
       )

       return private_key_bytes, public_key_bytes
   ```

   

   This function generates an RSA key pair (private and public keys) and returns them as bytes in PEM format.
   

4. <b>RSA Encryption:</b>
   ```py
   def rsa_encrypt(text, public_key_bytes):
       # Load the public key
       public_key = serialization.load_pem_public_key(public_key_bytes)

       # Encrypt the text
       encrypted_text = public_key.encrypt(
           text.encode('utf-8'),
           padding.OAEP(
               mgf=padding.MGF1(algorithm=hashes.SHA256()),
               algorithm=hashes.SHA256(),
               label=None
           )
       )

       return encrypted_text
   ```

   

   This function takes a plaintext <b><code>text</code></b> and a public key in bytes, encrypts the text using RSA-OAEP encryption, and returns the encrypted text.
   

5. <b>RSA Decryption:</b>
   ```py
   def rsa_decrypt(encrypted_text, private_key_bytes):
       # Load the private key
       private_key = serialization.load_pem_private_key(
           private_key_bytes,
           password=None
       )

       # Decrypt the text
       decrypted_text = private_key.decrypt(
           encrypted_text,
           padding.OAEP(
               mgf=padding.MGF1(algorithm=hashes.SHA256()),
               algorithm=hashes.SHA256(),
               label=None
           )
       )

       return decrypted_text.decode('utf-8')
   ```

   

   This function takes encrypted text and a private key in bytes, decrypts the text using RSA-OAEP decryption, and returns the decrypted text as a string.
   

6. <b>SHA-256 Encryption:</b>
   ```py
   def sha256_encrypt(text):
       sha256 = hashlib.sha256()
       sha256.update(text.encode('utf-8'))
       encrypted_text = sha256.hexdigest()
       return encrypted_text
   ```

   

   This function takes a plaintext <b><code>text</code></b>, computes its SHA-256 hash, and returns the hash as a hexadecimal string.
   

7. <b>Caesar Cipher Encryption:</b>
   ```py
   def caesar_encrypt(text, shift):
       encrypted_text = ""

       for char in text:
           if char.isalpha():
               # Shift only alphabetical characters
               if char.islower():
                   encrypted_text += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
               else:
                   encrypted_text += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
           else:
               # Keep non-alphabetic characters unchanged
               encrypted_text += char

       return encrypted_text
   ```

   

   This function performs Caesar cipher encryption on a plaintext <b><code>text</code></b> with a specified <b><code>shift</code></b> value.
   

8. <b>Caesar Cipher Decryption:</b>
   ```py
   def caesar_decrypt(encrypted_text, shift):
       # To decrypt, use a negative shift
       return caesar_encrypt(encrypted_text, -shift)
   ```

   

   This function decrypts Caesar cipher encrypted text by applying a negative shift.
   

9. <b>Fernet Symmetric Encryption:</b>
   ```py
   def encrypt_with_private_key(text, private_key):
       # Ensure the private key is properly formatted
       if isinstance(private_key, str):
           private_key = private_key.encode('utf-8')

       # Ensure the private key is 32 bytes long
       if len(private_key) != 32:
           raise ValueError("Fernet key must be 32 bytes.")

       cipher = Fernet(base64.urlsafe_b64encode(private_key))
       encrypted_text = cipher.encrypt(text.encode('utf-8'))
       return encrypted_text
   ```

   

   This function encrypts a plaintext <b><code>text</code></b> using Fernet symmetric encryption with a private key. It returns the encrypted text.
   

10. <b>Fernet Symmetric Decryption:</b>
    ```py
    def decrypt_with_private_key(encrypted_text, private_key):
        # Ensure the private key is properly formatted
        if isinstance(private_key, str):
            private_key = private_key.encode('utf-8')

        # Ensure the private key is 32 bytes long
        if len(private_key) != 32:
            raise ValueError("Fernet key must be 32 bytes.")

        cipher = Fernet(base64.urlsafe_b64encode(private_key))
        decrypted_text = cipher.decrypt(encrypted_text).decode('utf-8')
        return decrypted_text
    ```

This function decrypts Fernet symmetric encrypted text using a private key and returns the decrypted text.

1. <b>RSA Decryption Wrapper:</b>
   ```py
   def decrypt_with_rsa_private_key(encrypted_text, private_key):
       # Assuming you have an RSA decryption function in RSA_functions
       decrypted_text = rsa_decrypt(encrypted_text, private_key)
       return decrypted_text
   ```

This is a wrapper function for decrypting RSA encrypted text, assuming there's an RSA decryption function.

1. <b>Save Private Key to File:</b>
   ```py
   def save_private_key_to_file(private_key):
       with open(PRIVATE_KEY_FILE, "wb") as file:
           file.write(private_key
   ```

This function saves a private key to a file.

1. <b>Load Private Key from File:</b>
   ```py
   def load_private_key_from_file():
       try:
           with open(PRIVATE_KEY_FILE, "rb") as file:
               content = file.read()
               print(f"Content of {PRIVATE_KEY_FILE}: {content}")
               return content
       except Exception as e:
           print(f"Error loading private key: {e}")
           raise
   ```

This function loads a private key from a file and prints its content.

1. <b>Save Encrypted Text to File:</b>
   ```py
   def save_encrypted_text_to_file(encrypted_text):
       with open(ENCRYPTED_FILE, "wb") as file:
           file.write(encrypted_text)
   ```

This function saves encrypted text to a file.

1. <b>Main Function:</b>
   ```py
   def main():
       # ... [skipped menu code for brevity]

   if __name__ == "__main__":
       main()
   ```

The <b><code>main</code></b> function is the entry point of the script, providing an interactive menu for the user to choose encryption or decryption methods. The chosen method is then executed.

This code essentially provides a command-line interface for various encryption and decryption methods, including Caesar cipher, SHA-256 hash, Fernet symmetric encryption, and RSA encryption. It also includes functionality to save and load keys and encrypted text to and from files.

Explanation:

1. <b>Print Menu:</b>
   ```py
   print('1 - CAESAR ENCRYPTION\n'
       '2 - CAESAR DECRYPTION\n'
       '3 - SHA ENCRYPTION\n'
       '4 - SHA DECRYPTION\n'
       '5 - AES ENCRYPTION\n'
       '6 - AES DECRYPTION\n'
       '7 - RSA ENCRYPTION\n'
       '8 - RSA DECRYPTION\n')
   ```

   

   This prints the menu of available encryption and decryption methods.
   

2. <b>User Input:</b>
   ```py
   encryption_method = input('Enter an encryption method: ')
   ```

   

   This line takes user input for choosing an encryption or decryption method.
   

3. <b>Menu Options:</b><br />The code uses a series of <b><code>if</code></b> and <b><code>elif</code></b> statements to check the user's input and execute the corresponding encryption or decryption method based on the chosen option.
4. <b>Handling Each Option:</b>
   - <b>Option 1 (Caesar Encryption):</b>
     - Takes input text and rotation shift value.
     - Calls <b><code>caesar_encrypt</code></b> function.
     - Prints original and encrypted text.
   - <b>Option 2 (Caesar Decryption):</b>
     - Takes input encrypted text and rotation shift value.
     - Calls <b><code>caesar_decrypt</code></b> function.
     - Prints original and decrypted text.
   - <b>Option 3 (SHA-256 Encryption):</b>
     - Takes input text.
     - Calls <b><code>sha256_encrypt</code></b> function.
     - Prints original and encrypted text.
   - <b>Option 4 (SHA-256 Decryption):</b>
     - Prints that SHA-256 decryption is not possible as it's a one-way hash function.
   - <b>Option 5 (Fernet AES Encryption):</b>
     - Generates a Fernet private key.
     - Takes input text.
     - Calls <b><code>encrypt_with_private_key</code></b> function.
     - Prints private key, original, and encrypted text.
   - <b>Option 6 (Fernet AES Decryption):</b>
     - Takes input encrypted text and private key.
     - Calls <b><code>decrypt_with_private_key</code></b> function.
     - Prints decrypted text.
   - <b>Option 7 (RSA Encryption):</b>
     - Generates RSA key pair.
     - Takes input text.
     - Calls <b><code>rsa_encrypt</code></b> function.
     - Prints public key, private key (to be kept safe), and encrypted text.
     - Saves private key and encrypted text to files.
   - <b>Option 8 (RSA Decryption):</b>
     - Checks if the private key file exists.
     - Loads private key.
     - Takes input path to the file containing encrypted text.
     - Reads encrypted text from the file.
     - Calls <b><code>decrypt_with_rsa_private_key</code></b> function.
     - Prints decrypted text.
5. <b>Exception Handling:</b><br />The <b><code>try</code></b> block handles potential exceptions like <b><code>ValueError</code></b> and other unexpected errors. If an exception occurs, it prints an error message and exits the program.

This menu-driven approach allows the user to interactively choose different encryption and decryption methods based on their preferences.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-81e6-91e4-cf73f4417afa/3bb4a17c-c79a-4bdc-bf21-f4216be0e923?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=project.py", "notion-file-block://1c3b843c-69aa-81e6-91e4-cf73f4417afa/aac9495f-4bec-469f-af00-b137ca0b0afe?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=test_project.py", "notion-file-block://1c3b843c-69aa-81e6-91e4-cf73f4417afa/ffc7127a-3693-4937-b693-7ee5f371f4a5?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=README.md"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa8187b915c254586cb90e"]
- **Exercise Number** — 1
- **Problem Set** — 9
- **Status** — Done
- **Tags** — ["Final Project"]
- **date:Deadline:is_datetime** — 0
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/project/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa81e691e4cf73f4417afa)
