---
tipo: projeto
notion_id: 1c3b843c69aa81259bdcf750bd6da2a6
fonte_url: https://app.notion.com/p/1c3b843c69aa81259bdcf750bd6da2a6
titulo_original: File Integrity Monitor
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
tags_originais:
- Python tool
ultima_edicao_origem: '2025-03-27T17:38:26.284Z'
tags:
- area/engenharia-de-deteccao-e-threat-hunting
- tipo/projeto
- github/revisado
- github/codigo
- origem/github
- github/repositorio
- tema/telemetria
- tema/cadeia-de-custodia
- github/em-colecao
- origem/gds-defence
- tecnologia/python
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_16
estado_pendencia: sem_pendencias_identificadas
pendencias: []
github_id: '844324303'
github_repositorio: File_Integrity_Verifier
github_conta: gds-domingues
github_url: https://github.com/gds-domingues/File_Integrity_Verifier
github_fork: false
github_visibilidade: publico
github_branch: main
github_commit: 2dfd3c8cc95347cd51f0e6b95aeb026c807f814e
github_data_commit: '2024-08-19'
github_consulta: '2026-12-13'
github_licenca: MIT
github_linguagem: Python
github_vinculo: versao_distinta
github_tema: Detecção
github_recuperado: false
github_colecoes:
- Cybersec-Tools
- Cybersec-Notes
aliases:
- File_Integrity_Verifier
codigo_github_projeto: File_Integrity_Verifier
codigo_github_arquivos:
- file_integrity_verifier.py
codigo_github_estado: integral
codigo_github_revisao: 2dfd3c8cc95347cd51f0e6b95aeb026c807f814e
codigo_github_data: '2026-12-13'
github_codigo: importado
github_verificado_em: '2026-12-13'
github_associacao_revisada: true
---
# File Integrity Monitor

<!-- github-gds -->
## Projeto no GitHub

O verificador compara resumos de arquivos com um registro anterior. Para a triagem, uma diferença indica que o conteúdo mudou. A causa e a autorização da mudança dependem de outras evidências.

