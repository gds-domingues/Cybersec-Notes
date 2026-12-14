---
tipo: projeto
notion_id: 1c3b843c69aa8168af3cf976b34f9a62
fonte_url: https://app.notion.com/p/1c3b843c69aa8168af3cf976b34f9a62
titulo_original: Outdated
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Exceptions
ultima_edicao_origem: '2025-03-27T17:39:22.974Z'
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
- pset3/outdated/outdated.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Outdated

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### outdated.py

[`pset3/outdated/outdated.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset3/outdated/outdated.py) · `806e9c6b60aa`

```python
# List of months
months = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]

# Infinite loop to continuously prompt the user for a date
while True:
    # Get user input for a date
    date = input("Date: ")

    try:
        # Check if "/" is present in the date (mm/dd/yyyy format)
        if "/" in date:
            # Split the date into month, day, and year
            mm, dd, yyyy = date.split("/")
        # Check if "," is present in the date (month dd, yyyy format)
        elif "," in date:
            # Split the date into month and year
            mmdd, yyyy = date.split(", ")
            # Split the month and day
            mm, dd = mmdd.split(" ")
            # Find the index of the month in the months list and increment by 1
            mm = (months.index(mm)) + 1

        # Check if the month or day exceeds the valid range
        if int(mm) > 12 or int(dd) > 31:
            raise ValueError

    except (AttributeError, ValueError, NameError, KeyError):
        # Catch various exceptions, such as ValueError for invalid month or day
        pass
    else:
        # Print the date in the format yyyy-mm-dd and break out of the loop
        print(f"{int(yyyy)}-{int(mm):02}-{int(dd):02}")
        break

"""
This code continuously prompts the user for a date and tries to parse it in two possible formats (mm/dd/yyyy or month dd, yyyy). 
It then checks if the month or day exceeds the valid range and prints the date in the format yyyy-mm-dd if successful. 
The input is case-sensitive for months (e.g., "January" must be spelled with an uppercase "J").
"""
```

^gh-70421ad89c5267

### Material anterior da nota
<!-- fim-gds-git:fontes -->

In the United States, dates are typically formatted in [month-day-year order](https://en.wikipedia.org/wiki/Date_and_time_notation_in_the_United_States) (MM/DD/YYYY), otherwise known as [middle-endian](https://en.wikipedia.org/wiki/Endianness#Middle-endian)<br /> order, which is arguably bad design. Dates in that format can’t be <br />easily sorted because the date’s year comes last instead of first. Try <br />sorting, for instance, <code>2/2/1800</code>, <code>3/3/1900</code>, and <code>1/1/2000</code> chronologically in any program (e.g., a spreadsheet). Dates in that format are also ambiguous. Harvard was [founded](https://www.harvard.edu/about/history/) on September 8, 1636, but 9/8/1636 could also be interpreted as August 9, 1636!

Fortunately, computers tend to use [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601),<br /> an international standard that prescribes that dates should be <br />formatted in year-month-day (YYYY-MM-DD) order, no matter the country, <br />formatting years with four digits, months with two digits, and days with<br /> two digits, “padding” each with leading zeroes as needed.

In a file called <code>outdated.py</code>, implement a program that prompts the user for a date, [anno Domini](https://en.wikipedia.org/wiki/Anno_Domini), in month-day-year order, formatted like <code>9/8/1636</code> or <code>September 8, 1636</code>, wherein the month in the latter might be any of the values in the <code>list</code> below:

```py
[
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]
```

Then output that same date in <code>YYYY-MM-DD</code><br /> format. If the user’s input is not a valid date in either format, <br />prompt the user again. Assume that every month has no more than 31 days;<br /> no need to validate whether a month has 28, 29, 30, or 31 days.

<ul>
<li>
Recall that a <code>str</code> comes with quite a few methods, per [docs.python.org/3/library/stdtypes.html#string-methods](https://docs.python.org/3/library/stdtypes.html#string-methods), including <code>split</code>.
</li>
<li>
Recall that a <code>list</code> comes with quite a few methods, per [docs.python.org/3/tutorial/datastructures.html#more-on-lists](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists), among which is <code>index</code>.
</li>
<li>
Note that you can format an <code>int</code> with leading zeroes with code like 

<code>print(f"{n:02}")</code>

wherein, if <code>n</code> is a single digit, it will be prefixed with one <code>0</code>, per [docs.python.org/3/library/string.html#format-string-syntax](https://docs.python.org/3/library/string.html#format-string-syntax).

Code not solved below:

```py
def get_month_number(month_name):
    months = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ]
    return months.index(month_name) + 1  # Adding 1 because list indices start from 0

def convert_to_iso_date(date_str):
    try:
        if '/' in date_str:
            # Parse date in month-day-year format
            month, day, year = map(int, date_str.split('/'))
        else:
            # Parse date in month day, year format
            month_name, day, year = date_str.split()
            month = get_month_number(month_name)

        # Format date in ISO 8601 format
        iso_date = f"{year:04d}-{month:02d}-{day:02d}"
        return iso_date

    except (ValueError, IndexError):
        return None

def main():
    while True:
        user_input = input("Enter a date (in month-day-year or Month day, year format): ")

        iso_date = convert_to_iso_date(user_input)

        if iso_date:
            print(f"ISO 8601 format: {iso_date}")
            break
        else:
            print("Invalid date. Please try again.")

if __name__ == "__main__":
    main()
```
</li>
</ul>

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-8168-af3c-f976b34f9a62/5e3629d1-95ab-4665-9f93-eb737a52e70f?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=outdated.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa8135822be1361dd7de06"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa81edb525f07106a65991"]
- **Exercise Number** — 4
- **Problem Set** — 3
- **Status** — Done
- **Tags** — ["Exceptions"]
- **date:Deadline:is_datetime** — 0
- **date:Deadline:start** — 2023-12-14
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/3/outdated/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa8168af3cf976b34f9a62)
