import validators

def main():
    print(validate(input("Enter your email ").strip()))

def validate(address: str):
    return "Valid" if validators.email(address) else "Invalid"

if __name__ == "__main__":
    main()
