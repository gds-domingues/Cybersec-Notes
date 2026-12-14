---
tipo: projeto
notion_id: 1c3b843c69aa812db8dcdeec2fc1426c
fonte_url: https://app.notion.com/p/1c3b843c69aa812db8dcdeec2fc1426c
titulo_original: Working 9 to 5
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Regular Expressions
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
- pset7/work/test_working.py
- pset7/work/working.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Working 9 to 5

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### test_working.py

[`pset7/work/test_working.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset7/work/test_working.py) · `14042338beb2`

```python
from working import convert
import pytest

# // Test the convert function
def test_convert():
    assert convert("9:00 AM to 5:00 PM") == "09:00 to 17:00"
    assert convert("12:00 PM to 12:00 PM") == "12:00 to 12:00"

    # // Test for Value Errors
    with pytest.raises(ValueError):
        convert("09:00 to 17:00")
    with pytest.raises(ValueError):
        convert(" to ")
    with pytest.raises(ValueError):
        convert("14:00 AM to 13:00 PM")
    with pytest.raises(ValueError):
        convert("0:00 AM to 0:00 PM")
    with pytest.raises(ValueError):
        convert("13 AM to 15 PM")
    with pytest.raises(ValueError):
        convert("0 AM to 0 PM")
    with pytest.raises(ValueError):
        convert("13:67 AM to 7:61 PM")
    with pytest.raises(ValueError):
        convert("9AM to 5PM")
    with pytest.raises(ValueError):
        convert("6:19 AM 4:20 PM")

"""
The test suite utilizes the pytest framework to verify the functionality of the convert function in the "working" module. 
The test cases cover various scenarios, including valid conversions and potential ValueErrors. 
Valid conversions, such as "9:00 AM to 5:00 PM," are asserted to result in the expected standardized format, like "09:00 to 17:00." On the other hand, 
the test cases with invalid input formats, missing components, or inconsistent time representations are expected to raise ValueError exceptions. 
This comprehensive set of test cases helps ensure the robustness and correctness of the convert 
function by evaluating its behavior across different inputs and handling potential edge cases.
"""
```

^gh-9937d2fa4ac297

### working.py

[`pset7/work/working.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset7/work/working.py) · `cd6c8a27b36f`

