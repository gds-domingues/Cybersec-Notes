def main():
    fraction = input('Fraction: ')
    a = convert(fraction)
    b = gauge(a)
    return b


def convert(fraction):

          x, y = fraction.split('/')
          x = int(x)
          y = int(y)
          p = round((x/y)*100)
          p = int(p)
          return p


def gauge(percentage):
          
          if percentage >= 99:
            return 'F'
          elif percentage <= 1:
            return 'E'
          else:
            return (f'{percentage}%')


if __name__ == "__main__":
    main()
