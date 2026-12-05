import pytest
from rich._inspect import is_object_one_of_types


class Base:
    pass


class Sub(Base):
    pass


def test_is_object_one_of_types_builtin_instance():
    assert is_object_one_of_types(42, ["builtins.int"]) is True
    assert is_object_one_of_types("abc", ["builtins.int", "builtins.str"]) is True
    assert is_object_one_of_types([1, 2], ["builtins.dict"]) is False


def test_is_object_one_of_types_custom_class_and_instance():
    sub = Sub()
    base_name = f"{Base.__module__}.{Base.__qualname__}"
    sub_name = f"{Sub.__module__}.{Sub.__qualname__}"
    assert is_object_one_of_types(sub, [base_name]) is True
    assert is_object_one_of_types(sub, [sub_name]) is True
    assert is_object_one_of_types(Sub, [base_name]) is True
    assert is_object_one_of_types(Base, [sub_name]) is False


def test_is_object_one_of_types_empty_collection():
    assert is_object_one_of_types(123, []) is False
    assert is_object_one_of_types(None, set()) is False


def test_is_object_one_of_types_object_base():
    assert is_object_one_of_types(object(), ["builtins.object"]) is True
    assert is_object_one_of_types(None, ["builtins.NoneType"]) is True


def test_is_object_one_of_types_invalid_collection():
    with pytest.raises(TypeError):
        is_object_one_of_types(123, None)
