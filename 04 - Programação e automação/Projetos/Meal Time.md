---
tipo: projeto
notion_id: 1c3b843c69aa81f8993ece552267145d
fonte_url: https://app.notion.com/p/1c3b843c69aa81f8993ece552267145d
titulo_original: Meal Time
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Conditionals
ultima_edicao_origem: '2025-03-27T17:39:22.982Z'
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
- pset1/meal/meal.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Meal Time

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### meal.py

[`pset1/meal/meal.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset1/meal/meal.py) · `4b53d9bb0327`

```python
# Function to convert time from HH:MM format to a decimal representation
def convert(time):
    # Split the time into hours and minutes
    hours, minutes = time.split(':')
    # Convert hours and minutes to float type for decimal representation
    hours = float(hours)
    minutes = float(minutes)
    # Calculate the total time in hours
    return hours + minutes / 60

# Function to determine meal time based on the given time
def meal_time_indicator(time):
    # Convert the input time to a decimal representation
    time_in_hours = convert(time)

    # Check if the time falls within specified meal time ranges
    if 7.0 <= time_in_hours <= 8.0:
        print("Breakfast time")
    elif 12.0 <= time_in_hours <= 13.0:
        print("Lunch time")
    elif 18.0 <= time_in_hours <= 19.0:
        print("Dinner time")

# Main function to get user input and call the meal_time_indicator function
def main():
    # Get user input for the current time
    user_time = input("What Time is It?: ")
    # Call the meal_time_indicator function with the user-provided time
    meal_time_indicator(user_time)

# Entry point to the program
if __name__ == "__main__":
    # Call the main function when the script is executed
    main()
"""
This code takes a time input in HH:MM format, converts it to a decimal representation, 
and then checks if it falls within specified ranges for breakfast, lunch, or dinner. 
The result is printed based on the time provided by the user.
"""
```

^gh-fdf420ad6f81ba

### Material anterior da nota
<!-- fim-gds-git:fontes -->

Suppose that you’re in a country where it’s customary to eat breakfast between 7:00 and 8:00, lunch between 12:00 and 13:00, and dinner between 18:00 and 19:00. Wouldn’t it be nice if you had a program that could tell you what to eat when?

In <code>meal.py</code>, implement a program that prompts the user for a time and outputs whether it’s <code>breakfast time</code>, <code>lunch time</code>, or <code>dinner time</code>. If it’s not time for a meal, don’t output anything at all. Assume that the user’s input will be formatted in 24-hour time as <code>#:##</code> or <code>##:##</code>. And assume that each meal’s time range is inclusive. For instance, whether it’s 7:00, 7:01, 7:59, or 8:00, or anytime in between, it’s time for breakfast.

Structure your program per the below, wherein <code>convert</code> is a function (that can be called by <code>main</code>) that converts <code>time</code>, a <code>str</code> in 24-hour format, to the corresponding number of hours as a <code>float</code>. For instance, given a <code>time</code> like <code>"7:30"</code> (i.e., 7 hours and 30 minutes), <code>convert</code> should return <code>7.5</code> (i.e., 7.5 hours).

```py
def main():
    ...

def convert(time):
    ...

if __name__== "__main__":
main()
```

Solved code below:

```py
def convert(time):

    hours, minutes = time.split(':')
    hours = float(hours)
    minutes = float(minutes)
    return hours + minutes / 60

def meal_time_indicator(time):

    time_in_hours = convert(time)

    if 7.0 <= time_in_hours <= 8.0:
        print("breakfast time")
    elif 12.0 <= time_in_hours <= 13.0:
        print("lunch time")
    elif 18.0 <= time_in_hours <= 19.0:
        print("dinner time")

def main():

    user_time = input("What Time is It?: ")

    meal_time_indicator(user_time)

if __name__ == "__main__":
    main()
```

Explanation:

This code is a Python script that determines meal times based on the input time provided by the user. Let's break it down step by step:

### Function <code>convert(time)</code>

```py
def convert(time):
    hours, minutes = time.split(':')
    hours = float(hours)
    minutes = float(minutes)
    return hours + minutes / 60
```

- <code>convert(time)</code>: This function takes a time in the format of 'hh:mm' as a string and converts it into a floating-point number representing hours and minutes combined.
- <code>time.split(':')</code>: Splits the input time string at the colon (':') to separate hours and minutes.
- <code>hours = float(hours)</code> and <code>minutes = float(minutes)</code>: Converts hours and minutes from strings to floats for arithmetic operations.
- <code>return hours + minutes / 60</code>: Calculates the time in hours by adding the hours to the fraction of minutes as hours (minutes divided by 60).

### Function <code>meal_time_indicator(time)</code>

```py
def meal_time_indicator(time):
    time_in_hours = convert(time)
    if 7.0 <= time_in_hours <= 8.0:
        print("breakfast time")
    elif 12.0 <= time_in_hours <= 13.0:
        print("lunch time")
    elif 18.0 <= time_in_hours <= 19.0:
        print("dinner time")
```

- <code>meal_time_indicator(time)</code>: This function takes the converted time and determines the meal time.
- <code>time_in_hours = convert(time)</code>: Converts the input time using the <code>convert()</code> function.
- The <code>if</code> and <code>elif</code> conditions check if the <code>time_in_hours</code> falls within specific ranges to determine meal times:
  - If the time falls between 7 and 8, it's considered breakfast time.
  - If it falls between 12 and 13 (1 PM), it's considered lunchtime.
  - If it falls between 18 and 19 (6 PM to 7 PM), it's considered dinner time.
- The function prints the meal time based on the condition met.

### Function <code>main()</code>

```py
def main():
    user_time = input("What Time is It?: ")
    meal_time_indicator(user_time)

if __name__ == "__main__":
    main()
```

- <code>main()</code>: This function is the entry point of the script.
- <code>user_time = input("What Time is It?: ")</code>: Prompts the user to input the time.
- <code>meal_time_indicator(user_time)</code>: Calls the <code>meal_time_indicator()</code> function with the user-provided time.

### Execution

The script asks the user for a time input, converts it into hours, and then determines whether it's breakfast, lunch, or dinner time based on the conditions specified in the <code>meal_time_indicator()</code> function.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-81f8-993e-ce552267145d/2a76c774-15aa-4f5a-afa2-f14fa30bf9d9?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=meal.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa817b8d88e587cec9b05f"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa8179bcc2c39613bdf6b5"]
- **Exercise Number** — 5
- **Problem Set** — 1
- **Status** — Done
- **Tags** — ["Conditionals"]
- **date:Deadline:is_datetime** — 0
- **date:Deadline:start** — 2023-11-10
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/1/meal/

Área: [[Mapa - Programação e automação]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa81f8993ece552267145d)
