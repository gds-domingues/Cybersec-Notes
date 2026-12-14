---
tipo: projeto
notion_id: 1c3b843c69aa811dbf15df43bc62fe97
fonte_url: https://app.notion.com/p/1c3b843c69aa811dbf15df43bc62fe97
titulo_original: Coke Machine
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Loops
ultima_edicao_origem: '2025-03-27T17:39:22.980Z'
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
- pset2/coke/coke.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Coke Machine

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### coke.py

[`pset2/coke/coke.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset2/coke/coke.py) · `a330209a977d`

```python
# Initial amount due
amount_due = 50

# Infinite loop to simulate a vending machine until the user decides to exit
while True:
    # Display the current amount due
    print("Amount Due:", amount_due)

    # Get user input for the coin to be inserted
    insert_coin = input("Insert Coin: ")
    insert_coin = int(insert_coin)

    # Check if the inserted coin is a valid denomination (5, 10, 25, or 50)
    if insert_coin == 5 or insert_coin == 10 or insert_coin == 25 or insert_coin == 50:
        # Calculate the change owned after the coin is inserted
        change_owned = amount_due - insert_coin

        # Check if there is still remaining amount due after the coin is inserted
        if change_owned > 0:
            # Update the amount due if change is still owed
            amount_due = amount_due - insert_coin
        elif change_owned < 0:
            # If change is negative, the user has overpaid, calculate the change and exit the loop
            change_owned = (change_owned * (-1))
            print("Change Owed:", change_owned)
            break
        else:
            # If change is zero, exit the loop
            print("Change Owed:", change_owned)
            break
"""
This code simulates a vending machine where the user can insert coins (5, 10, 25, or 50) to pay the amount due. 
It calculates the change owed to the user or exits the loop if the amount is fully paid. 
The user can keep inserting coins until the desired amount is paid or receive change if they overpay.
"""
```

^gh-027111d8825e9d

### Material anterior da nota
<!-- fim-gds-git:fontes -->

Suppose that a machine sells bottles of Coca-Cola (Coke) for 50 cents<br />and only accepts coins in these denominations:

25 cents, 10 cents, and 5 cents.

In a file called <code>coke.py</code>, implement a program that prompts the user to insert a coin, one at a<br />time, each time informing the user of the amount due. Once the user has<br />inputted at least 50 cents, output how many cents in change the user is<br />owed.

Assume that the user will only input integers, and ignore any<br />integer that isn’t an accepted denomination.

Solved code below:

```py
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

```py
amount_due = 50

```

- <code>amount_due = 50</code>: Initializes the amount due as 50 units (could be 50 cents, 50 dollars, etc.).

```py
while(1):
    print("Amount Due:", amount_due)
    insert_coin = input("Insert Coin: ")
    insert_coin = int(insert_coin)

```

- <code>while(1):</code>: Starts an infinite loop to continuously prompt the user to insert coins until the transaction is completed.
- <code>print("Amount Due:", amount_due)</code>: Prints the current amount due.
- <code>insert_coin = input("Insert Coin: ")</code>: Prompts the user to insert a coin.
- <code>insert_coin = int(insert_coin)</code>: Converts the user input from string to an integer.

```py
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
  - <code>change_owned = amount_due - insert_coin</code>: Calculates the change owned after the coin is inserted.
  - If the change owned is greater than 0 (<code>change_owned > 0</code>), it updates the <code>amount_due</code>.
  - If the change owned is less than 0 (<code>change_owned < 0</code>), it calculates the absolute value of the change owed and prints it as the "Change Owed." Then, it exits the loop (<code>break</code>).
  - If the change owned is exactly 0 (<code>change_owned == 0</code>), it prints that no change is owed and exits the loop (<code>break</code>).
- The code continuously prompts the user to insert coins until the amount due is fully paid or exceeded. Once the payment covers the amount due, it stops and provides any change owed or confirms that no change is needed.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-811d-bf15-df43bc62fe97/274834d0-e406-479e-8348-6fc8d9786f1c?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=coke.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa8179bcc2c39613bdf6b5"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa81789c50c5eedc5f691b"]
- **Exercise Number** — 2
- **Problem Set** — 2
- **Status** — Done
- **Tags** — ["Loops"]
- **date:Deadline:is_datetime** — 0
- **date:Deadline:start** — 2023-11-14
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/2/coke/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa811dbf15df43bc62fe97)
