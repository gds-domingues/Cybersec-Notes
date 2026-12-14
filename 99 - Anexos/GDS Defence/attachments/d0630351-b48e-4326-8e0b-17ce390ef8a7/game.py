import random as rn
try:
    n = input('Level: ')
    n = int(n)
except ValueError:
    pass
while True:
    try:
        p = input('Guess: ')
        p = int(p)
        s = rn.randrange(0, n, 1)
        if p < s:
            print('Too small!')
        elif p > n:
            continue
        elif p > s:
            print('Too large!')
        elif p == s:
            print('Just right!')
            break
        else:
            continue
    except IndexError:
        pass
    except ValueError:
        pass

