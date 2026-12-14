import re

def main():
    html = input("HTML: ").strip()
    print(parse(html))

def parse(s):
    try:

        url: re.Match[s] = re.search('(?<=embed\/).*?(?=")', s)

        return f"https://youtu.be/{url.group(0)}"
    except Exception:
        return None

if __name__ == "__main__":
    main()

