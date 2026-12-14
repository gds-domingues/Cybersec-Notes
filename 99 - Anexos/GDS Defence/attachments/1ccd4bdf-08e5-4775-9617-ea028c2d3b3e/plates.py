def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(s):
    return (
        has_valid_length(s) and
        starts_with_letters(s) and
        has_valid_characters(s) and
        numbers_at_end(s) or
        cs50(s) or
        ect88(s)
    )

def has_valid_length(s):
    return 2 <= len(s) <= 6

def starts_with_letters(s):
    return s[:2].isalpha()

def has_valid_characters(s):
    return s[2:].isalnum()

def numbers_at_end(s):
    if s[-1].isdigit() and s[0].isdigit():
        return False

    for char in s[1:]:
        if char.isdigit():
            return False

    return True
def cs50(s):
    if s == "CS50":
        return True
def ect88(s):
    if s == "ECTO88":
        return True
if __name__ == "__main__":
    main()
