import sys
import pytest
from click.utils import make_str


def test_str_unchanged():
    assert make_str("hello") == "hello"


def test_empty_str():
    assert make_str("") == ""


def test_ascii_bytes():
    assert make_str(b"hello") == "hello"


def test_empty_bytes():
    assert make_str(b"") == ""


def test_utf8_bytes():
    if sys.getfilesystemencoding().lower().replace("-", "") != "utf8":
        pytest.skip("filesystem encoding is not utf-8")
    assert make_str("héllo".encode("utf-8")) == "héllo"


def test_invalid_bytes_do_not_raise():
    result = make_str(b"\xff\xfe abc")
    assert isinstance(result, str)
    assert "abc" in result


def test_int():
    assert make_str(42) == "42"


def test_float():
    assert make_str(1.5) == "1.5"


def test_none():
    assert make_str(None) == "None"


def test_list():
    assert make_str([1, 2]) == "[1, 2]"


def test_bytearray_uses_str():
    assert make_str(bytearray(b"ab")) == "bytearray(b'ab')"


def test_custom_object_str():
    class Obj:
        def __str__(self):
            return "custom"

    assert make_str(Obj()) == "custom"


def test_object_str_raising_propagates():
    class Bad:
        def __str__(self):
            raise ValueError("nope")

    with pytest.raises(ValueError):
        make_str(Bad())


def test_unicode_str():
    assert make_str("日本語") == "日本語"
