---
tipo: projeto
notion_id: 1c3b843c69aa817696c0d38534f1c758
fonte_url: https://app.notion.com/p/1c3b843c69aa817696c0d38534f1c758
titulo_original: Refueling
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Unit Tests
ultima_edicao_origem: '2025-03-27T17:39:22.975Z'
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
- pset5/test_fuel/fuel.py
- pset5/test_fuel/test_fuel.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Refueling

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### fuel.py

[`pset5/test_fuel/fuel.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset5/test_fuel/fuel.py) · `e6d5fc0f820f`

```python
def main():
    # Get user input for the fraction
    fraction = input('Fraction: ')
    
    # Call the convert function to convert the fraction to a percentage
    percentage = convert(fraction)
    
    # Call the gauge function to categorize the percentage and return the result
    result = gauge(percentage)
    
    # Print the result
    print(result)

def convert(fraction):
    # Split the fraction into numerator and denominator
    x, y = fraction.split('/')
    
    # Convert the numerator and denominator to integers
    x = int(x)
    y = int(y)
    
    # Calculate the percentage and round it
    p = round((x / y) * 100)
    
    # Convert the percentage to an integer and return it
    return int(p)

def gauge(percentage):
    # Categorize the percentage based on certain conditions
    if percentage >= 99:
        return 'F'
    elif percentage <= 1:
        return 'E'
    else:
        # Return the formatted percentage as a string
        return f'{percentage}%'

if __name__ == "__main__":
    main()

"""
This script calculates the percentage of a given fraction and then categorizes it as 'F' if it's greater than or equal to 99%, 
'E' if it's less than or equal to 1%, or returns the formatted percentage as a string otherwise.
"""
```

^gh-74252a10b5bc8f

### test_fuel.py

[`pset5/test_fuel/test_fuel.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset5/test_fuel/test_fuel.py) · `437749440346`

```python
# Import the necessary modules and functions for testing
from fuel import convert, gauge
import pytest

# Test cases for the convert function
def test_convert():
    # Check valid conversions
    assert convert('1/4') == 25
    assert convert('100/100') == 100

    # Check for ValueError when providing non-integer values
    with pytest.raises(ValueError):
        convert("three/four")

    # Check for ZeroDivisionError when dividing by zero
    with pytest.raises(ZeroDivisionError):
        convert("4/0")

# Test cases for the gauge function
def test_gauge():
    # Check the categorization of percentages
    assert gauge(25) == "25%"
    assert gauge(1) == "E"
    assert gauge(99) == "F"

"""
In these tests, pytest.raises is used to check if the expected exceptions (ValueError and ZeroDivisionError) are raised for specific inputs. 
The other assertions verify that the functions produce the expected results for valid input.
"""
```

^gh-314c89470226c0

### Material anterior da nota
<!-- fim-gds-git:fontes -->

