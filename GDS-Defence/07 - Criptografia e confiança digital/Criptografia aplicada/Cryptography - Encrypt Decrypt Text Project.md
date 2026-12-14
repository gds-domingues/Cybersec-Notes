---
tipo: projeto
notion_id: 1c3b843c69aa81b782d7d3231361a95b
fonte_url: https://app.notion.com/p/1c3b843c69aa81b782d7d3231361a95b
titulo_original: Cryptography - Encrypt/Decrypt Text Project
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
tags_originais:
- Python tool
ultima_edicao_origem: '2025-03-27T17:38:26.282Z'
tags:
- area/criptografia-e-confianca-digital
- tipo/projeto
- github/revisado
- github/codigo
- origem/github
- github/repositorio
- github/em-colecao
- origem/gds-defence
- tema/criptografia
- tecnologia/python
estado_importacao: parcial
cobertura_conteudo: a_revisar
responsavel: gds_area_07
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- A fonte está marcada como rascunho/importação incompleta; confirmar a versão de origem e a cobertura antes de fechar.
github_id: '744177307'
github_repositorio: EncryptDecryptText
github_conta: gds-domingues
github_url: https://github.com/gds-domingues/EncryptDecryptText
github_fork: false
github_visibilidade: publico
github_branch: main
github_commit: e2a45123e8f5e603ad6cbf232cd1aa730c199f0c
github_data_commit: '2024-08-19'
github_consulta: '2026-12-13'
github_licenca: MIT
github_linguagem: Python
github_vinculo: versao_distinta
github_tema: Criptografia
github_recuperado: false
github_colecoes:
- Cybersec-Tools
- Cybersec-Notes
aliases:
- EncryptDecryptText
codigo_github_projeto: EncryptDecryptText
codigo_github_arquivos:
- ED_text.py
- test_ED_text.py
codigo_github_estado: integral
codigo_github_revisao: e2a45123e8f5e603ad6cbf232cd1aa730c199f0c
codigo_github_data: '2026-12-13'
github_codigo: importado
github_verificado_em: '2026-12-13'
github_associacao_revisada: true
---
# Cryptography - Encrypt/Decrypt Text Project

<!-- github-gds -->
## Projeto no GitHub

O projeto reúne exemplos de transformação de texto. A raiz inclui um arquivo de implementação e um de testes. A descrição menciona técnicas com objetivos diferentes, o que torna a escolha de finalidade um bom tema de revisão.

