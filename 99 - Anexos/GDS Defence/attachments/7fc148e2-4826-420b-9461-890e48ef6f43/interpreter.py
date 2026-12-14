e = input("Expression: ")
x, y, z = e.split(" ")
x = float(x)
z = float(z)

if y == "+":
    print(x+z)
elif y == "-":
    print(x-z)
elif y == "*":
    print(x*z)
else:
    print(x/z)