In a file called <code>fuel.py</code>, reimplement [Fuel Gauge](https://cs50.harvard.edu/python/2022/psets/3/fuel/) from [Problem Set 3](https://cs50.harvard.edu/python/2022/psets/3/), restructuring your code per the below, wherein:

- <code>convert</code> expects a <code>str</code> in <code>X/Y</code> format as input, wherein each of <code>X</code> and <code>Y</code> is an integer, and returns that fraction as a percentage rounded to the nearest <code>int</code> between <code>0</code> and <code>100</code>, inclusive. If <code>X</code> and/or <code>Y</code> is not an integer, or if <code>X</code> is greater than <code>Y</code>, then <code>convert</code> should raise a <code>ValueError</code>. If <code>Y</code> is <code>0</code>, then <code>convert</code> should raise a <code>ZeroDivisionError</code>.
- <code>gauge</code> expects an <code>int</code> and returns a <code>str</code> that is:
  - <code>"E"</code> if that <code>int</code> is less than or equal to <code>1</code>,
  - <code>"F"</code> if that <code>int</code> is greater than or equal to <code>99</code>,
  - and <code>"Z%"</code> otherwise, wherein <code>Z</code> is that same <code>int</code>

  ```py
  def main():
      ...

  def convert(fraction):
      ...

  def gauge(percentage):
      ...

  if __name__ == "__main__":
      main()
  ```

  

  Then, in a file called <code>test_fuel.py</code>, implement <b>two or more</b> functions that collectively test your implementations of <code>convert</code> and <code>gauge</code> thoroughly, each of whose names should begin with <code>test_</code> so that you can execute your tests with:
  

  ```py
  pytest test_fuel.py
  ```

  

  Be sure to include
  

  ```py
  import fuel
  ```

  

  or
  

  ```py
  from fuel import convert, gauge
  ```

  - atop <code>test_fuel.py</code> so that you can call <code>convert</code> and <code>gauge</code> in your tests.
  - Take care to <code>return</code>, not <code>print</code>, an <code>int</code> in <code>convert</code> and a <code>str</code> in <code>gauge</code>. Only <code>main</code> should call <code>print</code>.
  - Note that you can check with <code>pytest</code> whether a function has raised an exception, per [docs.pytest.org/en/latest/how-to/assert.html#assertions-about-expected-exceptions](https://docs.pytest.org/en/latest/how-to/assert.html#assertions-about-expected-exceptions).

  

  

  Solved code below (fuel.py):
  

  ```py
  def main():
      fraction = input('Fraction: ')
      a = convert(fraction)
      b = gauge(a)
      return b

  def convert(fraction):

            x, y = fraction.split('/')
            x = int(x)
            y = int(y)
            p = round((x/y)*100)
            p = int(p)
            return p

  def gauge(percentage):
            
            if percentage >= 99:
              return 'F'
            elif percentage <= 1:
              return 'E'
            else:
              return (f'{percentage}%')

  if __name__ == "__main__":
      main()
  ```

  

  Solved code below:
  

  ```py
  from fuel import convert, gauge
  import pytest

  def test_fuel():

      assert convert('1/4') == 25
      assert convert('100/100') == 100

      with pytest.raises(ValueError):
          convert("three/four")

      with pytest.raises(ZeroDivisionError):
          convert("4/0")

  def test_gauge():
      assert gauge(25) == "25%"
      assert gauge(1) == "E"
      assert gauge(99) == "F"
  ```

  

  Explanation:
  

  

  This Python code defines two test functions using the <b><code>pytest</code></b> testing framework. The tests are related to functions named <b><code>convert</code></b> and <b><code>gauge</code></b> from a module named <b><code>fuel</code></b>.
  

  

  Here's a breakdown of each function and its associated tests:
  

  1. <b><code>test_fuel()</code></b><b> function:</b>
     - <b><code>assert convert('1/4') == 25</code></b>: This assertion checks if the result of calling the <b><code>convert</code></b> function with the argument '1/4' is equal to 25.
     - <b><code>assert convert('100/100') == 100</code></b>: This assertion checks if the result of calling the <b><code>convert</code></b> function with the argument '100/100' is equal to 100.
     - <b><code>with pytest.raises(ValueError): convert("three/four")</code></b>: This block tests whether calling <b><code>convert</code></b> with the argument 'three/four' raises a <b><code>ValueError</code></b> exception.
     - <b><code>with pytest.raises(ZeroDivisionError): convert("4/0")</code></b>: This block tests whether calling <b><code>convert</code></b> with the argument '4/0' raises a <b><code>ZeroDivisionError</code></b> exception.
  2. <b><code>test_gauge()</code></b><b> function:</b>
     - <b><code>assert gauge(25) == "25%"</code></b>: This assertion checks if the result of calling the <b><code>gauge</code></b> function with the argument 25 is equal to the string '25%'.
     - <b><code>assert gauge(1) == "E"</code></b>: This assertion checks if the result of calling the <b><code>gauge</code></b> function with the argument 1 is equal to the string 'E'.
     - <b><code>assert gauge(99) == "F"</code></b>: This assertion checks if the result of calling the <b><code>gauge</code></b> function with the argument 99 is equal to the string 'F'.

  

  In summary, these test functions use assertions to verify that the <b><code>convert</code></b> and <b><code>gauge</code></b> functions from the <b><code>fuel</code></b> module behave as expected under different scenarios. If any assertion fails, it indicates a potential issue in the implementation of these functions. The <b><code>pytest.raises</code></b> blocks are used to check if specific exceptions are raised under certain conditions.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-8176-96c0-d38534f1c758/fe482142-bb89-441c-9372-80ba89defb0f?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=fuel.py", "notion-file-block://1c3b843c-69aa-8176-96c0-d38534f1c758/f165b835-82b1-435a-8f1c-d56f1946b6b6?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=test_fuel.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa816eb1d6d3ca61050e37"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa817e9999cc26f972c155"]
- **Exercise Number** — 4
- **Problem Set** — 5
- **Status** — Done
- **Tags** — ["Unit Tests"]
- **date:Deadline:is_datetime** — 0
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/5/test_fuel/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa817696c0d38534f1c758)
