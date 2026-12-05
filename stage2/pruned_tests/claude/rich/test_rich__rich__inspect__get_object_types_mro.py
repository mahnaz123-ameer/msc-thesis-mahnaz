import abc
import json

import pytest

from rich._inspect import get_object_types_mro


class Base:
    pass


class Child(Base):
    pass


class MyABC(abc.ABC):
    pass


def test_class_returns_own_mro():
    assert get_object_types_mro(Child) == (Child, Base, object)


def test_instance_returns_class_mro():
    assert get_object_types_mro(Child()) == (Child, Base, object)


def test_builtin_int_instance():
    assert get_object_types_mro(1) == (int, object)


def test_builtin_bool_class():
    assert get_object_types_mro(bool) == (bool, int, object)


def test_object_class():
    assert get_object_types_mro(object) == (object,)


def test_none_value():
    assert get_object_types_mro(None) == (type(None), object)


def test_abc_class():
    assert get_object_types_mro(MyABC) == (MyABC, abc.ABC, object)


def test_abc_instance():
    class Concrete(MyABC):
        pass

    assert get_object_types_mro(Concrete()) == (Concrete, MyABC, abc.ABC, object)


def test_stdlib_class():
    assert get_object_types_mro(json.JSONDecoder) == (json.JSONDecoder, object)


def test_returns_tuple():
    assert isinstance(get_object_types_mro("text"), tuple)


def test_function_object():
    def func():
        pass

    assert get_object_types_mro(func) == (type(func), object)


def test_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        get_object_types_mro()
