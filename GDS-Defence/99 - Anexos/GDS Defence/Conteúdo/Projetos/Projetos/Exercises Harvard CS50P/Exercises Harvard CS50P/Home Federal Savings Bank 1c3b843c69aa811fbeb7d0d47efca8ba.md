# Home Federal Savings Bank

Tags: Conditionals
.py/file: ../../../../../../attachments/f0c2ba49-33aa-4ac8-b901-6067836961bf/bank.py
Deadline: December 7, 2023
Exercise Number: 2
Problem Set: 1
Status: Done
URL: https://cs50.harvard.edu/python/2022/psets/1/bank/

In [season 7, episode 24](https://en.wikipedia.org/wiki/The_Invitations) of [Seinfeld](https://en.wikipedia.org/wiki/Seinfeld), [Kramer](https://en.wikipedia.org/wiki/Cosmo_Kramer) visits a bank that promises to give $100 to anyone who isn’t greeted with a “hello.” Kramer is instead greeted with a “hey,” which he insists isn’t a “hello,” and so he asks for $100. The bank’s manager proposes a compromise: “You got a greeting that starts with an ‘h,’ how does $20 sound?” Kramer accepts.

In a file called `bank.py`, implement a program that prompts the user for a greeting. If the greeting starts with “hello”, output `$0`. If the greeting starts with an “h” (but not “hello”), output `$20`. Otherwise, output `$100`. Ignore any leading whitespace in the user’s greeting, and treat the user’s greeting case-insensitively.

- Recall that a `str` comes with quite a few methods, per [docs.python.org/3/library/stdtypes.html#string-methods](https://docs.python.org/3/library/stdtypes.html#string-methods).
- Be sure to give $0 not only for “hello” but also “hello there”, “hello, Newman”, and the like.

Solved code below:

```python

    user = input("Greeting: ").strip().lower()

    if user.startswith("hello"):
        print("$0")
    elif user.startswith("h"):
        print("$20")
    else:
        print("$100")

```

Explanation:

```python
user = input("Greeting: ").strip().lower()

```

- `input("Greeting: ")`: Prompts the user for input with the message "Greeting: ".
- `.strip().lower()`: Methods chained to the input:
    - `.strip()`: Removes leading and trailing whitespace from the input string.
    - `.lower()`: Converts the input string to lowercase. This ensures the comparison of greetings is case-insensitive.

```python
if user.startswith("hello"):
    print("$0")
elif user.startswith("h"):
    print("$20")
else:
    print("$100")

```

- `if user.startswith("hello"):`
    - Checks if the user's input starts with the string "hello".
    - If it does, it prints "$0".
- `elif user.startswith("h"):`
    - If the user's input does not start with "hello" but starts with the letter "h",
    - It prints "$20".
- `else:`
    - If the user's input doesn't match the conditions above (neither starts with "hello" nor "h"),
    - It prints "$100".

In summary, this code segment takes user input, treats it as a greeting, and based on the format of the greeting, assigns a specific value:

- If the greeting starts with "hello", it prints "$0".
- If the greeting starts with the letter "h" but not "hello", it prints "$20".
- If the greeting doesn't fit either condition, it prints "$100".