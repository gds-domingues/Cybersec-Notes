---
tipo: projeto
notion_id: 1c3b843c69aa812fa7b2c3813e3b6ab6
fonte_url: https://app.notion.com/p/1c3b843c69aa812fa7b2c3813e3b6ab6
titulo_original: Fuel Gauge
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
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
codigo_github_projeto: CS50P-Solutions
codigo_github_arquivos:
- pset3/fuel/fuel.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Fuel Gauge

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### fuel.py

[`pset3/fuel/fuel.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset3/fuel/fuel.py) · `161c2569e882`

```python
# Infinite loop to repeatedly prompt the user for a fraction
while 1:
    try:
        # Get user input for a fraction and split it into numerator and denominator
        split = input('Fraction: ')
        x, y = split.split('/')
        x = int(x)
        y = int(y)

        # Calculate the percentage value of the fraction and round it
        p = round((x / y) * 100)
        p = int(p)

        # Check the percentage value and print the corresponding grade
        if p >= 99:
            print('F')
            break
        elif p <= 1:
            print('E')
            break
        else:
            print(f'{p}%')
            break
    except ValueError:
        # Handle the case where the input cannot be converted to integers
        pass
    except ZeroDivisionError:
        # Handle the case where the denominator is zero
        pass

"""
This code continuously prompts the user for a fraction, calculates its percentage value, and prints a corresponding grade. 
It uses a try-except block to catch ValueErrors (when the input cannot be converted to integers) and ZeroDivisionError (when the denominator is zero), 
allowing the program to keep running even if invalid inputs are provided. The loop breaks when a valid input is processed and the corresponding grade is printed.
"""
```

^gh-8fdd93d4c8a3d2

### Material anterior da nota
<!-- fim-gds-git:fontes -->

Fuel gauges indicate, often with fractions, just how much fuel is in a<br /> tank. For instance 1/4 indicates that a tank is 25% full, 1/2 indicates<br /> that a tank is 50% full, and 3/4 indicates that a tank is 75% full.

In a file called <code>fuel.py</code>, implement a program that prompts the user for a fraction, formatted as <code>X/Y</code>, wherein each of <code>X</code> and <code>Y</code><br /> is an integer, and then outputs, as a percentage rounded to the nearest<br /> integer, how much fuel is in the tank. If, though, 1% or less remains, <br />output <code>E</code> instead to indicate that the tank is essentially empty. And if 99% or more remains, output <code>F</code> instead to indicate that the tank is essentially full.

If, though, <code>X</code> or <code>Y</code> is not an integer, <code>X</code> is greater than <code>Y</code>, or <code>Y</code> is <code>0</code>, instead prompt the user again. (It is not necessary for <code>Y</code> to be <code>4</code>.) Be sure to catch any exceptions like [<code>ValueError</code>](https://docs.python.org/3/library/exceptions.html#ValueError) or [<code>ZeroDivisionError</code>](https://docs.python.org/3/library/exceptions.html#ZeroDivisionError).

<ul>
<li>
Note that you can handle two exceptions separately with code like:  

```py
try:
    ...
except ValueError:
    ...
except ZeroDivisionError:
    ...
```

Or you can handle two exceptions together with code like:

```py
try:
    ...
except (ValueError, ZeroDivisionError):
    ...
```

Solved code below:<br />

```py
while True:
     try:
          split = input('Fraction: ')
          x, y = split.split('/')
          x = int(x)
          y = int(y)
          p = round((x/y)*100)
          p = int(p)
          if p >= 99:
               print('F')
               break
          elif p <= 1:
               print('E')
               break
          else:
               print(f'{p}%')
               break
     except ValueError:
          pass
     except ZeroDivisionError:
          pass
```

Explanation:

Certainly! This code is a simple fraction converter that computes the percentage of a given fraction. Here's a breakdown of how it works:

- <b><code>while True:</code></b> This sets up an indefinite loop that keeps asking for input until a valid fraction is entered or a specific condition is met.
- <b><code>try</code></b><b> - </b><b><code>except</code></b><b> block:</b> Encloses the code that might raise exceptions. It attempts to execute the code within the <code>try</code> block and handles any <code>ValueError</code> (e.g., when the input cannot be converted to integers) or <code>ZeroDivisionError</code> (when the denominator is zero) exceptions that might occur.
- <b><code>split = input('Fraction: ')</code></b>: Asks the user for a fraction input.
- <b><code>x, y = split.split('/')</code></b>: Splits the input string into two parts using the <code>/</code> separator and assigns the values to <code>x</code> and <code>y</code>.
- <b><code>x = int(x)</code></b><b> and </b><b><code>y = int(y)</code></b>: Converts the string inputs into integers.
- <b><code>p = round((x/y)*100)</code></b>: Computes the percentage of the fraction by dividing <code>x</code> by <code>y</code>, multiplying by 100, and rounding it.
- <b><code>p = int(p)</code></b>: Converts the calculated percentage into an integer.
- <b>Conditions based on the percentage:</b>
  - If the percentage is greater than or equal to 99, it prints 'F' (as in almost 100%) and breaks the loop.
  - If the percentage is less than or equal to 1, it prints 'E' (as in almost 0%) and breaks the loop.
  - If the percentage falls between 1 and 99, it prints the percentage value followed by '%' and breaks the loop.
- <b><code>except ValueError</code></b><b> and </b><b><code>except ZeroDivisionError</code></b><b>:</b> These <code>except</code> blocks catch specific errors:
  - <code>ValueError</code>: Catches errors raised when conversion to integers fails.
  - <code>ZeroDivisionError</code>: Catches errors when the denominator is zero.
- <b><code>pass</code></b><b> inside </b><b><code>except</code></b><b> blocks:</b> The <code>pass</code> statement in Python is a no-operation placeholder. It is used here to ignore the exceptions caught and continue the loop without any action when these specific exceptions occur.

Overall, this code repeatedly prompts the user to enter a fraction, calculates its percentage, and prints a corresponding letter ('F', 'E') or the percentage value based on the computed percentage. If the input is invalid or causes a division by zero, it skips the error and continues to ask for new input.
</li>
</ul>

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-812f-a7b2-c3813e3b6ab6/9d51d742-f467-4d8a-b645-174faae2c7e9?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=fuel.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa8135822be1361dd7de06"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa8183b318dc7e6e5be25f"]
- **Exercise Number** — 1
- **Problem Set** — 3
- **Status** — Done
- **Tags** — ["Exceptions"]
- **date:Deadline:is_datetime** — 0
- **date:Deadline:start** — 2023-12-11
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/3/fuel/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa812fa7b2c3813e3b6ab6)
