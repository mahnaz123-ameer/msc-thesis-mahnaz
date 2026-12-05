import functools

import pytest

import attr
from attr.exceptions import NotCallableError
from attr.validators import is_callable


@attr.s
class C:
    x = attr.ib(validator=is_callable())


def test_function_passes():
    def f():
        pass

    assert C(f).x is f


def test_lambda_and_builtin_pass():
    assert C(len).x is len
    lam = lambda: None  # noqa: E731
    assert C(lam).x is lam


def test_class_is_callable():
    assert C(int).x is int


def test_object_with_call_passes():
    class Callable:
        def __call__(self):
            return 1

    obj = Callable()
    assert C(obj).x is obj


def test_partial_passes():
    p = functools.partial(int, "1")
    assert C(p).x is p


@pytest.mark.parametrize("value", [1, "str", None, [], {}, 1.5])
def test_non_callable_raises(value):
    with pytest.raises(NotCallableError):
        C(value)


def test_not_callable_error_is_type_error():
    with pytest.raises(TypeError):
        C(42)


def test_error_contains_name_and_value():
    with pytest.raises(NotCallableError) as exc:
        C(42)
    assert "x" in str(exc.value)
    assert "42" in str(exc.value)
    assert exc.value.value == 42


def test_returns_new_validator_instance():
    v = is_callable()
    assert callable(v)
    assert "is_callable" in repr(v) or "callable" in repr(v).lower()


def test_takes_no_arguments():
    with pytest.raises(TypeError):
        is_callable(1)
