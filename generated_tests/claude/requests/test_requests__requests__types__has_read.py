import io

import pytest
from requests._types import has_read


def test_stringio_has_read():
    assert has_read(io.StringIO("data")) is True


def test_bytesio_has_read():
    assert has_read(io.BytesIO(b"data")) is True


def test_custom_class_with_read_method():
    class Reader:
        def read(self, size=-1):
            return b""

    assert has_read(Reader()) is True


def test_getattr_proxy_with_read():
    class Proxy:
        def __init__(self, wrapped):
            self._wrapped = wrapped

        def __getattr__(self, name):
            return getattr(self._wrapped, name)

    assert has_read(Proxy(io.BytesIO(b"x"))) is True


def test_object_with_non_callable_read_attribute():
    class Weird:
        read = None

    assert has_read(Weird()) is True


def test_class_itself_with_read_method():
    class Reader:
        def read(self):
            return ""

    assert has_read(Reader) is True


def test_str_does_not_have_read():
    assert has_read("some string") is False


def test_bytes_does_not_have_read():
    assert has_read(b"some bytes") is False


def test_none_does_not_have_read():
    assert has_read(None) is False


def test_dict_and_list_do_not_have_read():
    assert has_read({"read": 1}) is False
    assert has_read([1, 2, 3]) is False


def test_int_does_not_have_read():
    assert has_read(42) is False


def test_plain_object_does_not_have_read():
    assert has_read(object()) is False


def test_getattr_proxy_without_read():
    class Proxy:
        def __getattr__(self, name):
            raise AttributeError(name)

    assert has_read(Proxy()) is False


def test_returns_bool():
    assert isinstance(has_read(io.StringIO()), bool)
    assert isinstance(has_read(1), bool)
