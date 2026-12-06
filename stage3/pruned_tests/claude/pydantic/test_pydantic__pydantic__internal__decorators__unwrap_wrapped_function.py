from functools import cached_property, partial, partialmethod

import pytest

from pydantic._internal._decorators import unwrap_wrapped_function


def func(a, b=1):
    return a + b


def test_plain_function_returned():
    assert unwrap_wrapped_function(func) is func


def test_non_callable_returned_as_is():
    assert unwrap_wrapped_function(42) == 42
    assert unwrap_wrapped_function(None) is None


def test_staticmethod_unwrapped():
    assert unwrap_wrapped_function(staticmethod(func)) is func


def test_classmethod_unwrapped():
    assert unwrap_wrapped_function(classmethod(func)) is func


def test_partial_unwrapped():
    assert unwrap_wrapped_function(partial(func, 1)) is func


def test_nested_partial_unwrapped():
    # functools flattens nested partials, but result is still the base func
    assert unwrap_wrapped_function(partial(partial(func, 1), b=2)) is func


def test_partialmethod_unwrapped():
    assert unwrap_wrapped_function(partialmethod(func, 1)) is func


def test_property_unwrapped_to_getter():
    prop = property(func)
    assert unwrap_wrapped_function(prop) is func


def test_property_without_getter_returns_none():
    assert unwrap_wrapped_function(property()) is None


def test_cached_property_unwrapped():
    cp = cached_property(func)
    assert unwrap_wrapped_function(cp) is func


def test_classmethod_of_partial():
    assert unwrap_wrapped_function(classmethod(partial(func, 1))) is func


def test_property_of_staticmethod():
    prop = property(staticmethod(func))
    assert unwrap_wrapped_function(prop) is func


def test_unwrap_partial_false_keeps_partial():
    p = partial(func, 1)
    assert unwrap_wrapped_function(p, unwrap_partial=False) is p


def test_unwrap_partial_false_still_unwraps_staticmethod():
    assert unwrap_wrapped_function(staticmethod(func), unwrap_partial=False) is func


def test_unwrap_partial_false_stops_at_inner_partial():
    p = partial(func, 1)
    assert unwrap_wrapped_function(classmethod(p), unwrap_partial=False) is p


def test_unwrap_class_static_false_keeps_staticmethod():
    sm = staticmethod(func)
    assert unwrap_wrapped_function(sm, unwrap_class_static_method=False) is sm


def test_unwrap_class_static_false_keeps_classmethod():
    cm = classmethod(func)
    assert unwrap_wrapped_function(cm, unwrap_class_static_method=False) is cm


def test_unwrap_class_static_false_still_unwraps_partial():
    assert unwrap_wrapped_function(partial(func, 1), unwrap_class_static_method=False) is func


def test_both_false_still_unwraps_property():
    assert unwrap_wrapped_function(property(func), unwrap_partial=False, unwrap_class_static_method=False) is func


def test_lambda_returned():
    lam = lambda: 1  # noqa: E731
    assert unwrap_wrapped_function(lam) is lam


def test_functools_wraps_not_unwrapped():
    import functools

    @functools.wraps(func)
    def wrapper(*a, **k):
        return func(*a, **k)

    assert unwrap_wrapped_function(wrapper) is wrapper


def test_options_keyword_only():
    with pytest.raises(TypeError):
        unwrap_wrapped_function(func, False)
