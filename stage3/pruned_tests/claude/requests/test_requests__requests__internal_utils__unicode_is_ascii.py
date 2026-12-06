import pytest
from requests._internal_utils import unicode_is_ascii


def test_plain_ascii():
    assert unicode_is_ascii("hello") is True








def test_latin1_character():
    assert unicode_is_ascii("café") is False










@pytest.mark.parametrize("value", [b"bytes", 123, None, ["a"]])
def test_non_str_input_raises_assertion(value):
    with pytest.raises(AssertionError):
        unicode_is_ascii(value)
