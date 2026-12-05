from functools import cached_property
import pytest
from pydantic._internal._decorators import ensure_property


class Descr:
    def __get__(self, obj, objtype=None):
        return 1

    def __set__(self, obj, value):
        pass


def test_ensure_property_wraps_function():
    def fn(self):
        return 42

    prop = ensure_property(fn)
    assert isinstance(prop, property)
    assert prop.fget is fn


def test_ensure_property_preserves_property_and_cached_property():
    p = property(lambda self: 1)
    cp = cached_property(lambda self: 2)
    assert ensure_property(p) is p
    assert ensure_property(cp) is cp


def test_ensure_property_preserves_descriptors():
    d = Descr()
    assert ensure_property(d) is d
    assert ensure_property(classmethod(lambda cls: 1))


def test_ensure_property_non_callable_still_wraps():
    res = ensure_property(123)
    assert isinstance(res, property)
