from PIL import Image, ImageOps
import sys, os

def main():
    arguments_check()
    extention_check()
    shirt_resize()

def arguments_check():
    if len(sys.argv) > 3:
        sys.exit('Too many arguments')
    elif len(sys.argv) < 3:
        sys.exit('Too few arguments')
    elif not os.path.isfile(sys.argv[1]):
        sys.exit("Invalid Path")

def shirt_resize():
    try:
        shirt = Image.open('shirt.png')
        image = Image.open(sys.argv[1])

        image = ImageOps.fit(image, shirt.size)
        image.paste(shirt,shirt)

        image.save(sys.argv[2])

    except FileNotFoundError:
        sys.exit('File not found')

def extention_check():
    a, b = os.path.splitext(sys.argv[1])
    c, d = os.path.splitext(sys.argv[2])
    if b != d:
        sys.exit('Files must have same extention')
        
if __name__ == "__main__":
    main()
