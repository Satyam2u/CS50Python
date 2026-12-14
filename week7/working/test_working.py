import pytest
from working import convert


def test_convert():
    assert convert("5:00 PM to 5:00 AM") == "17:00 to 05:00"
    assert convert("2:40 AM to 2:40 PM") == "02:40 to 14:40"
    assert convert("7:23 PM to 11:30 PM") == "19:23 to 23:30"
    assert convert("12:30 AM to 12:30 PM") == "00:30 to 12:30"
    assert convert("12:30 PM to 12:30 AM") == "12:30 to 00:30"
    assert convert("12:10 AM to 11:50 PM") == "00:10 to 23:50"
    assert convert("5:35 PM to 12:25 AM") == "17:35 to 00:25"


def test_formet_matches():
    assert convert("8:17 AM to 9:47 AM") == "08:17 to 09:47"
    assert convert("8 AM to 9:47 PM") == "08:00 to 21:47"
    assert convert("7:34 PM to 9 PM") == "19:34 to 21:00"
    assert convert("8:51 PM to 9:09 AM") == "20:51 to 09:09"
    assert convert("11 PM to 6 AM") == "23:00 to 06:00"
    with pytest.raises(ValueError):
        convert("03:21 AM to 4:42 PM")
    with pytest.raises(ValueError):
        convert("5:54AM to 11:45 PM")
    with pytest.raises(ValueError):
        convert("8:45: PM - 10:23 AM")
    with pytest.raises(ValueError):
        convert("12:49 PM to3:12 PM")
    with pytest.raises(ValueError):
        convert("8:45 to 7:33 PM")
    with pytest.raises(ValueError):
        convert("9:03 PM to 12:38")
    with pytest.raises(ValueError):
        convert("7:48 FM to 9:36 PM")
    with pytest.raises(ValueError):
        convert("10:28 AM to 5:34 CM")
    with pytest.raises(ValueError):
        convert("2:43 AM")
    with pytest.raises(ValueError):
        convert("12:34")
    with pytest.raises(ValueError):
        convert("words")
    with pytest.raises(ValueError):
        convert("S:11 PM to 3:23 AM")


def test_range_of_hour():
    assert convert("12:00 PM to 3:43 AM") == "12:00 to 03:43"
    assert convert("5:34 AM to 12:00 AM") == "05:34 to 00:00"
    assert convert("12:00 AM to 12:00 PM") == "00:00 to 12:00"
    assert convert("1:00 PM to 11:34 AM") == "13:00 to 11:34"
    assert convert("8:48 AM to 1:00 AM") == "08:48 to 01:00"
    assert convert("1:00 AM to 1:00 PM") == "01:00 to 13:00"
    assert convert("1:00 PM to 12:00 AM") == "13:00 to 00:00"
    assert convert("12:00 PM to 1:00 AM") == "12:00 to 01:00"
    with pytest.raises(ValueError):
        convert("0:34 AM to 4:29 PM")
    with pytest.raises(ValueError):
        convert("3:19 PM to 0:12 PM")
    with pytest.raises(ValueError):
        convert("0:00 AM to 0:00 PM")
    with pytest.raises(ValueError):
        convert("13:34 AM to 3:56 AM")
    with pytest.raises(ValueError):
        convert("11:34 AM to 20:59 PM")
    with pytest.raises(ValueError):
        convert("13:00 PM to 13:00 AM")


def test_range_of_minute():
    assert convert("12:00 AM to 9:30 PM") == "00:00 to 21:30"
    assert convert("5:30 PM to 11:00 PM") == "17:30 to 23:00"
    assert convert("4:00 PM to 8:00 AM") == "16:00 to 08:00"
    assert convert("4:59 AM to 10:10 PM") == "04:59 to 22:10"
    assert convert("4:20 PM to 6:59 PM") == "16:20 to 18:59"
    assert convert("1:59 PM to 7:59 AM") == "13:59 to 07:59"
    assert convert("11:59 PM to 6:00 AM") == "23:59 to 06:00"
    assert convert("8:00 PM to 12:59 AM") == "20:00 to 00:59"
    with pytest.raises(ValueError):
        convert("12:60 AM to 4:29 PM")
    with pytest.raises(ValueError):
        convert("3:19 PM to 4:60 PM")
    with pytest.raises(ValueError):
        convert("11:60 AM to 4:60 PM")
    with pytest.raises(ValueError):
        convert("1:23 AM to 3:89 AM")
    with pytest.raises(ValueError):
        convert("11:111 AM to 2:51 PM")
