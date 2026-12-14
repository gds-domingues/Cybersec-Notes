# Fuel Gauge

Tags: Exceptions
.py/file: ../../../../../../attachments/9d51d742-f467-4d8a-b645-174faae2c7e9/fuel.py
Deadline: December 11, 2023
Exercise Number: 1
Problem Set: 3
Status: Done
URL: https://cs50.harvard.edu/python/2022/psets/3/fuel/

Fuel gauges indicate, often with fractions, just how much fuel is in a
 tank. For instance 1/4 indicates that a tank is 25% full, 1/2 indicates
 that a tank is 50% full, and 3/4 indicates that a tank is 75% full.

In a file called `fuel.py`, implement a program that prompts the user for a fraction, formatted as `X/Y`, wherein each of `X` and `Y`
 is an integer, and then outputs, as a percentage rounded to the nearest
 integer, how much fuel is in the tank. If, though, 1% or less remains, 
output `E` instead to indicate that the tank is essentially empty. And if 99% or more remains, output `F` instead to indicate that the tank is essentially full.

If, though, `X` or `Y` is not an integer, `X` is greater than `Y`, or `Y` is `0`, instead prompt the user again. (It is not necessary for `Y` to be `4`.) Be sure to catch any exceptions like [`ValueError`](https://docs.python.org/3/library/exceptions.html#ValueError) or [`ZeroDivisionError`](https://docs.python.org/3/library/exceptions.html#ZeroDivisionError).

- Note that you can handle two exceptions separately with code like:
    
    
    ```python
    try:
        ...
    except ValueError:
        ...
    except ZeroDivisionError:
        ...
    ```
    
    Or you can handle two exceptions together with code like:
    
    ```python
    try:
        ...
    except (ValueError, ZeroDivisionError):
        ...
    ```
    
    Solved code below:
    
    ```python
    while True:
         try:
              split = input('Fraction: ')
              x, y = split.split('/')
              x = int(x)
              y = int(y)
              p = round((x/y)*100)
              p = int(p)
              if p >= 99:
                   print('F')
                   break
              elif p <= 1:
                   print('E')
                   break
              else:
                   print(f'{p}%')
                   break
         except ValueError:
              pass
         except ZeroDivisionError:
              pass
    ```
    
    Explanation:
    
    Certainly! This code is a simple fraction converter that computes the percentage of a given fraction. Here's a breakdown of how it works:
    
    - **`while True:`** This sets up an indefinite loop that keeps asking for input until a valid fraction is entered or a specific condition is met.
    - **`try` - `except` block:** Encloses the code that might raise exceptions. It attempts to execute the code within the `try` block and handles any `ValueError` (e.g., when the input cannot be converted to integers) or `ZeroDivisionError` (when the denominator is zero) exceptions that might occur.
    - **`split = input('Fraction: ')`**: Asks the user for a fraction input.
    - **`x, y = split.split('/')`**: Splits the input string into two parts using the `/` separator and assigns the values to `x` and `y`.
    - **`x = int(x)` and `y = int(y)`**: Converts the string inputs into integers.
    - **`p = round((x/y)*100)`**: Computes the percentage of the fraction by dividing `x` by `y`, multiplying by 100, and rounding it.
    - **`p = int(p)`**: Converts the calculated percentage into an integer.
    - **Conditions based on the percentage:**
        - If the percentage is greater than or equal to 99, it prints 'F' (as in almost 100%) and breaks the loop.
        - If the percentage is less than or equal to 1, it prints 'E' (as in almost 0%) and breaks the loop.
        - If the percentage falls between 1 and 99, it prints the percentage value followed by '%' and breaks the loop.
    - **`except ValueError` and `except ZeroDivisionError`:** These `except` blocks catch specific errors:
        - `ValueError`: Catches errors raised when conversion to integers fails.
        - `ZeroDivisionError`: Catches errors when the denominator is zero.
    - **`pass` inside `except` blocks:** The `pass` statement in Python is a no-operation placeholder. It is used here to ignore the exceptions caught and continue the loop without any action when these specific exceptions occur.
    
    Overall, this code repeatedly prompts the user to enter a fraction, calculates its percentage, and prints a corresponding letter ('F', 'E') or the percentage value based on the computed percentage. If the input is invalid or causes a division by zero, it skips the error and continues to ask for new input.