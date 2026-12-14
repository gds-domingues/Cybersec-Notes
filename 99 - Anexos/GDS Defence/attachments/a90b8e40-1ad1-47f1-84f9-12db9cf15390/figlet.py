import sys
import random
from pyfiglet import Figlet

def get_random_font():
    figlet = Figlet()
    fonts = figlet.getFonts()
    return random.choice(fonts)

def main():
    if len(sys.argv) == 1:
        font_name = get_random_font()
    elif len(sys.argv) == 3 and (sys.argv[1] == '-f' or sys.argv[1] == '--font'):
        font_name = sys.argv[2]
    else:
        sys.exit("Usage: python figlet.py [-f FONT_NAME]")

    figlet = Figlet(font=font_name)
    text = input("Enter text: ")
    output = figlet.renderText(text)
    print(output)

if __name__ == "__main__":
    main()
