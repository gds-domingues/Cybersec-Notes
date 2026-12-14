def convert(time):

    hours, minutes = time.split(':')
    hours = float(hours)
    minutes = float(minutes)
    return hours + minutes / 60

def meal_time_indicator(time):

    time_in_hours = convert(time)

    if 7.0 <= time_in_hours <= 8.0:
        print("breakfast time")
    elif 12.0 <= time_in_hours <= 13.0:
        print("lunch time")
    elif 18.0 <= time_in_hours <= 19.0:
        print("dinner time")

def main():

    user_time = input("What Time is It?: ")

    meal_time_indicator(user_time)

if __name__ == "__main__":
    main()
