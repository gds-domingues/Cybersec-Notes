# Pizza Py

Tags: File I/O
.py/file: ../../../../../../attachments/e120547f-421b-4e93-a83e-71705688271e/pizza.py
Exercise Number: 2
Problem Set: 6
Status: Done
URL: https://cs50.harvard.edu/python/2022/psets/6/pizza/

Perhaps the most popular place for pizza in [Harvard Square](https://en.wikipedia.org/wiki/Harvard_Square) is [Pinocchio’s Pizza & Subs](https://www.pinocchiospizza.net/), aka Noch’s, known for its [Sicilian pizza](https://www.pinocchiospizza.net/sicilian_vs_regular.html), which is “a deep-dish or thick-crust pizza.”

Students tend to buy pizza by the slice, but Pinocchio’s also has whole pizzas on its [menu](https://www.pinocchiospizza.net/menu.html) too, per this CSV file of Sicilian pizzas, [sicilian.csv](https://cs50.harvard.edu/python/2022/psets/6/pizza/sicilian.csv), below:

```
Sicilian Pizza,Small,Large
Cheese,$25.50,$39.95
1 item,$27.50,$41.95
2 items,$29.50,$43.95
3 items,$31.50,$45.95
Special,$33.50,$47.95
```

See [regular.csv](https://cs50.harvard.edu/python/2022/psets/6/pizza/regular.csv) for a CSV file of regular pizzas as well.

Of course, a CSV file isn’t the most customer-friendly format to look at. Prettier might be a table, formatted as [ASCII art](https://en.wikipedia.org/wiki/ASCII_art), like this one:

```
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

In a file called `pizza.py`, implement a program that expects exactly one command-line argument, the name (or path) of a CSV file in Pinocchio’s format, and outputs a table formatted as ASCII art using `tabulate`, a package on PyPI at [pypi.org/project/tabulate](https://pypi.org/project/tabulate/). Format the table using the library’s `grid` format. If the user does not specify exactly one command-line argument, or if the specified file’s name does not end in `.csv`, or if the specified file does not exist, the program should instead exit via `sys.exit`.

- Recall that the `csv` module comes with quite a few methods, per [docs.python.org/3/library/csv.html](https://docs.python.org/3/library/csv.html), among which are `reader`, per [docs.python.org/3/library/csv.html#csv.reader](https://docs.python.org/3/library/csv.html#csv.reader), and `DictReader`, per [docs.python.org/3/library/csv.html#csv.DictReader](https://docs.python.org/3/library/csv.html#csv.DictReader).
- Note that `open` can `raise` a `FileNotFoundError`, per [docs.python.org/3/library/exceptions.html#FileNotFoundError](https://docs.python.org/3/library/exceptions.html#FileNotFoundError).
- Note that the `tabulate` package comes with just one function, per [pypi.org/project/tabulate](https://pypi.org/project/tabulate/). You can install the package with:

```python
pip install tabulate
```

Solved code below:

.csv files:
Sicilian Pizza:

```python
Sicilian Pizza,Small,Large
Cheese,$25.50,$39.95
1 item,$27.50,$41.95
2 items,$29.50,$43.95
3 items,$31.50,$45.95
Special,$33.50,$47.95
```

Regular Pizza:

```python
Regular Pizza,Small,Large
Cheese,$13.50,$18.95
1 topping,$14.75,$20.95
2 toppings,$15.95,$22.95
3 toppings,$16.95,$24.95
Special,$18.50,$26.95
```

Code:

```python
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

1. **Command-line Argument Handling:**
    - The script checks the number of command-line arguments provided when running the script.
    - If there are more than two arguments, it indicates that there are too many and exits with an error message.
    - If there are fewer than two arguments, it implies there are too few, and the script exits with an error message.
2. **CSV File Check:**
    - The script examines the second command-line argument (assuming it exists) to verify if it contains the ".csv" extension.
    - If the extension is not found, it concludes that the file is not a CSV file and exits with an error message.
3. **File Opening and Error Handling:**
    - The script attempts to open the specified file in read mode ("r").
    - If the file is not found (raises a **`FileNotFoundError`**), it exits with an error message indicating that the file does not exist.
4. **CSV Reading:**
    - It uses the **`csv.reader`** to read the content of the CSV file.
    - The first row is considered as headers, and they are stored in the **`headers`** variable.
    - The remaining rows are stored in the **`tables`** list.
5. **Tabulating and Printing:**
    - The **`tabulate`** library is used to format the CSV data into a grid.
    - The **`tabulate.tabulate`** function takes the **`tables`** (data rows), **`headers`**, and specifies the table format as "grid."
    - The resulting formatted grid is stored in the **`result`** variable.
    - Finally, the script prints the formatted grid to the console.

In summary, the script performs a series of checks to ensure proper usage, file type, and existence. It then reads the CSV file, formats the data into a grid, and prints it to the console for easy readability.