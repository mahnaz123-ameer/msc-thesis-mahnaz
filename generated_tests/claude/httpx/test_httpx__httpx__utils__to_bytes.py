import pytest
from httpx._utils import to_bytes


def test_str_is_encoded_utf8_by_default():
    assert to_bytes("hello") == b"hello"


def test_str_returns_bytes_type():
    assert isinstance(to_bytes("hello"), bytes)


def test_non_ascii_str_utf8():
    assert to_bytes("café") == b"caf\xc3\xa9"


def test_emoji_str_utf8():
    assert to_bytes("\U0001F600") == b"\xf0\x9f\x98\x80"


def test_bytes_returned_unchanged():
    value = b"\x00\xffraw"
    assert to_bytes(value) == value


def test_bytes_returned_as_same_object():
    value = b"same"
    assert to_bytes(value) is value


def test_bytes_ignores_encoding_argument():
    value = b"\xc3\xa9"
    assert to_bytes(value, encoding="ascii") is value


def test_empty_str():
    assert to_bytes("") == b""


def test_empty_bytes():
    assert to_bytes(b"") == b""


def test_custom_encoding_latin1():
    assert to_bytes("café", encoding="latin-1") == b"caf\xe9"


def test_custom_encoding_utf16():
    assert to_bytes("a", "utf-16-le") == b"a\x00"


def test_ascii_encoding_with_ascii_text():
    assert to_bytes("abc", encoding="ascii") == b"abc"


def test_ascii_encoding_with_non_ascii_raises():
    with pytest.raises(UnicodeEncodeError):
        to_bytes("café", encoding="ascii")


def test_unknown_encoding_raises_lookup_error():
    with pytest.raises(LookupError):
        to_bytes("abc", encoding="not-a-real-encoding")


def test_lone_surrogate_raises_unicode_error():
    with pytest.raises(UnicodeEncodeError):
        to_bytes("\ud800")


def test_non_str_values_are_passed_through():
    # The function only encodes str; anything else is returned as-is.
    assert to_bytes(None) is None
    assert to_bytes(123) == 123


def test_bytearray_passed_through():
    value = bytearray(b"abc")
    assert to_bytes(value) is value
