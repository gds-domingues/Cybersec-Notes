# Little Professor

Tags: Libraries
.py/file: ../../../../../../attachments/c5f4fd00-8d92-4cd2-ab6f-39b135bd1716/professor.py
Exercise Number: 5
Problem Set: 4
Status: Done
URL: https://cs50.harvard.edu/python/2022/psets/4/professor/

One of David’s first toys as a child, funny enough, was [Little Professor](https://en.wikipedia.org/wiki/Little_Professor), a “calculator” that would generate ten different math problems for David to solve. For instance, if the toy were to display `4 + 0 =` , David would (hopefully) answer with `4`. If the toy were to display `4 + 1 =` , David would (hopefully) answer with `5`. If David were to answer incorrectly, the toy would display `EEE`. And after three incorrect answers for the same problem, the toy would simply display the correct answer (e.g., `4 + 0 = 4` or `4 + 1 = 5`).

In a file called `professor.py`, implement a program that:

- Prompts the user for a level, . If the user does not input `1`, `2`, or `3`, the program should prompt again.
- Randomly generates ten (10) math problems formatted as `X + Y =` , wherein each of `X` and `Y` is a non-negative integer with  digits. No need to support operations other than addition (`+`).
- Prompts the user to solve each of those problems. If an answer is not correct (or not even a number), the program should output `EEE` and prompt the user again, allowing the user up to three tries in total for that problem. If the user has still not answered correctly after three tries, the program should output the correct answer.
- The program should ultimately output the user’s score: the number of correct answers out of 10.

Structure your program as follows, wherein `get_level` prompts (and, if need be, re-prompts) the user for a level and returns `1`, `2`, or `3`, and `generate_integer` returns a randomly generated non-negative integer with `level` digits or raises a `ValueError` if `level` is not `1`, `2`, or `3`:

Solved code below:

```python
import random

def get_level():
    while True:
        try:
            level = int(input('Level: '))
            if level not in [1, 2, 3]:
                raise ValueError()
            return level
        except ValueError:
            print("Invalid input. Please enter 1, 2, or 3.")

def generate_integer(level):
    if level == 1:
        return random.randint(0, 9)
    elif level == 2:
        return random.randint(10, 99)
    elif level == 3:
        return random.randint(100, 999)

def main():
    score = 0
    level = get_level()

    for _ in range(10):
        x = generate_integer(level)
        y = generate_integer(level)
        correct_answer = x + y

        attempts = 0
        while attempts < 3:
            try:
                user_answer = int(input(f"{x} + {y} = "))
                if user_answer == correct_answer:
                    score += 1
                    break
                else:
                    print('EEE')
                    attempts += 1
            except ValueError:
                print("EEE")
                attempts += 1
        else:
            print(f"Correct answer: {correct_answer}")

    print(f"{score}")
    return 0
if __name__ == "__main__":
    main()
```

Explanation:

Let's break down the code step by step:

1. **`get_level` function:**
    - This function prompts the user to input a level (1, 2, or 3) and uses a **`while`** loop to keep asking until a valid input is provided.
    - It uses a **`try-except`** block to catch a **`ValueError`** if the input is not an integer or is not in the range [1, 2, 3].
    - If a valid input is received, the function returns the chosen level.
2. **`generate_integer` function:**
    - This function takes a level as an argument and generates a random integer based on the specified ranges for each level.
    - If the level is 1, it generates a random integer between 0 and 9 (inclusive).
    - If the level is 2, it generates a random integer between 10 and 99 (inclusive).
    - If the level is 3, it generates a random integer between 100 and 999 (inclusive).
3. **`main` function:**
    - The main part of the script where the game logic is implemented.
    - It initializes the **`score`** variable to 0 and calls the **`get_level`** function to get the game level from the user.
    - Then, it enters a loop to run the game 10 times (as indicated by **`for _ in range(10)`**).
    - For each iteration, it generates two random integers (**`x`** and **`y`**) based on the chosen level and calculates the **`correct_answer`** by adding them.
    - It then enters another loop to give the user three attempts to answer the addition question correctly.
    - Inside this loop, it uses a **`try-except`** block to handle user input. If the input is not a valid integer, it catches the **`ValueError`** and prompts the user again.
    - If the user's answer is correct, it increments the **`score`** and breaks out of the loop. Otherwise, it prints "EEE" and allows the user to try again.
    - If the user fails to answer correctly after three attempts, it prints the correct answer.
    - After the game is complete, it prints the total score out of 10.
4. **`if __name__ == "__main__":`**
    - This block ensures that the **`main`** function is executed only if the script is run as the main program (not imported as a module).

In summary, the code is a simple addition game where the user is asked to input the level of difficulty, and then they are presented with addition questions based on the chosen level. The user has three attempts to answer each question, and the final score is displayed at the end.