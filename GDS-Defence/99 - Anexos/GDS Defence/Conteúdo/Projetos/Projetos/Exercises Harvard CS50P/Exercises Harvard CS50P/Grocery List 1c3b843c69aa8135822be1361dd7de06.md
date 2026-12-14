# Grocery List

Tags: Exceptions
.py/file: ../../../../../../attachments/1bbe41d7-0363-4fad-a7e8-512f36dd5d7f/grocery.py
Deadline: December 13, 2023
Exercise Number: 3
Problem Set: 3
Status: Done
URL: https://cs50.harvard.edu/python/2022/psets/3/grocery/

Suppose that you’re in the habit of making a list of items you need from the grocery store.
In a file called `grocery.py`, implement a program that prompts the user for items, one per line, until the user inputs control-d (which is a common way of ending one’s input to a program). Then output the user’s grocery list in all uppercase, sorted alphabetically by item, prefixing each line with the number of times the user inputted that item. No need to pluralize the items. Treat the user’s input case-insensitively.**Hints**
• Note that you can detect when the user has inputted control-d by catching an [`EOFError`](https://docs.python.org/3/library/exceptions.html#EOFError) with code like:
``
• Odds are you’ll want to store your grocery list as a `dict`.
• Note that a `dict` comes with quite a few methods, per [docs.python.org/3/library/stdtypes.html#mapping-types-dict](https://docs.python.org/3/library/stdtypes.html#mapping-types-dict), among them `get`, and supports operations like:

```python
try:
    item = input()
except EOFError:
    ...
```

```python
d[key]

and

if key **in** d:
    ...
```

wherein `d` is a `dict` and `key` is a `str`.
• Be sure to avoid or catch any [`KeyError`](https://docs.python.org/3/library/exceptions.html#KeyError).

**Solved code below:**

```python
products = {}
try:
    while True:

        item = input().lower()

        if item in products:
           products[item] += 1

        else:
            products[item] = 1

except EOFError:
        sorted_items = sorted(products.items())
        for key, value in sorted_items:
            print(f"{value} {key.upper()}")
```

Explanation:

1. **`products = {}`**: Initializes an empty dictionary called **`products`** to store items and their counts.
2. **`while True:`**: Initiates an infinite loop to continuously accept user input.
3. **`item = input("Enter an item: ")`**: Prompts the user to enter an item, and stores the input in the variable **`item`**.
4. **`if item in products:`**: Checks if the entered item is already in the **`products`** dictionary.
5. If the item exists (**`if`** block):
    - **`products[item] += 1`**: Increments the count associated with the item by 1.
6. If the item does not exist (**`else`** block):
    - **`products[item] = 1`**: Adds the item to the dictionary with an initial count of 1.
7. **`sorted_items = sorted(products.items())`**: Creates a list of tuples **`(key, value)`** sorted based on the keys (items) of the dictionary **`products`**.
8. **`for key, value in sorted_items:`**: Iterates over the sorted items and prints each item and its count in alphabetical order with uppercase letters.
9. **`except EOFError:`**: Catches the **`EOFError`** exception, which occurs when the input is ended (for example, by pressing Ctrl+D on the keyboard).
10. **`print("Data input ended.")`**: Prints a message indicating that the data input has ended.

This code allows the user to input items, and it keeps track of the count for each item in the **`products`** dictionary. After each input, it prints the items in alphabetical order with uppercase letters. The program continues to run until the user ends the input.