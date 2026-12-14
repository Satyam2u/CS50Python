from um import count


def test_single_um():
    assert count("um") == 1
    assert count("um?") == 1
    assert count("um!") == 1
    assert count("um... thanks") == 1
    assert count("Hello, um, world") == 1


def test_case_insensitivity():
    assert count("Um, thanks for the album.") == 1
    assert count("UM, hello, Um, world") == 2


def test_substrings():
    assert count("yummy") == 0
    assert count("album") == 0
    assert count("instrumentation") == 0
