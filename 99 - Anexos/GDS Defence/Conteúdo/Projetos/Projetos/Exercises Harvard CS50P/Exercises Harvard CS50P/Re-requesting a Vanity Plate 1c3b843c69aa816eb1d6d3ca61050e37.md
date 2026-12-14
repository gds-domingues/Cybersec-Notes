# Re-requesting a Vanity Plate

Tags: Unit Tests
.py/file: ../../../../../../attachments/8001c634-85da-45b5-a464-5079b95d3a4d/plates.py, ../../../../../../attachments/0fccc91e-6c45-4241-a41d-b041114199f0/test_plates.py
Exercise Number: 3
Problem Set: 5
Status: Done
URL: https://cs50.harvard.edu/python/2022/psets/5/test_plates/

In a file called `plates.py`, reimplement [Vanity Plates](https://cs50.harvard.edu/python/2022/psets/2/plates/) from [Problem Set 2](https://cs50.harvard.edu/python/2022/psets/2/), restructuring your code per the below, wherein `is_valid` still expects a `str` as input and returns `True` if that `str` meets all requirements and `False` if it does not, but `main` is only called if the value of `__name__` is `"__main__"`:

```python
def main():
    ...

def is_valid(s):
    ...

if __name__ == "__main__":
    main()
```

Then, in a file called `test_plates.py`, implement **four or more** functions that collectively test your implementation of `is_valid` thoroughly, each of whose names should begin with `test_` so that you can execute your tests with:

```python
pytest test_plates.py
```

Be sure to include

```python
import plates
```

or

```python
from plates import is_valid
```

- atop `test_plates.py` so that you can call `is_valid` in your tests.
- Take care to `return`, not `print`, a `bool` in `is_valid`. Only `main` should call `print`.

Solved code below (plates.py):

```python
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
```

Solved code below (test_plates.py):

```python
from plates import is_valid

def test_is_valid():
    assert is_valid("CS50")
    assert not is_valid("H")
    assert not is_valid("AI2.14")
    assert not is_valid("thistoolong")
    assert not is_valid("AAA22A")
    assert not is_valid("CS05")
    assert not is_valid("57EED")
    assert not is_valid("32")
```