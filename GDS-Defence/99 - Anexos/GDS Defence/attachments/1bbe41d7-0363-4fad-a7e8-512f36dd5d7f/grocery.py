products = {}
try:
    while True:

        item = input().lower()

        if item in products:
           products[item] += 1

        else:
            products[item] = 1

except EOFError:
        sorted_items = sorted(products.items())
        for key, value in sorted_items:
            print(f"{value} {key.upper()}")
