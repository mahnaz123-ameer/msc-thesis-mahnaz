import pytest
from httpx._utils import to_bytes


def test_to_bytes_with_str():
    # Normal case: standard ASCII string
    assert to_bytes("hello") == b"hello"


def test_to_bytes_with_bytes():
    # Normal case: already bytes input should be returned as-is
    assert to_bytes(b"hello") == b"hello"




def test_to_bytes_with_custom_encoding():
    # Edge case: specifying a custom encoding
    assert to_bytes("café", encoding="latin-1") == b"caf\xe9"






def test_to_bytes_invalid_type():
    # Invalid input: passing an int or other types should raise AttributeError
    with pytest.raises(AttributeError):
        to_bytes(123)  # type: ignore

    with pytest.raises(AttributeError):
        to_bytes(None)  # type: ignore
