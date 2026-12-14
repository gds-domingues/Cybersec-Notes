def main():
    greeting = input().lower()
    a = value(greeting)
    print(a)


def value(greeting):
    if greeting.startswith("hello"):
        greeting = 0
        return  greeting
    elif greeting.startswith("h"):
         greeting = 20
         return greeting
    else:
        greeting = 100
        return greeting

if __name__ == "__main__":
    main()
