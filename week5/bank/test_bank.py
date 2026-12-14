from bank import value


def test_Hello():
    assert value("Hello, sir! How can I help you?") == 0

def test_uppercase_HELLO():
    assert value("HELLO, BRO") == 0

def test_lowercase_hello():
    assert value("hello dear user") == 0

def test_uppercase_H():
    assert value("Hey, dear kid") == 20
    assert value("Hi, how are you?") == 20
    assert value("How are you?") == 20

def test_lowercase_h():
    assert value("hey, what's up?") == 20
    assert value("hi! please do something") == 20
    assert value("how dare you?") == 20

def test_no_greet():
    assert value("What's up?") == 100
    assert value("Which horse is yours?") == 100
    assert value("O.. Hello, sir! all good") == 100

def test_int_value():
    assert value("123, hello, my dear friend!") == 100
