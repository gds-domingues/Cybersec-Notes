# Cookie Jar

Tags: Objected-Oriented
.py/file: ../../../../../../attachments/3455a53b-d1be-4951-b13a-dc0e703cbe82/jar.py, ../../../../../../attachments/3b67b742-b0b3-47e6-866f-79c464b8b555/test_jar.py
Exercise Number: 2
Problem Set: 8
Status: Done
URL: https://cs50.harvard.edu/python/2022/psets/8/jar/

Suppose that you’d like to implement a [cookie jar](https://en.wikipedia.org/wiki/Cookie_jar) in which to store cookies. In a file called `jar.py`, implement a `class` called `Jar` with these methods:

- `__init__` should initialize a cookie jar with the given `capacity`, which represents the maximum number of cookies that can fit in the cookie jar. If `capacity` is not a non-negative `int`, though, `__init__` should instead raise a `ValueError`.
- `__str__` should return a `str` with  , where  is the number of cookies in the cookie jar. For instance, if there are 3 cookies in the cookie jar, then `str` should return `""`
- `deposit` should add `n` cookies to the cookie jar. If adding that many would exceed the cookie jar’s capacity, though, `deposit` should instead raise a `ValueError`.
- `withdraw` should remove `n` cookies from the cookie jar. Nom nom nom. If there aren’t that many cookies in the cookie jar, though, `withdraw` should instead raise a `ValueError`.
- `capacity` should return the cookie jar’s capacity.
- `size` should return the number of cookies actually in the cookie jar, initially `0`.

Structure your `class` per the below. You may not alter these methods’ parameters, but you may add your own methods.

```python
class Jar:
    def __init__(self, capacity=12):
        ...

    def __str__(self):
        ...

    def deposit(self, n):
        ...

    def withdraw(self, n):
        ...

    @property
    def capacity(self):
        ...

    @property
    def size(self):
        ...
```

Either before or after you implement `jar.py`, additionally implement, in a file called `test_jar.py`, **four or more** functions that collectively test your implementation of `Jar` thoroughly, each of whose names should begin with `test_` so that you can execute your tests with:

`pytest test_jar.py`

Note that it’s not as easy to test instance methods as it is to test functions alone, since instance methods sometimes manipulate the same “state” (i.e., instance variables). To test one method (e.g., `withdraw`), then, you might need to call another method first (e.g., `deposit`). But the method you call first might itself not be correct!

And so programmers sometimes [mock](https://en.wikipedia.org/wiki/Mock_object) (i.e., simulate) state when testing methods, as with Python’s own [mock object library](https://docs.python.org/3/library/unittest.mock.html), so that you can call just the one method but modify the underlying state first, without calling the other method to do so.

For simplicity, though, no need to mock any state. Implement your tests as you normally would!

```python
from jar import Jar

def test_init():
    ...

def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"

def test_deposit():
    ...

def test_withdraw():
    ...
```

Solved code below (jar.py):

```
class Jar:
    def __init__(self, capacity=12):
        if not isinstance(capacity, int) or capacity < 0:
            raise ValueError("Capacity must be a non-negative integer")
        self._capacity = capacity
        self._cookies = 0

    def __str__(self):
        return "🍪" * self._cookies

    def deposit(self, n):
        if not isinstance(n, int) or n < 0:
            raise ValueError("Number of cookies to deposit must be a non-negative integer")
        if self._cookies + n > self._capacity:
            raise ValueError("Exceeds the cookie jar's capacity")
        self._cookies += n

    def withdraw(self, n):
        if not isinstance(n, int) or n < 0:
            raise ValueError("Number of cookies to withdraw must be a non-negative integer")
        if n > self._cookies:
            raise ValueError("Not enough cookies in the jar")
        self._cookies -= n

    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self._cookies
```

test_jar:

```python
from jar import Jar

def test_init():
    jar = Jar()
    assert jar.capacity == 12
    assert jar.size == 0

def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"

def test_deposit():
    jar = Jar()
    jar.deposit(5)
    assert jar.size == 5
    jar.deposit(7)
    assert jar.size == 12
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"
    # Test depositing more than the capacity
    try:
        jar.deposit(1)
    except ValueError as e:
        assert str(e) == "Exceeds the cookie jar's capacity"

def test_withdraw():
    jar = Jar()
    jar.deposit(10)
    jar.withdraw(5)
    assert jar.size == 5
    assert str(jar) == "🍪🍪🍪🍪🍪"
    # Test withdrawing more cookies than available
    try:
        jar.withdraw(7)
    except ValueError as e:
        assert str(e) == "Not enough cookies in the jar"
```

Explanation:

Python code defines a simple class **`Jar`** to represent a cookie jar. The class has methods for initializing the jar, depositing cookies, withdrawing cookies, and properties to get the jar's capacity and current size.

Here's a breakdown of the **`Jar`** class:

```python
pythonCopy code
class Jar:
    def __init__(self, capacity=12):
        # Initializes the jar with a given capacity (default is 12)
        if not isinstance(capacity, int) or capacity < 0:
            raise ValueError("Capacity must be a non-negative integer")
        self._capacity = capacity
        self._cookies = 0

    def __str__(self):
        # Returns a string representation of the jar, using 🍪 emoji to represent cookies
        return "🍪" * self._cookies

    def deposit(self, n):
        # Deposits 'n' cookies into the jar
        if not isinstance(n, int) or n < 0:
            raise ValueError("Number of cookies to deposit must be a non-negative integer")
        if self._cookies + n > self._capacity:
            raise ValueError("Exceeds the cookie jar's capacity")
        self._cookies += n

    def withdraw(self, n):
        # Withdraws 'n' cookies from the jar
        if not isinstance(n, int) or n < 0:
            raise ValueError("Number of cookies to withdraw must be a non-negative integer")
        if n > self._cookies:
            raise ValueError("Not enough cookies in the jar")
        self._cookies -= n

    @property
    def capacity(self):
        # Property to get the jar's capacity
        return self._capacity

    @property
    def size(self):
        # Property to get the current number of cookies in the jar
        return self._cookies
```

The accompanying **`test_jar.py`** file contains test cases using the **`pytest`** framework to ensure that the **`Jar`** class functions as expected. The tests cover initialization, string representation, depositing, and withdrawing cookies, as well as handling error cases when attempting to deposit more cookies than the jar's capacity or withdrawing more cookies than available.

These tests serve as a form of documentation and validation for the expected behavior of the **`Jar`** class. If you run the tests using **`pytest test_jar.py`** in the command line, it should confirm whether the implementation works as intended.