---
tipo: projeto
notion_id: 1c3b843c69aa817e9999cc26f972c155
fonte_url: https://app.notion.com/p/1c3b843c69aa817e9999cc26f972c155
titulo_original: Lines of Code
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- File I/O
ultima_edicao_origem: '2025-03-27T17:39:22.980Z'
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
- pset6/lines/lines.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Lines of Code

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### lines.py

[`pset6/lines/lines.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset6/lines/lines.py) · `eea56c8ab80d`

```python
import sys

# Check the number of command-line arguments
if len(sys.argv) > 2:
    sys.exit('Too many arguments')
if len(sys.argv) <= 1:
    sys.exit('Too few arguments')

# Check if the provided argument is a Python file
if '.py' not in sys.argv[1]:
    sys.exit('It is not a Python file')

try:
    # Try to open the file in read mode
    file = open(sys.argv[1], "r")
except FileNotFoundError:
    # Exit if the file is not found
    sys.exit('File not found')

# Initialize a variable to count non-empty lines
lines = 0

# Iterate through each line in the file
for line in file.read().splitlines():
    # Skip empty lines
    if len(line.strip()) == 0:
        continue
    
    # Check if the line does not start with '#'
    if not line.strip().startswith('#'):
        lines += 1

# Print the count of non-empty lines
print(lines)

"""
This script uses command-line arguments to specify the Python file to be analyzed. 
It checks the number of non-empty lines in the file and excludes lines that start with the '#' character, which are considered comments in Python. 
If the file is not found or if there are issues with the command-line arguments, appropriate error messages are displayed, and the script exits.
"""
```

^gh-1497fd15a34e42

### Material anterior da nota
<!-- fim-gds-git:fontes -->

One way to measure the complexity of a program is to count its number of [lines of code](https://en.wikipedia.org/wiki/Source_lines_of_code) (LOC), excluding blank lines and comments. For instance, a program like

```py
# Say hello

name = input("What's your name? ")
print(f"hello, {name}")
```

has just two lines of code, not four, since its first line is a comment, and its second line is blank (i.e., just whitespace). That’s not that many, so odds are the program isn’t that complex. Of course, just because a program (or even function) has more lines of code than another doesn’t necessarily mean it’s more complex. For instance, a function like

```py
def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False
```

isn’t really twice as complex as a function like

```py
def is_even(n):
    return n % 2 == 0
```

even though the former has (more than) twice as many lines of code. In fact, the former might arguably be simpler if it’s easier to read! So lines of code should be taken with a [grain of salt](https://en.wikipedia.org/wiki/Grain_of_salt).

Even so, in a file called <code>lines.py</code>, implement a program that expects exactly one command-line argument, the name (or path) of a Python file, and outputs the number of lines of code in that file, excluding comments and blank lines. If the user does not specify exactly one command-line argument, or if the specified file’s name does not end in <code>.py</code>, or if the specified file does not exist, the program should instead exit via <code>sys.exit</code>.

Assume that any line that starts with <code>#</code>, optionally preceded by whitespace, is a comment. (A [docstring](https://peps.python.org/pep-0257/) should not be considered a comment.) Assume that any line that only contains whitespace is blank.

- Recall that a <code>str</code> comes with quite a few methods, per [docs.python.org/3/library/stdtypes.html#string-methods](https://docs.python.org/3/library/stdtypes.html#string-methods), including <code>lstrip</code> and <code>startswith</code>.
- Note that <code>open</code> can <code>raise</code> a <code>FileNotFoundError</code>, per [docs.python.org/3/library/exceptions.html#FileNotFoundError](https://docs.python.org/3/library/exceptions.html#FileNotFoundError).
- You might find it helpful to test your program on, e.g., some of [Week 6’s source code](https://cdn.cs50.net/python/2022/x/lectures/6/src6/) as well as on programs of your own.

Solved code below:

```py
import sys

if len(sys.argv) > 2:
    sys.exit('Too many arguments')
if len(sys.argv) <= 1:
    sys.exit('Too few arguments')

if '.py' not in sys.argv[1]:
    sys.exit('It not a python file')

try:
    file = open(sys.argv[1], "r")
except FileNotFoundError:
    sys.exit('File not Found')

lines = 0

for l in file.read().splitlines():
    if len(l.strip()) == 0:
        continue
    if not l.strip().startswith('#'):
        lines += 1
print(lines)
```

Test module:

```py
>>> def main(name):
	    return name

		def test(x, y):
	    return x+y

return = 4
```

Explanation:

It’s a command-line tool that takes a filename as an argument and counts the number of non-empty lines in the Python file (excluding lines that start with a '#' character, which typically denote comments). Let's break down the code step by step:

1. <b>Command-line Argument Handling:</b>
   ```py
   if len(sys.argv) > 2:
       sys.exit('Too many arguments')
   if len(sys.argv) <= 1:
       sys.exit('Too few arguments')
   ```

   - The script checks the number of command-line arguments passed when running the script.
   - If there are more than two arguments, it exits with an error message indicating too many arguments.
   - If there are one or zero arguments, it exits with an error message indicating too few arguments.
2. <b>File Type Check:</b>
   ```py
   if '.py' not in sys.argv[1]:
       sys.exit('It not a python file')
   ```

   - The script checks if the provided file argument (the second command-line argument) contains ".py" in its name.
   - If not, it exits with an error message indicating that it's not a Python file.
3. <b>File Opening and Error Handling:</b>
   ```py
   try:
       file = open(sys.argv[1], "r")
   except FileNotFoundError:
       sys.exit('File not Found')
   ```

   - The script attempts to open the specified file in read mode ("r").
   - If the file is not found (raises a <b><code>FileNotFoundError</code></b>), it exits with an error message indicating that the file was not found.
4. <b>Counting Non-Empty Lines:</b>
   ```py
   lines = 0

   for l in file.read().splitlines():
       if len(l.strip()) == 0:
           continue
       if not l.strip().startswith('#'):
           lines += 1
   ```

   - The script initializes a counter variable <b><code>lines</code></b> to zero.
   - It reads the content of the file, splits it into lines, and iterates through each line.
   - If a line is empty (contains only whitespace), it is skipped.
   - If a line does not start with '#' (indicating it's not a comment), the <b><code>lines</code></b> counter is incremented.
5. <b>Printing the Result:</b>
   ```py
   print(lines)
   ```

   - Finally, the script prints the total count of non-empty lines (excluding comments) in the Python file to the console.

In summary, this script performs checks on the command-line arguments and file type, reads a Python file, and counts the number of non-empty lines (excluding comments), providing the count as the output.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-817e-9999-cc26f972c155/d545ab05-9a14-42eb-8333-cda188a63efa?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=lines.py", "notion-file-block://1c3b843c-69aa-817e-9999-cc26f972c155/387092bd-7180-400e-89a8-e5f20e205283?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=test_lines.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa817696c0d38534f1c758"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa81dba31cc02cd5c436cd"]
- **Exercise Number** — 1
- **Problem Set** — 6
- **Status** — Done
- **Tags** — ["File I/O"]
- **date:Deadline:is_datetime** — 0
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/6/lines/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa817e9999cc26f972c155)
