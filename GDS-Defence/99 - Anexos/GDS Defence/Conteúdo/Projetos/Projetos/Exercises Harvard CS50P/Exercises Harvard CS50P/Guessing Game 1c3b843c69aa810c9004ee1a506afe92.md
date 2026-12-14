# Guessing Game

Tags: Libraries
.py/file: ../../../../../../attachments/d0630351-b48e-4326-8e0b-17ce390ef8a7/game.py
Exercise Number: 4
Problem Set: 4
Status: Done
URL: https://cs50.harvard.edu/python/2022/psets/4/game/

I’m thinking of a number between 1 and 100…

What is it?

In a file called `game.py`, implement a program that:

- Prompts the user for a level,
- . If the user does not input a positive integer, the program should prompt again.
- Randomly generates an integer between 1 and
- , inclusive, using the `random` module.
- Prompts the user to guess that integer. If the guess is not a positive integer, the program should prompt the user again.
    - If the guess is smaller than that integer, the program should output `Too small!` and prompt the user again.
    - If the guess is larger than that integer, the program should output `Too large!` and prompt the user again.
    - If the guess is the same as that integer, the program should output `Just right!` and exit.
- Hints
    - Note that the `random` module comes with quite a few functions, per [docs.python.org/3/library/random.html](https://docs.python.org/3/library/random.html).
    
    Solved code below:
    
    ```python
    import random as rn
    try:
        n = input('Level: ')
        n = int(n)
    except ValueError:
        pass
    while True:
        try:
            p = input('Guess: ')
            p = int(p)
            s = rn.randrange(0, n, 1)
            if p < s:
                print('Too small!')
            elif p > n:
                continue
            elif p > s:
                print('Too large!')
            elif p == s:
                print('Just right!')
                break
            else:
                continue
        except IndexError:
            pass
        except ValueError:
            pass
    ```
    
    Explanation:
    
    This code represents a simple number guessing game with certain logic and error handling. Let's go through it step by step:
    
    - **`import random as rn`**: Imports the `random` module and assigns it the alias `rn` for ease of use.
    - **Outer `try-except` block:**
        - **`n = input('Level: ')`**: Asks the user to enter the level of the game (presumably the maximum value for the random number).
        - **`n = int(n)`**: Tries to convert the input to an integer. If successful, the game continues; otherwise, if a non-integer value is entered, it proceeds to the `except ValueError` block.
        - **`except ValueError:`**: Catches the `ValueError` if the input cannot be converted to an integer and does nothing (`pass`).
    - **`while True:`**: Starts an infinite loop for the game to keep running until the user guesses the correct number and breaks out of the loop.
    - **Inner `try-except` block:**
        - **`p = input('Guess: ')`**: Asks the user to make a guess.
        - **`p = int(p)`**: Tries to convert the guess to an integer. If successful, it continues to the guess evaluation logic; otherwise, if a non-integer value is entered, it proceeds to the `except ValueError` block.
        - **`s = rn.randrange(0, n, 1)`**: Generates a random number (`s`) between 0 (inclusive) and `n` (exclusive), where `n` is the level entered earlier by the user.
        - **Guess evaluation logic:**
            - If the guess (`p`) is less than the random number (`s`), it prints 'Too small!'
            - If the guess is greater than `n`, it continues the loop without further processing.
            - If the guess is greater than the random number, it prints 'Too large!'
            - If the guess matches the random number, it prints 'Just right!' and breaks out of the loop.
        - **`except IndexError:`** and **`except ValueError:`**: These `except` blocks catch specific errors:
            - `IndexError`: Catches errors that might occur when trying to access an index that doesn't exist (although it's not used in this context).
            - `ValueError`: Catches errors raised when conversion to integers fails and continues the loop without any action (`pass`).
    
    Overall, this code creates a simple number guessing game where the user needs to guess a number between 0 and the level they specified. The program provides hints based on the user's guesses until the correct number is guessed, or the loop is terminated by an improper input (non-integer guess).