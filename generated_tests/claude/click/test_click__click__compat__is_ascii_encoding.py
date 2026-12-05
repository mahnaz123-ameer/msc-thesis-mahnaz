import pytest

from click._compat import is_ascii_encoding


def test_ascii_lowercase():
    assert is_ascii_encoding("ascii") is True


def test_ascii_uppercase():
    assert is_ascii_encoding("ASCII") is True


@pytest.mark.parametrize("alias", ["us-ascii", "US-ASCII", "646", "us_ascii"])
def test_ascii_aliases(alias):
    assert is_ascii_encoding(alias) is True


@pytest.mark.parametrize(
    "encoding", ["utf-8", "UTF8", "latin-1", "iso-8859-1", "cp1252", "utf-16"]
)
def test_non_ascii_encodings(encoding):
    assert is_ascii_encoding(encoding) is False


def test_unknown_encoding_returns_false():
    assert is_ascii_encoding("definitely-not-a-real-encoding") is False


def test_empty_string_returns_false():
    assert is_ascii_encoding("") is False


def test_whitespace_string_returns_false():
    assert is_ascii_encoding("   ") is False


def test_returns_bool_type():
    assert isinstance(is_ascii_encoding("utf-8"), bool)
    assert isinstance(is_ascii_encoding("ascii"), bool)


def test_none_raises_type_error():
    with pytest.raises(TypeError):
        is_ascii_encoding(None)


def test_integer_raises_type_error():
    with pytest.raises(TypeError):
        is_ascii_encoding(123)
