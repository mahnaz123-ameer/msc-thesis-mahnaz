import pytest
from requests._internal_utils import to_native_string


def test_str_input_returned_unchanged():
    assert to_native_string("hello") == "hello"


def test_str_input_returns_same_object():
    s = "hello world"
    assert to_native_string(s) is s


def test_bytes_input_decoded_with_ascii():
    result = to_native_string(b"hello")
    assert result == "hello"
    assert isinstance(result, str)


def test_empty_str():
    assert to_native_string("") == ""


def test_empty_bytes():
    assert to_native_string(b"") == ""


def test_non_ascii_str_returned_unchanged():
    assert to_native_string("café") == "café"


def test_str_ignores_encoding_argument():
    assert to_native_string("abc", encoding="utf-16") == "abc"


def test_utf8_bytes_with_utf8_encoding():
    assert to_native_string("café".encode("utf-8"), encoding="utf-8") == "café"


def test_latin1_bytes_with_latin1_encoding():
    assert to_native_string(b"\xe9", encoding="latin-1") == "é"


def test_bytearray_is_decoded():
    assert to_native_string(bytearray(b"abc")) == "abc"


def test_non_ascii_bytes_with_default_encoding_raises():
    with pytest.raises(UnicodeDecodeError):
        to_native_string("café".encode("utf-8"))


def test_unknown_encoding_raises_lookup_error():
    with pytest.raises(LookupError):
        to_native_string(b"abc", encoding="no-such-encoding")


def test_int_input_raises_attribute_error():
    with pytest.raises(AttributeError):
        to_native_string(123)


def test_none_input_raises_attribute_error():
    with pytest.raises(AttributeError):
        to_native_string(None)