[gds-domingues/EncryptDecryptText](https://github.com/gds-domingues/EncryptDecryptText) · [Documentação da revisão](https://github.com/gds-domingues/EncryptDecryptText/blob/e2a45123e8f5e603ad6cbf232cd1aa730c199f0c/README.md) · [Revisão e2a45123](https://github.com/gds-domingues/EncryptDecryptText/commit/e2a45123e8f5e603ad6cbf232cd1aa730c199f0c)

Ramo **main** · Commit de **19/08/2024** · Linguagem principal **Python** · Licença **MIT**.

**Revisão da associação em 13/12/2026** · O programa e os testes do GitHub coincidem com o projeto final do CS50P. Os dois anexos do Notion e a implementação anterior são versões diferentes. O teste importa o módulo project, nome usado no curso. [[90 - Manutenção/Sincronização GitHub e Obsidian|Ver critérios da comparação]].

Também aparece em [[00 - Início e mapas/Projetos/Ferramentas de Cibersegurança|Cybersec-Tools]] em `Encrypt-Decrypt-Text` e [[00 - Início e mapas/Projetos/Notas da Faculdade de Segurança da Informação|Cybersec-Notes]] em `Projetos/Encrypt-Decrypt-Text`. A comparação entre coleções considera os identificadores dos arquivos de código na data da consulta.

### Prática sugerida

Separe exemplos de confidencialidade e de verificação de integridade. Para cada um, explique o que a saída permite concluir e o que continua em aberto.

**Entrega** · Uma comparação entre finalidade, uso de chave, reversibilidade e limite de cada exemplo. Mantenha explícita a distinção entre resumo e cifra.

### Conexões para estudar

- **Leitura** · [[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/05 - Ativos e ameaças/Módulo II/Symmetric and asymmetric encryption|Symmetric and asymmetric encryption]]
- **Complemento** · [[04 - Programação e automação/Cursos/Python Introdutório/00 - Curso - Python Introdutório|Python Introdutório]]
- **Projetos relacionados** · [[16 - Engenharia de detecção e threat hunting/Projetos/File Integrity Monitor|File_Integrity_Verifier]] · [[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]]

[[00 - Início e mapas/Projetos|Índice de projetos]] · [[00 - Início e mapas/Projetos do GitHub.base|Base do GitHub]] · [[07 - Criptografia e confiança digital/Mapa - Criptografia e confiança digital|Mapa da área]] · [[07 - Criptografia e confiança digital/Criptografia aplicada/Mapa mental - Criptografia aplicada|Mapa da pasta]]
<!-- fim-github-gds -->

<!-- gds-git:fontes -->
## Código do GitHub

### ED_text.py

[`ED_text.py`](https://github.com/gds-domingues/EncryptDecryptText/blob/e2a45123e8f5e603ad6cbf232cd1aa730c199f0c/ED_text.py) · `6dc4b0a2e7fe`

```python
# Import necessary modules for encryption and decryption
import sys
import os
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.fernet import Fernet
import base64
import hashlib

# Constants for file names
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
        # Prompt user for encryption method choice
        print('1 - CAESAR ENCRYPTION\n'
            '2 - CAESAR DECRYPTION\n'
            '3 - SHA ENCRYPTION\n'
            '4 - SHA DECRYPTION\n'
            '5 - AES ENCRYPTION\n'
            '6 - AES DECRYPTION\n'
            '7 - RSA ENCRYPTION\n'
            '8 - RSA DECRYPTION\n')

        encryption_method = input('Enter an encryption method: ')

        # Perform the chosen encryption or decryption method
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
    main()  # Execute the main function if the script is run as the main program

"""
The code imports necessary modules for encryption and decryption, including cryptography and Fernet.
Constants for file names (PRIVATE_KEY_FILE and ENCRYPTED_FILE) are defined.
Functions for various encryption and decryption methods are provided, including RSA, Caesar cipher, SHA-256 hash, and Fernet symmetric encryption.
Functions to save and load private keys and encrypted text to and from files are defined.
The main() function provides a user interface for choosing an encryption or decryption method and executing the corresponding operations.
The script checks for errors during user input and unexpected exceptions, printing informative messages and exiting with an error status if needed.
The script is designed to be executed as the main program, ensuring that the main() function is called when the script is run.
"""
```

^gh-90613a6d7a3f4f

### test_ED_text.py

[`test_ED_text.py`](https://github.com/gds-domingues/EncryptDecryptText/blob/e2a45123e8f5e603ad6cbf232cd1aa730c199f0c/test_ED_text.py) · `e1b7123d187c`

No repositório do curso, o módulo referenciado pelos testes se chama `project.py`.

```python
# Import necessary modules for testing and functions from the 'project' module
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

# Define test functions for different encryption and decryption methods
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

# Run the tests using pytest when the script is executed
if __name__ == "__main__":
    pytest.main()

"""
The code imports necessary modules for testing (pytest) and functions from the 'project' module.
Test functions are defined for different encryption and decryption methods, including Caesar cipher, SHA-256 hash, Fernet symmetric encryption, and RSA encryption.
The pytest.main() is called to execute the tests when the script is run. Each test function contains assertions to check if the implemented functions produce the expected results.
The script can be extended by adding more test functions as needed for additional functionalities or edge cases.
"""
```

^gh-b5834d987af48d

### Material anterior da nota
<!-- fim-gds-git:fontes -->


Full code below:

```py
# Gabriel Domingues Silva
# gabriel.domingues.silva@usp.br
# github.com/gds-domingues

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

^gds-versao-notion-criptografia

Explanation:

### <b>1. Import Statements:</b>

The script begins by importing necessary modules. <b><code>sys</code></b> and <b><code>os</code></b> are fundamental for system interactions, while the <b><code>cryptography</code></b> library provides tools for RSA encryption and hashing. The use of <b><code>Fernet</code></b> from the <b><code>cryptography.fernet</code></b> module indicates the inclusion of symmetric encryption capabilities. Additionally, <b><code>base64</code></b> is imported for encoding and decoding, and <b><code>hashlib</code></b> is included for working with hash functions.

### <b>2. Constants:</b>

Two constants, <b><code>PRIVATE_KEY_FILE</code></b> and <b><code>ENCRYPTED_FILE</code></b>, define the filenames for storing the private key and encrypted text, respectively. These constants help maintain clarity and consistency in file handling throughout the script.

### <b>3. Functions for Encryption and Decryption:</b>

### <b><code>generate_rsa_key_pair</code></b>:

This function generates an RSA key pair with a specified public exponent and key size. It utilizes the <b><code>cryptography</code></b> library to create a private key, extract the corresponding public key, and serialize both into PEM-encoded bytes.

### <b><code>rsa_encrypt</code></b> and <b><code>rsa_decrypt</code></b>:

These functions handle RSA encryption and decryption. They use the public and private keys to perform the respective operations, employing the Optimal Asymmetric Encryption Padding (OAEP) scheme with SHA-256 as the hash function for added security.

### <b><code>sha256_encrypt</code></b>:

This function takes a text input, encodes it in UTF-8, and computes its SHA-256 hash using the <b><code>hashlib</code></b> library. The result is a hexadecimal digest of the hash, providing a secure representation of the input text.

### <b><code>caesar_encrypt</code></b> and <b><code>caesar_decrypt</code></b>:

These functions implement the Caesar cipher for encryption and decryption. The cipher operates by shifting each alphabetical character by a specified amount. Non-alphabetic characters remain unchanged.

### <b><code>encrypt_with_private_key</code></b> and <b><code>decrypt_with_private_key</code></b>:

These functions use the Fernet symmetric encryption algorithm for text encryption and decryption. The private key serves as the encryption key, and they ensure that the key is 32 bytes long for Fernet compatibility.

### <b><code>decrypt_with_rsa_private_key</code></b>:

This is a wrapper function that calls <b><code>rsa_decrypt</code></b> to decrypt RSA-encrypted text. It abstracts the details of RSA decryption for ease of use.

### <b>4. File Operations:</b>

### <b><code>save_private_key_to_file</code></b> and <b><code>load_private_key_from_file</code></b>:

These functions handle saving the RSA private key to a file and loading it from a file. The private key is stored in PEM format.

### <b><code>save_encrypted_text_to_file</code></b>:

This function saves encrypted text to a file.

### <b>5. Main Function (</b><b><code>main</code></b><b>):</b>

### Menu Presentation:

The <b><code>main</code></b> function begins by presenting a menu to the user, displaying options for different encryption and decryption methods. Users select a method by entering the corresponding number.

### User Input and Handling:

The function prompts the user for various inputs, such as text, shift values, private keys, etc. It includes error handling for potential issues, such as <b><code>ValueError</code></b> or unexpected errors.

### Method Execution:

Based on the user's choice, the script executes the selected encryption or decryption method. It displays the original and encrypted/decrypted text, providing a clear representation of the results.

### RSA Key Handling:

For RSA encryption/decryption, the script generates an RSA key pair, displays the public key, and saves the private key to a file. In the case of RSA decryption, it checks whether the private key file exists before proceeding.

### <b>6. Script Execution:</b>

The script concludes with the standard Python idiom: <b><code>if __name__ == "__main__": main()</code></b>. This ensures that the <b><code>main</code></b> function is executed only when the script is run directly, not when it is imported as a module.

In summary, this script provides a comprehensive set of functions for different encryption and decryption techniques, offering both symmetric (Fernet) and asymmetric (RSA) cryptography. The user interface is designed to be interactive, guiding users through the process and displaying the results of each operation. Error handling and clear separation of concerns contribute to the script's overall reliability and maintainability.

## Propriedades no Notion

- **Tags** — ["Python tool"]

Área: [[Mapa - Criptografia e confiança digital]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa81b782d7d3231361a95b)

## Anexos da exportação GDS Defense

- [[99 - Anexos/GDS Defence/attachments/db2bed4e-5b33-4ffc-bc8b-1c418f1837ed/project.py|project.py]]
- [[99 - Anexos/GDS Defence/attachments/d284d25c-91c0-4147-b092-455678292ae5/test_project.py|test_project.py]]
