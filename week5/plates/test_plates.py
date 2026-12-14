from plates import is_valid

def test_is_valid_for_first_two_letters():
    assert is_valid("SA3455") == True
    assert is_valid("SATYA3") == True
    assert is_valid("SATYAm") == True
    assert is_valid("SA") == True
    assert is_valid("1Sat") == False
    assert is_valid("23dfL") == False
    assert is_valid("56") == False
    assert is_valid("2Rfg") == False


def test_is_valid_for_length():
    assert is_valid("SA45") == True
    assert is_valid("PY") == True
    assert is_valid("stg435") == True
    assert is_valid("O") == False
    assert is_valid("") == False
    assert is_valid("URdg563") == False


def test_is_valid_for_special_characters():
    assert is_valid("DgsGS") == True
    assert is_valid(" DsGS") == False
    assert is_valid("Sat43^") == False
    assert is_valid("@SPY4") == False
    assert is_valid("Puf%$") == False
    assert is_valid("@#$^&") == False


def test_is_valid_for_first_digit_non_zero():
    assert is_valid("SAt345") == True
    assert is_valid("SAt305") == True
    assert is_valid("SAt300") == True
    assert is_valid("SAt045") == False


def test_is_valid_for_digits_in_last():
    assert is_valid("LjJ93") == True
    assert is_valid("GJfD") == True
    assert is_valid("Lj45Q") == False
