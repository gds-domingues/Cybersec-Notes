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
