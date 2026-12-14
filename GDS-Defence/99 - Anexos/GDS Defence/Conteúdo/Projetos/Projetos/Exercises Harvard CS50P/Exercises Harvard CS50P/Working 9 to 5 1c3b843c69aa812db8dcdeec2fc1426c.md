# Working 9 to 5

Tags: Regular Expressions
.py/file: ../../../../../../attachments/2c56c21f-4bed-46c2-90be-4c6afda3fcc8/working.py, ../../../../../../attachments/4a22a012-183f-411a-8e13-d2be611fe6d7/test_working.py
Exercise Number: 3
Problem Set: 7
Status: Done
URL: https://cs50.harvard.edu/python/2022/psets/7/working/

Whereas [most countries](https://en.wikipedia.org/wiki/Date_and_time_representation_by_country#Time) use a [24-hour clock](https://en.wikipedia.org/wiki/24-hour_clock), the United States tends to use a [12-hour clock](https://en.wikipedia.org/wiki/12-hour_clock). Accordingly, instead of “09:00 to 17:00”, many Americans would say they work “9:00 AM to 5:00 PM” (or “9 AM to 5 PM”), wherein “AM” is an abbreviation for “ante meridiem” and “PM” is an abbreviation for “post meridiem”, wherein “meridiem” means midday (i.e., noon).

Just as “12:00 AM” in 12-hour format would be “00:00” in 24-hour format, so would “12:01 AM” through “12:59 AM” be “00:01” through “00:59”, respectively.

| 12-Hour | 24-Hour |
| --- | --- |
| 12:00 AM | 00:00 |
| 1:00 AM | 01:00 |
| 2:00 AM | 02:00 |
| 3:00 AM | 03:00 |
| 4:00 AM | 04:00 |
| 5:00 AM | 05:00 |
| 6:00 AM | 06:00 |
| 7:00 AM | 07:00 |
| 8:00 AM | 08:00 |
| 9:00 AM | 09:00 |
| 10:00 AM | 10:00 |
| 11:00 AM | 11:00 |
| 12:00 PM | 12:00 |
| 1:00 PM | 13:00 |
| 2:00 PM | 14:00 |
| 3:00 PM | 15:00 |
| 4:00 PM | 16:00 |
| 5:00 PM | 17:00 |
| 6:00 PM | 18:00 |
| 7:00 PM | 19:00 |
| 8:00 PM | 20:00 |
| 9:00 PM | 21:00 |
| 10:00 PM | 22:00 |
| 11:00 PM | 23:00 |
| 12:00 AM | 00:00 |

In a file called `working.py`, implement a function called `convert` that expects a `str` in either of the 12-hour formats below and returns the corresponding `str` in 24-hour format (i.e., `9:00 to 17:00`). Expect that `AM` and `PM` will be capitalized (with no periods therein) and that there will be a space before each. Assume that these times are representative of actual times, not necessarily 9:00 AM and 5:00 PM specifically.

- `9:00 AM to 5:00 PM`
- `9 AM to 5 PM`

Raise a `ValueError` instead if the input to `convert` is not in either of those formats or if either time is invalid (e.g., `12:60 AM`, `13:00 PM`, etc.). But do not assume that someone’s hours will start ante meridiem and end post meridiem; someone might work late and even long hours (e.g., `5:00 PM to 9:00 AM`).

Structure `working.py` as follows, wherein you’re welcome to modify `main` and/or implement other functions as you see fit, but you may not import any other libraries. You’re welcome, but not required, to use `re` and/or `sys`.

```python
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

Either before or after you implement `convert` in `working.py`, additionally implement, in a file called `test_working.py`, **three or more** functions that collectively test your implementation of `convert` thoroughly, each of whose names should begin with `test_` so that you can execute your tests with:

```python
pytest test_working.py
```

- Recall that the `re` module comes with quite a few functions, per [docs.python.org/3/library/re.html](https://docs.python.org/3/library/re.html), including `search`.
- Recall that regular expressions support quite a few special characters, per [docs.python.org/3/library/re.html#regular-expression-syntax](https://docs.python.org/3/library/re.html#regular-expression-syntax).
- Because backslashes in regular expressions could be mistaken for escape sequences (like `\n`), best to use [Python’s raw string notation for regular expression patterns](https://docs.python.org/3/library/re.html#module-re), else `pytest` will warn with `DeprecationWarning: invalid escape sequence`. Just as format strings are prefixed with `f`, so are raw strings prefixed with `r`. For instance, instead of `"harvard\.edu"`, use `r"harvard\.edu"`.
- Note that `re.search`, if passed a pattern with “capturing groups” (i.e., parentheses), returns a “match object,” per [docs.python.org/3/library/re.html#match-objects](https://docs.python.org/3/library/re.html#match-objects), wherein matches are 1-indexed, which you can access individually with `group`, per [docs.python.org/3/library/re.html#re.Match.group](https://docs.python.org/3/library/re.html#re.Match.group), or collectively with `groups`, per [docs.python.org/3/library/re.html#re.Match.groups](https://docs.python.org/3/library/re.html#re.Match.groups).
- Note that you can format an `int` with leading zeroes with code like

```python
print(f"{n:02}")
```

wherein, if `n` is a single digit, it will be prefixed with one `0`, per [docs.python.org/3/library/string.html#format-string-syntax](https://docs.python.org/3/library/string.html#format-string-syntax).

Solved code below (working.py):

```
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

test_working.py:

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
```

Explanation:

Certainly! Let's break down the provided Python code into more details:

### **1. Regular Expression Definitions:**

```python
import re
```

This line imports the **`re`** module, which provides support for regular expressions.

```python
find_work_times = lambda x: re.findall(r"^\d.*\b(?= to)|(?<=to\s).*?[a-z]\b", x, re.IGNORECASE)
```

Here, a lambda function named **`find_work_times`** is defined. It uses the **`re.findall`** method to search for patterns in the input string **`x`**. The regular expression **`r"^\d.*\b(?= to)|(?<=to\s).*?[a-z]\b"`** is used to find work times in the input string. Let's break down the regular expression:

- **`^\d.*\b(?= to)`**: Matches a sequence of digits at the beginning of the string, followed by a word boundary **`\b`** and a positive lookahead **`(?= to)`** for the substring " to".
- **`|`**: OR operator, allowing for an alternative pattern.
- **`(?<=to\s).*?[a-z]\b`**: Matches any sequence of characters after "to" followed by a space **`\s`** using a positive lookbehind **`(?<=to\s)`**, followed by any character **`.*?`** until a lowercase letter **`[a-z]`** is encountered, and a word boundary **`\b`**.

### **2. Lambda Functions for Regex Matching:**

```python
has_mins_regex = lambda x: re.match(r"^(1[0-2]|0?[1-9]):([0-5]?[0-9])$", x)
has_hours_regex = lambda x: re.match(r"^(1[0-2]|0?[1-9])", x)
```

These lambda functions, **`has_mins_regex`** and **`has_hours_regex`**, are defined to check whether a given string matches the patterns for minutes and hours, respectively. They use regular expressions to enforce the following patterns:

- **`^(1[0-2]|0?[1-9]):([0-5]?[0-9])$`**: Matches the format for minutes in HH:MM where hours are in the range of 0-12 and minutes are in the range of 0-59.
- **`^(1[0-2]|0?[1-9])`**: Matches the format for hours in HH where hours are in the range of 0-12.

### **3. Handling Functions for Different Cases:**

Several functions are defined to handle different cases for hours and minutes in both AM and PM formats. For example:

```python
def handle_has_mins_AM(minutes: re.Match[str], work_hours: list[str]) -> list[str]:
    # ... (details inside the function)
```

These functions receive a match object (**`minutes`** or **`hours`**) and a list of **`work_hours`**. They handle different cases based on the AM or PM format, convert the time as needed, and update the **`work_hours`** list.

### **4. Main Function:**

```python
def main():
    hours: str = input("Hours: ").strip()
    print(convert(hours))
```

The **`main`** function prompts the user to input working hours, strips leading and trailing whitespaces, calls the **`convert`** function, and prints the result.

### **5. Convert Function:**

```python
def convert(s: str) -> str:
```

The **`convert`** function is responsible for processing the input string, extracting work times, determining whether it's AM or PM, and calling the appropriate handling functions. The result is a formatted string indicating the working hours.

### **6. Executing the Program:**

```python
if __name__ == "__main__":
    main()
```

This block checks whether the script is being run as the main module and, if so, executes the **`main`** function.

In summary, the script is designed to handle user input representing working hours, parse and convert them into a standardized format, and raise **`ValueError`** for invalid inputs. Regular expressions and lambda functions are used for pattern matching and extraction, and the code is organized into functions for better readability and maintainability.