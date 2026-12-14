---
tipo: projeto
notion_id: 1c3b843c69aa810c9004ee1a506afe92
fonte_url: https://app.notion.com/p/1c3b843c69aa810c9004ee1a506afe92
titulo_original: Guessing Game
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Libraries
ultima_edicao_origem: '2025-03-27T17:39:22.976Z'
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
- pset4/game/game.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Guessing Game

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### game.py

[`pset4/game/game.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset4/game/game.py) · `ff677e7337d9`

```python
import random as rn

try:
    # Get user input for the level
    n = input('Level: ')
    n = int(n)
except ValueError:
    # Handle the case where the input for the level is not a valid integer
    pass

# Infinite loop to continuously prompt the user for guesses
while True:
    try:
        # Get user input for the guess
        p = input('Guess: ')
        p = int(p)
        
        # Generate a random number within the specified level
        s = rn.randrange(0, n, 1)

        # Compare the guess with the random number
        if p < s:
            print('Too small!')
        elif p > n:
            # If the guess is greater than the specified level, continue to the next iteration
            continue
        elif p > s:
            print('Too large!')
        elif p == s:
            print('Just right!')
            # Break out of the loop if the guess is correct
            break
        else:
            # Continue to the next iteration if none of the above conditions are met
            continue
    except IndexError:
        # Handle the case where an IndexError occurs (e.g., if the specified level is 0)
        pass
    except ValueError:
        # Handle the case where the input for the guess is not a valid integer
        pass

"""
This code is a guessing game where the user needs to guess a randomly generated number within a specified level. 
The program provides feedback on whether the guess is too small, too large, or just right. 
The loop continues until the correct guess is made. 
The provided code includes error handling for cases where the user inputs non-integer values or the level is 0.
"""
```

^gh-db1c18bb33ff56

### Material anterior da nota
<!-- fim-gds-git:fontes -->

I’m thinking of a number between 1 and 100…

What is it?

In a file called <code>game.py</code>, implement a program that:

- Prompts the user for a level,
- . If the user does not input a positive integer, the program should prompt again.
- Randomly generates an integer between 1 and
- , inclusive, using the <code>random</code> module.
- Prompts the user to guess that integer. If the guess is not a positive integer, the program should prompt the user again.
  - If the guess is smaller than that integer, the program should output <code>Too small!</code> and prompt the user again.
  - If the guess is larger than that integer, the program should output <code>Too large!</code> and prompt the user again.
  - If the guess is the same as that integer, the program should output <code>Just right!</code> and exit.

Hints

- Note that the <code>random</code> module comes with quite a few functions, per [docs.python.org/3/library/random.html](https://docs.python.org/3/library/random.html).

Solved code below:

```py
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

- <b><code>import random as rn</code></b>: Imports the <code>random</code> module and assigns it the alias <code>rn</code> for ease of use.
- <b>Outer </b><b><code>try-except</code></b><b> block:</b>
  - <b><code>n = input('Level: ')</code></b>: Asks the user to enter the level of the game (presumably the maximum value for the random number).
  - <b><code>n = int(n)</code></b>: Tries to convert the input to an integer. If successful, the game continues; otherwise, if a non-integer value is entered, it proceeds to the <code>except ValueError</code> block.
  - <b><code>except ValueError:</code></b>: Catches the <code>ValueError</code> if the input cannot be converted to an integer and does nothing (<code>pass</code>).
- <b><code>while True:</code></b>: Starts an infinite loop for the game to keep running until the user guesses the correct number and breaks out of the loop.
- <b>Inner </b><b><code>try-except</code></b><b> block:</b>
  - <b><code>p = input('Guess: ')</code></b>: Asks the user to make a guess.
  - <b><code>p = int(p)</code></b>: Tries to convert the guess to an integer. If successful, it continues to the guess evaluation logic; otherwise, if a non-integer value is entered, it proceeds to the <code>except ValueError</code> block.
  - <b><code>s = rn.randrange(0, n, 1)</code></b>: Generates a random number (<code>s</code>) between 0 (inclusive) and <code>n</code> (exclusive), where <code>n</code> is the level entered earlier by the user.
  - <b>Guess evaluation logic:</b>
    - If the guess (<code>p</code>) is less than the random number (<code>s</code>), it prints 'Too small!'
    - If the guess is greater than <code>n</code>, it continues the loop without further processing.
    - If the guess is greater than the random number, it prints 'Too large!'
    - If the guess matches the random number, it prints 'Just right!' and breaks out of the loop.
  - <b><code>except IndexError:</code></b> and <b><code>except ValueError:</code></b>: These <code>except</code> blocks catch specific errors:
    - <code>IndexError</code>: Catches errors that might occur when trying to access an index that doesn't exist (although it's not used in this context).
    - <code>ValueError</code>: Catches errors raised when conversion to integers fails and continues the loop without any action (<code>pass</code>).

Overall, this code creates a simple number guessing game where the user needs to guess a number between 0 and the level they specified. The program provides hints based on the user's guesses until the correct number is guessed, or the loop is terminated by an improper input (non-integer guess).

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-810c-9004-ee1a506afe92/d0630351-b48e-4326-8e0b-17ce390ef8a7?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=game.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa816db445f3daaa1ab98c"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa8135bfebeb13fc9d7b39"]
- **Exercise Number** — 4
- **Problem Set** — 4
- **Status** — Done
- **Tags** — ["Libraries"]
- **date:Deadline:is_datetime** — 0
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/4/game/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa810c9004ee1a506afe92)
