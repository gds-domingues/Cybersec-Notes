# CamelCase

Tags: Loops
.py/file: ../../../../../../attachments/a2e15146-c6b1-4810-8f6c-742dbcd2aefa/camel.py
Deadline: November 13, 2023
Exercise Number: 1
Problem Set: 2
Status: Done
URL: https://cs50.harvard.edu/python/2022/psets/2/camel/

In some languages, it’s common to use [camel case](https://en.wikipedia.org/wiki/Camel_case) (otherwise known as “mixed case”) for variables’ names when those names comprise multiple words, whereby the first letter of the first word is lowercase but the first letter of each subsequent word is uppercase.

For instance, whereas a variable for a user’s name might be called `name`, a variable for a user’s first name might be called `firstName`, and a variable for a user’s preferred first name (e.g., nickname) might be called `preferredFirstName`.

Python, by contrast, [recommends](https://peps.python.org/pep-0008/#function-and-variable-names) [snake case](https://en.wikipedia.org/wiki/Snake_case), whereby words are instead separated by underscores (`_`), with all letters in lowercase. For instance, those same variables would be called `name`, `first_name`, and `preferred_first_name`, respectively, in Python.

In a file called `camel.py`, implement a program that prompts the user for the name of a variable in camel case and outputs the corresponding name in snake case.

Assume that the user’s input will indeed be in camel case.

- Recall that a `str` comes with quite a few methods, per [docs.python.org/3/library/stdtypes.html#string-methods](https://docs.python.org/3/library/stdtypes.html#string-methods).
- Much like a `list`, a `str` is “iterable,” which means you can iterate over each of its characters in a loop. For instance, if `s` is a `str`, you could print each of its characters, one at a time, with code like:

Solved code below:

```python
camel_case_input = input("Enter a variable name in camel case: ")

snake_case_output = ''
for char in camel_case_input:

    if char.isupper():
        snake_case_output += '_' + char.lower()
    else:
        snake_case_output += char

print(f"The snake case version is: {snake_case_output}")

```

Explanation:

This code takes a variable name in camel case as input and converts it into snake case. Here's the breakdown:

```python
camel_case_input = input("Enter a variable name in camel case: ")

```

- `input("Enter a variable name in camel case: ")`: Prompts the user to enter a variable name in camel case.
- The entered variable name is stored in the variable `camel_case_input`.

```python
snake_case_output = ''
for char in camel_case_input:
    if char.isupper():
        snake_case_output += '_' + char.lower()
    else:
        snake_case_output += char

```

- `snake_case_output = ''`: Initializes an empty string to store the converted snake case variable name.
- `for char in camel_case_input:`: Loops through each character in the input camel case variable name.
- `if char.isupper():`: Checks if the character is uppercase.
    - If it is, it appends an underscore `'_'` followed by the lowercase version of the uppercase character to `snake_case_output`.
    - If it's not uppercase, it appends the character directly to `snake_case_output`.

```python
print(f"The snake case version is: {snake_case_output}")

```

- `print(f"The snake case version is: {snake_case_output}")`: Prints the converted snake case version of the variable name.

This code essentially converts a camel case variable name into snake case by inserting underscores (_) before each uppercase letter and converting it to lowercase. For example, `myVariableName` in camel case becomes `my_variable_name` in snake case.