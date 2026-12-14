# Tip Calculator

Tags: basics
.py/file: ../../../../../../attachments/9d84269e-d5bf-4f0a-93a4-2c81b6cb0ad7/tip.py
Deadline: November 3, 2023
Exercise Number: 5
Problem Set: 0
Status: Done
URL: https://cs50.harvard.edu/python/2022/psets/0/tip/

In the United States, it’s customary to leave a tip for your server after dining in a restaurant, typically an amount equal to 15% or more of your meal’s cost. Not to worry, though, we’ve written a tip calculator for you, below!

```python
def main():
    dollars=dollars_to_float(input("How much was the meal? "))
    percent=percent_to_float(input("What percentage would you like to tip? "))
    tip= dollars* percent
print(f"Leave ${tip:.2f}")

def dollars_to_float(d):
# TODO
def percent_to_float(p):
# TODO
main()

```

Well, we’ve written *most* of a tip calculator for you. Unfortunately, we didn’t have time to implement two functions:

- `dollars_to_float`, which should accept a `str` as input (formatted as `$##.##`, wherein each `#` is a decimal digit), remove the leading `$`, and return the amount as a `float`. For instance, given `$50.00` as input, it should return `50.0`.
- `percent_to_float`, which should accept a `str` as input (formatted as `##%`, wherein each `#` is a decimal digit), remove the trailing `%`, and return the percentage as a `float`. For instance, given `15%` as input, it should return `0.15`.

Assume that the user will input values in the expected formats.

- Recall that `input` returns a `str`, per [docs.python.org/3/library/functions.html#input](https://docs.python.org/3/library/functions.html#input).
- Recall that `float` can convert a `str` to a `float`, per [docs.python.org/3/library/functions.html#float](https://docs.python.org/3/library/functions.html#float).
- Recall that a `str` comes with quite a few methods, per [docs.python.org/3/library/stdtypes.html#string-methods](https://docs.python.org/3/library/stdtypes.html#string-methods).

Solved code below:

```python
def main():
    dollars = dollars_to_float(input("How much was the meal? "))
    percent = percent_to_float(input("What percentage would you like to tip? "))
    tip = dollars * percent
    print(f"Leave ${tip:.2f}")

def dollars_to_float(d):
    d_w = d.replace("$", "")
    return float(d_w)

def percent_to_float(p):
    p_w = p.replace("%", "")
    p_w = float(p_w) / 100
    return float(p_w)

main()

```

Explanation:

### 1. `main()`

- Takes user input for the cost of a meal (`dollars`) and the percentage for the tip (`percent`).
- Calculates the tip amount (`tip`) based on the meal cost and tip percentage.
- Prints the calculated tip amount formatted to two decimal places.

### 2. `dollars_to_float(d)`

- Takes a string (`d`) representing a dollar amount (potentially with a dollar sign).
- Removes the dollar sign if present and converts the string to a floating-point number.
- Returns the converted float value.

### 3. `percent_to_float(p)`

- Takes a string (`p`) representing a percentage (potentially with a percentage sign).
- Removes the percentage sign if present, converts the string to a float, and divides it by 100 to get the decimal value of the percentage.
- Returns the converted float value representing the decimal percentage.

### Execution Flow:

1. The `main()` function is called to start the program.
2. User inputs for meal cost and tip percentage are collected.
3. `dollars_to_float()` function is called with the meal cost input, converting it to a float.
4. `percent_to_float()` function is called with the tip percentage input, converting it to a float representing the decimal form of the percentage.
5. The tip amount is calculated by multiplying the meal cost (`dollars`) by the tip percentage (`percent`).
6. The calculated tip amount is printed, formatted with two decimal places.

This code is a simple tip calculator that takes user inputs, converts them to appropriate numeric formats, calculates the tip based on the meal cost and percentage, and prints the resulting tip amount.