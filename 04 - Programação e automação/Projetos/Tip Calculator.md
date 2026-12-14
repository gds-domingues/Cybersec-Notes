---
tipo: projeto
notion_id: 1c3b843c69aa8188bb87cf2f5877946d
fonte_url: https://app.notion.com/p/1c3b843c69aa8188bb87cf2f5877946d
titulo_original: Tip Calculator
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- basics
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
revisao_tecnica: pendente
estado_pendencia: em_revisao
pendencias:
- Revisar precisão técnica, atualização e correspondência com a fonte antes do fechamento.
codigo_github_projeto: CS50P-Solutions
codigo_github_arquivos:
- pset0/tip/tip.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Tip Calculator

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### tip.py

[`pset0/tip/tip.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset0/tip/tip.py) · `0d88a560ed12`

```python
def main():
    # Get the cost of the meal from the user and convert it to a floating-point number
    dollars = dollars_to_float(input("How much was the meal? "))
    
    # Get the desired tip percentage from the user and convert it to a floating-point number
    percent = percent_to_float(input("What percentage would you like to tip? "))
    
    # Calculate the tip amount by multiplying the meal cost and the tip percentage
    tip = dollars * percent
    
    # Print the calculated tip amount formatted with two decimal places
    print(f"Leave ${tip:.2f}")

def dollars_to_float(d):
    # Remove the dollar sign from the input string and convert the result to a floating-point number
    d_w = d.replace("$", "")
    return float(d_w)

def percent_to_float(p):
    # Remove the percentage sign from the input string, convert to a floating-point number, and divide by 100
    p_w = p.replace("%", "")
    p_w = float(p_w) / 100
    return float(p_w)

# Call the main function to run the program
if __name__ == "__main__":
    main()

    """
    This code take user input for the cost of a meal and the desired tip percentage, 
    calculates the tip amount, and then prints the result. The dollars_to_float and 
    percent_to_float functions handle the conversion of input strings to floating-point 
    numbers, removing any extra characters like dollar signs or percentage signs.
    """
```

^gh-7e2a584c63211d

### Material anterior da nota
<!-- fim-gds-git:fontes -->

In the United States, it’s customary to leave a tip for your server after dining in a restaurant, typically an amount equal to 15% or more of your meal’s cost. Not to worry, though, we’ve written a tip calculator for you, below!

```py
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

Well, we’ve written <i>most</i> of a tip calculator for you. Unfortunately, we didn’t have time to implement two functions:

- <code>dollars_to_float</code>, which should accept a <code>str</code> as input (formatted as <code>$##.##</code>, wherein each <code>#</code> is a decimal digit), remove the leading <code>$</code>, and return the amount as a <code>float</code>. For instance, given <code>$50.00</code> as input, it should return <code>50.0</code>.
- <code>percent_to_float</code>, which should accept a <code>str</code> as input (formatted as <code>##%</code>, wherein each <code>#</code> is a decimal digit), remove the trailing <code>%</code>, and return the percentage as a <code>float</code>. For instance, given <code>15%</code> as input, it should return <code>0.15</code>.

Assume that the user will input values in the expected formats.

- Recall that <code>input</code> returns a <code>str</code>, per [docs.python.org/3/library/functions.html#input](https://docs.python.org/3/library/functions.html#input).
- Recall that <code>float</code> can convert a <code>str</code> to a <code>float</code>, per [docs.python.org/3/library/functions.html#float](https://docs.python.org/3/library/functions.html#float).
- Recall that a <code>str</code> comes with quite a few methods, per [docs.python.org/3/library/stdtypes.html#string-methods](https://docs.python.org/3/library/stdtypes.html#string-methods).

Solved code below:

```py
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

### 1. <code>main()</code>

- Takes user input for the cost of a meal (<code>dollars</code>) and the percentage for the tip (<code>percent</code>).
- Calculates the tip amount (<code>tip</code>) based on the meal cost and tip percentage.
- Prints the calculated tip amount formatted to two decimal places.

### 2. <code>dollars_to_float(d)</code>

- Takes a string (<code>d</code>) representing a dollar amount (potentially with a dollar sign).
- Removes the dollar sign if present and converts the string to a floating-point number.
- Returns the converted float value.

### 3. <code>percent_to_float(p)</code>

- Takes a string (<code>p</code>) representing a percentage (potentially with a percentage sign).
- Removes the percentage sign if present, converts the string to a float, and divides it by 100 to get the decimal value of the percentage.
- Returns the converted float value representing the decimal percentage.

### Execution Flow:

1. The <code>main()</code> function is called to start the program.
2. User inputs for meal cost and tip percentage are collected.
3. <code>dollars_to_float()</code> function is called with the meal cost input, converting it to a float.
4. <code>percent_to_float()</code> function is called with the tip percentage input, converting it to a float representing the decimal form of the percentage.
5. The tip amount is calculated by multiplying the meal cost (<code>dollars</code>) by the tip percentage (<code>percent</code>).
6. The calculated tip amount is printed, formatted with two decimal places.

This code is a simple tip calculator that takes user inputs, converts them to appropriate numeric formats, calculates the tip based on the meal cost and percentage, and prints the resulting tip amount.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-8188-bb87-cf2f5877946d/9d84269e-d5bf-4f0a-93a4-2c81b6cb0ad7?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=tip.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa81bbb369e23ef3d04583"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa815ea962f080eead054d"]
- **Exercise Number** — 5
- **Problem Set** — 0
- **Status** — Done
- **Tags** — ["basics"]
- **date:Deadline:is_datetime** — 0
- **date:Deadline:start** — 2023-11-03
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/0/tip/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa8188bb87cf2f5877946d)
