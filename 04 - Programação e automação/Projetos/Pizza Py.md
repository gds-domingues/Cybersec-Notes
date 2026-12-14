---
tipo: projeto
notion_id: 1c3b843c69aa81dba31cc02cd5c436cd
fonte_url: https://app.notion.com/p/1c3b843c69aa81dba31cc02cd5c436cd
titulo_original: Pizza Py
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- File I/O
ultima_edicao_origem: '2025-03-27T17:39:22.978Z'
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
- pset6/pizza/pizza.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Pizza Py

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### pizza.py

[`pset6/pizza/pizza.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset6/pizza/pizza.py) · `f30a680a1397`

```python
import sys
import csv
import tabulate

# Check the number of command-line arguments
if len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")
elif len(sys.argv) < 2:
    sys.exit("Too few command-line arguments")

# Check if the provided argument is a CSV file
if ".csv" not in sys.argv[1]:
    sys.exit("Not a CSV file")

try:
    # Try to open the CSV file in read mode
    file = open(sys.argv[1], "r")
except FileNotFoundError:
    # Exit if the file is not found
    sys.exit("File does not exist")

# Use the CSV reader to read data from the file
reader = csv.reader(file, delimiter=',')
headers = next(reader)  # Get the header row

# Read the remaining rows from the CSV file
tables = [row for row in reader]

# Use tabulate to create a formatted table
result = tabulate.tabulate(tables, headers, tablefmt="grid")

# Print the tabulated result
print(result)


"""
This script reads a CSV file, extracts the headers and data, 
and then prints the data in a grid format using the tabulate library. 
The script checks for the correct number of command-line arguments, 
verifies that the file has a .csv extension, 
and handles the case where the file is not found.
"""
```

^gh-50d559e1819943

### Material anterior da nota
<!-- fim-gds-git:fontes -->

Perhaps the most popular place for pizza in [Harvard Square](https://en.wikipedia.org/wiki/Harvard_Square) is [Pinocchio’s Pizza & Subs](https://www.pinocchiospizza.net/), aka Noch’s, known for its [Sicilian pizza](https://www.pinocchiospizza.net/sicilian_vs_regular.html), which is “a deep-dish or thick-crust pizza.”

Students tend to buy pizza by the slice, but Pinocchio’s also has whole pizzas on its [menu](https://www.pinocchiospizza.net/menu.html) too, per this CSV file of Sicilian pizzas, [sicilian.csv](https://cs50.harvard.edu/python/2022/psets/6/pizza/sicilian.csv), below:

```txt
Sicilian Pizza,Small,Large
Cheese,$25.50,$39.95
1 item,$27.50,$41.95
2 items,$29.50,$43.95
3 items,$31.50,$45.95
Special,$33.50,$47.95
```

See [regular.csv](https://cs50.harvard.edu/python/2022/psets/6/pizza/regular.csv) for a CSV file of regular pizzas as well.

Of course, a CSV file isn’t the most customer-friendly format to look at. Prettier might be a table, formatted as [ASCII art](https://en.wikipedia.org/wiki/ASCII_art), like this one:

```txt
+------------------+---------+---------+
| Sicilian Pizza   | Small   | Large   |
+==================+=========+=========+
| Cheese           | $25.50  | $39.95  |
+------------------+---------+---------+
| 1 item           | $27.50  | $41.95  |
+------------------+---------+---------+
| 2 items          | $29.50  | $43.95  |
+------------------+---------+---------+
| 3 items          | $31.50  | $45.95  |
+------------------+---------+---------+
| Special          | $33.50  | $47.95  |
+------------------+---------+---------+
```

In a file called <code>pizza.py</code>, implement a program that expects exactly one command-line argument, the name (or path) of a CSV file in Pinocchio’s format, and outputs a table formatted as ASCII art using <code>tabulate</code>, a package on PyPI at [pypi.org/project/tabulate](https://pypi.org/project/tabulate/). Format the table using the library’s <code>grid</code> format. If the user does not specify exactly one command-line argument, or if the specified file’s name does not end in <code>.csv</code>, or if the specified file does not exist, the program should instead exit via <code>sys.exit</code>.

- Recall that the <code>csv</code> module comes with quite a few methods, per [docs.python.org/3/library/csv.html](https://docs.python.org/3/library/csv.html), among which are <code>reader</code>, per [docs.python.org/3/library/csv.html#csv.reader](https://docs.python.org/3/library/csv.html#csv.reader), and <code>DictReader</code>, per [docs.python.org/3/library/csv.html#csv.DictReader](https://docs.python.org/3/library/csv.html#csv.DictReader).
- Note that <code>open</code> can <code>raise</code> a <code>FileNotFoundError</code>, per [docs.python.org/3/library/exceptions.html#FileNotFoundError](https://docs.python.org/3/library/exceptions.html#FileNotFoundError).
- Note that the <code>tabulate</code> package comes with just one function, per [pypi.org/project/tabulate](https://pypi.org/project/tabulate/). You can install the package with:

```py
pip install tabulate
```

Solved code below:

.csv files:<br />Sicilian Pizza:

```py
Sicilian Pizza,Small,Large
Cheese,$25.50,$39.95
1 item,$27.50,$41.95
2 items,$29.50,$43.95
3 items,$31.50,$45.95
Special,$33.50,$47.95
```

Regular Pizza:

```py
Regular Pizza,Small,Large
Cheese,$13.50,$18.95
1 topping,$14.75,$20.95
2 toppings,$15.95,$22.95
3 toppings,$16.95,$24.95
Special,$18.50,$26.95
```

Code:

```py
import sys, csv, tabulate

if len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")
elif len(sys.argv) < 2:
    sys.exit("Too few command-line arguments")

if ".csv" not in sys.argv[1]:
    sys.exit("Not a CSV file")

try:
    file = open(sys.argv[1], "r")
except FileNotFoundError:
    sys.exit("File does not exist")

reader = csv.reader(file, delimiter=',')
headers: any = next(reader)

tables: list[any] = [r for r in reader]

result: str = tabulate.tabulate(tables, headers, tablefmt="grid")

print(result)
```

Explanation:

1. <b>Command-line Argument Handling:</b>
   - The script checks the number of command-line arguments provided when running the script.
   - If there are more than two arguments, it indicates that there are too many and exits with an error message.
   - If there are fewer than two arguments, it implies there are too few, and the script exits with an error message.
2. <b>CSV File Check:</b>
   - The script examines the second command-line argument (assuming it exists) to verify if it contains the ".csv" extension.
   - If the extension is not found, it concludes that the file is not a CSV file and exits with an error message.
3. <b>File Opening and Error Handling:</b>
   - The script attempts to open the specified file in read mode ("r").
   - If the file is not found (raises a <b><code>FileNotFoundError</code></b>), it exits with an error message indicating that the file does not exist.
4. <b>CSV Reading:</b>
   - It uses the <b><code>csv.reader</code></b> to read the content of the CSV file.
   - The first row is considered as headers, and they are stored in the <b><code>headers</code></b> variable.
   - The remaining rows are stored in the <b><code>tables</code></b> list.
5. <b>Tabulating and Printing:</b>
   - The <b><code>tabulate</code></b> library is used to format the CSV data into a grid.
   - The <b><code>tabulate.tabulate</code></b> function takes the <b><code>tables</code></b> (data rows), <b><code>headers</code></b>, and specifies the table format as "grid."
   - The resulting formatted grid is stored in the <b><code>result</code></b> variable.
   - Finally, the script prints the formatted grid to the console.

In summary, the script performs a series of checks to ensure proper usage, file type, and existence. It then reads the CSV file, formats the data into a grid, and prints it to the console for easy readability.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-81db-a31c-c02cd5c436cd/e120547f-421b-4e93-a83e-71705688271e?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=pizza.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa817e9999cc26f972c155"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa812783a5dd2484ed856f"]
- **Exercise Number** — 2
- **Problem Set** — 6
- **Status** — Done
- **Tags** — ["File I/O"]
- **date:Deadline:is_datetime** — 0
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/6/pizza/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa81dba31cc02cd5c436cd)
