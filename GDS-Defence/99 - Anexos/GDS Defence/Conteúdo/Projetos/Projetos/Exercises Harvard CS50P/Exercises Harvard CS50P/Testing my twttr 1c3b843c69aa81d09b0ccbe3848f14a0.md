# Testing my twttr

Tags: Unit Tests
.py/file: ../../../../../../attachments/c1241325-8940-426b-8dff-0e1931e11ea6/twttr.py, ../../../../../../attachments/3481aeb3-e902-4331-8554-dfb8a7c644f0/test_twttr.py
Deadline: December 18, 2023 → December 31, 2023
Exercise Number: 1
Problem Set: 5
Status: Done
URL: https://cs50.harvard.edu/python/2022/psets/5/test_twttr/

In a file called `twttr.py`, reimplement [Setting up my twttr](https://cs50.harvard.edu/python/2022/psets/2/twttr/) from [Problem Set 2](https://cs50.harvard.edu/python/2022/psets/2/), restructuring your code per the below, wherein `shorten` expects a `str` as input and returns that same `str` but with all vowels (A, E, I, O, and U) omitted, whether inputted in uppercase or lowercase.

```python
def main():
    ...

def shorten(word):
    ...

if __name__ == "__main__":
    main()
```

Then, in a file called `test_twttr.py`, implement **one or more** functions that collectively test your implementation of `shorten` thoroughly, each of whose names should begin with `test_` so that you can execute your tests with:

```bash
pytest test_twttr.py
```

Be sure to include

```python
import twttr
```

or

```python
from twttr import shorten
```

- atop `test_twttr.py` so that you can call `shorten` in your tests.
- Take care to `return`, not `print`, a `str` in `shorten`. Only `main` should call `print`.

Solved (twttr) code below:

```python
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
```

Solved (test_twttr) code below:

```python
from twttr import shorten

def test_shorten():
    assert shorten("testing") == "tstng"
    assert shorten("this is my tweet!") == "ths s my twt!"
    assert shorten("UPPERCASE") == "PPRCS"
    assert shorten("s0meth1ng") == "s0mth1ng"
```