import pytest
from requests._internal_utils import to_native_string


def test_to_native_string_with_str():
    """Test that passing a standard Python string returns the string unchanged."""
    input_str = "hello"
    result = to_native_string(input_str)
    assert result == "hello"
    assert isinstance(result, str)


def test_to_native_string_with_bytes_default_ascii():
    """Test that passing ASCII bytes decodes correctly using the default 'ascii' encoding."""
    input_bytes = b"hello"
    result = to_native_string(input_bytes)
    assert result == "hello"
    assert isinstance(result, str)


def test_to_native_string_with_bytes_custom_encoding():
    """Test that passing bytes with a custom encoding decodes correctly."""
    input_bytes = "héllo".encode("utf-8")
    result = to_native_string(input_bytes, encoding="utf-8")
    assert result == "héllo"
    assert isinstance(result, str)


def test_to_native_string_empty_str():
    """Test with an empty string."""
    assert to_native_string("") == ""


def test_to_native_string_empty_bytes():
    """Test with empty bytes."""
    assert to_native_string(b"") == ""


def test_to_native_string_invalid_encoding():
    """Test that passing an invalid or unsupported encoding raises a LookupError."""
    input_bytes = b"hello"
    with pytest.raises(LookupError):
        to_native_string(input_bytes, encoding="nonexistent-encoding")


def test_to_native_string_decode_error():
    """Test that passing bytes that cannot be decoded with the given encoding raises UnicodeDecodeError."""
    # Byte 0xff is invalid in strict ascii decoding
    input_bytes = b"\xff"
    with pytest.raises(UnicodeDecodeError):
        to_native_string(input_bytes, encoding="ascii")


def test_to_native_string_invalid_type():
    """Test that passing an unsupported type (e.g., int, None) raises an AttributeError."""
    with pytest.raises(AttributeError):
        to_native_string(123)  # type: ignore[arg-type]

    with pytest.raises(AttributeError):
        to_native_string(None)  # type: ignore[arg-type]
