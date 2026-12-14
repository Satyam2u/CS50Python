from twttr import shorten

def test_lowercase_shorten():
    assert shorten("twitter") == "twttr"


def test_uppercase_shorten():
    assert shorten("APPLE") == "PPL"


def test_int_shorten():
    assert shorten("Earth613") == "rth613"


def test_special_characters_shorten():
    assert shorten("Do you know? 2 + 2 != 5") == "D y knw? 2 + 2 != 5"


def test_no_vowel_shorten():
    assert shorten("try") == "try"
