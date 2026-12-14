import pytest
from fuel import convert
from fuel import gauge


def test_convert():
    assert convert("2/3") == 67
    assert convert("3/6") == 50
    assert convert("1/100") == 1
    assert convert("1/1000") == 0
    assert convert("99/100") == 99
    assert convert("999/1000") == 100

def test_convert_for_character_value():
    with pytest.raises(ValueError):
        convert("2/dog")
    with pytest.raises(ValueError):
        convert("apple/3")
    with pytest.raises(ValueError):
        convert("mango")
    with pytest.raises(ValueError):
        convert("dog/cat")
    with pytest.raises(ValueError):
        convert("3")

def test_convert_for_wrong_condition():
    with pytest.raises(ValueError):
        convert("4/2")
    with pytest.raises(ValueError):
        convert("-1/2")
    with pytest.raises(ValueError):
        convert("-2/-1")

def test_convert_for_division_by_zero():
    with pytest.raises(ZeroDivisionError):
        convert("2/0")
    with pytest.raises(ZeroDivisionError):
        convert("0/0")

def test_gauge():
    assert gauge(75) == "75%"
    assert gauge(50) == "50%"
    assert gauge(2) == "2%"
    assert gauge(98) == "98%"
    assert gauge(1) == "E"
    assert gauge(0) == "E"
    assert gauge(99) == "F"
    assert gauge(100) == "F"
