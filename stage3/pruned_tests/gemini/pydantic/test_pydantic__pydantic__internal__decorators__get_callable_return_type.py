import pytest
from pydantic._internal._decorators import get_callable_return_type
from pydantic_core import PydanticUndefined


def annotated_fn(x: int) -> str:
    return str(x)


def unannotated_fn(x):
    return x


class CallableObj:
    def __call__(self, x: int) -> float:
        return float(x)


class UnannotatedCallableObj:
    def __call__(self, x):
        return x


def test_get_callable_return_type_type():
    assert get_callable_return_type(int) is int
    assert get_callable_return_type(CallableObj) is CallableObj


def test_get_callable_return_type_function():
    assert get_callable_return_type(annotated_fn) is str
    assert get_callable_return_type(unannotated_fn) is PydanticUndefined


def test_get_callable_return_type_callable_instance():
    assert get_callable_return_type(CallableObj()) is float
    assert get_callable_return_type(UnannotatedCallableObj()) is PydanticUndefined


def test_get_callable_return_type_with_namespaces():
    def fn() -> "CustomAlias":  # type: ignore[name-defined]
        pass

    assert get_callable_return_type(fn, localns={"CustomAlias": bytes}) is bytes


def test_get_callable_return_type_non_callable():
    assert get_callable_return_type(123) is PydanticUndefined
