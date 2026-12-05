import pytest

from requests._internal_utils import to_native_string


def test_bytes_ascii_decoded_to_str():
    assert to_native_string(b"hello") == "hello"


def test_str_returned_unchanged():
    value = "hello"
    result = to_native_string(value)
    assert result == "hello"
    assert isinstance(result, str)


def test_empty_str():
    assert to_native_string("") == ""


def test_empty_bytes():
    assert to_native_string(b"") == ""


def test_unicode_str_returned_unchanged():
    value = "café résumé"
    assert to_native_string(value) == value


def test_bytes_with_utf8_encoding():
    original = "café naïve"
    encoded = original.encode("utf-8")
    assert to_native_string(encoded, encoding="utf-8") == original


def test_bytes_with_latin1_encoding():
    original = "café"
    encoded = original.encode("latin-1")
    assert to_native_string(encoded, encoding="latin-1") == original


def test_default_encoding_is_ascii_for_ascii_bytes():
    assert to_native_string(b"abc123 !?") == "abc123 !?"


def test_bytes_with_whitespace_and_control_chars():
    value = b"line1\nline2\ttab"
    assert to_native_string(value) == "line1\nline2\ttab"


def test_bytes_non_ascii_with_default_ascii_encoding_raises():
    with pytest.raises(UnicodeDecodeError):
        to_native_string(b"\xff\xfe")


def test_bytes_invalid_for_utf8_encoding_raises():
    with pytest.raises(UnicodeDecodeError):
        to_native_string(b"\x80", encoding="utf-8")


def test_invalid_encoding_name_raises():
    with pytest.raises(LookupError):
        to_native_string(b"hello", encoding="no-such-encoding")


def test_none_input_raises():
    with pytest.raises(AttributeError):
        to_native_string(None)  # type: ignore[arg-type]


def test_non_string_non_bytes_input_raises():
    with pytest.raises(AttributeError):
        to_native_string(12345)  # type: ignore[arg-type]
