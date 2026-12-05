import pytest
from httpx._utils import to_str


def test_bytes_decoded_utf8_by_default():
    assert to_str(b"hello") == "hello"


def test_bytes_returns_str_type():
    assert isinstance(to_str(b"hello"), str)


def test_non_ascii_bytes_utf8():
    assert to_str(b"caf\xc3\xa9") == "café"


def test_emoji_bytes_utf8():
    assert to_str(b"\xf0\x9f\x98\x80") == "\U0001F600"


def test_str_returned_unchanged():
    assert to_str("already text") == "already text"


def test_str_returned_as_same_object():
    value = "same"
    assert to_str(value) is value


def test_str_ignores_encoding_argument():
    value = "café"
    assert to_str(value, encoding="ascii") is value


def test_empty_bytes():
    assert to_str(b"") == ""


def test_empty_str():
    assert to_str("") == ""


def test_custom_encoding_latin1():
    assert to_str(b"caf\xe9", encoding="latin-1") == "café"


def test_custom_encoding_utf16():
    assert to_str(b"a\x00", "utf-16-le") == "a"


def test_bytearray_is_decoded():
    assert to_str(bytearray(b"abc")) == "abc"


def test_invalid_utf8_raises_unicode_decode_error():
    with pytest.raises(UnicodeDecodeError):
        to_str(b"\xff\xfe\xfa")


def test_ascii_encoding_with_non_ascii_bytes_raises():
    with pytest.raises(UnicodeDecodeError):
        to_str(b"caf\xc3\xa9", encoding="ascii")


def test_unknown_encoding_raises_lookup_error():
    with pytest.raises(LookupError):
        to_str(b"abc", encoding="not-a-real-encoding")


def test_none_raises_attribute_error():
    with pytest.raises(AttributeError):
        to_str(None)


def test_int_raises_attribute_error():
    with pytest.raises(AttributeError):
        to_str(123)
