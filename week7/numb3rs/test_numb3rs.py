from numb3rs import validate

def test_matches():
    assert validate("54.34.235.65") == True
    assert validate("12.43.54.34.32") == False
    assert validate("21.34,43.3") == False
    assert validate("34.64.234.34.") == False
    assert validate("43.34.3") == False
    assert validate("65.34.61 5") == False


def test_formatted_zero():
    assert validate("75.34.0.5") == True
    assert validate("0.65.23.34") == True
    assert validate("56.00.45.3") == False
    assert validate("23.65.003.23") == False
    assert validate("0123.43.23.5") == False


def test_in_range():
    assert validate("0.0.0.0") == True
    assert validate("255.255.255.255") == True
    assert validate("0.0.255.255") == True
    assert validate("123.234.36.5") == True
    assert validate("512.1.1.1") == False
    assert validate("1.512.1.1") == False
    assert validate("1.1.512.1") == False
    assert validate("1.1.1.1000") == False
    assert validate("-5.0.255.25") == False


def test_char():
    assert validate("cat") == False
    assert validate("cat.boy.car.dog") == False
    assert validate("3.5.car.34") == False
    assert validate("3.5.$%#.34") == False
    assert validate("3.5.f.34") == False
    assert validate("3...43.34") == False
