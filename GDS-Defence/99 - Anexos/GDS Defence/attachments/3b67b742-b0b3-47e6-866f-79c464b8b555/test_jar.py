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
