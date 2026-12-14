---
tipo: projeto
notion_id: 1c3b843c69aa81e5a932f63be861159e
fonte_url: https://app.notion.com/p/1c3b843c69aa81e5a932f63be861159e
titulo_original: Password Cracker
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
tags_originais:
- Python tool
ultima_edicao_origem: '2025-03-27T17:38:26.283Z'
tags:
- area/red-team-e-avaliacao-de-seguranca
- tipo/projeto
- github/revisado
- origem/github
- github/repositorio
- tema/autenticacao
- tema/avaliacoes-e-escopo
- github/em-colecao
- origem/gds-defence
- tecnologia/python
estado_importacao: completa
fonte_exportacao: 99 - Anexos/GDS Defence/Conteúdo/Projetos/Projetos/Password Cracker 1c3b843c69aa81e5a932f63be861159e.md
cobertura_conteudo: completa
responsavel: gds_area_14
estado_pendencia: sem_pendencias_identificadas
pendencias: []
github_id: '756358213'
github_repositorio: Password-Cracker
github_conta: gds-domingues
github_url: https://github.com/gds-domingues/Password-Cracker
github_fork: false
github_visibilidade: publico
github_branch: main
github_commit: cd14cab5fd9030e43860d5aba084867bae1814d4
github_data_commit: '2024-08-19'
github_consulta: '2026-12-13'
github_licenca: MIT
github_linguagem: Python
github_vinculo: escopo_parcial
github_tema: Identidade
github_recuperado: false
github_colecoes:
- Cybersec-Tools
- Cybersec-Notes
aliases:
- Password-Cracker
github_codigo: referencia
github_verificado_em: '2026-12-13'
github_associacao_revisada: true
---
# Password Cracker

<!-- github-gds -->
## Projeto no GitHub

Referência de estudo sobre riscos de credenciais. A ligação com a trilha de identidade serve para avaliar políticas de proteção e os limites de uma avaliação autorizada.

