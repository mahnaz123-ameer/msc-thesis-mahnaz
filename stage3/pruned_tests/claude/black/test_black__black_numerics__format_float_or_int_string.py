import pytest

from black.numerics import format_float_or_int_string


@pytest.mark.parametrize("text", ["0",     ])
def test_no_dot_returned_unchanged(text):
    assert format_float_or_int_string(text) == text








def test_only_dot():
    assert format_float_or_int_string(".") == "0.0"










def test_multiple_dots_raises():
    with pytest.raises(ValueError):
        format_float_or_int_string("1.2.3")


def test_non_string_raises():
    with pytest.raises(TypeError):
        format_float_or_int_string(1.5)


def test_returns_str():
    assert isinstance(format_float_or_int_string("1."), str)
