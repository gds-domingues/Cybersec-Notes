# Nutrition

Tags: Loops
.py/file: ../../../../../../attachments/a8293a9b-6ce0-4f2f-a1de-71e1ee0a4d89/nutrition.py
Deadline: November 17, 2023
Exercise Number: 5
Problem Set: 2
Status: Done
URL: https://cs50.harvard.edu/python/2022/psets/2/nutrition/

The U.S. Food & Drug Adminstration (FDA) offers [downloadable/printable posters](https://www.fda.gov/food/food-labeling-nutrition/nutrition-information-raw-fruits-vegetables-and-fish) that “show nutrition information for the 20 most frequently consumed raw fruits … in the United States. Retail stores are welcome to download the posters, print, display and/or distribute them to consumers in close proximity to the relevant foods in the stores.”

In a file called `nutrition.py`, implement a program that prompts ~~consumers~~ users to input a fruit (case-insensitively) and then outputs the number of calories in one portion of that fruit, per the [FDA’s poster for fruits](https://cs50.harvard.edu/python/2022/psets/2/nutrition/Nutrition-Information-for-Raw-Fruits---small-PDF-Poster.pdf), which is also [available as text](https://www.fda.gov/food/food-labeling-nutrition/raw-fruits-poster-text-version-accessible-version). Capitalization aside, assume that users will input fruits exactly as written in the poster (e.g., `strawberries`, not `strawberry`). Ignore any input that isn’t a fruit.

- Rather than use a conditional with 20 Boolean expressions, one for each fruit, better to use a `dict` to associate a fruit with its calories!
- If `k` is a `str` and `d` is a `dict`, you can check whether `k` is a key in `d` with code like:
    
    `if k **in** d:       ...`
    

Solved code below:

```python
fruit = input('Item: ').lower().strip()
calories = dict([('apple', 130),
                 ('avocado', 50),
                 ('banana', 110),
                 ('grapefruit', 60),
                 ('grapes', 90),
                 ('honeydew melon', 50),
                 ('kiwifruit', 90),
                 ('lemon', 15),
                 ('lime', 20),
                 ('nectarine', 60),
                 ('orange', 80),
                 ('peach', 60),
                 ('pear', 100),
                 ('plums', 70),
                 ('strawberries', 50),
                 ('sweet cherries', 100),
                 ('tangerine', 50),
                 ('watermelon', 80)])
for k in calories:
    if fruit == k:
        print('Calories: ', calories[fruit])
    elif fruit != k:
        continue
    else:
        break

```

Explanation:
This code snippet is designed to look up the calorie count for a given fruit entered by the user. Let's break it down step by step:

```python
fruit = input('Item: ').lower().strip()

```

- `input('Item: ')`: Prompts the user to input the name of a fruit.
- `.lower()`: Converts the input string to lowercase to ensure case-insensitive comparisons.
- `.strip()`: Removes leading and trailing whitespace from the input string.
- Stores the cleaned input in the variable `fruit`.

```python
calories = dict([('apple', 130),
                 # Dictionary containing fruit names as keys and their respective calorie counts as values
                 # ... (other fruits and calorie counts)
                 ('watermelon', 80)])

```

The `calories` dictionary holds pairs of fruit names as keys and their corresponding calorie counts as values.

```python
for k in calories:
    if fruit == k:
        print('Calories: ', calories[fruit])
    elif fruit != k:
        continue
    else:
        break

```

- `for k in calories:`: Iterates through each key in the `calories` dictionary.
- `if fruit == k:`: Checks if the user-inputted `fruit` matches the current key `k` in the loop.
    - If there's a match, it prints the corresponding calorie count for that fruit.
- `elif fruit != k:`: If the fruit doesn't match the current key `k`, it continues to the next iteration without performing any action.
- `else:`: If the fruit doesn't match any key in the dictionary, it breaks out of the loop. However, this part of the code is not reachable because the `elif` statement is effectively the inverse of the `if` condition.

### Example:

- If the user enters 'apple', the code will print 'Calories: 130' because it matches the 'apple' key in the `calories` dictionary.
- If the user enters a fruit not present in the dictionary, the code won't print anything specific regarding the calorie count because the loop won't find a matching key.

This code snippet effectively looks up the calorie count for a fruit entered by the user from a pre-defined dictionary and prints it if the fruit is found. If not found, it doesn't display any calorie count information.