# Felipe’s Taqueria

Tags: Exceptions
.py/file: ../../../../../../attachments/bdc15495-ff46-443a-96d1-115d86fa5ba7/taqueria.py
Deadline: December 12, 2023
Exercise Number: 2
Problem Set: 3
Status: Done
URL: https://cs50.harvard.edu/python/2022/psets/3/taqueria/

One of the most popular places to eat in [Harvard Square](https://en.wikipedia.org/wiki/Harvard_Square) is [Felipe’s Taqueria](https://www.felipesboston.com/), which offers a [menu](https://www.felipesboston.com/menu) of entrees, per the `dict` below, wherein the value of each key is a price in dollars:

```python
{
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}
```

In a file called `taqueria.py`,
 implement a program that enables a user to place an order, prompting 
them for items, one per line, until the user inputs control-d (which is a
 common way of ending one’s input to a program). After each inputted 
item, display the total cost of all items inputted thus far, prefixed 
with a dollar sign (`$`)
 and formatted to two decimal places. Treat the user’s input case 
insensitively. Ignore any input that isn’t an item. Assume that every 
item on the menu will be [titlecased](https://docs.python.org/3/library/stdtypes.html#str.title).

- Hints
    - Note that you can detect when the user has inputted control-d by catching an [`EOFError`](https://docs.python.org/3/library/exceptions.html#EOFError) with code like:
        
        `try:
            item = input()
        except EOFError:
            ...`
        
        You might want to print a new line so that the user’s cursor (and
         subsequent prompt) doesn’t remain on the same line as your program’s 
        own prompt.
        
    - Inputting control-d does not require inputting Enter as well, and so the user’s
    cursor (and subsequent prompt) might thus remain on the same line as
    your program’s own prompt. You can move the user’s cursor to a new line
    by printing `\n` yourself!
    - Note that a `dict` comes with quite a few methods, per [docs.python.org/3/library/stdtypes.html#mapping-types-dict](https://docs.python.org/3/library/stdtypes.html#mapping-types-dict), among them `get`, and supports operations like:
        
        `d[key]`
        
        and
        
        `if key in d:
            ...`
        
        wherein `d` is a `dict` and `key` is a `str`.
        
    - Be sure to avoid or catch any [`KeyError`](https://docs.python.org/3/library/exceptions.html#KeyError).

Solved code below:

```python
products = {
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}

total = 0

try:
    while True:
        try:
            item = input('Item: ').title()
        except EOFError:
            break

        if item in products:
            price = products[item]
            total += price
            print(f"${total:.2f}")
        else:
            print("Item not found")
            continue

except KeyboardInterrupt:
    pass
```

Explanation:

This code represents a simple program that acts as a menu system for a list of food items and their corresponding prices. Let's break it down step by step:

- **`products`**: It's a dictionary where food items are keys, and their prices are the corresponding values.
- **`total = 0`**: Initializes a variable `total` to keep track of the running total of the items selected by the user.
- **Outer `try-except` block:**
    - **`while True:`**: Creates an infinite loop to repeatedly prompt the user for input.
    - **Inner `try-except` block:**
        - **`item = input('Item: ').title()`**: Asks the user for the name of an item, converting the input to title case (capitalizing the first letter of each word).
        - **`except EOFError:`**: Catches the end-of-file error (commonly triggered by Ctrl+D or Ctrl+Z depending on the operating system), breaking the outer loop and ending the program if encountered.
    - **`if item in products:`**: Checks if the entered item exists in the `products` dictionary.
        - If the item exists, it retrieves its price from the dictionary, adds the price to the running total, and prints the updated total with a dollar sign and two decimal places (`f"${total:.2f}"`).
        - If the item is not found in the `products` dictionary, it prints "Item not found" and continues the loop.
- **`except KeyboardInterrupt:`**: Catches the keyboard interrupt (Ctrl+C), allowing the program to gracefully exit without displaying an error message when the user tries to interrupt the loop.

This program effectively acts as a simple food ordering system. It continuously prompts the user for food items, adds the price of selected items to a running total, and displays the total cost whenever a valid item is entered. The loop continues until the user triggers an EOFError (usually by entering Ctrl+D/Ctrl+Z) or a KeyboardInterrupt (Ctrl+C) to exit the program.