[gds-domingues/Password-Cracker](https://github.com/gds-domingues/Password-Cracker) · [Documentação da revisão](https://github.com/gds-domingues/Password-Cracker/blob/cd14cab5fd9030e43860d5aba084867bae1814d4/README.md) · [Revisão cd14cab5](https://github.com/gds-domingues/Password-Cracker/commit/cd14cab5fd9030e43860d5aba084867bae1814d4)

Ramo **main** · Commit de **19/08/2024** · Linguagem principal **Python** · Licença **MIT**.

**Revisão da associação em 13/12/2026** · O título e a finalidade coincidem. Nenhum dos nove blocos tem o mesmo identificador do arquivo completo. O conteúdo de ataque a credenciais ficou fora da importação. [[90 - Manutenção/Sincronização GitHub e Obsidian|Ver critérios da comparação]].

Também aparece em [[00 - Início e mapas/Projetos/Ferramentas de Cibersegurança|Cybersec-Tools]] em `Password-Cracker` e [[00 - Início e mapas/Projetos/Notas da Faculdade de Segurança da Informação|Cybersec-Notes]] em `Projetos/Password-Cracker`. A comparação entre coleções considera os identificadores dos arquivos de código na data da consulta.

### Prática sugerida

Compare políticas fictícias para contas comuns e administrativas. Identifique a cobertura de autenticação adicional, recuperação de conta e revisão de acessos.

**Entrega** · Uma matriz de riscos e controles com uma pergunta de auditoria por tipo de conta.

### Conexões para estudar

- **Leitura** · [[14 - Red Team e avaliação de segurança/Livros/Hacking for Dummies/07 - Senhas|Senhas]]
- **Complemento** · [[16 - Engenharia de detecção e threat hunting/Cursos/Google Cybersecurity/05 - Ativos e ameaças/Módulo II/The rise of SSO and MFA|The rise of SSO and MFA]]
- **Projetos relacionados** · [[27 - Segurança de IA e aprendizado de máquina/Aprendizado de máquina/Machine Learning based Password Strength Classification|Password-Strength]] · [[04 - Programação e automação/Python/Python Password Generator|Password_Generator]]

[[00 - Início e mapas/Projetos|Índice de projetos]] · [[00 - Início e mapas/Projetos do GitHub.base|Base do GitHub]] · [[14 - Red Team e avaliação de segurança/Mapa - Red Team e avaliação de segurança|Mapa da área]] · [[14 - Red Team e avaliação de segurança/Projetos/Mapa mental - Projetos|Mapa da pasta]]
<!-- fim-github-gds -->


Tags: Python tool

Code:

```python
import hashlib
import argparse

def brute_force_attack(hash_value, charset, max_length):
    """
    Perform a brute force attack to crack the password.
    """
    # Initialize password variable
    password = ""
    
    # Iterate through all possible password lengths
    for length in range(1, max_length + 1):
        # Generate all possible combinations of characters with given length
        for combination in itertools.product(charset, repeat=length):
            password_attempt = "".join(combination)
            # Calculate hash of password attempt
            hashed_attempt = hashlib.sha256(password_attempt.encode()).hexdigest()
            # Check if hash matches the target hash
            if hashed_attempt == hash_value:
                return password_attempt
    return None

def dictionary_attack(hash_value, dictionary):
    """
    Perform a dictionary attack to crack the password.
    """
    # Iterate through each word in the dictionary
    for word in dictionary:
        # Calculate hash of dictionary word
        hashed_word = hashlib.sha256(word.encode()).hexdigest()
        # Check if hash matches the target hash
        if hashed_word == hash_value:
            return word
    return None

def crack_password(hash_value, charset, max_length, dictionary):
    """
    Crack the password using various techniques.
    """
    # Try brute force attack
    password = brute_force_attack(hash_value, charset, max_length)
    if password:
        return password
    # Try dictionary attack
    password = dictionary_attack(hash_value, dictionary)
    if password:
        return password
    return None

if __name__ == "__main__":
    # Parse command-line arguments
    parser = argparse.ArgumentParser(description="Password Cracker Tool")
    parser.add_argument("hash_value", help="Hash value of the password to be cracked")
    parser.add_argument("-c", "--charset", default="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789",
                        help="Character set to use for brute force attack (default: alphanumeric)")
    parser.add_argument("-m", "--max-length", type=int, default=8,
                        help="Maximum length of password for brute force attack (default: 8)")
    parser.add_argument("-d", "--dictionary", type=argparse.FileType("r"),
                        help="Path to dictionary file for dictionary attack")
    args = parser.parse_args()

    # Read dictionary words
    dictionary = set()
    if args.dictionary:
        for line in args.dictionary:
            dictionary.add(line.strip())

    # Crack the password
    password = crack_password(args.hash_value, args.charset, args.max_length, dictionary)
    if password:
        print("Password cracked:", password)
    else:
        print("Password not cracked.")

"""
This code provides a basic implementation of a password cracker tool in Python. 
It includes functions for brute force attack, dictionary attack, and a main function to orchestrate the cracking process. 
The tool takes the hash value of the password as input, along with optional parameters such as character set, 
maximum password length, and dictionary file for dictionary attack. 
It then attempts to crack the password using various techniques and prints the cracked password if successful.
"""
```

Explanation:

Let's break down the code into smaller parts and explain each part:

```python
import hashlib
import argparse
```

These lines import the necessary modules: **`hashlib`** for hashing functions and **`argparse`** for parsing command-line arguments.

```python
def brute_force_attack(hash_value, charset, max_length):
    """
    Perform a brute force attack to crack the password.
    """
    # Initialize password variable
    password = ""

    # Iterate through all possible password lengths
    for length in range(1, max_length + 1):
        # Generate all possible combinations of characters with given length
        for combination in itertools.product(charset, repeat=length):
            password_attempt = "".join(combination)
            # Calculate hash of password attempt
            hashed_attempt = hashlib.sha256(password_attempt.encode()).hexdigest()
            # Check if hash matches the target hash
            if hashed_attempt == hash_value:
                return password_attempt
    return None
```

This function **`brute_force_attack`** performs a brute force attack to crack the password. It iterates through all possible password lengths up to a specified maximum length, generates all possible combinations of characters from the given character set, calculates the hash of each combination, and checks if the hash matches the target hash. If a matching hash is found, it returns the corresponding password.

```python
def dictionary_attack(hash_value, dictionary):
    """
    Perform a dictionary attack to crack the password.
    """
    # Iterate through each word in the dictionary
    for word in dictionary:
        # Calculate hash of dictionary word
        hashed_word = hashlib.sha256(word.encode()).hexdigest()
        # Check if hash matches the target hash
        if hashed_word == hash_value:
            return word
    return None
```

This function **`dictionary_attack`** performs a dictionary attack to crack the password. It iterates through each word in the dictionary, calculates the hash of the word, and checks if the hash matches the target hash. If a matching hash is found, it returns the corresponding word.

```python
def crack_password(hash_value, charset, max_length, dictionary):
    """
    Crack the password using various techniques.
    """
    # Try brute force attack
    password = brute_force_attack(hash_value, charset, max_length)
    if password:
        return password
    # Try dictionary attack
    password = dictionary_attack(hash_value, dictionary)
    if password:
        return password
    return None
```

This function **`crack_password`** orchestrates the password cracking process. It tries a brute force attack first and then falls back to a dictionary attack if the brute force attack fails. It returns the cracked password if successful, otherwise, it returns **`None`**.

```python
if __name__ == "__main__":
```

This line checks if the script is being run as the main program.

```python
    # Parse command-line arguments
    parser = argparse.ArgumentParser(description="Password Cracker Tool")
    parser.add_argument("hash_value", help="Hash value of the password to be cracked")
    parser.add_argument("-c", "--charset", default="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789",
                        help="Character set to use for brute force attack (default: alphanumeric)")
    parser.add_argument("-m", "--max-length", type=int, default=8,
                        help="Maximum length of password for brute force attack (default: 8)")
    parser.add_argument("-d", "--dictionary", type=argparse.FileType("r"),
                        help="Path to dictionary file for dictionary attack")
    args = parser.parse_args()
```

These lines set up a command-line argument parser using **`argparse`**. It defines several arguments: **`hash_value`** for the hash value of the password to be cracked (required), **`charset`** for the character set to use in the brute force attack (defaulting to alphanumeric characters), **`max-length`** for the maximum length of passwords to try in the brute force attack (defaulting to 8), and **`dictionary`** for the path to a dictionary file to use in the dictionary attack.

```python
    # Read dictionary words
    dictionary = set()
    if args.dictionary:
        for line in args.dictionary:
            dictionary.add(line.strip())
```

These lines read the words from the specified dictionary file (if provided) and store them in a set.

```python
# Crack the password
    password = crack_password(args.hash_value, args.charset, args.max_length, dictionary)
    if password:
        print("Password cracked:", password)
    else:
        print("Password not cracked.")
```

This part calls the **`crack_password`** function with the provided arguments (**`hash_value`**, **`charset`**, **`max_length`**, **`dictionary`**). It then prints the cracked password if one is found, or a message indicating that the password could not be cracked.

This part of the code is responsible for parsing command-line arguments, reading dictionary words (if provided), and initiating the password cracking process based on the specified arguments. It leverages the **`argparse`** module for a clean and organized way of handling command-line inputs.
