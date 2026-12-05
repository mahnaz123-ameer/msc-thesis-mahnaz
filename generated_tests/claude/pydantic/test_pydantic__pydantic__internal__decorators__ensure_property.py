import functools

import pytest
from pydantic._internal._decorators import ensure_property


def test_plain_function_wrapped_in_property():
    def f(self):
        return 1

    result = ensure_property(f)
    assert isinstance(result, property)
    assert result.fget is f


def test_property_returned_unchanged():
    p = property(lambda self: 1)
    assert ensure_property(p) is p


def test_cached_property_returned_unchanged():
    cp = functools.cached_property(lambda self: 1)
    assert ensure_property(cp) is cp


def test_staticmethod_returned_unchanged():
    sm = staticmethod(lambda: 1)
    assert ensure_property(sm) is sm


def test_classmethod_returned_unchanged():
    cm = classmethod(lambda cls: 1)
    assert ensure_property(cm) is cm


def test_custom_data_descriptor_unchanged():
    class Desc:
        def __get__(self, obj, objtype=None):
            return 42

        def __set__(self, obj, value):
            pass

    d = Desc()
    assert ensure_property(d) is d


def test_custom_non_data_descriptor_unchanged():
    class Desc:
        def __get__(self, obj, objtype=None):
            return 42

    d = Desc()
    assert ensure_property(d) is d


def test_lambda_wrapped():
    f = lambda self: 5  # noqa: E731
    result = ensure_property(f)
    assert isinstance(result, property)


def test_wrapped_property_works_on_class():
    def value(self):
        return self._v * 2

    class A:
        def __init__(self):
            self._v = 3

        v = ensure_property(value)

    assert A().v == 6


def test_wrapped_property_read_only():
    class A:
        v = ensure_property(lambda self: 1)

    with pytest.raises(AttributeError):
        A().v = 2


def test_builtin_method_descriptor_unchanged():
    d = str.upper
    assert ensure_property(d) is d


def test_none_wrapped_in_property():
    result = ensure_property(None)
    assert isinstance(result, property)
    assert result.fget is None


def test_non_callable_wrapped_then_fails_on_access():
    p = ensure_property(42)

    class A:
        v = p

    with pytest.raises(TypeError):
        A().v
