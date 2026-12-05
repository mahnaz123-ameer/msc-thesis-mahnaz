import pytest
from attr.validators import instance_of


class DummyAttr:
    def __init__(self, name):
        self.name = name


def test_instance_of_success_single_type():
    """Test that a value of the correct single type passes validation."""
    validator = instance_of(int)
    attr = DummyAttr("x")
    # Should not raise an exception
    validator(None, attr, 42)


def test_instance_of_success_tuple_types():
    """Test that a value matching one of the types in a tuple passes validation."""
    validator = instance_of((int, float))
    attr = DummyAttr("x")
    # Should not raise an exception
    validator(None, attr, 3.14)
    validator(None, attr, 42)


def test_instance_of_failure_single_type():
    """Test that a value of the wrong type raises a TypeError with a helpful message."""
    validator = instance_of(int)
    attr = DummyAttr("age")

    with pytest.raises(TypeError) as exc_info:
        validator(None, attr, "forty-two")

    msg = str(exc_info.value)
    assert "'age'" in msg
    assert "int" in msg
    assert "str" in msg


def test_instance_of_failure_tuple_types():
    """Test that a value matching none of the types in a tuple raises a TypeError."""
    validator = instance_of((int, float))
    attr = DummyAttr("value")

    with pytest.raises(TypeError) as exc_info:
        validator(None, attr, "not a number")

    msg = str(exc_info.value)
    assert "'value'" in msg
    assert "int" in msg
    assert "float" in msg
    assert "str" in msg


def test_instance_of_subclass():
    """Test that inheritance is properly handled (since isinstance is used)."""
    validator = instance_of(BaseException)
    attr = DummyAttr("error")

    # ValueError is a subclass of BaseException
    validator(None, attr, ValueError("test"))


def test_instance_of_repr():
    """Test the string representation of the validator instance."""
    validator = instance_of(int)
    assert "instance_of" in repr(validator)
    assert "int" in repr(validator)
