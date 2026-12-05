import pytest
from pydantic import BaseModel
from pydantic._internal._utils import is_model_class


def test_is_model_class_with_subclass():
    """Test that a proper subclass of BaseModel returns True."""
    class MyModel(BaseModel):
        x: int

    assert is_model_class(MyModel) is True


def test_is_model_class_with_base_model():
    """Test that BaseModel itself returns False (it's not a _proper_ subclass)."""
    assert is_model_class(BaseModel) is False


def test_is_model_class_with_subclass_of_subclass():
    """Test that a subclass of a BaseModel subclass returns True."""
    class MyModel(BaseModel):
        x: int

    class SubModel(MyModel):
        y: str

    assert is_model_class(SubModel) is True


def test_is_model_class_with_non_model_class():
    """Test that a regular Python class returns False."""
    class RegularClass:
        pass

    assert is_model_class(RegularClass) is False


def test_is_model_class_with_builtins():
    """Test that built-in types return False."""
    assert is_model_class(int) is False
    assert is_model_class(str) is False
    assert is_model_class(dict) is False
    assert is_model_class(list) is False


def test_is_model_class_with_none():
    """Test that None returns False without raising an error."""
    assert is_model_class(None) is False


def test_is_model_class_with_primitive_instances():
    """Test that instances (rather than classes) return False."""
    class MyModel(BaseModel):
        x: int

    instance = MyModel(x=1)
    assert is_model_class(instance) is False
    assert is_model_class(123) is False
    assert is_model_class("hello") is False
