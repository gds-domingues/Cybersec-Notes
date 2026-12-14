# Final Project

Tags: Final Project
.py/file: ../../../../../../attachments/3bb4a17c-c79a-4bdc-bf21-f4216be0e923/project.py, ../../../../../../attachments/aac9495f-4bec-469f-af00-b137ca0b0afe/test_project.py, ../../../../../../attachments/ffc7127a-3693-4937-b693-7ee5f371f4a5/README.md
Exercise Number: 1
Problem Set: 9
Status: Done
URL: https://cs50.harvard.edu/python/2022/project/

Once you have solved each of the course’s problem sets, it’s time to implement your final project, a Python program of your very own! The design and implementation of your project is entirely up to you, albeit subject to these requirements:

- Your project must be implemented in Python.
- Your project must have a `main` function and three or more additional functions. At least three of those additional functions must be accompanied by tests that can be executed with `pytest`.
    - Your `main` function must be in a file called `project.py`, which should be in the “root” (i.e., top-level folder) of your project.
    - Your 3 required custom functions other than `main` must also be in `project.py` and defined at the same indentation level as `main` (i.e., not nested under any classes or functions).
    - Your test functions must be in a file called `test_project.py`, which should also be in the “root” of your project. Be sure they have the same name as your custom functions, prepended with `test_` (`test_custom_function`, for example, where `custom_function` is a function you’ve implemented in `project.py`).
    - You are welcome to implement additional classes and functions as you see fit beyond the minimum requirement.
- Implementing your project should entail more time and effort than is required by each of the course’s problem sets.
- Any `pip`installable libraries that your project requires must be listed, one per line, in a file called `requirements.txt` in the root of your project.

