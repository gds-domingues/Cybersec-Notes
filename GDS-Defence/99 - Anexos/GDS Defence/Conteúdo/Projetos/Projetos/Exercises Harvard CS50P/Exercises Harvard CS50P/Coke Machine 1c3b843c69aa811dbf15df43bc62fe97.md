# Coke Machine

Tags: Loops
.py/file: ../../../../../../attachments/274834d0-e406-479e-8348-6fc8d9786f1c/coke.py
Deadline: November 14, 2023
Exercise Number: 2
Problem Set: 2
Status: Done
URL: https://cs50.harvard.edu/python/2022/psets/2/coke/

Suppose that a machine sells bottles of Coca-Cola (Coke) for 50 cents
and only accepts coins in these denominations:

25 cents, 10 cents, and 5 cents.

In a file called `coke.py`, implement a program that prompts the user to insert a coin, one at a
time, each time informing the user of the amount due. Once the user has
inputted at least 50 cents, output how many cents in change the user is
owed.

Assume that the user will only input integers, and ignore any
integer that isn’t an accepted denomination.

Solved code below:

```python
amount_due = 50

while(1):
    print("Amount Due:", amount_due)
    insert_coin = input("Insert Coin: ")
    insert_coin = int(insert_coin)
    if insert_coin == 5 or insert_coin == 10 or insert_coin == 25 or insert_coin == 50:
        change_owned = amount_due - insert_coin
        if  change_owned > 0:
            amount_due = amount_due - insert_coin
        elif change_owned < 0:
             change_owned = (change_owned * (-1))
             print("Change Owed:", change_owned)
             break
        else:
             print("Change Owed:", change_owned)
             break

```

Explanation:

This code simulates a simple vending machine or payment system for a specific amount due. Let's break it down:

```python
amount_due = 50

```

- `amount_due = 50`: Initializes the amount due as 50 units (could be 50 cents, 50 dollars, etc.).

```python
while(1):
    print("Amount Due:", amount_due)
    insert_coin = input("Insert Coin: ")
    insert_coin = int(insert_coin)

```

- `while(1):`: Starts an infinite loop to continuously prompt the user to insert coins until the transaction is completed.
- `print("Amount Due:", amount_due)`: Prints the current amount due.
- `insert_coin = input("Insert Coin: ")`: Prompts the user to insert a coin.
- `insert_coin = int(insert_coin)`: Converts the user input from string to an integer.

```python
if insert_coin == 5 or insert_coin == 10 or insert_coin == 25 or insert_coin == 50:
    change_owned = amount_due - insert_coin
    if  change_owned > 0:
        amount_due = amount_due - insert_coin
    elif change_owned < 0:
        change_owned = (change_owned * (-1))
        print("Change Owed:", change_owned)
        break
    else:
        print("Change Owed:", change_owned)
        break

```

- Checks if the inserted coin is valid (5, 10, 25, or 50):
    - `change_owned = amount_due - insert_coin`: Calculates the change owned after the coin is inserted.
    - If the change owned is greater than 0 (`change_owned > 0`), it updates the `amount_due`.
    - If the change owned is less than 0 (`change_owned < 0`), it calculates the absolute value of the change owed and prints it as the "Change Owed." Then, it exits the loop (`break`).
    - If the change owned is exactly 0 (`change_owned == 0`), it prints that no change is owed and exits the loop (`break`).
- The code continuously prompts the user to insert coins until the amount due is fully paid or exceeded. Once the payment covers the amount due, it stops and provides any change owed or confirms that no change is needed.