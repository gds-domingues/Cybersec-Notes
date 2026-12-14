while 1:
     try:
          split = input('Fraction: ')
          x, y = split.split('/')
          x = int(x)
          y = int(y)
          p = round((x/y)*100)
          p = int(p)
          if p >= 99:
               print('F')
               break
          elif p <= 1:
               print('E')
               break
          else:
               print(f'{p}%')
               break
     except ValueError:
          pass
     except ZeroDivisionError:
          pass

