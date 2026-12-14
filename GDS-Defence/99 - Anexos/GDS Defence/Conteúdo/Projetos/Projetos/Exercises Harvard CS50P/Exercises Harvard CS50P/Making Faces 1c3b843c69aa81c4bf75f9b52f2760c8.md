# Making Faces

Tags: basics
.py/file: ../../../../../../attachments/d7012211-7af3-4015-afcf-d4ae5da6914a/faces.py
Deadline: November 1, 2023
Exercise Number: 3
Problem Set: 0
Status: Done
URL: https://cs50.harvard.edu/python/2022/psets/0/faces/

Before there were emoji, there were [emoticons](https://en.wikipedia.org/wiki/List_of_emoticons), whereby text like `:)` was a happy face and text like `:(` was a sad face. Nowadays, programs tend to convert emoticons to emoji automatically!

In a file called

```python
faces.py

```

implement a function called

```
convert
```

that accepts a

```
str
```

as input and returns that same input with any

```
:)
```

converted to:

![https://twemoji.maxcdn.com/v/14.0.2/72x72/1f642.png](https://twemoji.maxcdn.com/v/14.0.2/72x72/1f642.png)

(otherwise known as a [slightly smiling face](https://emojipedia.org/slightly-smiling-face/)) and any

```
:(
```

converted to:

![https://twemoji.maxcdn.com/v/14.0.2/72x72/1f641.png](https://twemoji.maxcdn.com/v/14.0.2/72x72/1f641.png)

(otherwise known as a [slightly frowning face](https://emojipedia.org/slightly-frowning-face/)). All other text should be returned unchanged.

Then, in that same file, implement a function called `main` that prompts the user for input, calls `convert` on that input, and prints the result. You’re welcome, but not required, to prompt the user explicitly, as by passing a `str` of your own as an argument to `input`. Be sure to call `main` at the bottom of your file.

- Recall that `input` returns a `str`, per [docs.python.org/3/library/functions.html#input](https://docs.python.org/3/library/functions.html#input).
- Recall that a `str` comes with quite a few methods, per [docs.python.org/3/library/stdtypes.html#string-methods](https://docs.python.org/3/library/stdtypes.html#string-methods).
- An emoji is actually just a character, so you can quote it like any `str`, a la `""`. And you can copy and paste the emoji from this page into your own code as needed.
    
    Solved code below:
    
    ```python
    def convert(a):
        a = a.replace(':)', '🙂')
        a = a.replace(':(', '🙁')
        return a
    x = input()
    x = convert(x)
    print(x)
    
    ```
    

Explanation:

This code defines a function `convert(a)` that replaces specific emoticons within a string and then utilizes this function to modify user input.

Let's break it down:

- `def convert(a):` defines a function named `convert` that takes a string `a` as an argument.
- `a = a.replace(':)', '🙂')` replaces all occurrences of the string ':)' in `a` with the emoji '🙂' (smiling face).
- `a = a.replace(':(', '🙁')` replaces all occurrences of the string ':(' in `a` with the emoji '🙁' (sad face).
- `return a` returns the modified string `a` after the replacements.

After defining the `convert()` function, the code continues:

- `x = input()` prompts the user to input a string, which is then stored in the variable `x`.
- `x = convert(x)` passes the user input `x` through the `convert()` function, which replaces ':)' with '🙂' and ':(' with '🙁' in the input string. The modified string is then reassigned to `x`.
- `print(x)` prints the modified string `x`, which now contains emojis instead of the ':)' and ':(' strings.

This code demonstrates a simple function that replaces specific emoticons with corresponding emojis in a given string and applies this function to modify user input before printing the transformed string.