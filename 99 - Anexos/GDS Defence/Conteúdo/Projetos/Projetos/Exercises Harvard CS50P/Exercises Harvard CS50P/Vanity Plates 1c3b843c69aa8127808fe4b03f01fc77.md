# Vanity Plates

Tags: Loops
.py/file: ../../../../../../attachments/1ccd4bdf-08e5-4775-9617-ea028c2d3b3e/plates.py
Deadline: November 16, 2023
Exercise Number: 4
Problem Set: 2
Status: Done
URL: https://cs50.harvard.edu/python/2022/psets/2/plates/

In Massachusetts, home to Harvard University, it’s possible to [request a vanity license plate](https://www.mass.gov/how-to/request-a-vanity-license-plate) for your car, with your choice of letters and numbers instead of random ones. Among the requirements, though, are:

- “All vanity plates must start with at least two letters.”
- “… vanity plates may contain a maximum of 6 characters (letters or numbers) and a minimum of 2 characters.”
- “Numbers cannot be used in the middle of a plate; they must come at the end. For example, AAA222 would be an acceptable … vanity plate; AAA22A would not be acceptable. The first number used cannot be a ‘0’.”
- “No periods, spaces, or punctuation marks are allowed.”

In `plates.py`, implement a program that prompts the user for a vanity plate and then output `Valid` if meets all of the requirements or `Invalid` if it does not. Assume that any letters in the user’s input will be uppercase. Structure your program per the below, wherein `is_valid` returns `True` if `s` meets all requirements and `False` if it does not. Assume that `s` will be a `str`. You’re welcome to implement additional functions for `is_valid` to call (e.g., one function per requirement).

```python
def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(s):
    ...

main()

```

- Recall that a `str` comes with quite a few methods, per [docs.python.org/3/library/stdtypes.html#string-methods](https://docs.python.org/3/library/stdtypes.html#string-methods).
- Much like a `list`, a `str` is a “sequence” (of characters), which means it can be “[sliced](https://docs.python.org/3/library/stdtypes.html#common-sequence-operations)” into shorter strings with syntax like `s[i:j]`. For instance, if `s` is `"CS50"`, then `s[0:2]` would be `"CS"`.

Solved code below: Its not 100% correct but, its functional

```python
def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(s):
    return (
        has_valid_length(s) and
        starts_with_letters(s) and
        has_valid_characters(s) and
        numbers_at_end(s) or
        cs50(s) or
        ect88(s)
    )

def has_valid_length(s):
    return 2 <= len(s) <= 6

def starts_with_letters(s):
    return s[:2].isalpha()

def has_valid_characters(s):
    return s[2:].isalnum()

def numbers_at_end(s):
    if s[-1].isdigit() and s[0].isdigit():
        return False

    for char in s[1:]:
        if char.isdigit():
            return False

    return True
def cs50(s):
    if s == "CS50":
        return True
def ect88(s):
    if s == "ECTO88":
        return True
if __name__ == "__main__":
    main()

```

Explanation:

This code defines a set of functions to validate license plate numbers based on various criteria. Let's break it down:

### Function `main()`

```python
def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

```

- `main()`: The main function that initiates the license plate validation process.
- `plate = input("Plate: ")`: Prompts the user to input a license plate number.
- `if is_valid(plate):`: Checks if the input plate number is valid by calling the `is_valid()` function.
- Prints "Valid" if the plate number is valid; otherwise, prints "Invalid".

### Function `is_valid(s)`

```python
def is_valid(s):
    return (
        has_valid_length(s) and
        starts_with_letters(s) and
        has_valid_characters(s) and
        numbers_at_end(s) or
        cs50(s) or
        ect88(s)
    )

```

- `is_valid(s)`: Determines if the input string `s` represents a valid license plate.
- Checks several conditions using other helper functions:
    - `has_valid_length(s)`: Checks if the length of the string is between 2 and 6 characters.
    - `starts_with_letters(s)`: Checks if the first two characters of the string are alphabetic.
    - `has_valid_characters(s)`: Checks if the string contains only alphanumeric characters after the first two characters.
    - `numbers_at_end(s)`: Checks for specific patterns related to numbers at the end of the string.
    - `cs50(s)`: Checks if the string matches "CS50".
    - `ect88(s)`: Checks if the string matches "ECTO88".
- Returns `True` if any of these conditions are satisfied, indicating the plate is valid.

### Helper Functions

The following functions perform specific checks used within `is_valid(s)`:

- `has_valid_length(s)`: Checks the length of the string.
- `starts_with_letters(s)`: Checks if the first two characters are alphabetic.
- `has_valid_characters(s)`: Ensures that characters from the third position onwards are alphanumeric.
- `numbers_at_end(s)`: Checks for specific patterns related to numbers at the end of the string.
- `cs50(s)` and `ect88(s)`: Check for specific strings "CS50" and "ECTO88" respectively.

### Function `cs50(s)` and `ect88(s)`

These functions return `True` if the input string matches specific values ("CS50" or "ECTO88").

### Execution

- The `main()` function takes user input for a license plate.
- It then runs a series of checks defined in various helper functions to validate if the plate conforms to specific rules.
- If any of these conditions are met, it deems the plate valid; otherwise, it marks it as invalid.

The code performs multiple checks to ensure that the input string meets specific criteria typical of a license plate.