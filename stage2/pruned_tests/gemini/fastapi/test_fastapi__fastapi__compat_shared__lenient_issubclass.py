from typing import Generic, TypeVar
import pytest
from fastapi._compat.shared import lenient_issubclass


def test_lenient_issubclass_true_cases():
    class Base:
        pass

    class Sub(Base):
        pass

    assert lenient_issubclass(Sub, Base) is True
    assert lenient_issubclass(Base, Base) is True
    assert lenient_issubclass(bool, (int, str)) is True


def test_lenient_issubclass_false_for_non_types():
    assert lenient_issubclass("not a type", str) is False
    assert lenient_issubclass(123, int) is False
    assert lenient_issubclass(None, object) is False


def test_lenient_issubclass_false_for_generic_alias():
    T = TypeVar("T")

    class Box(Generic[T]):
        pass

    assert lenient_issubclass(Box[int], Box) is False
    assert lenient_issubclass(list[int], list) is False
