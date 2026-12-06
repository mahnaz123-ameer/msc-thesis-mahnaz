from types import SimpleNamespace
import pytest
from attr.filters import exclude


class _Attr:
    def __init__(self, name):
        self.name = name


def test_exclude_by_type():
    flt = exclude(int)
    assert flt(_Attr("a"), 1) is False
    assert flt(_Attr("a"), "1") is True


def test_exclude_by_name():
    flt = exclude("secret")
    assert flt(_Attr("secret"), "abc") is False
    assert flt(_Attr("public"), "abc") is True


def test_exclude_ignored_non_attribute_object():
    a1 = _Attr("x")
    flt = exclude(a1, 123)
    assert flt(a1, 123) is True


def test_exclude_multiple_criteria():
    flt = exclude(float, "token")
    assert flt(_Attr("x"), 1.5) is False
    assert flt(_Attr("token"), "xyz") is False
    assert flt(_Attr("ok"), "xyz") is True


def test_exclude_empty():
    flt = exclude()
    assert flt(_Attr("any"), 42) is True


def test_exclude_unhashable_attribute():
    flt = exclude()
    with pytest.raises(TypeError):
        flt(SimpleNamespace(name="a"), 1)
