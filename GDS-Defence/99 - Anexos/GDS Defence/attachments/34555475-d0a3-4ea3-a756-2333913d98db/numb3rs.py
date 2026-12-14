def main():
    print(validate(input("IPv4 Address: ")))

def validate(ip):
    try:
        w, x, y, z = ip.split('.')
        w, x, y, z = int(w), int(x), int(y), int(z)
        if w> 255 or x > 255 or y > 255 or z > 255:
            return False
        elif w == '' or x == '' or y == '' or z == '':
            return False
        else:
            return True
    except ValueError:
        return False

if __name__ == "__main__":
    main()
