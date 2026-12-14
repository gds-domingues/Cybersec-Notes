---
tipo: projeto
notion_id: 1c3b843c69aa818db92cc898508032c3
fonte_url: https://app.notion.com/p/1c3b843c69aa818db92cc898508032c3
titulo_original: Seasons of Love
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Objected-Oriented
ultima_edicao_origem: '2025-03-27T17:39:22.982Z'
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
- pset8/seasons/seasons.py
- pset8/seasons/test_seasons.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Seasons of Love

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### seasons.py

[`pset8/seasons/seasons.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset8/seasons/seasons.py) · `ef4c2cd948dd`

```python
from datetime import date, datetime  # Import necessary modules for handling dates and times
import sys  # Import the sys module for system-related functionality
import math  # Import the math module for basic arithmetic operations
import inflect  # Import the inflect module for converting numbers to words

p = inflect.engine()  # Create an inflect engine instance for number-to-words conversion

def get_user_date_of_birth():
    # Function to prompt the user for their date of birth and return it as a datetime.date object
    user_date_str = input("Enter your date of birth in YYYY-MM-DD format: ")
    try:
        user_date = datetime.strptime(user_date_str, '%Y-%m-%d').date()  # Convert input string to datetime.date
        return user_date
    except ValueError:
        sys.exit('Invalid date format. Please enter the date in YYYY-MM-DD format.')  # Exit the program if the format is invalid

def calculate_age_in_minutes(user_date):
    # Function to calculate the user's age in minutes based on their date of birth
    today = date.today()
    birth_datetime = datetime.combine(user_date, datetime.min.time())
    today_datetime = datetime.combine(today, datetime.min.time())
    age_difference = today_datetime - birth_datetime
    age_in_minutes = math.ceil(age_difference.total_seconds() / 60)  # Calculate age in minutes, rounding up
    return age_in_minutes

def convert_minutes_to_words(minutes):
    # Function to convert the given number of minutes to words using the inflect module
    words = p.number_to_words(minutes)
    words_without_and = words.replace(' and ', ' ')  # Remove 'and' from the word representation
    return words_without_and.capitalize()  # Capitalize the result

def main():
    # Main function to execute the program
    user_date_of_birth = get_user_date_of_birth()  # Get the user's date of birth
    age_in_minutes = calculate_age_in_minutes(user_date_of_birth)  # Calculate age in minutes
    age_in_words = convert_minutes_to_words(age_in_minutes)  # Convert age in minutes to words
    print(f"{age_in_words} minutes")  # Print the result in the format "X minutes", where X is the age in words

if __name__ == "__main__":
    main()  # Execute the main function if the script is run as the main program

"""
This Python script calculates and prints the user's age in minutes. 
It uses the datetime module to handle date and time operations, the inflect module to convert numbers to words, 
and basic arithmetic with the math module. The script begins by prompting the user to enter their date of birth in the 'YYYY-MM-DD' format, 
converting the input string to a datetime.date object. 
It then calculates the age in minutes by finding the difference between the current date and time and the user's birth date and time. 
The age in minutes is then converted to words using the inflect module, and the final result is printed in the format "X minutes," where X is the age in words. 
If the user enters an invalid date format, the program exits with an error message. 
The script is wrapped in a main() function, and the main block ensures that the script runs when executed as the main program.
"""
```

^gh-a59d21488b0ffa

### test_seasons.py

[`pset8/seasons/test_seasons.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset8/seasons/test_seasons.py) · `2cca47cb353c`

```python
# Import the convert_minutes_to_words function from the 'seasons' module for testing
from seasons import convert_minutes_to_words

def test_seasons():
    # Test cases for the convert_minutes_to_words function

    # Test case 1: 15266880 minutes should be converted to "Fifteen million, two hundred sixty-six thousand, eight hundred eighty minutes"
    assert convert_minutes_to_words(15266880) == "Fifteen million, two hundred sixty-six thousand, eight hundred eighty minutes"

    # Test case 2: 12592800 minutes should be converted to "Twelve million, five hundred ninety-two thousand, eight hundred minutes"
    assert convert_minutes_to_words(12592800) == "Twelve million, five hundred ninety-two thousand, eight hundred minutes"

    # Test case 3: 17370720 minutes should be converted to "Seventeen million, three hundred seventy thousand, seven hundred twenty minutes"
    assert convert_minutes_to_words(17370720) == "Seventeen million, three hundred seventy thousand, seven hundred twenty minutes"

    # Test case 4: Test invalid date input, expecting "Invalid Date" as the result
    assert convert_minutes_to_words(29, 1, 2983) == "Invalid Date"

"""
The code imports the convert_minutes_to_words function from the 'seasons' module.
The test_seasons function is defined to contain test cases for the imported function.
Test case 1 checks if the function correctly converts 15266880 minutes to its word representation.
Test case 2 checks if the function correctly converts 12592800 minutes to its word representation.
Test case 3 checks if the function correctly converts 17370720 minutes to its word representation.
Test case 4 checks the behavior of the function when provided with an invalid date input (29, 1, 2983), expecting the result "Invalid Date".
These test cases serve to verify the correctness and expected behavior of the convert_minutes_to_words function for different input scenarios.
"""
```

