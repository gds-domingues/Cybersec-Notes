---
tipo: projeto
notion_id: 1c3b843c69aa817bae23f2cdf2fc12f4
fonte_url: https://app.notion.com/p/1c3b843c69aa817bae23f2cdf2fc12f4
titulo_original: Cookie Jar
caminho_original:
- GDS Defence
- Conteúdo
- Projetos
- Projetos
- Exercises Harvard CS50P
- Exercises Harvard CS50P
tags_originais:
- Objected-Oriented
ultima_edicao_origem: '2025-03-27T17:39:22.982Z'
tags:
- area/seguranca-de-aplicacoes-e-produtos
- tipo/projeto
- origem/github
- github/codigo
- origem/gds-defence
- tecnologia/python
estado_importacao: integral
cobertura_conteudo: completa
responsavel: gds_area_08
estado_pendencia: sem_pendencias_identificadas
pendencias: []
codigo_github_projeto: CS50P-Solutions
codigo_github_arquivos:
- pset8/jar/jar.py
- pset8/jar/test_jar.py
codigo_github_estado: integral
codigo_github_revisao: 242fba96774a197a81a024ab85bdfc992dc92de3
codigo_github_data: '2026-12-13'
---
# Cookie Jar

<!-- gds-git:fontes -->
## Código do GitHub

[[04 - Programação e automação/Python/Exercises Harvard CS50P|CS50P-Solutions]] · [[90 - Manutenção/Sincronização GitHub e Obsidian|Histórico de importação]]

### jar.py

