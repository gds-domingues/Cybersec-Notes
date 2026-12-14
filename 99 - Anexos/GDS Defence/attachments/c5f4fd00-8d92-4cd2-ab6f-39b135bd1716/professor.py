import random

def get_level():
    while True:
        try:
            level = int(input('Level: '))
            if level not in [1, 2, 3]:
                raise ValueError()
            return level
        except ValueError:
            print("Invalid input. Please enter 1, 2, or 3.")

def generate_integer(level):
    if level == 1:
        return random.randint(0, 9)
    elif level == 2:
        return random.randint(10, 99)
    elif level == 3:
        return random.randint(100, 999)

def main():
    score = 0
    level = get_level()

    for _ in range(10):
        x = generate_integer(level)
        y = generate_integer(level)
        correct_answer = x + y

        attempts = 0
        while attempts < 3:
            try:
                user_answer = int(input(f"{x} + {y} = "))
                if user_answer == correct_answer:
                    score += 1
                    break
                else:
                    print('EEE')
                    attempts += 1
            except ValueError:
                print("EEE")
                attempts += 1
        else:
            print(f"Correct answer: {correct_answer}")

    print(f"{score}")
    return 0
if __name__ == "__main__":
    main()
