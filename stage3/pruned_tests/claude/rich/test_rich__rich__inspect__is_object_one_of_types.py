import pytest
from rich._inspect import is_object_one_of_types


class Base:
    pass


class Child(Base):
    pass


def _fqn(cls):
    return f"{cls.__module__}.{cls.__qualname__}"


def test_builtin_int_instance():
    assert is_object_one_of_types(5, ["builtins.int"]) is True


def test_builtin_str_not_int():
    assert is_object_one_of_types("x", ["builtins.int"]) is False


def test_bool_matches_int_via_mro():
    assert is_object_one_of_types(True, ["builtins.int"]) is True


def test_custom_class_instance():
    assert is_object_one_of_types(Child(), [_fqn(Child)]) is True


def test_parent_class_in_mro():
    assert is_object_one_of_types(Child(), [_fqn(Base)]) is True


def test_parent_instance_not_child():
    assert is_object_one_of_types(Base(), [_fqn(Child)]) is False


def test_class_object_itself():
    assert is_object_one_of_types(Child, [_fqn(Base)]) is True


def test_empty_names():
    assert is_object_one_of_types(5, []) is False


def test_multiple_names_one_matches():
    assert is_object_one_of_types(3.5, ["builtins.int", "builtins.float"]) is True


def test_unqualified_name_does_not_match():
    assert is_object_one_of_types(5, ["int"]) is False


def test_accepts_set_and_tuple():
    assert is_object_one_of_types([], {"builtins.list"}) is True
    assert is_object_one_of_types({}, ("builtins.dict",)) is True


def test_none_object():
    assert is_object_one_of_types(None, ["builtins.int"]) is False


def test_returns_bool():
    assert isinstance(is_object_one_of_types(1, ["x.y"]), bool)
