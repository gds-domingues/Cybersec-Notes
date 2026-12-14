from datetime import date, datetime
import sys
import math
import inflect

p = inflect.engine()

def get_user_date_of_birth():
    user_date_str = input("Enter your date of birth in YYYY-MM-DD format: ")
    try:
        user_date = datetime.strptime(user_date_str, '%Y-%m-%d').date()
        return user_date
    except ValueError:
        sys.exit('Invalid date format. Please enter the date in YYYY-MM-DD format.')

def calculate_age_in_minutes(user_date):
    today = date.today()
    birth_datetime = datetime.combine(user_date, datetime.min.time())
    today_datetime = datetime.combine(today, datetime.min.time())
    age_difference = today_datetime - birth_datetime
    age_in_minutes = math.ceil(age_difference.total_seconds() / 60)
    return age_in_minutes


def convert_minutes_to_words(minutes):
    words = p.number_to_words(minutes)
    words_without_and = words.replace(' and ', ' ')
    return words_without_and.capitalize()

def main():
    user_date_of_birth = get_user_date_of_birth()
    age_in_minutes = calculate_age_in_minutes(user_date_of_birth)
    age_in_words = convert_minutes_to_words(age_in_minutes)
    print(f"{age_in_words} minutes")

if __name__ == "__main__":
    main()


