---
tipo: projeto
notion_id: 1c3b843c69aa8135bfebeb13fc9d7b39
fonte_url: https://app.notion.com/p/1c3b843c69aa8135bfebeb13fc9d7b39
titulo_original: Little Professor
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Libraries
ultima_edicao_origem: '2025-03-27T17:39:22.972Z'
tags:
- area/programacao-e-automacao
- tipo/projeto
- origem/github
- github/codigo
- origem/gds-defence
- tecnologia/python
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_04
estado_pendencia: sem_pendencias_identificadas
pendencias: []
codigo_github_projeto: CS50P-Solutions
codigo_github_arquivos:
- pset4/professor/professor.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Little Professor

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### professor.py

[`pset4/professor/professor.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset4/professor/professor.py) · `f3c0a1ef746f`

```python
import random

# Function to get the user-selected level (1, 2, or 3)
def get_level():
    while True:
        try:
            level = int(input('Level: '))
            
            # Check if the entered level is 1, 2, or 3
            if level not in [1, 2, 3]:
                raise ValueError()
            
            return level
        except ValueError:
            print("Invalid input. Please enter 1, 2, or 3.")

# Function to generate a random integer based on the selected level
def generate_integer(level):
    if level == 1:
        return random.randint(0, 9)
    elif level == 2:
        return random.randint(10, 99)
    elif level == 3:
        return random.randint(100, 999)

# Main game logic
def main():
    score = 0
    level = get_level()

    # Loop for 10 questions
    for _ in range(10):
        x = generate_integer(level)
        y = generate_integer(level)
        correct_answer = x + y

        attempts = 0
        # Allow the user up to 3 attempts for each question
        while attempts < 3:
            try:
                user_answer = int(input(f"{x} + {y} = "))
                
                # Check if the user's answer is correct
                if user_answer == correct_answer:
                    score += 1
                    break
                else:
                    print('Incorrect answer. Try again.')
                    attempts += 1
            except ValueError:
                # Handle the case where the user enters a non-integer
                print("Invalid input. Please enter an integer.")
                attempts += 1
        else:
            # If the user exceeds 3 attempts, reveal the correct answer
            print(f"Correct answer: {correct_answer}")

    # Print the final score
    print(f"Your score: {score}")
    return 0

# Entry point to the script
if __name__ == "__main__":
    main()

"""
This code is a simple arithmetic quiz game where the user needs to answer addition questions. 
The user selects a level (1, 2, or 3), and for each question, they have up to 3 attempts to answer correctly. 
The final score is then displayed.
"""
```

^gh-66d2a279177835

### Material anterior da nota
<!-- fim-gds-git:fontes -->

One of David’s first toys as a child, funny enough, was [Little Professor](https://en.wikipedia.org/wiki/Little_Professor), a “calculator” that would generate ten different math problems for David to solve. For instance, if the toy were to display <code>4 + 0 = </code>, David would (hopefully) answer with <code>4</code>. If the toy were to display <code>4 + 1 = </code>, David would (hopefully) answer with <code>5</code>. If David were to answer incorrectly, the toy would display <code>EEE</code>. And after three incorrect answers for the same problem, the toy would simply display the correct answer (e.g., <code>4 + 0 = 4</code> or <code>4 + 1 = 5</code>).

In a file called <code>professor.py</code>, implement a program that:

- Prompts the user for a level, . If the user does not input <code>1</code>, <code>2</code>, or <code>3</code>, the program should prompt again.
- Randomly generates ten (10) math problems formatted as <code>X + Y = </code>, wherein each of <code>X</code> and <code>Y</code> is a non-negative integer with  digits. No need to support operations other than addition (<code>+</code>).
- Prompts the user to solve each of those problems. If an answer is not correct (or not even a number), the program should output <code>EEE</code> and prompt the user again, allowing the user up to three tries in total for that problem. If the user has still not answered correctly after three tries, the program should output the correct answer.
- The program should ultimately output the user’s score: the number of correct answers out of 10.

Structure your program as follows, wherein <code>get_level</code> prompts (and, if need be, re-prompts) the user for a level and returns <code>1</code>, <code>2</code>, or <code>3</code>, and <code>generate_integer</code> returns a randomly generated non-negative integer with <code>level</code> digits or raises a <code>ValueError</code> if <code>level</code> is not <code>1</code>, <code>2</code>, or <code>3</code>:

Solved code below:

```py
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

1. <b><code>get_level</code></b><b> function:</b>
   - This function prompts the user to input a level (1, 2, or 3) and uses a <b><code>while</code></b> loop to keep asking until a valid input is provided.
   - It uses a <b><code>try-except</code></b> block to catch a <b><code>ValueError</code></b> if the input is not an integer or is not in the range \[1, 2, 3\].
   - If a valid input is received, the function returns the chosen level.
2. <b><code>generate_integer</code></b><b> function:</b>
   - This function takes a level as an argument and generates a random integer based on the specified ranges for each level.
   - If the level is 1, it generates a random integer between 0 and 9 (inclusive).
   - If the level is 2, it generates a random integer between 10 and 99 (inclusive).
   - If the level is 3, it generates a random integer between 100 and 999 (inclusive).
3. <b><code>main</code></b><b> function:</b>
   - The main part of the script where the game logic is implemented.
   - It initializes the <b><code>score</code></b> variable to 0 and calls the <b><code>get_level</code></b> function to get the game level from the user.
   - Then, it enters a loop to run the game 10 times (as indicated by <b><code>for _ in range(10)</code></b>).
   - For each iteration, it generates two random integers (<b><code>x</code></b> and <b><code>y</code></b>) based on the chosen level and calculates the <b><code>correct_answer</code></b> by adding them.
   - It then enters another loop to give the user three attempts to answer the addition question correctly.
   - Inside this loop, it uses a <b><code>try-except</code></b> block to handle user input. If the input is not a valid integer, it catches the <b><code>ValueError</code></b> and prompts the user again.
   - If the user's answer is correct, it increments the <b><code>score</code></b> and breaks out of the loop. Otherwise, it prints "EEE" and allows the user to try again.
   - If the user fails to answer correctly after three attempts, it prints the correct answer.
   - After the game is complete, it prints the total score out of 10.
4. <b><code>if __name__ == "__main__":</code></b>
   - This block ensures that the <b><code>main</code></b> function is executed only if the script is run as the main program (not imported as a module).

In summary, the code is a simple addition game where the user is asked to input the level of difficulty, and then they are presented with addition questions based on the chosen level. The user has three attempts to answer each question, and the final score is displayed at the end.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-8135-bfeb-eb13fc9d7b39/c5f4fd00-8d92-4cd2-ab6f-39b135bd1716?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=professor.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa810c9004ee1a506afe92"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa81c1b836fae3c9e5e2dd"]
- **Exercise Number** — 5
- **Problem Set** — 4
- **Status** — Done
- **Tags** — ["Libraries"]
- **date:Deadline:is_datetime** — 0
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/4/professor/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa8135bfebeb13fc9d7b39)
