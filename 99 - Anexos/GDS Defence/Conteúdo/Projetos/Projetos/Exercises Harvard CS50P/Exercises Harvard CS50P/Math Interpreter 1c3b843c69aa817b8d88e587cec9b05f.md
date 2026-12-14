# Math Interpreter

Tags: Conditionals
.py/file: ../../../../../../attachments/7fc148e2-4826-420b-9461-890e48ef6f43/interpreter.py
Deadline: December 9, 2023
Exercise Number: 4
Problem Set: 1
Status: Done
URL: https://cs50.harvard.edu/python/2022/psets/1/interpreter/

Python already supports math, whereby *you* can write code to add, subtract, multiply, or divide values and even variables. But let’s write a program that enables *users* to do math, even without knowing Python.

In a file called `interpreter.py`, implement a program that prompts the user for an arithmetic expression and then calculates and outputs the result as a floating-point value formatted to one decimal place. Assume that the user’s input will be formatted as `x y z`, with one space between `x` and `y` and one space between `y` and `z`, wherein:

- `x` is an integer
- `y` is `+`, `,` , or `/`
- `z` is an integer

For instance, if the user inputs `1 + 1`, your program should output `2.0`. Assume that, if `y` is `/`, then `z` will not be `0`.

Note that, just as `python` itself is an interpreter for Python, so will your `interpreter.py` be an interpreter for math!

Recall that a `str` comes with quite a few methods, per [docs.python.org/3/library/stdtypes.html#string-methods](https://docs.python.org/3/library/stdtypes.html#string-methods), including `split`, which separates a `str` into a sequence of values, all of which can be assigned to variables at once. For instance, if `expression` is a `str` like `1 + 1`, then

`x, y, z **=** expression.**split**(" ")`

will assign `1` to `x`, `+` to `y`, and `1` to `z`.

Solve code below:

```python
e = input("Expression: ")
x, y, z = e.split(" ")
x = float(x)
z = float(z)

if y == "+":
    print(x+z)
elif y == "-":
    print(x-z)
elif y == "*":
    print(x*z)
else:
    print(x/z)

```

Explanation

This code takes an arithmetic expression in the form of `number operator number` as input from the user and performs the specified operation. Let's break it down:

```python
e = input("Expression: ")
x, y, z = e.split(" ")
x = float(x)
z = float(z)

```

- `input("Expression: ")`: Prompts the user to enter an expression.
- `e.split(" ")`: Splits the input string `e` into three parts based on spaces, assigning them to variables `x`, `y`, and `z`.
- `x = float(x)` and `z = float(z)`: Converts the strings `x` and `z` into floating-point numbers to enable mathematical operations.

Now, the code performs the arithmetic operation based on the operator provided in the input:

```python
if y == "+":
    print(x+z)
elif y == "-":
    print(x-z)
elif y == "*":
    print(x*z)
else:
    print(x/z)

```

- `if y == "+":`: Checks if the variable `y` contains the `+` operator. If true, it adds `x` and `z` and prints the result.
- `elif y == "-":`: Checks if `y` contains the `` operator. If true, it subtracts `z` from `x` and prints the result.
- `elif y == "*":`: Checks if `y` contains the `` operator. If true, it multiplies `x` and `z` and prints the result.
- `else:`: If none of the above conditions match (i.e., if `y` contains `/` or any other operator), it performs division of `x` by `z` and prints the result.

In summary, this code segment allows the user to input an arithmetic expression in the format of `number operator number`, where the operator can be `+`, `-`, `*`, or `/`. It then carries out the specified arithmetic operation and displays the result.