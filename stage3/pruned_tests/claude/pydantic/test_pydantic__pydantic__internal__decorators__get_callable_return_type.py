import functools
from typing import List, Optional

import pytest

from pydantic._internal._decorators import get_callable_return_type


def test_function_with_return_annotation():
    def f(x: int) -> str:
        return str(x)

    assert get_callable_return_type(f) is str


def test_function_without_return_annotation_returns_undefined():
    def f(x):
        return x

    result = get_callable_return_type(f)
    assert result is not None
    assert result is not str
    assert repr(result) == 'PydanticUndefined'


def test_function_returning_none_annotation():
    def f() -> None:
        pass

    assert get_callable_return_type(f) is type(None)


def test_type_returns_itself():
    assert get_callable_return_type(int) is int
    assert get_callable_return_type(str) is str


def test_custom_class_returns_itself():
    class Foo:
        pass

    assert get_callable_return_type(Foo) is Foo


def test_lambda_has_no_return_annotation():
    result = get_callable_return_type(lambda x: x)
    assert repr(result) == 'PydanticUndefined'


def test_generic_return_annotation():
    def f() -> List[int]:
        return []

    assert get_callable_return_type(f) == List[int]


def test_optional_return_annotation():
    def f() -> Optional[int]:
        return None

    assert get_callable_return_type(f) == Optional[int]


def test_callable_instance_uses_call_method():
    class C:
        def __call__(self, x: int) -> float:
            return float(x)

    assert get_callable_return_type(C()) is float


def test_callable_instance_without_annotation():
    class C:
        def __call__(self, x):
            return x

    assert repr(get_callable_return_type(C())) == 'PydanticUndefined'


def test_partial_is_unwrapped():
    def f(x: int, y: int) -> bytes:
        return b''

    p = functools.partial(f, 1)
    assert get_callable_return_type(p) is bytes


def test_wrapped_function_is_unwrapped():
    def f(x: int) -> int:
        return x

    @functools.wraps(f)
    def wrapper(*args, **kwargs):
        return f(*args, **kwargs)

    assert get_callable_return_type(wrapper) is int


def test_staticmethod_and_classmethod():
    class A:
        @staticmethod
        def s() -> int:
            return 1

        @classmethod
        def c(cls) -> str:
            return ''

    assert get_callable_return_type(A.__dict__['s']) is int
    assert get_callable_return_type(A.__dict__['c']) is str


def test_bound_method():
    class A:
        def m(self) -> dict:
            return {}

    assert get_callable_return_type(A().m) is dict


def test_string_annotation_resolved_with_localns():
    class Local:
        pass

    def f() -> 'Local':
        return Local()

    assert get_callable_return_type(f, localns={'Local': Local}) is Local


def test_string_annotation_resolved_with_globalns():
    class Glob:
        pass

    def f() -> 'Glob':
        return Glob()

    assert get_callable_return_type(f, globalns={'Glob': Glob}) is Glob


def test_builtin_string_annotation():
    def f() -> 'int':
        return 1

    assert get_callable_return_type(f) is int
