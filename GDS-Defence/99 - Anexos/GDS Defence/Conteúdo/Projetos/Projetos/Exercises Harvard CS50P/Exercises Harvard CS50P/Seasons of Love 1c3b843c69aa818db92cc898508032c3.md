# Seasons of Love

Tags: Objected-Oriented
.py/file: ../../../../../../attachments/c1817f23-0d96-4c08-b57c-ff922e5a1b37/seasons.py, ../../../../../../attachments/dcb07235-1e9d-4c43-acd8-d39ab1783a87/test_seasons.py
Exercise Number: 1
Problem Set: 8
Status: Done
URL: https://cs50.harvard.edu/python/2022/psets/8/seasons/

Assuming there are 365 days in a year, there are 365×24×60=525,600 minutes in that same year (because there are 24 hours in a day and 60 minutes in an hour). But how many minutes are there in two or more years? Well, it depends on how many of those are [leap years](https://en.wikipedia.org/wiki/Leap_year) with 366 days, per the [Gregorian calendar](https://en.wikipedia.org/wiki/Gregorian_calendar), as some of them could have 1×24×60=1,440 additional minutes. In fact, how many minutes has it been since you were born? Well, that, too, depends on how many leap years there have been since! There is an [algorithm](https://en.wikipedia.org/wiki/Leap_year#Algorithm) for such, but let’s not reinvent that wheel. Let’s use a library instead. Fortunately, Python comes with a `datetime` module that has a class called `date` that can help, per [docs.python.org/3/library/datetime.html#date-objects](https://docs.python.org/3/library/datetime.html#date-objects).

In a file called `seasons.py`, implement a program that prompts the user for their date of birth in `YYYY-MM-DD` format and then ~~sings~~ prints how old they are in minutes, rounded to the nearest integer, using English words instead of numerals, just like the song from *Rent*, without any `and` between words. Since a user might not know the time at which they were born, assume, for simplicity, that the user was born at midnight (i.e., 00:00:00) on that date. And assume that the current time is also midnight. In other words, even if the user runs the program at noon, assume that it’s actually midnight, on the same date. Use `datetime.date.today` to get today’s date, per [docs.python.org/3/library/datetime.html#datetime.date.today](https://docs.python.org/3/library/datetime.html#datetime.date.today).

Structure your program per the below, not only with a `main` function but also with one or more other functions as well:

```python
from datetime import date

def main():
    ...

...

if __name__ == "__main__":
    main()
```

You’re welcome to import other (built-in) libraries, or any that are specified in the below hints. Exit via `sys.exit` if the user does not input a date in `YYYY-MM-DD` format. Ensure that your program will not raise any exceptions.

Either before or after you implement `seasons.py`, additionally implement, in a file called `test_seasons.py`, **one or more** functions that test your implementation of any functions besides `main` in `seasons.py` thoroughly, each of whose names should begin with `test_` so that you can execute your tests with:

`pytest test_seasons.py`

- Note that the `date` class comes with quite a few methods and “supported operations,” per [docs.python.org/3/library/datetime.html#date-objects](https://docs.python.org/3/library/datetime.html#date-objects). In particular, the class implements `__sub__`, per [docs.python.org/3/library/operator.html#operator.__sub__](https://docs.python.org/3/library/operator.html#operator.__sub__), overloading  in such a way that subtracting one `date` object from another returns a `timedelta` object, which itself comes with several (read-only) “instance attributes,” per [docs.python.org/3/library/datetime.html#timedelta-objects](https://docs.python.org/3/library/datetime.html#timedelta-objects).
- Note that the `inflect` module comes with quite a few methods, per [pypi.org/project/inflect](https://pypi.org/project/inflect/). You can install it with:
    
    `pip install inflect`
    
    Solved code below (seasons.py):
    
    ```python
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
    ```
    
    test_seasons.py:
    
    ```python
    from seasons import convert_minutes_to_words
    
    def test_seasons():
        assert convert_minutes_to_words(15266880) == "Fifteen million, two hundred sixty-six thousand, eight hundred eighty minutes"
        assert convert_minutes_to_words(12592800) == "Twelve million, five hundred ninety-two thousand, eight hundred minutes"
        assert convert_minutes_to_words(17370720) == "Seventeen million, three hundred seventy thousand, seven hundred twenty minutes"
        assert convert_minutes_to_words(29, 1, 2983) == "Invalid Date"
    ```
    
    Explanation:
    
    **seasons.py:**
    
    - **Libraries Imported:**
        - **`datetime`**: Used for working with dates and times.
        - **`sys`**: Provides access to some variables used or maintained by the Python interpreter.
        - **`math`**: Provides mathematical functions.
        - **`inflect`**: A library for converting numbers to words.
    - **Functions:**
        - **`get_user_date_of_birth`**: Takes user input for the date of birth in the format 'YYYY-MM-DD', converts it to a **`datetime.date`** object, and handles exceptions for invalid input.
        - **`calculate_age_in_minutes`**: Calculates the age of the user in minutes based on their date of birth using **`datetime`** and **`math`**.
        - **`convert_minutes_to_words`**: Converts a given number of minutes into words using the **`inflect`** library, manipulating the output to remove the word "and."
        - **`main`**: Orchestrates the main execution flow, taking user input, calculating age in minutes, converting to words, and printing the result.
    - **Execution Check:**
        - The **`main`** function is executed only if the script is run directly (**`__name__ == "__main__"`**).
    
    **test_seasons.py:**
    
    - **Libraries Imported:**
        - No additional libraries imported.
    - **Test Function:**
        - **`test_seasons`**: Contains multiple **`assert`** statements to check whether the **`convert_minutes_to_words`** function produces the expected output for different input values.
        - Input values are chosen to cover various scenarios, including typical age values in minutes and an invalid date.
    
    These files together create a program that interacts with the user to get their date of birth, calculates their age in minutes, converts that duration into words, and prints the result. The test file ensures that the conversion function works as expected under different conditions.