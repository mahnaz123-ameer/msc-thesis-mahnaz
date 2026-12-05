from unittest.mock import patch
from click.utils import make_str


def test_make_str_from_str_and_primitives():
    assert make_str("hello") == "hello"
    assert make_str(123) == "123"
    assert make_str(None) == "None"


def test_make_str_from_valid_bytes():
    assert make_str(b"hello") == "hello"


def test_make_str_from_invalid_bytes_fallback():
    with patch("sys.getfilesystemencoding", return_value="ascii"):
        res = make_str(b"bad\xffbytes")
        assert "\ufffd" in res


def test_make_str_custom_object():
    class Obj:
        def __str__(self):
            return "custom"

    assert make_str(Obj()) == "custom"
