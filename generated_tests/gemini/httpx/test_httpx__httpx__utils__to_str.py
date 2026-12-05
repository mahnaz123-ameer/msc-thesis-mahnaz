from httpx._utils import to_str
import pytest


def test_to_str_with_string_input():
    # Normal case: passing a regular string should return the same string
    result = to_str("hello")
    assert result == "hello"


def test_to_str_with_bytes_input_default_encoding():
    # Normal case: passing bytes should decode using default "utf-8"
    result = to_str(b"hello")
    assert result == "hello"


def test_to_str_with_bytes_input_custom_encoding():
    # Edge case: passing bytes with a specific encoding (e.g., latin-1)
    encoded = "café".encode("latin-1")
    result = to_str(encoded, encoding="latin-1")
    assert result == "café"


def test_to_str_with_empty_string():
    # Edge case: empty string
    result = to_str("")
    assert result == ""


def test_to_str_with_empty_bytes():
    # Edge case: empty bytes
    result = to_str(b"")
    assert result == ""


def test_to_str_with_invalid_encoding():
    # Invalid input: unsupported or incorrect encoding raises LookupError / UnicodeDecodeError
    encoded = b"\xff\xff"
    with pytest.raises(UnicodeDecodeError):
        to_str(encoded, encoding="utf-8")


def test_to_str_with_invalid_type():
    # Invalid input: passing an unsupported type (e.g., int, None) raises AttributeError
    with pytest.raises(AttributeError):
        to_str(123)  # type: ignore

    with pytest.raises(AttributeError):
        to_str(None)  # type: ignore