^gh-f932e2e4fb4be5

### Material anterior da nota
<!-- fim-gds-git:fontes -->

Assuming there are 365 days in a year, there are 365×24×60=525,600 minutes in that same year (because there are 24 hours in a day and 60 minutes in an hour). But how many minutes are there in two or more years? Well, it depends on how many of those are [leap years](https://en.wikipedia.org/wiki/Leap_year) with 366 days, per the [Gregorian calendar](https://en.wikipedia.org/wiki/Gregorian_calendar), as some of them could have 1×24×60=1,440 additional minutes. In fact, how many minutes has it been since you were born? Well, that, too, depends on how many leap years there have been since! There is an [algorithm](https://en.wikipedia.org/wiki/Leap_year#Algorithm) for such, but let’s not reinvent that wheel. Let’s use a library instead. Fortunately, Python comes with a <code>datetime</code> module that has a class called <code>date</code> that can help, per [docs.python.org/3/library/datetime.html#date-objects](https://docs.python.org/3/library/datetime.html#date-objects).

In a file called <code>seasons.py</code>, implement a program that prompts the user for their date of birth in <code>YYYY-MM-DD</code> format and then <s>sings</s> prints how old they are in minutes, rounded to the nearest integer, using English words instead of numerals, just like the song from <i>Rent</i>, without any <code>and</code> between words. Since a user might not know the time at which they were born, assume, for simplicity, that the user was born at midnight (i.e., 00:00:00) on that date. And assume that the current time is also midnight. In other words, even if the user runs the program at noon, assume that it’s actually midnight, on the same date. Use <code>datetime.date.today</code> to get today’s date, per [docs.python.org/3/library/datetime.html#datetime.date.today](https://docs.python.org/3/library/datetime.html#datetime.date.today).

Structure your program per the below, not only with a <code>main</code> function but also with one or more other functions as well:

```py
from datetime import date

def main():
    ...

...

if __name__ == "__main__":
    main()
```

You’re welcome to import other (built-in) libraries, or any that are specified in the below hints. Exit via <code>sys.exit</code> if the user does not input a date in <code>YYYY-MM-DD</code> format. Ensure that your program will not raise any exceptions.

Either before or after you implement <code>seasons.py</code>, additionally implement, in a file called <code>test_seasons.py</code>, <b>one or more</b> functions that test your implementation of any functions besides <code>main</code> in <code>seasons.py</code> thoroughly, each of whose names should begin with <code>test_</code> so that you can execute your tests with:

<code>pytest test_seasons.py</code>

- Note that the <code>date</code> class comes with quite a few methods and “supported operations,” per [docs.python.org/3/library/datetime.html#date-objects](https://docs.python.org/3/library/datetime.html#date-objects). In particular, the class implements <code>__sub__</code>, per [docs.python.org/3/library/operator.html#operator.\_\_sub\_\_](https://docs.python.org/3/library/operator.html#operator.__sub__), overloading  in such a way that subtracting one <code>date</code> object from another returns a <code>timedelta</code> object, which itself comes with several (read-only) “instance attributes,” per [docs.python.org/3/library/datetime.html#timedelta-objects](https://docs.python.org/3/library/datetime.html#timedelta-objects).
- Note that the <code>inflect</code> module comes with quite a few methods, per [pypi.org/project/inflect](https://pypi.org/project/inflect/). You can install it with:
  

  <code>pip install inflect</code>
  

  

  Solved code below (seasons.py):
  

  ```py
  from datetime import date, datetime
  import sys
  import math
  import inflect

  p = inflect.engine()

  def get_user_date_of_birth():
      user_date_str = input("Enter your date of birth in YYYY-MM-DD format: ")
      try:
          user_date = datetime.strptime(user_date_str, '%Y-%m-%d').date()
          return user_date
      except ValueError:
          sys.exit('Invalid date format. Please enter the date in YYYY-MM-DD format.')

  def calculate_age_in_minutes(user_date):
      today = date.today()
      birth_datetime = datetime.combine(user_date, datetime.min.time())
      today_datetime = datetime.combine(today, datetime.min.time())
      age_difference = today_datetime - birth_datetime
      age_in_minutes = math.ceil(age_difference.total_seconds() / 60)
      return age_in_minutes

  def convert_minutes_to_words(minutes):
      words = p.number_to_words(minutes)
      words_without_and = words.replace(' and ', ' ')
      return words_without_and.capitalize()

  def main():
      user_date_of_birth = get_user_date_of_birth()
      age_in_minutes = calculate_age_in_minutes(user_date_of_birth)
      age_in_words = convert_minutes_to_words(age_in_minutes)
      print(f"{age_in_words} minutes")

  if __name__ == "__main__":
      main()
  ```

  

  test\_seasons.py:
  

  ```py
  from seasons import convert_minutes_to_words

  def test_seasons():
      assert convert_minutes_to_words(15266880) == "Fifteen million, two hundred sixty-six thousand, eight hundred eighty minutes"
      assert convert_minutes_to_words(12592800) == "Twelve million, five hundred ninety-two thousand, eight hundred minutes"
      assert convert_minutes_to_words(17370720) == "Seventeen million, three hundred seventy thousand, seven hundred twenty minutes"
      assert convert_minutes_to_words(29, 1, 2983) == "Invalid Date"
  ```

  

  Explanation:
  

  

  <b>seasons.py:</b>
  

  - <b>Libraries Imported:</b>
    - <b><code>datetime</code></b>: Used for working with dates and times.
    - <b><code>sys</code></b>: Provides access to some variables used or maintained by the Python interpreter.
    - <b><code>math</code></b>: Provides mathematical functions.
    - <b><code>inflect</code></b>: A library for converting numbers to words.
  - <b>Functions:</b>
    - <b><code>get_user_date_of_birth</code></b>: Takes user input for the date of birth in the format 'YYYY-MM-DD', converts it to a <b><code>datetime.date</code></b> object, and handles exceptions for invalid input.
    - <b><code>calculate_age_in_minutes</code></b>: Calculates the age of the user in minutes based on their date of birth using <b><code>datetime</code></b> and <b><code>math</code></b>.
    - <b><code>convert_minutes_to_words</code></b>: Converts a given number of minutes into words using the <b><code>inflect</code></b> library, manipulating the output to remove the word "and."
    - <b><code>main</code></b>: Orchestrates the main execution flow, taking user input, calculating age in minutes, converting to words, and printing the result.
  - <b>Execution Check:</b>
    - The <b><code>main</code></b> function is executed only if the script is run directly (<b><code>__name__ == "__main__"</code></b>).

  

  <b>test\_seasons.py:</b>
  

  - <b>Libraries Imported:</b>
    - No additional libraries imported.
  - <b>Test Function:</b>
    - <b><code>test_seasons</code></b>: Contains multiple <b><code>assert</code></b> statements to check whether the <b><code>convert_minutes_to_words</code></b> function produces the expected output for different input values.
    - Input values are chosen to cover various scenarios, including typical age values in minutes and an invalid date.

  

  These files together create a program that interacts with the user to get their date of birth, calculates their age in minutes, converts that duration into words, and prints the result. The test file ensures that the conversion function works as expected under different conditions.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-818d-b92c-c898508032c3/c1817f23-0d96-4c08-b57c-ff922e5a1b37?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=seasons.py", "notion-file-block://1c3b843c-69aa-818d-b92c-c898508032c3/dcb07235-1e9d-4c43-acd8-d39ab1783a87?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=test_seasons.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa81b4a40fda5956e5cccf"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa817bae23f2cdf2fc12f4"]
- **Exercise Number** — 1
- **Problem Set** — 8
- **Status** — Done
- **Tags** — ["Objected-Oriented"]
- **date:Deadline:is_datetime** — 0
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/8/seasons/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa818db92cc898508032c3)
