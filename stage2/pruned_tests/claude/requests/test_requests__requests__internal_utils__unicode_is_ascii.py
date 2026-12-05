import pytest
from requests._internal_utils import unicode_is_ascii


def test_plain_ascii():
    assert unicode_is_ascii("hello") is True


def test_empty_string():
    assert unicode_is_ascii("") is True


def test_ascii_punctuation_and_digits():
    assert unicode_is_ascii("abc 123 !@#$%^&*()") is True


def test_control_characters_are_ascii():
    assert unicode_is_ascii("\x00\t\n\x7f") is True


def test_latin1_character():
    assert unicode_is_ascii("café") is False


def test_first_non_ascii_codepoint():
    assert unicode_is_ascii("\x80") is False


def test_cjk_characters():
    assert unicode_is_ascii("你好") is False


def test_emoji():
    assert unicode_is_ascii("hi \U0001F600") is False


def test_mixed_ascii_and_non_ascii():
    assert unicode_is_ascii("abcÿdef") is False


@pytest.mark.parametrize("value", [b"bytes", 123, None, ["a"]])
def test_non_str_input_raises_assertion(value):
    with pytest.raises(AssertionError):
        unicode_is_ascii(value)
