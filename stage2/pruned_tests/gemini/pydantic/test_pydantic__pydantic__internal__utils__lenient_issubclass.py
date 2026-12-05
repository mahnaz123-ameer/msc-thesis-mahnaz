import pytest
from pydantic._internal._utils import lenient_issubclass


class Base:
    pass


class Sub(Base):
    pass


def test_lenient_issubclass_valid_classes():
    assert lenient_issubclass(Sub, Base) is True
    assert lenient_issubclass(Base, Base) is True
    assert lenient_issubclass(Base, Sub) is False
    assert lenient_issubclass(bool, (str, int)) is True


def test_lenient_issubclass_non_classes_and_generics():
    assert lenient_issubclass(123, int) is False
    assert lenient_issubclass(None, object) is False
    assert lenient_issubclass(list[int], list) is False


def test_lenient_issubclass_invalid_second_arg():
    with pytest.raises(TypeError):
        lenient_issubclass(int, 123)
