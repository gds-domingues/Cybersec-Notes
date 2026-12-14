# File Integrity Monitor

Tags: Python tool

```python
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

1. **Importing Necessary Modules:**
    
    ```python
    import hashlib
    import os
    import time
    ```
    
    - **`hashlib`**: This module provides a common interface to various secure hash and message digest algorithms (such as MD5, SHA-1, SHA-256).
    - **`os`**: This module provides a way of interacting with the operating system, like reading or writing files and directories.
    - **`time`**: This module provides various time-related functions.
2. **`calculate_checksum` Function:**
    
    ```python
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
    - The **`hexdigest()`** method converts the hash into a hexadecimal representation.
3. **`monitor_directory` Function:**
    
    ```python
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
    - It uses an infinite loop (**`while True`**) to repeatedly check the directory.
    - It iterates over all files in the directory, calculates their checksums, and compares them with the stored checksums.
    - If a file has been modified (checksums differ), it prints a message indicating the modification.
    - The **`file_checksums`** dictionary is used to store the checksums of files for comparison in subsequent iterations.
    - The **`time.sleep(interval)`** pauses the script for a specified interval (default is 60 seconds) before the next iteration.
4. **`__main__` Block:**
    
    ```python
    if __name__ == "__main__":
        # Replace 'directory_path' with the path of the directory to monitor
        directory_path = "directory_path"
        monitor_directory(directory_path)
    ```
    
    - This block is executed when the script is run directly (not imported as a module).
    - It sets the **`directory_path`** variable to the path of the directory you want to monitor (replace **`"your_directory_path"`**).
    - Then, it calls the **`monitor_directory`** function to start monitoring the specified directory.