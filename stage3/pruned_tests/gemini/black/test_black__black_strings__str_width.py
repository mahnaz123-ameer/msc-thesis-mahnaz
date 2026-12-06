import pytest
from black.strings import str_width


def test_str_width_ascii_normal():
    # Normal ASCII string
    assert str_width("hello") == 5








def test_str_width_east_asian_wide():
    # CJK characters typically have an East Asian Width of 'W' or 'F' (width 2)
    # "你好" consists of two Chinese characters, each taking width 2.
    assert str_width("你好") == 4




def test_str_width_invalid_inputs():
    # Type checking / invalid inputs: str_width expects a str.
    # Passing non-string inputs should raise a TypeError.
    with pytest.raises(TypeError):
        str_width(None)  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        str_width(123)  # type: ignore[arg-type]
