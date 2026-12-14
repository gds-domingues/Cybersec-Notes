# Just Setting up my Twttr

Tags: Loops
.py/file: ../../../../../../attachments/5535c9b8-783f-4af1-a45c-9064012b32d3/twttr.py
Deadline: November 15, 2023
Exercise Number: 3
Problem Set: 2
Status: Done
URL: https://cs50.harvard.edu/python/2022/psets/2/twttr/

When texting or tweeting, it’s not uncommon to shorten words to save time or space, as by omitting vowels, much like Twitter was originally called *twttr*. In a file called `twttr.py`, implement a program that prompts the user for a `str` of text and then outputs that same text but with all vowels (A, E, I, O, and U) omitted, whether inputted in uppercase or lowercase.

- Recall that a `str` comes with quite a few methods, per [docs.python.org/3/library/stdtypes.html#string-methods](https://docs.python.org/3/library/stdtypes.html#string-methods).
- Much like a `list`, a `str` is “iterable,” which means you can iterate over each of its characters in a loop. For instance, if `s` is a `str`, you could print each of its characters, one at a time, with code like:
    
    ```python
    for c in s:
        print(c, end="")
    
    ```
    

Solved code below (don't sure if its the real solution but, it works)

```python
Input = input("Input: ")
string = []
for c in Input:
    if c != 'a' and c != 'e' and c != 'i' and c != 'o' and c != 'u' and c != 'A' and c != 'E' and c != 'I' and c != 'O' and c != 'U':
        string.append(c)
final = "".join(string)
print("Output", final)

```

Explanation:
This Python code filters out vowels from the user-inputted string and outputs the modified string without any vowels. Here's the breakdown:

- `Input = input("Input: ")`: Prompts the user to input a string and stores it in the variable `Input`.
- `string = []`: Initializes an empty list `string` to store characters without vowels.
- `for c in Input:`: Iterates through each character `c` in the input string `Input`.
- `if c != 'a' and c != 'e'...`: Checks if the character `c` is not a vowel (both lowercase and uppercase).
    - If the character is not a vowel, it appends it to the `string` list.
- `final = "".join(string)`: Joins the characters in the `string` list together to form a single string called `final`. This creates a string containing only the non-vowel characters from the user input.
- `print("Output", final)`: Prints the modified string `final`, which contains the input string without any vowels.
- If the user enters `"Hello World"`, the output will be `"Hll Wrld"` because all the vowels ('e', 'o', 'o') are removed from the original string.