```python
import re

# Function to find work times in the input string
find_work_times = lambda x: re.findall(r"^\d.*\b(?= to)|(?<=to\s).*?[a-z]\b", x, re.IGNORECASE)

# Regular expressions to check if a string has minutes, hours, or both
has_mins_regex = lambda x: re.match(r"^(1[0-2]|0?[1-9]):([0-5]?[0-9])$", x)
has_hours_regex = lambda x: re.match(r"^(1[0-2]|0?[1-9])", x)

def main():
    # Prompt the user for input and print the converted working hours
    hours: str = input("Hours: ").strip()
    print(convert(hours))

# Function to handle the case where minutes are present in the time string (AM)
def handle_has_mins_AM(minutes: re.Match[str], work_hours: list[str]) -> list[str]:
    # Extract groups from the regex match
    group_1: int = int(minutes.group(1))
    group_2: int = int(minutes.group(2))

    if group_1 < 1 or group_1 > 12:
        raise ValueError

    elif group_1 == 12:
        return [*work_hours, f"00:{group_2}"]

    elif group_1 <= 9:
        return [*work_hours, f"0{group_1}:{group_2}0"]

    return [*work_hours, f"{group_1}:{group_2}0"]

# Function to handle the case where hours are present in the time string (AM)
def handle_has_hours_AM(hours: re.Match[str], work_hours: list[str]) -> list[str]:
    # Extract groups from the regex match
    group_1: int = int(hours.group(1))

    if group_1 == 12:
        return [*work_hours, f"00:00"]

    elif group_1 <= 9:
        return [*work_hours, f"0{group_1}:00"]

    return [*work_hours, f"{group_1}:00"]

# Function to handle the case where minutes are present in the time string (PM)
def handle_has_mins_PM(minutes: re.Match[str], work_hours: list[str]) -> list[str]:
    # Extract groups from the regex match
    group_1: int = int(minutes.group(1))
    group_2: int = int(minutes.group(2))

    if group_1 > 12 or group_1 < 1:
        raise ValueError

    elif group_1 == 12:
        return [*work_hours, f"12:{group_2}0"]
    return [*work_hours, f"{group_1 + 12}:{group_2}0"]

# Function to handle the case where hours are present in the time string (PM)
def handle_has_hours_PM(hours: re.Match[str], work_hours: list[str]) -> list[str]:
    # Extract groups from the regex match
    group_1: int = int(hours.group(1))

    if int(group_1) == 12:
        return [*work_hours, f"12:00"]
    return [*work_hours, f"{group_1 + 12}:00"]

# Function to handle the case when the time is in the AM period
def handle_AM(time: str, work_hours: list[str]) -> list[str]:
    if minutes := has_mins_regex(time):
        return handle_has_mins_AM(minutes, work_hours)

    elif hours := has_hours_regex(time):
        if int(time) > 12 or int(time) < 1:
            raise ValueError
        return handle_has_hours_AM(hours)
    raise ValueError

# Function to handle the case when the time is in the PM period
def handle_PM(time: str, work_hours: list[str]) -> list[str]:
    if minutes := has_mins_regex(time):
        return handle_has_mins_PM(minutes, work_hours)

    elif hours := has_hours_regex(time):
        if int(time) > 12 or int(time) < 1:
            raise ValueError
        return handle_has_hours_PM(hours)
    raise ValueError

# Main function to convert the input working hours string
def convert(s: str) -> str:
    work_hours: list[str] = []

    # Find the work times in the input string
    work_times: list = find_work_times(s)

    # Check if there are exactly 2 work times
    if len(work_times) != 2:
        raise ValueError

    # Process each work time
    for time in work_times:
        time: str = str(time).lower()

        # Check if the time is in the AM period
        if " am" in time:
            time: str = time.strip(" am")
            work_hours = handle_AM(time, work_hours)

        # Check if the time is in the PM period
        elif " pm" in time:
            time: str = time.strip(" pm")
            work_hours = handle_PM(time, work_hours)

    # Check if the converted working hours list has exactly 2 elements
    if len(work_hours) == 2:
        return f"{work_hours[0]} to {work_hours[1]}"
    raise ValueError

# Entry point of the script
if __name__ == "__main__":
    main()

"""
The Python script is designed to convert a user-input string containing working hours in a 
human-readable format (e.g., "9 am to 5 pm") into a standardized format (e.g., "09:00 to 17:00"). 
The script utilizes regular expressions to identify and extract the working hours from the input string. It then handles cases where minutes, 
hours, or both are present, considering the AM and PM periods. 
The conversion is performed by manipulating the time components and building a list of formatted working hours. 
The script provides a clear separation of concerns by using functions to handle different scenarios and maintain readability. Additionally, 
the main function interacts with the user by taking input and printing the converted working hours. 
The code aims to provide a robust solution for converting varied input formats into a consistent time representation.
"""
```

^gh-961adcddce84f0

### Material anterior da nota
<!-- fim-gds-git:fontes -->

