import pytest

from click._compat import is_ascii_encoding


def test_ascii_lowercase():
    assert is_ascii_encoding("ascii") is True






@pytest.mark.parametrize(
    "encoding", ["utf-8",     ]
)
def test_non_ascii_encodings(encoding):
    assert is_ascii_encoding(encoding) is False


def test_unknown_encoding_returns_false():
    assert is_ascii_encoding("definitely-not-a-real-encoding") is False






def test_returns_bool_type():
    assert isinstance(is_ascii_encoding("utf-8"), bool)
    assert isinstance(is_ascii_encoding("ascii"), bool)


def test_none_raises_type_error():
    with pytest.raises(TypeError):
        is_ascii_encoding(None)


def test_integer_raises_type_error():
    with pytest.raises(TypeError):
        is_ascii_encoding(123)