[gds-domingues/File_Integrity_Verifier](https://github.com/gds-domingues/File_Integrity_Verifier) · [Documentação da revisão](https://github.com/gds-domingues/File_Integrity_Verifier/blob/2dfd3c8cc95347cd51f0e6b95aeb026c807f814e/README.md) · [Revisão 2dfd3c8c](https://github.com/gds-domingues/File_Integrity_Verifier/commit/2dfd3c8cc95347cd51f0e6b95aeb026c807f814e)

Ramo **main** · Commit de **19/08/2024** · Linguagem principal **Python** · Licença **MIT**.

**Revisão da associação em 13/12/2026** · O monitor local acompanha alterações em diretório. A implementação do GitHub gera e compara referências de integridade. As duas abordagens foram preservadas nesta ficha. [[90 - Manutenção/Sincronização GitHub e Obsidian|Ver critérios da comparação]].

Também aparece em [[00 - Início e mapas/Projetos/Ferramentas de Cibersegurança|Cybersec-Tools]] em `File-Integrity-Verifier` e [[00 - Início e mapas/Projetos/Notas da Faculdade de Segurança da Informação|Cybersec-Notes]] em `Projetos/File-Integrity-Verifier`. A comparação entre coleções considera os identificadores dos arquivos de código na data da consulta.

### Prática sugerida

Compare duas versões de um relatório fictício. Descreva como você distinguiria uma edição prevista de uma alteração sem justificativa.

**Entrega** · Uma linha do tempo com a referência inicial, a mudança observada, a fonte de confirmação e a conclusão possível.

### Conexões para estudar

- **Leitura** · [[20 - Forense digital/Trabalhos acadêmicos/Forense computacional/TP2 - Auditoria da cadeia de custódia digital|Auditoria da cadeia de custódia digital]]
- **Complemento** · [[15 - Blue Team e operações de segurança/Trabalhos acadêmicos/Projeto de bloco - Blue Team/TP5 - Do alerta ao encerramento de um caso|Do alerta ao encerramento de um caso]]
- **Projetos relacionados** · [[07 - Criptografia e confiança digital/Criptografia aplicada/Cryptography - Encrypt Decrypt Text Project|EncryptDecryptText]] · [[21 - Análise de malware e engenharia reversa/Análise de malware/Malware Analysis Tool|Malware-Analysis]]
- **Simulação fictícia** · [O arquivo que mudou](https://gds-defence-labs.booships.chatgpt.site/#lab/forense)

[[00 - Início e mapas/Projetos|Índice de projetos]] · [[00 - Início e mapas/Projetos do GitHub.base|Base do GitHub]] · [[16 - Engenharia de detecção e threat hunting/Mapa - Engenharia de detecção e threat hunting|Mapa da área]] · [[16 - Engenharia de detecção e threat hunting/Projetos/Mapa mental - Projetos|Mapa da pasta]]
<!-- fim-github-gds -->

<!-- gds-git:fontes -->
## Código do GitHub

### file_integrity_verifier.py

[`file_integrity_verifier.py`](https://github.com/gds-domingues/File_Integrity_Verifier/blob/2dfd3c8cc95347cd51f0e6b95aeb026c807f814e/file_integrity_verifier.py) · `bc2a06488ec6`

```python
import hashlib
import os

def compute_file_hash(file_path, algorithm='sha256'):
    """
    Compute the hash of a file using the specified algorithm.
    
    Parameters:
    - file_path: Path to the file to be hashed.
    - algorithm: Hash algorithm to use (default is SHA-256).
    
    Returns:
    - The hexadecimal hash of the file.
    """
    hash_algo = hashlib.new(algorithm)
    
    # Open the file in binary read mode
    with open(file_path, 'rb') as file:
        # Read the file in chunks to avoid memory issues with large files
        while chunk := file.read(8192):
            hash_algo.update(chunk)
    
    # Return the computed hash as a hexadecimal string
    return hash_algo.hexdigest()

def store_hashes(hash_dict, hash_file):
    """
    Store the file paths and their corresponding hashes in a file.
    
    Parameters:
    - hash_dict: Dictionary containing file paths as keys and their hashes as values.
    - hash_file: Path to the file where the hashes will be stored.
    """
    # Open the hash file in write mode
    with open(hash_file, 'w') as f:
        # Write each file path and its hash to the file
        for file_path, file_hash in hash_dict.items():
            f.write(f'{file_path}:{file_hash}\n')

def generate_hashes(directory, hash_file, algorithm='sha256'):
    """
    Generate and store hashes for all files in a directory and its subdirectories.
    
    Parameters:
    - directory: The root directory to scan for files.
    - hash_file: Path to the file where the hashes will be stored.
    - algorithm: Hash algorithm to use (default is SHA-256).
    """
    hash_dict = {}
    
    # Walk through the directory and its subdirectories
    for root, dirs, files in os.walk(directory):
        for file in files:
            # Get the full path of the file
            file_path = os.path.join(root, file)
            # Compute the hash of the file
            file_hash = compute_file_hash(file_path, algorithm)
            # Store the file path and its hash in the dictionary
            hash_dict[file_path] = file_hash
    
    # Store all hashes in the specified file
    store_hashes(hash_dict, hash_file)

def verify_integrity(hash_file, algorithm='sha256'):
    """
    Verify the integrity of files by comparing their current hashes to stored hashes.
    
    Parameters:
    - hash_file: Path to the file containing the stored hashes.
    - algorithm: Hash algorithm to use for verification (default is SHA-256).
    """
    # Read the stored hashes from the file
    with open(hash_file, 'r') as f:
        stored_hashes = dict(line.strip().split(':') for line in f)
    
    # Compare each stored hash with the current hash of the corresponding file
    for file_path, old_hash in stored_hashes.items():
        if os.path.exists(file_path):
            # Compute the current hash of the file
            current_hash = compute_file_hash(file_path, algorithm)
            if current_hash != old_hash:
                print(f'File changed: {file_path}')
            else:
                print(f'File intact: {file_path}')
        else:
            print(f'File missing: {file_path}')

# Example usage:

# Directory to scan for files and generate hashes
directory = '/path/to/your/directory'

# File to store the generated hashes
hash_file = 'file_hashes.txt'

# Generate and store hashes for all files in the specified directory
generate_hashes(directory, hash_file)

# Verify the integrity of the files by comparing their current hashes to the stored hashes
verify_integrity(hash_file)
```

^gh-f9aedb0095e4c1

### Material anterior da nota
<!-- fim-gds-git:fontes -->


```py
# Gabriel Domingues Silva
# gabriel.domingues.silva@usp.br
# github.com/gds-domingues

import hashlib
import os
import time

def calculate_checksum(file_path, hash_algorithm="sha256", chunk_size=8192):
    """
    Calculate the checksum of a file using the specified hash algorithm.
    """
    hasher = hashlib.new(hash_algorithm)
    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(chunk_size), b""):
            hasher.update(chunk)
    return hasher.hexdigest()

def monitor_directory(directory_path, hash_algorithm="sha256", interval=60):
    """
    Monitor a directory for file changes using a specified hash algorithm.
    """
    file_checksums = {}

    while True:
        for root, dirs, files in os.walk(directory_path):
            for file in files:
                file_path = os.path.join(root, file)

                # Skip directories
                if os.path.isdir(file_path):
                    continue

                # Check if the file is already in the checksums dictionary
                if file_path in file_checksums:
                    # Compare the stored checksum with the current checksum
                    current_checksum = calculate_checksum(file_path, hash_algorithm)
                    if current_checksum != file_checksums[file_path]:
                        print(f"File {file_path} has been modified!")

                # Update or add the file to the checksums dictionary
                file_checksums[file_path] = calculate_checksum(file_path, hash_algorithm)

        time.sleep(interval)

if __name__ == "__main__":
    # Replace 'directory_path' with the path of the directory to monitor
    directory_path = "directory_path"
    monitor_directory(directory_path)
```

Explanation:

1. <b>Importing Necessary Modules:</b>
   ```py
   import hashlib
   import os
   import time
   ```

   - <b><code>hashlib</code></b>: This module provides a common interface to various secure hash and message digest algorithms (such as MD5, SHA-1, SHA-256).
   - <b><code>os</code></b>: This module provides a way of interacting with the operating system, like reading or writing files and directories.
   - <b><code>time</code></b>: This module provides various time-related functions.
2. <b><code>calculate_checksum</code></b><b> Function:</b>
   ```py
   def calculate_checksum(file_path, hash_algorithm="sha256", chunk_size=8192):
       """
       Calculate the checksum of a file using the specified hash algorithm.
       """
       hasher = hashlib.new(hash_algorithm)
       with open(file_path, "rb") as f:
           for chunk in iter(lambda: f.read(chunk_size), b""):
               hasher.update(chunk)
       return hasher.hexdigest()
   ```

   - This function takes a file path and calculates the checksum (hash) of the file using the specified hash algorithm (default is SHA-256).
   - It reads the file in chunks to avoid loading the entire file into memory at once.
   - The <b><code>hexdigest()</code></b> method converts the hash into a hexadecimal representation.
3. <b><code>monitor_directory</code></b><b> Function:</b>
   ```py
   def monitor_directory(directory_path, hash_algorithm="sha256", interval=60):
       """
       Monitor a directory for file changes using a specified hash algorithm.
       """
       file_checksums = {}

       while True:
           for root, dirs, files in os.walk(directory_path):
               for file in files:
                   file_path = os.path.join(root, file)

                   # Skip directories
                   if os.path.isdir(file_path):
                       continue

                   # Check if the file is already in the checksums dictionary
                   if file_path in file_checksums:
                       # Compare the stored checksum with the current checksum
                       current_checksum = calculate_checksum(file_path, hash_algorithm)
                       if current_checksum != file_checksums[file_path]:
                           print(f"File {file_path} has been modified!")

                   # Update or add the file to the checksums dictionary
                   file_checksums[file_path] = calculate_checksum(file_path, hash_algorithm)

           time.sleep(interval)
   ```

   - This function takes a directory path and continuously monitors it for file changes.
   - It uses an infinite loop (<b><code>while True</code></b>) to repeatedly check the directory.
   - It iterates over all files in the directory, calculates their checksums, and compares them with the stored checksums.
   - If a file has been modified (checksums differ), it prints a message indicating the modification.
   - The <b><code>file_checksums</code></b> dictionary is used to store the checksums of files for comparison in subsequent iterations.
   - The <b><code>time.sleep(interval)</code></b> pauses the script for a specified interval (default is 60 seconds) before the next iteration.
4. <b><code>__main__</code></b><b> Block:</b>
   ```py
   if __name__ == "__main__":
       # Replace 'directory_path' with the path of the directory to monitor
       directory_path = "directory_path"
       monitor_directory(directory_path)
   ```

   - This block is executed when the script is run directly (not imported as a module).
   - It sets the <b><code>directory_path</code></b> variable to the path of the directory you want to monitor (replace <b><code>"your_directory_path"</code></b>).
   - Then, it calls the <b><code>monitor_directory</code></b> function to start monitoring the specified directory.

## Propriedades no Notion

- **Tags** — ["Python tool"]

Área: [[Mapa - Engenharia de detecção e threat hunting]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa81259bdcf750bd6da2a6)