Whereas [most countries](https://en.wikipedia.org/wiki/Date_and_time_representation_by_country#Time) use a [24-hour clock](https://en.wikipedia.org/wiki/24-hour_clock), the United States tends to use a [12-hour clock](https://en.wikipedia.org/wiki/12-hour_clock). Accordingly, instead of “09:00 to 17:00”, many Americans would say they work “9:00 AM to 5:00 PM” (or “9 AM to 5 PM”), wherein “AM” is an abbreviation for “ante meridiem” and “PM” is an abbreviation for “post meridiem”, wherein “meridiem” means midday (i.e., noon).

Just as “12:00 AM” in 12-hour format would be “00:00” in 24-hour format, so would “12:01 AM” through “12:59 AM” be “00:01” through “00:59”, respectively.

<table>
<tr>
<td>
12-Hour
</td>
<td>
24-Hour
</td>
</tr>
<tr>
<td>
12:00 AM
</td>
<td>
00:00
</td>
</tr>
<tr>
<td>
1:00 AM
</td>
<td>
01:00
</td>
</tr>
<tr>
<td>
2:00 AM
</td>
<td>
02:00
</td>
</tr>
<tr>
<td>
3:00 AM
</td>
<td>
03:00
</td>
</tr>
<tr>
<td>
4:00 AM
</td>
<td>
04:00
</td>
</tr>
<tr>
<td>
5:00 AM
</td>
<td>
05:00
</td>
</tr>
<tr>
<td>
6:00 AM
</td>
<td>
06:00
</td>
</tr>
<tr>
<td>
7:00 AM
</td>
<td>
07:00
</td>
</tr>
<tr>
<td>
8:00 AM
</td>
<td>
08:00
</td>
</tr>
<tr>
<td>
9:00 AM
</td>
<td>
09:00
</td>
</tr>
<tr>
<td>
10:00 AM
</td>
<td>
10:00
</td>
</tr>
<tr>
<td>
11:00 AM
</td>
<td>
11:00
</td>
</tr>
<tr>
<td>
12:00 PM
</td>
<td>
12:00
</td>
</tr>
<tr>
<td>
1:00 PM
</td>
<td>
13:00
</td>
</tr>
<tr>
<td>
2:00 PM
</td>
<td>
14:00
</td>
</tr>
<tr>
<td>
3:00 PM
</td>
<td>
15:00
</td>
</tr>
<tr>
<td>
4:00 PM
</td>
<td>
16:00
</td>
</tr>
<tr>
<td>
5:00 PM
</td>
<td>
17:00
</td>
</tr>
<tr>
<td>
6:00 PM
</td>
<td>
18:00
</td>
</tr>
<tr>
<td>
7:00 PM
</td>
<td>
19:00
</td>
</tr>
<tr>
<td>
8:00 PM
</td>
<td>
20:00
</td>
</tr>
<tr>
<td>
9:00 PM
</td>
<td>
21:00
</td>
</tr>
<tr>
<td>
10:00 PM
</td>
<td>
22:00
</td>
</tr>
<tr>
<td>
11:00 PM
</td>
<td>
23:00
</td>
</tr>
<tr>
<td>
12:00 AM
</td>
<td>
00:00
</td>
</tr>
</table>

In a file called <code>working.py</code>, implement a function called <code>convert</code> that expects a <code>str</code> in either of the 12-hour formats below and returns the corresponding <code>str</code> in 24-hour format (i.e., <code>9:00 to 17:00</code>). Expect that <code>AM</code> and <code>PM</code> will be capitalized (with no periods therein) and that there will be a space before each. Assume that these times are representative of actual times, not necessarily 9:00 AM and 5:00 PM specifically.

- <code>9:00 AM to 5:00 PM</code>
- <code>9 AM to 5 PM</code>

Raise a <code>ValueError</code> instead if the input to <code>convert</code> is not in either of those formats or if either time is invalid (e.g., <code>12:60 AM</code>, <code>13:00 PM</code>, etc.). But do not assume that someone’s hours will start ante meridiem and end post meridiem; someone might work late and even long hours (e.g., <code>5:00 PM to 9:00 AM</code>).

Structure <code>working.py</code> as follows, wherein you’re welcome to modify <code>main</code> and/or implement other functions as you see fit, but you may not import any other libraries. You’re welcome, but not required, to use <code>re</code> and/or <code>sys</code>.

```py
import re
import sys

def main():
    print(convert(input("Hours: ")))

def convert(s):
    ...

...

if __name__ == "__main__":
    main()
```

Either before or after you implement <code>convert</code> in <code>working.py</code>, additionally implement, in a file called <code>test_working.py</code>, <b>three or more</b> functions that collectively test your implementation of <code>convert</code> thoroughly, each of whose names should begin with <code>test_</code> so that you can execute your tests with:

```py
pytest test_working.py
```

- Recall that the <code>re</code> module comes with quite a few functions, per [docs.python.org/3/library/re.html](https://docs.python.org/3/library/re.html), including <code>search</code>.
- Recall that regular expressions support quite a few special characters, per [docs.python.org/3/library/re.html#regular-expression-syntax](https://docs.python.org/3/library/re.html#regular-expression-syntax).
- Because backslashes in regular expressions could be mistaken for escape sequences (like <code>\n</code>), best to use [Python’s raw string notation for regular expression patterns](https://docs.python.org/3/library/re.html#module-re), else <code>pytest</code> will warn with <code>DeprecationWarning: invalid escape sequence</code>. Just as format strings are prefixed with <code>f</code>, so are raw strings prefixed with <code>r</code>. For instance, instead of <code>"harvard\.edu"</code>, use <code>r"harvard\.edu"</code>.
- Note that <code>re.search</code>, if passed a pattern with “capturing groups” (i.e., parentheses), returns a “match object,” per [docs.python.org/3/library/re.html#match-objects](https://docs.python.org/3/library/re.html#match-objects), wherein matches are 1-indexed, which you can access individually with <code>group</code>, per [docs.python.org/3/library/re.html#re.Match.group](https://docs.python.org/3/library/re.html#re.Match.group), or collectively with <code>groups</code>, per [docs.python.org/3/library/re.html#re.Match.groups](https://docs.python.org/3/library/re.html#re.Match.groups).
- Note that you can format an <code>int</code> with leading zeroes with code like

```py
print(f"{n:02}")
```

wherein, if <code>n</code> is a single digit, it will be prefixed with one <code>0</code>, per [docs.python.org/3/library/string.html#format-string-syntax](https://docs.python.org/3/library/string.html#format-string-syntax).

Solved code below (working.py):

```javascript
import re

find_work_times = lambda x: re.findall(r"^\d.*\b(?= to)|(?<=to\s).*?[a-z]\b", x, re.IGNORECASE)
has_mins_regex = lambda x: re.match(r"^(1[0-2]|0?[1-9]):([0-5]?[0-9])$", x)
has_hours_regex = lambda x: re.match(r"^(1[0-2]|0?[1-9])", x)

def main():
    hours: str = input("Hours: ").strip()
    print(convert(hours))

def handle_has_mins_AM(minutes: re.Match[str], work_hours: list[str]) -> list[str]:

    group_1: int = int(minutes.group(1))
    group_2: int = int(minutes.group(2))

    if group_1 < 1 or group_1 > 12:
        raise ValueError

    elif group_1 == 12:
        return [*work_hours, f"00:{group_2}"]

    elif group_1 <= 9:
        return [*work_hours, f"0{group_1}:{group_2}0"]

    return [*work_hours, f"{group_1}:{group_2}0"]

def handle_has_hours_AM(hours: re.Match[str], work_hours: list[str]) -> list[str]:
    group_1: int = int(hours.group(1))

    if group_1 == 12:
        return [*work_hours, f"00:00"]

    elif group_1 <= 9:
        return [*work_hours, f"0{group_1}:00"]

    return [*work_hours, f"{group_1}:00"]

def handle_has_mins_PM(minutes: re.Match[str], work_hours: list[str]) -> list[str]:

    group_1: int = int(minutes.group(1))
    group_2: int = int(minutes.group(2))

    if group_1 > 12 or group_1 < 1:
        raise ValueError

    elif group_1 == 12:
        return [*work_hours, f"12:{group_2}0"]
    return [*work_hours, f"{group_1 + 12}:{group_2}0"]

def handle_has_hours_PM(hours: re.Match[str], work_hours: list[str]) -> list[str]:
    group_1: int = int(hours.group(1))

    if int(group_1) == 12:
        return [*work_hours, f"12:00"]
    return [*work_hours, f"{group_1 + 12}:00"]

def handle_AM(time: str, work_hours: list[str]) -> list[str]:

    if minutes := has_mins_regex(time):
        return handle_has_mins_AM(minutes, work_hours)

    elif hours := has_hours_regex(time):

        if int(time) > 12 or int(time) < 1:
            raise ValueError
        # // Else, handle the time
        return handle_has_hours_AM(hours)
    raise ValueError

def handle_PM(time: str, work_hours: list[str]) -> list[str]:

    if minutes := has_mins_regex(time):
        return handle_has_mins_PM(minutes, work_hours)

    elif hours := has_hours_regex(time):

        if int(time) > 12 or int(time) < 1:
            raise ValueError

        return handle_has_hours_PM(hours)
    raise ValueError

def convert(s: str) -> str:

    work_hours: list[str] = []

    work_times: list = find_work_times(s)

    if len(work_times) > 2 or len(work_times) < 2:
        raise ValueError

    for time in work_times:
        time: str = str(time).lower()

        if " am" in time:
            time: str = time.strip(" am")
            work_hours = handle_AM(time, work_hours)

        elif " pm" in time:
            time: str = time.strip(" pm")
            work_hours = handle_PM(time, work_hours)

    if len(work_hours) == 2:
        return f"{work_hours[0]} to {work_hours[1]}"
    raise ValueError

if __name__ == "__main__":
    main()
```

test\_working.py:

```py
from working import convert
import pytest

# // Test the convert function
def test_convert():
    assert convert("9:00 AM to 5:00 PM") == "09:00 to 17:00"
    assert convert("12:00 PM to 12:00 PM") == "12:00 to 12:00"

    # // Test for Value Errors
    with pytest.raises(ValueError):
        convert("09:00 to 17:00")
    with pytest.raises(ValueError):
        convert(" to ")
    with pytest.raises(ValueError):
        convert("14:00 AM to 13:00 PM")
    with pytest.raises(ValueError):
        convert("0:00 AM to 0:00 PM")
    with pytest.raises(ValueError):
        convert("13 AM to 15 PM")
    with pytest.raises(ValueError):
        convert("0 AM to 0 PM")
    with pytest.raises(ValueError):
        convert("13:67 AM to 7:61 PM")
    with pytest.raises(ValueError):
        convert("9AM to 5PM")
    with pytest.raises(ValueError):
        convert("6:19 AM 4:20 PM")
```

Explanation:<br />

Certainly! Let's break down the provided Python code into more details:

### <b>1. Regular Expression Definitions:</b>

```py
import re
```

This line imports the <b><code>re</code></b> module, which provides support for regular expressions.

```py
find_work_times = lambda x: re.findall(r"^\d.*\b(?= to)|(?<=to\s).*?[a-z]\b", x, re.IGNORECASE)
```

Here, a lambda function named <b><code>find_work_times</code></b> is defined. It uses the <b><code>re.findall</code></b> method to search for patterns in the input string <b><code>x</code></b>. The regular expression <b><code>r"^\d.*\b(?= to)|(?<=to\s).*?[a-z]\b"</code></b> is used to find work times in the input string. Let's break down the regular expression:

- <b><code>^\d.*\b(?= to)</code></b>: Matches a sequence of digits at the beginning of the string, followed by a word boundary <b><code>\b</code></b> and a positive lookahead <b><code>(?= to)</code></b> for the substring " to".
- <b><code>|</code></b>: OR operator, allowing for an alternative pattern.
- <b><code>(?<=to\s).*?[a-z]\b</code></b>: Matches any sequence of characters after "to" followed by a space <b><code>\s</code></b> using a positive lookbehind <b><code>(?<=to\s)</code></b>, followed by any character <b><code>.*?</code></b> until a lowercase letter <b><code>[a-z]</code></b> is encountered, and a word boundary <b><code>\b</code></b>.

### <b>2. Lambda Functions for Regex Matching:</b>

```py
has_mins_regex = lambda x: re.match(r"^(1[0-2]|0?[1-9]):([0-5]?[0-9])$", x)
has_hours_regex = lambda x: re.match(r"^(1[0-2]|0?[1-9])", x)
```

These lambda functions, <b><code>has_mins_regex</code></b> and <b><code>has_hours_regex</code></b>, are defined to check whether a given string matches the patterns for minutes and hours, respectively. They use regular expressions to enforce the following patterns:

- <b><code>^(1[0-2]|0?[1-9]):([0-5]?[0-9])$</code></b>: Matches the format for minutes in HH:MM where hours are in the range of 0-12 and minutes are in the range of 0-59.
- <b><code>^(1[0-2]|0?[1-9])</code></b>: Matches the format for hours in HH where hours are in the range of 0-12.

### <b>3. Handling Functions for Different Cases:</b>

Several functions are defined to handle different cases for hours and minutes in both AM and PM formats. For example:

```py
def handle_has_mins_AM(minutes: re.Match[str], work_hours: list[str]) -> list[str]:
    # ... (details inside the function)
```

These functions receive a match object (<b><code>minutes</code></b> or <b><code>hours</code></b>) and a list of <b><code>work_hours</code></b>. They handle different cases based on the AM or PM format, convert the time as needed, and update the <b><code>work_hours</code></b> list.

### <b>4. Main Function:</b>

```py
def main():
    hours: str = input("Hours: ").strip()
    print(convert(hours))
```

The <b><code>main</code></b> function prompts the user to input working hours, strips leading and trailing whitespaces, calls the <b><code>convert</code></b> function, and prints the result.

### <b>5. Convert Function:</b>

```py
def convert(s: str) -> str:
```

The <b><code>convert</code></b> function is responsible for processing the input string, extracting work times, determining whether it's AM or PM, and calling the appropriate handling functions. The result is a formatted string indicating the working hours.

### <b>6. Executing the Program:</b>

```py
if __name__ == "__main__":
    main()
```

This block checks whether the script is being run as the main module and, if so, executes the <b><code>main</code></b> function.

In summary, the script is designed to handle user input representing working hours, parse and convert them into a standardized format, and raise <b><code>ValueError</code></b> for invalid inputs. Regular expressions and lambda functions are used for pattern matching and extraction, and the code is organized into functions for better readability and maintainability.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-812d-b8dc-deec2fc1426c/2c56c21f-4bed-46c2-90be-4c6afda3fcc8?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=working.py", "notion-file-block://1c3b843c-69aa-812d-b8dc-deec2fc1426c/4a22a012-183f-411a-8e13-d2be611fe6d7?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=test_working.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa81b2820ef2906d957f45"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa817f8936ef6304c436de"]
- **Exercise Number** — 3
- **Problem Set** — 7
- **Status** — Done
- **Tags** — ["Regular Expressions"]
- **date:Deadline:is_datetime** — 0
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/7/working/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa812db8dcdeec2fc1426c)
