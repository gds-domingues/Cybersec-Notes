import inflect as inf

def print_plural(items):

    p = inf.engine()
    plurals = p.join(items)
    print('Adieu, adieu, to', plurals)

user_inputs = []

def main():

    while True:
        try:
            item = input()
            user_inputs.append(item)
        except EOFError:
            print_plural(user_inputs)
            break

main()