[`pset8/jar/jar.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset8/jar/jar.py) · `835df0acc27f`

```python
class Jar:
    # Constructor method to initialize the cookie jar with a specified capacity (default is 12)
    def __init__(self, capacity=12):
        # Check if the given capacity is a non-negative integer
        if not isinstance(capacity, int) or capacity < 0:
            raise ValueError("Capacity must be a non-negative integer")
        
        # Set the capacity and initialize the number of cookies in the jar to 0
        self._capacity = capacity
        self._cookies = 0

    # String representation of the Jar, using emoji to represent the cookies
    def __str__(self):
        return "🍪" * self._cookies

    # Method to deposit a specified number of cookies into the jar
    def deposit(self, n):
        # Check if the given number of cookies to deposit is a non-negative integer
        if not isinstance(n, int) or n < 0:
            raise ValueError("Number of cookies to deposit must be a non-negative integer")
        
        # Check if depositing the specified number of cookies exceeds the jar's capacity
        if self._cookies + n > self._capacity:
            raise ValueError("Exceeds the cookie jar's capacity")
        
        # Update the number of cookies in the jar
        self._cookies += n

    # Method to withdraw a specified number of cookies from the jar
    def withdraw(self, n):
        # Check if the given number of cookies to withdraw is a non-negative integer
        if not isinstance(n, int) or n < 0:
            raise ValueError("Number of cookies to withdraw must be a non-negative integer")
        
        # Check if withdrawing the specified number of cookies exceeds the current number of cookies
        if n > self._cookies:
            raise ValueError("Not enough cookies in the jar")
        
        # Update the number of cookies in the jar after withdrawal
        self._cookies -= n

    # Property to get the capacity of the cookie jar
    @property
    def capacity(self):
        return self._capacity

    # Property to get the current number of cookies in the jar
    @property
    def size(self):
        return self._cookies

"""
The code defines a Jar class representing a cookie jar. 
The class has a constructor method that initializes the jar with a specified capacity (default is 12), 
and it includes input validation to ensure that the capacity is a non-negative integer. 
The class has methods for depositing and withdrawing a specified number of cookies, each with corresponding input validations. 
It also provides a string representation using emoji to visualize the number of cookies in the jar. 
Two properties, capacity and size, are defined to access the jar's capacity and the current number of cookies, respectively. 
The code emphasizes proper encapsulation and validation to maintain the integrity of the jar's state.
"""
```

^gh-d28d022897881c

### test_jar.py

[`pset8/jar/test_jar.py`](https://github.com/gds-domingues/CS50P-Solutions/blob/242fba96774a197a81a024ab85bdfc992dc92de3/pset8/jar/test_jar.py) · `18664c8da805`

```python
from jar import Jar  # Assuming the Jar class is defined in a module named 'jar'

# Test case for the initialization of the Jar class
def test_init():
    jar = Jar()
    # Check if the default capacity is set to 12
    assert jar.capacity == 12
    # Check if the initial size is 0
    assert jar.size == 0

# Test case for the string representation of the Jar class
def test_str():
    jar = Jar()
    # Check if an empty jar is represented as an empty string
    assert str(jar) == ""
    # Deposit 1 cookie and check the string representation
    jar.deposit(1)
    assert str(jar) == "🍪"
    # Deposit 11 more cookies and check the string representation
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"

# Test case for depositing cookies into the Jar class
def test_deposit():
    jar = Jar()
    # Deposit 5 cookies and check if the size is updated
    jar.deposit(5)
    assert jar.size == 5
    # Deposit 7 more cookies, exceeding the capacity, and check if the size is capped at the capacity
    jar.deposit(7)
    assert jar.size == 12
    # Check if the string representation reflects the deposited cookies
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"
    # Test depositing more than the capacity and check if it raises a ValueError
    try:
        jar.deposit(1)
    except ValueError as e:
        assert str(e) == "Exceeds the cookie jar's capacity"

# Test case for withdrawing cookies from the Jar class
def test_withdraw():
    jar = Jar()
    # Deposit 10 cookies and withdraw 5, checking if the size and string representation are updated
    jar.deposit(10)
    jar.withdraw(5)
    assert jar.size == 5
    assert str(jar) == "🍪🍪🍪🍪🍪"
    # Test withdrawing more cookies than available and check if it raises a ValueError
    try:
        jar.withdraw(7)
    except ValueError as e:
        assert str(e) == "Not enough cookies in the jar"

"""
This code defines a set of test cases for a hypothetical Jar class, presumably defined in a module named 'jar'. 
The first test case (test_init()) checks if the initialization of a Jar object sets its default capacity to 12 and the initial size to 0. 
The second test case (test_str()) verifies the string representation of the jar, 
starting with an empty jar and then depositing and checking different quantities of cookies. 
The third test case (test_deposit()) focuses on the deposit functionality, 
checking if the size is updated correctly and if exceeding the capacity raises a ValueError with the appropriate message. 
The fourth test case (test_withdraw()) tests the withdrawal functionality, 
ensuring that the size and string representation are updated accordingly and that attempting to withdraw more cookies than available 
raises a ValueError with the expected message. The tests collectively assess the basic functionalities and error handling of the Jar class.
"""
```

^gh-12e3ac74d14adc

### Material anterior da nota
<!-- fim-gds-git:fontes -->

Suppose that you’d like to implement a [cookie jar](https://en.wikipedia.org/wiki/Cookie_jar) in which to store cookies. In a file called <code>jar.py</code>, implement a <code>class</code> called <code>Jar</code> with these methods:

- <code>__init__</code> should initialize a cookie jar with the given <code>capacity</code>, which represents the maximum number of cookies that can fit in the cookie jar. If <code>capacity</code> is not a non-negative <code>int</code>, though, <code>__init__</code> should instead raise a <code>ValueError</code>.
- <code>__str__</code> should return a <code>str</code> with  , where  is the number of cookies in the cookie jar. For instance, if there are 3 cookies in the cookie jar, then <code>str</code> should return <code>""</code>
- <code>deposit</code> should add <code>n</code> cookies to the cookie jar. If adding that many would exceed the cookie jar’s capacity, though, <code>deposit</code> should instead raise a <code>ValueError</code>.
- <code>withdraw</code> should remove <code>n</code> cookies from the cookie jar. Nom nom nom. If there aren’t that many cookies in the cookie jar, though, <code>withdraw</code> should instead raise a <code>ValueError</code>.
- <code>capacity</code> should return the cookie jar’s capacity.
- <code>size</code> should return the number of cookies actually in the cookie jar, initially <code>0</code>.

Structure your <code>class</code> per the below. You may not alter these methods’ parameters, but you may add your own methods.

```py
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

Either before or after you implement <code>jar.py</code>, additionally implement, in a file called <code>test_jar.py</code>, <b>four or more</b> functions that collectively test your implementation of <code>Jar</code> thoroughly, each of whose names should begin with <code>test_</code> so that you can execute your tests with:

<code>pytest test_jar.py</code>

Note that it’s not as easy to test instance methods as it is to test functions alone, since instance methods sometimes manipulate the same “state” (i.e., instance variables). To test one method (e.g., <code>withdraw</code>), then, you might need to call another method first (e.g., <code>deposit</code>). But the method you call first might itself not be correct!

And so programmers sometimes [mock](https://en.wikipedia.org/wiki/Mock_object) (i.e., simulate) state when testing methods, as with Python’s own [mock object library](https://docs.python.org/3/library/unittest.mock.html), so that you can call just the one method but modify the underlying state first, without calling the other method to do so.

For simplicity, though, no need to mock any state. Implement your tests as you normally would!

```py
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

Solved code below (jar.py):<br />

```javascript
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

test\_jar:

```py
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

Python code defines a simple class <b><code>Jar</code></b> to represent a cookie jar. The class has methods for initializing the jar, depositing cookies, withdrawing cookies, and properties to get the jar's capacity and current size.

Here's a breakdown of the <b><code>Jar</code></b> class:

```py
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

The accompanying <b><code>test_jar.py</code></b> file contains test cases using the <b><code>pytest</code></b> framework to ensure that the <b><code>Jar</code></b> class functions as expected. The tests cover initialization, string representation, depositing, and withdrawing cookies, as well as handling error cases when attempting to deposit more cookies than the jar's capacity or withdrawing more cookies than available.

These tests serve as a form of documentation and validation for the expected behavior of the <b><code>Jar</code></b> class. If you run the tests using <b><code>pytest test_jar.py</code></b> in the command line, it should confirm whether the implementation works as intended.

## Propriedades no Notion

- **.py/file** — ["notion-file-block://1c3b843c-69aa-817b-ae23-f2cdf2fc12f4/3455a53b-d1be-4951-b13a-dc0e703cbe82?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=jar.py", "notion-file-block://1c3b843c-69aa-817b-ae23-f2cdf2fc12f4/3b67b742-b0b3-47e6-866f-79c464b8b555?space_id=027a468d-21f6-409a-8d5a-7c010e8bd2ce&name=test_jar.py"]
- **Bloqueado por** — ["https://app.notion.com/p/1c3b843c69aa818db92cc898508032c3"]
- **Bloqueando** — ["https://app.notion.com/p/1c3b843c69aa8187b915c254586cb90e"]
- **Exercise Number** — 2
- **Problem Set** — 8
- **Status** — Done
- **Tags** — ["Objected-Oriented"]
- **date:Deadline:is_datetime** — 0
- **userDefined:URL** — https://cs50.harvard.edu/python/2022/psets/8/jar/

Área: [[Mapa - Segurança de aplicações e produtos]]. [Original no Notion](https://app.notion.com/p/1c3b843c69aa817bae23f2cdf2fc12f4)
