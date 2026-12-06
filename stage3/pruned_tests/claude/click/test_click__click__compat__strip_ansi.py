import pytest

from click._compat import strip_ansi






def test_removes_simple_color_code():
    assert strip_ansi("\x1b[31mred\x1b[0m") == "red"




def test_removes_multiple_codes_in_middle():
    value = "a\x1b[1mb\x1b[22mc\x1b[4md\x1b[0m"
    assert strip_ansi(value) == "abcd"


















def test_returns_str():
    assert isinstance(strip_ansi("\x1b[31mx\x1b[0m"), str)


def test_none_raises_type_error():
    with pytest.raises(TypeError):
        strip_ansi(None)


def test_bytes_raises_type_error():
    with pytest.raises(TypeError):
        strip_ansi(b"\x1b[31mred\x1b[0m")
