# Regular, um, Expressions

Tags: Regular Expressions
.py/file: ../../../../../../attachments/bf2d705e-522d-4656-a24e-0299cfeba661/um.py, ../../../../../../attachments/5a3afb35-237a-4284-9b99-03f437120728/test_um.py
Exercise Number: 4
Problem Set: 7
Status: Done
URL: https://cs50.harvard.edu/python/2022/psets/7/um/

It’s not uncommon, in English, at least, to say “um” when trying to, um, think of a word. The more you do it, though, the more noticeable it tends to be!

In a file called `um.py`, implement a function called `count` that expects a line of text as input as a `str` and returns, as an `int`, the number of times that “um” appears in that text, case-insensitively, as a word unto itself, not as a substring of some other word. For instance, given text like `hello, um, world`, the function should return `1`. Given text like `yummy`, though, the function should return `0`.

Structure `um.py` as follows, wherein you’re welcome to modify `main` and/or implement other functions as you see fit, but you may not import any other libraries. You’re welcome, but not required, to use `re` and/or `sys`.

```python
import re
import sys

def main():
    print(count(input("Text: ")))

def count(s):
    ...

...

if __name__ == "__main__":
    main()
```

Either before or after you implement `count` in `um.py`, additionally implement, in a file called `test_um.py`, **three or more** functions that collectively test your implementation of `count` thoroughly, each of whose names should begin with `test_` so that you can execute your tests with:

```python
pytest test_um.py
```

- Recall that the `re` module comes with quite a few functions, per [docs.python.org/3/library/re.html](https://docs.python.org/3/library/re.html), including `findall`.
- Recall that regular expressions support quite a few special characters, per [docs.python.org/3/library/re.html#regular-expression-syntax](https://docs.python.org/3/library/re.html#regular-expression-syntax).
- Because backslashes in regular expressions could be mistaken for escape sequences (like `\n`), best to use [Python’s raw string notation for regular expression patterns](https://docs.python.org/3/library/re.html#module-re). Just as format strings are prefixed with `f`, so are raw strings prefixed with `r`. For instance, instead of `"harvard\.edu"`, use `r"harvard\.edu"`.
- Note that `\b` is “defined as the boundary between a `\w` and a `\W` character (or vice versa), or between `\w` at the beginning/end of the string,” per [docs.python.org/3/library/re.html#regular-expression-syntax](https://docs.python.org/3/library/re.html#regular-expression-syntax).
- You might find [regex101.com](https://regex101.com/) or [regexr.com](https://regexr.com/) helpful for testing regular expressions (and visualizing matches).
- See [thefreedictionary.com/words-containing-um](https://www.thefreedictionary.com/words-containing-um) for some words that contain “um”.

Solved code below (um.py):

```python
import re

def main():
    inp: str = input("Text: ")
    print(count(inp))

def count(s: str):
    res: list[str] = re.findall(r"^um\b|(?<=\s)um\b", s, re.IGNORECASE)
    return len(res)

if __name__ == "__main__":
    main()
```

test_um.py:

```python
from um import count

def test_count():
    assert count("no Um! hi um? um. who") == 3
    assert count(", uM, ! mU") == 1
    assert count("wHat, um, yea") == 1
    assert count(" what! Um???") == 1
    assert count("UM who Is tHat") == 1
    assert count("UMM what!") == 0
    assert count("Hey UM?") == 1
    assert count("WHat U.m?") == 0
    assert count("WHo Is tHat U m!") == 0
```

Explanation:

This Python code is a simple program that counts the occurrences of the word "um" in a given text. Let's break down the code:

1. **Importing the `re` module:**
    
    ```python
    import re
    ```
    
    The **`re`** module provides support for regular expressions, which are used in this code to find specific patterns within the input text.
    
2. **Defining the `main` function:**
    
    ```python
    def main():
        inp: str = input("Text: ")
        print(count(inp))
    ```
    
    The **`main`** function is responsible for taking user input, calling the **`count`** function with the input text, and printing the result.
    
3. **Defining the `count` function:**
    
    ```python
    def count(s: str):
        res: list[str] = re.findall(r"^um\b|(?<=\s)um\b", s, re.IGNORECASE)
        return len(res)
    ```
    
    - **`count`** function takes a string **`s`** as its parameter.
    - It uses the **`re.findall`** function to find all occurrences of the word "um" in the input string **`s`**. The regular expression **`r"^um\b|(?<=\s)um\b"`** is used for this purpose.
        - **`r"^um\b"`** matches "um" at the beginning of the string.
        - **`(?<=\s)um\b`** matches "um" preceded by a whitespace character (space, tab, etc.).
    - The **`re.IGNORECASE`** flag is used to make the pattern matching case-insensitive.
    - The result is stored in the **`res`** variable, which is a list of strings.
    - The function returns the length of the list **`res`**, which represents the count of occurrences of "um" in the input string.
4. **Executing the program if it's the main module:**
    
    ```python
    if __name__ == "__main__":
        main()
    ```
    
    This block checks whether the script is being run as the main module (not imported as a module into another script). If it is the main module, it calls the **`main`** function to start the program.
    

In summary, this script prompts the user to input a text, searches for occurrences of the word "um" (case-insensitive) at the beginning of the string or after a whitespace character, and then prints the count of such occurrences.