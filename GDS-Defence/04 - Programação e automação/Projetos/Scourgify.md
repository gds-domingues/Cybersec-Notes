---
tipo: projeto
notion_id: 1c3b843c69aa812783a5dd2484ed856f
fonte_url: https://app.notion.com/p/1c3b843c69aa812783a5dd2484ed856f
titulo_original: Scourgify
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- File I/O
ultima_edicao_origem: '2025-03-27T17:39:22.976Z'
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
- pset6/scourgify/scourgify.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Scourgify

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### scourgify.py

[`pset6/scourgify/scourgify.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset6/scourgify/scourgify.py) · `18716f9491b6`

```python
import sys
import csv

def main():
    # Check command-line arguments and process data
    check()
    scourgify()

def check():
    # Check the number and format of command-line arguments
    if len(sys.argv) != 3:
        sys.exit("Usage: python script.py input.csv output.csv")

    elif not sys.argv[1].endswith(".csv"):
        sys.exit("Input file is not a CSV file")

def scourgify():
    try:
        # Open input and output CSV files
        input_file = open(sys.argv[1], "r")
        output_file = open(sys.argv[2], "w")

    except FileNotFoundError:
        sys.exit("Could not read file")

    # Create a CSV reader for the input file
    column_data = csv.DictReader(input_file, delimiter=",")

    # Create a CSV writer for the output file with specified columns
    column_writer = csv.DictWriter(output_file, ["first", "last", "house"])

    # Write header to the output file
    column_writer.writeheader()

    # Process each row and write modified data to the output file
    for row in column_data:
        last, first = row["name"].split(",")
        column_writer.writerow({
            "first": first.strip(),
            "last": last,
            "house": row["house"]
        })

if __name__ == "__main__":
    main()

"""
This script follows a modular structure with a main function and two sub-functions (check and scourgify). 
It checks the command-line arguments for correctness, processes the data from the input CSV file, 
and writes the modified data to the output CSV file.
"""
```

^gh-10f872eab332fd

### Material anterior da nota
<!-- fim-gds-git:fontes -->

<quote>
“Ah, well,” said Tonks, slamming the trunk’s lid shut, “at least it’s all in. That could do with a bit of cleaning, too.” She pointed her wand at Hedwig’s cage. “Scourgify.” A few feathers and droppings vanished.

— <i>Harry Potter and the Order of the Phoenix</i>
</quote>

Data, too, often needs to be “cleaned,” as by reformatting it, so that values are in a consistent, if not more convenient, format. Consider, for instance, this CSV file of students, [before.csv](https://cs50.harvard.edu/python/2022/psets/6/scourgify/before.csv), below:

```txt
name,house
"Abbott, Hannah",Hufflepuff
"Bell, Katie",Gryffindor
"Bones, Susan",Hufflepuff
"Boot, Terry",Ravenclaw
"Brown, Lavender",Gryffindor
"Bulstrode, Millicent",Slytherin
"Chang, Cho",Ravenclaw
"Clearwater, Penelope",Ravenclaw
"Crabbe, Vincent",Slytherin
"Creevey, Colin",Gryffindor
"Creevey, Dennis",Gryffindor
"Diggory, Cedric",Hufflepuff
"Edgecombe, Marietta",Ravenclaw
"Finch-Fletchley, Justin",Hufflepuff
"Finnigan, Seamus",Gryffindor
"Goldstein, Anthony",Ravenclaw
"Goyle, Gregory",Slytherin
"Granger, Hermione",Gryffindor
"Johnson, Angelina",Gryffindor
"Jordan, Lee",Gryffindor
"Longbottom, Neville",Gryffindor
"Lovegood, Luna",Ravenclaw
"Lupin, Remus",Gryffindor
"Malfoy, Draco",Slytherin
"Malfoy, Scorpius",Slytherin
"Macmillan, Ernie",Hufflepuff
"McGonagall, Minerva",Gryffindor
"Midgen, Eloise",Gryffindor
"McLaggen, Cormac",Gryffindor
"Montague, Graham",Slytherin
"Nott, Theodore",Slytherin
"Parkinson, Pansy",Slytherin
"Patil, Padma",Gryffindor
"Patil, Parvati",Gryffindor
"Potter, Harry",Gryffindor
"Riddle, Tom",Slytherin
"Robins, Demelza",Gryffindor
"Scamander, Newt",Hufflepuff
"Slughorn, Horace",Slytherin
"Smith, Zacharias",Hufflepuff
"Snape, Severus",Slytherin
"Spinnet, Alicia",Gryffindor
"Sprout, Pomona",Hufflepuff
"Thomas, Dean",Gryffindor
"Vane, Romilda",Gryffindor
"Warren, Myrtle",Ravenclaw
"Weasley, Fred",Gryffindor
"Weasley, George",Gryffindor
"Weasley, Ginny",Gryffindor
"Weasley, Percy",Gryffindor
"Weasley, Ron",Gryffindor
"Wood, Oliver",Gryffindor
"Zabini, Blaise",Slytherin
```

Source: [en.wikipedia.org/wiki/List\_of\_Harry\_Potter\_characters](https://en.wikipedia.org/wiki/List_of_Harry_Potter_characters)

Even though each “row” in the file has three values (last name, first name, and house), the first two are combined into one “column” (name), escaped with double quotes, with last name and first name separated by a comma and space. Not ideal if [Hogwarts](https://en.wikipedia.org/wiki/Hogwarts) wants to send a [form letter](https://en.wikipedia.org/wiki/Form_letter) to each student, as via [mail merge](https://en.wikipedia.org/wiki/Mail_merge), since it’d be strange to start a letter with:

> Dear Potter, Harry,

Rather than with, for instance:

> Dear Harry,

In a file called <code>scourgify.py</code>, implement a program that:

- Expects the user to provide two command-line arguments:
  - the name of an existing CSV file to read as input, whose columns are assumed to be, in order, <code>name</code> and <code>house</code>, and
  - the name of a new CSV to write as output, whose columns should be, in order, <code>first</code>, <code>last</code>, and <code>house</code>.
- Converts that input to that output, splitting each <code>name</code> into a <code>first</code> name and <code>last</code> name. Assume that each student will have both a first name and last name.

If the user does not provide exactly two command-line arguments, or if the first cannot be read, the program should exit via <code>sys.exit</code> with an error message.

- Note that <code>csv</code> module comes with quite a few methods, per [docs.python.org/3/library/csv.html](https://docs.python.org/3/library/csv.html), among which are <code>DictReader</code>, per [docs.python.org/3/library/csv.html#csv.DictReader](https://docs.python.org/3/library/csv.html#csv.DictReader) and <code>DictWriter</code>, per [docs.python.org/3/library/csv.html#csv.DictWriter](https://docs.python.org/3/library/csv.html#csv.DictWriter).
- Note that you can tell a <code>DictWriter</code> to write its <code>fieldnames</code> to a file using <code>writeheader</code> with no arguments, per [docs.python.org/3/library/csv.html#csv.DictWriter.writeheader](https://docs.python.org/3/library/csv.html#csv.DictWriter.writeheader).

Solved code below:

```py
import sys, csv

def main():
    check()
    scourgify()

def check():

    if len(sys.argv) < 3:
        sys.exit("Too few arguments")

    elif len(sys.argv) > 3:
        sys.exit("Too many arguments")

    elif not sys.argv[1].endswith(".csv"):
        sys.exit("Not a CSV file")

def scourgify():
    try:
        input_file = open(sys.argv[1], "r")
        output_file = open(sys.argv[2], "w")

    except FileNotFoundError:
        sys.exit("Could not read file")

    column_data = csv.DictReader(input_file, delimiter=",")
    column_writer = csv.DictWriter(output_file, ["first", "last", "house"])

    column_writer.writeheader()

    for row in column_data:
        last, first = row["name"].split(",")
        column_writer.writerow({
            "first": first.strip(),
            "last": last,
            "house": row["house"]})

if __name__ == "__main__":
    main()
```

Explanation:

This Python script is designed to transform data from one CSV file format to another. It expects to be run from the command line and takes two command-line arguments: the input CSV file and the output CSV file. The goal of the script is to read data from the input CSV file, process it, and write a modified version to the output CSV file.

Let's break down the code:

1. The script starts by importing the <b><code>sys</code></b> and <b><code>csv</code></b> modules.
2. The <b><code>main</code></b> function is defined, which calls two other functions: <b><code>check</code></b> and <b><code>scourgify</code></b>.
3. The <b><code>check</code></b> function checks the number of command-line arguments and ensures that there are exactly two arguments. It also verifies that the first argument (the input file) ends with ".csv". If any of these conditions are not met, the script exits with an error message.
4. The <b><code>scourgify</code></b> function is the main part of the script. It opens the input file (specified by the first command-line argument) for reading and the output file (specified by the second command-line argument) for writing.
5. Inside a <b><code>try</code></b> block, the script attempts to open the input and output files. If the input file is not found, a <b><code>FileNotFoundError</code></b> is caught, and the script exits with an error message.
6. The script then uses the <b><code>csv.DictReader</code></b> class to read the data from the input file. It assumes that the input file has a header row with column names. The delimiter is set to ",".
7. A <b><code>csv.DictWriter</code></b> instance is created for writing data to the output file. The <b><code>writeheader</code></b> method is called to write the header row to the output file.
8. The script iterates through each row in the input file using the <b><code>for</code></b> loop. It splits the "name" column into "last" and "first" components based on a comma (<b><code>,</code></b>). It then writes a new row to the output file with the modified columns "first," "last," and "house."
9. If the script is run directly (not imported as a module), the <b><code>__name__</code></b> variable is checked. If it is equal to "<b>main</b>," the <b><code>main</code></b> function is called, starting the execution of the script.

In summary, the script takes two command-line arguments, checks for errors, opens the input and output files, reads data from the input file, processes it, and writes the modified data to the output file in a new CSV format.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-8127-83a5-dd2484ed856f/25b25e51-afaa-4d58-8007-636ce6427dbc?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=scourgify.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa81dba31cc02cd5c436cd"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa8113bd36ef23edc4ff07"]
- **Exercise Number** — 3
- **Problem Set** — 6
- **Status** — Done
- **Tags** — ["File I/O"]
- **date:Deadline:is_datetime** — 0
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/6/scourgify/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa812783a5dd2484ed856f)
