from functools import cached_property, partial, partialmethod
import pytest
from pydantic._internal._decorators import unwrap_wrapped_function


def base_fn(a, b=1):
    return a + b


def test_unwrap_wrapped_function_layers():
    p = partial(base_fn, 1)
    sm = staticmethod(p)
    cm = classmethod(sm)
    prop = property(cm)
    assert unwrap_wrapped_function(prop) is base_fn


def test_unwrap_wrapped_function_cached_property_and_partialmethod():
    pm = partialmethod(base_fn, 2)
    cp = cached_property(base_fn)
    assert unwrap_wrapped_function(pm) is base_fn
    assert unwrap_wrapped_function(cp) is base_fn


def test_unwrap_wrapped_function_flags():
    p = partial(base_fn, 1)
    sm = staticmethod(p)
    assert unwrap_wrapped_function(sm, unwrap_class_static_method=False) is sm
    assert unwrap_wrapped_function(sm, unwrap_partial=False) is p


def test_unwrap_wrapped_function_plain_and_non_callable():
    assert unwrap_wrapped_function(base_fn) is base_fn
    assert unwrap_wrapped_function(123) == 123
