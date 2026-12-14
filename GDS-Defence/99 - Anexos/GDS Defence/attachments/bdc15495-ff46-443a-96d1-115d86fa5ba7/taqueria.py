products = {
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}

total = 0

try:
    while True:
        try:
            item = input('Item: ').title()
        except EOFError:
            break

        if item in products:
            price = products[item]
            total += price
            print(f"${total:.2f}")
        else:
            print("Item not found")
            continue

except KeyboardInterrupt:
    pass


