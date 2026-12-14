def main():
    word = input("Input: ")
    shortened_word = shorten(word)
    print("Output: " + shortened_word)

def shorten(word):
        word_vowels = ""
        for letter in word:
            if not letter.lower() in ['a', 'e', 'i', 'o', 'u']:
                word_vowels += letter
        return word_vowels

if __name__ == "__main__":
    main()