[p](http://project.py/)roject.py

```python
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

test_project.py

```python
def test_function_1():
    ...

def test_function_2():
    ...

def test_function_n():
    ...
```

You are welcome, but not required, to collaborate with one or two classmates on your project. ([You might want to collaborate with Live Share](https://code.visualstudio.com/learn/collaboration/live-share)!) But a two- or three-person should entail twice or thrice the time and effort required by a one-person project.

Note that CS50’s staff audits submissions to CS50P including this final project. Students found to be in violation of [**the Academic Honesty policy**](https://cs50.harvard.edu/python/2022/#honesty) will be removed from the course and deemed ineligible for a certificate. Students who have already completed CS50P, if found to be in violation, will have their CS50 Certificate (and edX Certificate, if applicable) revoked.

## Getting Started

Creating an entire project may seem daunting. Here are some questions that you should think about as you start:

- What will your software do? What features will it have? How will it be executed?
- What new skills will you need to acquire? What topics will you need to research?
- If working with one or two classmates, who will do what?
- In the world of software, most everything takes longer to implement than you expect. And so it’s not uncommon to accomplish less in a fixed amount of time than you hope. What might you consider to be a good outcome for your project? A better outcome? The best outcome?

Consider making goal milestones to keep you on track.

## How to Submit

**You must complete all three steps!**

### Step 1 of 3

Create a short video (that’s no more than 3 minutes in length) in which you present your project to the world, as with slides, screenshots, voiceover, and/or live action. Your video should somehow include your project’s title, your name, your city and country, and any other details that you’d like to convey to viewers. See [howtogeek.com/205742/how-to-record-your-windows-mac-linux-android-or-ios-screen](https://www.howtogeek.com/205742/how-to-record-your-windows-mac-linux-android-or-ios-screen/) for tips on how to make a “screencast,” though you’re welcome to use an actual camera. Upload your video to YouTube (or, if blocked in your country, a similar site) and take note of its URL; it’s fine to flag it as “unlisted,” but don’t flag it as “private.”

Submit [this form](https://forms.cs50.io/5e2dd8e8-3c8b-4eb2-b77d-085836253f26)!

### Step 2 of 3

Create a `README.md` text file (named exactly that!) in your `~/project` folder that explains your project. This file should include your Project title, the URL of your video (created in step 1 above) and a description of your project. You may use the below as a template.

    `# YOUR PROJECT TITLE
    #### Video Demo:  <URL HERE>
    #### Description:
    TODO`

If unfamiliar with Markdown syntax, you might find GitHub’s [Basic Writing and Formatting Syntax](https://docs.github.com/en/free-pro-team@latest/github/writing-on-github/basic-writing-and-formatting-syntax) helpful. If you are using the CS50 Codespace and are prompted to “Open in CS50 Lab”, you can simply press `cancel` to open in the Editor. You can also preview your `.md` file by clicking the ‘preview’ icon as explained here: [Markdown Preview in vscode](https://code.visualstudio.com/docs/languages/markdown#_markdown-preview). Standard software project `README`s can often run into the thousands or tens of thousands of words in length; yours need not be that long, but should at least be several hundred words that describe things in detail!

Your `README.md` file should be minimally multiple paragraphs in length, and should explain what your project is, what each of the files you wrote for the project contains and does, and if you debated certain design choices, explaining why you made them. Ensure you allocate sufficient time and energy to writing a `README.md` that documents your project thoroughly. Be proud of it! If it is too short, the system will reject it.

Execute the `submit50` command below from within your `~/project` directory (or from whichever directory contains `README.md` file and your project’s code, which must also be submitted). If your project does not meet all the requirements above, it may be rejected, so be sure you have satisfied all of the bullet points atop this specification and written a thorough `README`:

`submit50 cs50/problems/2022/python/project`

If you encounter issues because your project is too large, try to ZIP all of the contents of that directory (except for `README.md`) and then submit that instead. If still too large, try removing certain configuration files, reducing the size of your submission below 100MB, or try to upload directly [using GitHub’s web interface](https://docs.github.com/en/free-pro-team@latest/github/managing-files-in-a-repository/adding-a-file-to-a-repository) by visiting [github.com/me50/USERNAME](https://github.com/me50/USERNAME) (where `USERNAME` is your own GitHub username) and manually dragging and dropping folders, ensuring that when uploading you are doing so to your `cs50/problems/2022/python/project` branch, otherwise the system will not be able to check it!

### Step 3 of 3

That’s it! Your project should be graded within a few minutes. Be sure to visit your gradebook at [cs50.me/cs50p](https://cs50.me/cs50p) a few minutes after you submit. It’s only by loading your Gradebook that the system can check to see whether you have completed the course, and that is also what triggers the (instant) generation of your free CS50 Certificate and the (within 30 days) generation of the Verified Certificate from edX, if you’ve completed all of the other assignments.

This was CS50P!

Project below:

```python
import sys
import os
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.fernet import Fernet
import base64
import hashlib

PRIVATE_KEY_FILE = "private_key.txt"
ENCRYPTED_FILE = "encrypted_message.txt"

def generate_rsa_key_pair():
    """
    Generate an RSA key pair.

    Returns:
        Tuple of private key bytes and public key bytes
    """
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

def rsa_encrypt(text, public_key_bytes):
    """
    Encrypt text using RSA public key.

    Args:
        text (str): Text to encrypt.
        public_key_bytes (bytes): RSA public key bytes.

    Returns:
        bytes: Encrypted text.
    """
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

def rsa_decrypt(encrypted_text, private_key_bytes):
    """
    Decrypt RSA encrypted text.

    Args:
        encrypted_text (bytes): Encrypted text.
        private_key_bytes (bytes): RSA private key bytes.

    Returns:
        str: Decrypted text.
    """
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

def sha256_encrypt(text):
    """
    Encrypt text using SHA-256 hash.

    Args:
        text (str): Text to encrypt.

    Returns:
        str: Encrypted text (SHA-256 hash).
    """
    sha256 = hashlib.sha256()
    sha256.update(text.encode('utf-8'))
    encrypted_text = sha256.hexdigest()
    return encrypted_text

def caesar_encrypt(text, shift):
    """
    Encrypt text using Caesar cipher.

    Args:
        text (str): Text to encrypt.
        shift (int): Shift value for the cipher.

    Returns:
        str: Encrypted text (Caesar cipher).
    """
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

def caesar_decrypt(encrypted_text, shift):
    """
    Decrypt Caesar cipher encrypted text.

    Args:
        encrypted_text (str): Encrypted text (Caesar cipher).
        shift (int): Shift value for decryption.

    Returns:
        str: Decrypted text.
    """
    # To decrypt, use a negative shift
    return caesar_encrypt(encrypted_text, -shift)

def encrypt_with_private_key(text, private_key):
    """
    Encrypt text using Fernet symmetric encryption.

    Args:
        text (str): Text to encrypt.
        private_key (bytes/str): Fernet private key.

    Returns:
        bytes: Encrypted text.
    """
    # Ensure the private key is properly formatted
    if isinstance(private_key, str):
        private_key = private_key.encode('utf-8')

    # Ensure the private key is 32 bytes long
    if len(private_key) != 32:
        raise ValueError("Fernet key must be 32 bytes.")

    cipher = Fernet(base64.urlsafe_b64encode(private_key))
    encrypted_text = cipher.encrypt(text.encode('utf-8'))
    return encrypted_text

def decrypt_with_private_key(encrypted_text, private_key):
    """
    Decrypt Fernet symmetric encrypted text.

    Args:
        encrypted_text (bytes): Encrypted text.
        private_key (bytes/str): Fernet private key.

    Returns:
        str: Decrypted text.
    """
    # Ensure the private key is properly formatted
    if isinstance(private_key, str):
        private_key = private_key.encode('utf-8')

    # Ensure the private key is 32 bytes long
    if len(private_key) != 32:
        raise ValueError("Fernet key must be 32 bytes.")

    cipher = Fernet(base64.urlsafe_b64encode(private_key))
    decrypted_text = cipher.decrypt(encrypted_text).decode('utf-8')
    return decrypted_text

def decrypt_with_rsa_private_key(encrypted_text, private_key):
    """
    Decrypt RSA encrypted text.

    Args:
        encrypted_text (bytes): Encrypted text.
        private_key (bytes): RSA private key.

    Returns:
        str: Decrypted text.
    """
    # Assuming you have an RSA decryption function in RSA_functions
    decrypted_text = rsa_decrypt(encrypted_text, private_key)
    return decrypted_text

def save_private_key_to_file(private_key):
    """
    Save private key to a file.

    Args:
        private_key (bytes): Private key to be saved.
    """
    with open(PRIVATE_KEY_FILE, "wb") as file:
        file.write(private_key)

def load_private_key_from_file():
    """
    Load private key from a file.

    Returns:
        bytes: Loaded private key.
    """
    try:
        with open(PRIVATE_KEY_FILE, "rb") as file:
            content = file.read()
            print(f"Content of {PRIVATE_KEY_FILE}: {content}")
            return content
    except Exception as e:
        print(f"Error loading private key: {e}")
        raise

def save_encrypted_text_to_file(encrypted_text):
    """
    Save encrypted text to a file.

    Args:
        encrypted_text (bytes): Encrypted text to be saved.
    """
    with open(ENCRYPTED_FILE, "wb") as file:
        file.write(encrypted_text)

def main():
    try:
        print('1 - CAESAR ENCRYPTION\n'
            '2 - CAESAR DECRYPTION\n'
            '3 - SHA ENCRYPTION\n'
            '4 - SHA DECRYPTION\n'
            '5 - AES ENCRYPTION\n'
            '6 - AES DECRYPTION\n'
            '7 - RSA ENCRYPTION\n'
            '8 - RSA DECRYPTION\n')

        encryption_method = input('Enter an encryption method: ')

        if '1' in encryption_method:
            text = input('Enter the Text to Encrypt: ')
            rotation = int(input('Enter the shift value: '))
            encrypted_text = caesar_encrypt(text, rotation)
            print(f"Original Text: {text}")
            print(f"Encrypted Text (CAESAR): {encrypted_text}")

        elif '2' in encryption_method:
            encrypted_text = input('Enter text to decrypt: ')
            rotation = int(input('Enter the shift Value: '))
            decrypted_text = caesar_decrypt(encrypted_text, rotation)
            print(f"Original Text: {encrypted_text}")
            print(f"Decrypted Text (CAESAR): {decrypted_text}")

        elif '3' in encryption_method:
            text_to_encrypt = input('Enter the text to Encrypt')
            encrypted_text_sha256 = sha256_encrypt(text_to_encrypt)
            print(f"Original Text: {text_to_encrypt}")
            print(f"Encrypted Text (SHA-256): {encrypted_text_sha256}")

        elif '4' in encryption_method:
            print("SHA Decryption is not possible as it's a one-way hash function.")

        elif '5' in encryption_method:
            private_key = Fernet.generate_key()
            text_to_encrypt = input('Enter the text to encrypt: ')
            encrypted_text = encrypt_with_private_key(text_to_encrypt, private_key)
            print(f"Private Key (Keep safe): {private_key}")
            print(f"Original Text: {text_to_encrypt}")
            print(f"Encrypted Text: {encrypted_text}")

        elif '6' in encryption_method:
            encrypted_text = input('Enter the text to decrypt: ')
            private_key = input('Enter the private key: ')
            decrypted_text = decrypt_with_private_key(encrypted_text, private_key)
            print(f"Decrypted Text: {decrypted_text}")

        elif '7' in encryption_method:
            private_key, public_key = generate_rsa_key_pair()
            text_to_encrypt = input('Enter the text for encryption: ')
            encrypted_text = rsa_encrypt(text_to_encrypt, public_key)

            print(f"\nPublic Key:\n{public_key}\n")
            print("\nPrivate Key (Safekeeping Required):\n{}".format(private_key.decode('utf-8')))
            print(f"Encrypted Text: {encrypted_text}")

            # Save private key to file
            save_private_key_to_file(private_key)

            # Save encrypted text to file
            save_encrypted_text_to_file(encrypted_text)

        elif '8' in encryption_method:
            # Decryption logic for function 8
            if not os.path.exists(PRIVATE_KEY_FILE):
                print("Private key file not found. Please run option 7 to generate the key.")
                return

            private_key_input = load_private_key_from_file()

            # Instead of input, read from a file
            encrypted_text_file_path = input("Enter the path to the file containing encrypted text: ")
            try:
                with open(encrypted_text_file_path, "rb") as file:
                    encrypted_text_input = file.read()

                decrypted_text = decrypt_with_rsa_private_key(
                    encrypted_text_input,
                    private_key_input
                )

                print(f"Decrypted Text: {decrypted_text}")

            except FileNotFoundError:
                print(f"File not found: {encrypted_text_file_path}")

    except ValueError as ve:
        print(f"ValueError: {ve}")
        sys.exit('Please enter a valid input')
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        sys.exit('Exiting due to an error')

if __name__ == "__main__":
    main()
```

project_test:

```python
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

Explanation:

1. **Import Statements:**
    
    ```python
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
    
    These are import statements bringing in necessary modules and libraries for the code. Key libraries include **`cryptography`** for cryptographic operations and **`Fernet`** for symmetric encryption.
    
2. **Global Variabl**PRIVATE_KEY_FILE = "private_key.txt"
ENCRYPTED_FILE = "encrypted_message.txt"
    
    ```python
    
    ```
    
    These are global variables defining file names for saving the private key and encrypted text.
    
3. **RSA Key Pair Generation:**
    
    ```python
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
    
4. **RSA Encryption:**
    
    ```python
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
    
    This function takes a plaintext **`text`** and a public key in bytes, encrypts the text using RSA-OAEP encryption, and returns the encrypted text.
    
5. **RSA Decryption:**
    
    ```python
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
    
6. **SHA-256 Encryption:**
    
    ```python
    def sha256_encrypt(text):
        sha256 = hashlib.sha256()
        sha256.update(text.encode('utf-8'))
        encrypted_text = sha256.hexdigest()
        return encrypted_text
    ```
    
    This function takes a plaintext **`text`**, computes its SHA-256 hash, and returns the hash as a hexadecimal string.
    
7. **Caesar Cipher Encryption:**
    
    ```python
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
    
    This function performs Caesar cipher encryption on a plaintext **`text`** with a specified **`shift`** value.
    
8. **Caesar Cipher Decryption:**
    
    ```python
    def caesar_decrypt(encrypted_text, shift):
        # To decrypt, use a negative shift
        return caesar_encrypt(encrypted_text, -shift)
    ```
    
    This function decrypts Caesar cipher encrypted text by applying a negative shift.
    
9. **Fernet Symmetric Encryption:**
    
    ```python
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
    
    This function encrypts a plaintext **`text`** using Fernet symmetric encryption with a private key. It returns the encrypted text.
    
10. **Fernet Symmetric Decryption:**
    
    ```python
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

1. **RSA Decryption Wrapper:**
    
    ```python
    def decrypt_with_rsa_private_key(encrypted_text, private_key):
        # Assuming you have an RSA decryption function in RSA_functions
        decrypted_text = rsa_decrypt(encrypted_text, private_key)
        return decrypted_text
    ```
    

This is a wrapper function for decrypting RSA encrypted text, assuming there's an RSA decryption function.

1. **Save Private Key to File:**
    
    ```python
    def save_private_key_to_file(private_key):
        with open(PRIVATE_KEY_FILE, "wb") as file:
            file.write(private_key
    ```
    

This function saves a private key to a file.

1. **Load Private Key from File:**
    
    ```python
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

1. **Save Encrypted Text to File:**
    
    ```python
    def save_encrypted_text_to_file(encrypted_text):
        with open(ENCRYPTED_FILE, "wb") as file:
            file.write(encrypted_text)
    ```
    

This function saves encrypted text to a file.

1. **Main Function:**
    
    ```python
    def main():
        # ... [skipped menu code for brevity]
    
    if __name__ == "__main__":
        main()
    ```
    

The **`main`** function is the entry point of the script, providing an interactive menu for the user to choose encryption or decryption methods. The chosen method is then executed.

This code essentially provides a command-line interface for various encryption and decryption methods, including Caesar cipher, SHA-256 hash, Fernet symmetric encryption, and RSA encryption. It also includes functionality to save and load keys and encrypted text to and from files.

Explanation:

1. **Print Menu:**
    
    ```python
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
    
2. **User Input:**
    
    ```python
    encryption_method = input('Enter an encryption method: ')
    ```
    
    This line takes user input for choosing an encryption or decryption method.
    
3. **Menu Options:**
The code uses a series of **`if`** and **`elif`** statements to check the user's input and execute the corresponding encryption or decryption method based on the chosen option.
4. **Handling Each Option:**
    - **Option 1 (Caesar Encryption):**
        - Takes input text and rotation shift value.
        - Calls **`caesar_encrypt`** function.
        - Prints original and encrypted text.
    - **Option 2 (Caesar Decryption):**
        - Takes input encrypted text and rotation shift value.
        - Calls **`caesar_decrypt`** function.
        - Prints original and decrypted text.
    - **Option 3 (SHA-256 Encryption):**
        - Takes input text.
        - Calls **`sha256_encrypt`** function.
        - Prints original and encrypted text.
    - **Option 4 (SHA-256 Decryption):**
        - Prints that SHA-256 decryption is not possible as it's a one-way hash function.
    - **Option 5 (Fernet AES Encryption):**
        - Generates a Fernet private key.
        - Takes input text.
        - Calls **`encrypt_with_private_key`** function.
        - Prints private key, original, and encrypted text.
    - **Option 6 (Fernet AES Decryption):**
        - Takes input encrypted text and private key.
        - Calls **`decrypt_with_private_key`** function.
        - Prints decrypted text.
    - **Option 7 (RSA Encryption):**
        - Generates RSA key pair.
        - Takes input text.
        - Calls **`rsa_encrypt`** function.
        - Prints public key, private key (to be kept safe), and encrypted text.
        - Saves private key and encrypted text to files.
    - **Option 8 (RSA Decryption):**
        - Checks if the private key file exists.
        - Loads private key.
        - Takes input path to the file containing encrypted text.
        - Reads encrypted text from the file.
        - Calls **`decrypt_with_rsa_private_key`** function.
        - Prints decrypted text.
5. **Exception Handling:**
The **`try`** block handles potential exceptions like **`ValueError`** and other unexpected errors. If an exception occurs, it prints an error message and exits the program.

This menu-driven approach allows the user to interactively choose different encryption and decryption methods based on their preferences.