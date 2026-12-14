# Adieu

Tags: Libraries
.py/file: ../../../../../../attachments/76ce62ce-c98c-4127-a042-87f20ccc729b/adieu.py
Exercise Number: 3
Problem Set: 4
Status: Done
URL: https://cs50.harvard.edu/python/2022/psets/4/adieu/

In [The Sound of Music](https://en.wikipedia.org/wiki/The_Sound_of_Music_(film)), there’s a song sung largely in English, [So Long, Farewell](https://www.youtube.com/watch?v=Qy9_lfjQopU), with these [lyrics](https://www.lyrics.com/lyric/3998488/Julie+Andrews/So+Long%2C+Farewell), wherein “adieu” means “goodbye” in French:

> Adieu, adieu, to yieu and yieu and yieu
> 

Of course, the line isn’t grammatically correct, since it would typically be written (with an [Oxford comma](https://en.wikipedia.org/wiki/Serial_comma)) as:

> Adieu, adieu, to yieu, yieu, and yieu
> 

To be fair, “yieu” isn’t even a word; it just rhymes with “you”!

In a file called `adieu.py`, implement a program that prompts the user for names, one per line, until the user inputs control-d. Assume that the user will input at least one name. Then bid adieu to those names, separating two names with one `and`, three names with two commas and one `and`, and � names with �−1 commas and one `and`, as in the below:

Note that the `inflect` module comes with quite a few methods, per [pypi.org/project/inflect](https://pypi.org/project/inflect/). You can install it with:

```python
pip install inflect
```

Solved code below:

```python
import inflect as inf

def print_plural(items):

    p = inf.engine()
    plurals = p.join(items)
    print('Adieu, adieu, to', plurals)

user_inputs = []

def main():

    while True:
        try:
            item = input()
            user_inputs.append(item)
        except EOFError:
            print_plural(user_inputs)
            break

main()
```

Explanation:

1. **Import `inflect` Library:**
    - The code starts by importing the **`inflect`** library and aliasing it as **`inf`**.
2. **Define `print_plural` Function:**
    - A function named **`print_plural`** is defined, taking a list of items as input.
    - Inside the function:
        - An inflect engine (**`p`**) is created.
        - The **`join`** method of the inflect engine is used to create the plural forms of the items.
        - The farewell message with the pluralized list is printed.
3. **Create an Empty List:**
    - An empty list called **`user_inputs`** is created to store user input.
4. **Define `main` Function:**
    - The **`main`** function is defined to handle the main logic of the program.
    - Inside the function:
        - It runs an infinite loop (**`while True`**) to continuously take user input.
        - It uses a **`try-except`** block to handle the **`EOFError`** (end of input).
        - User input is taken using the **`input`** function, and the item is appended to the **`user_inputs`** list.
        - When an **`EOFError`** is encountered, the **`print_plural`** function is called with the user input list, and the loop is exited using **`break`**.
5. **Call `main` Function:**
    - The program is executed by calling the **`main`** function.

Overall, this program allows the user to input a list of items, and when the input is terminated (by an EOF signal, typically by pressing Ctrl+D), it prints a farewell message with the pluralized list of items.