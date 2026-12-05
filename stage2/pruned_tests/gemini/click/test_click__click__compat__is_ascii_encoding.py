import pytest
from click._compat import is_ascii_encoding


@pytest.mark.parametrize(
    "encoding,expected",
    [
        ("ascii", True),
        ("ASCII", True),
        ("ANSI_X3.4-1968", True),  # Standard alias for ascii in Python
        ("us-ascii", True),
        ("utf-8", False),
        ("utf-16", False),
        ("latin-1", False),
        ("cp1252", False),
    ],
)
def test_is_ascii_encoding_normal_cases(encoding, expected):
    """Test standard ASCII and non-ASCII encodings, including case-insensitivity and aliases."""
    assert is_ascii_encoding(encoding) is expected


@pytest.mark.parametrize(
    "invalid_encoding",
    [
        "nonexistent-encoding-12345",
        "not_an_encoding",
        "",
    ],
)
def test_is_ascii_encoding_invalid_inputs(invalid_encoding):
    """Test that invalid or unknown encoding names gracefully return False instead of raising LookupError."""
    assert is_ascii_encoding(invalid_encoding) is False


def test_is_ascii_encoding_type_error():
    """Test that passing non-string types raises an appropriate exception (like TypeError from codecs.lookup)."""
    with pytest.raises((TypeError, AttributeError)):
        is_ascii_encoding(None)  # type: ignore

    with pytest.raises((TypeError, AttributeError)):
        is_ascii_encoding(123)  # type: ignore
