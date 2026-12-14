def convert(a):
    a = a.replace(':)', '🙂')
    a = a.replace(':(', '🙁')
    return a
x = input()
x = convert(x)
print(x)
