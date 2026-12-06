from types import SimpleNamespace
import pytest
from attr.filters import include


class _Attr:
    def __init__(self, name):
        self.name = name


def test_include_by_type():
    flt = include(int)
    assert flt(_Attr("a"), 1) is True
    assert flt(_Attr("a"), "1") is False


def test_include_by_name():
    flt = include("keep")
    assert flt(_Attr("keep"), "abc") is True
    assert flt(_Attr("drop"), "abc") is False


def test_include_ignored_non_attribute_object():
    a1 = _Attr("x")
    flt = include(a1, 123)
    assert flt(a1, 123) is False


def test_include_multiple_criteria():
    flt = include(str, "id")
    assert flt(_Attr("other"), "hello") is True
    assert flt(_Attr("id"), 99) is True
    assert flt(_Attr("other"), 99) is False


def test_include_empty():
    flt = include()
    assert flt(_Attr("any"), 42) is False


def test_include_unhashable_attribute():
    flt = include()
    with pytest.raises(TypeError):
        flt(SimpleNamespace(name="a"), 1)
