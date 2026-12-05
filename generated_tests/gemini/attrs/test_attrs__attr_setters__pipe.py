import pytest
from attr.setters import pipe


def test_pipe_normal_execution():
    """Test that multiple setters run in sequence and the last return value is used."""
    setter1_called = []
    setter2_called = []

    def setter1(instance, attrib, new_value):
        setter1_called.append((instance, attrib, new_value))
        return new_value + " modified by 1"

    def setter2(instance, attrib, new_value):
        setter2_called.append((instance, attrib, new_value))
        return new_value + " modified by 2"

    chained = pipe(setter1, setter2)
    
    dummy_instance = object()
    dummy_attrib = object()
    
    result = chained(dummy_instance, dummy_attrib, "initial")

    assert setter1_called == [(dummy_instance, dummy_attrib, "initial")]
    assert setter2_called == [(dummy_instance, dummy_attrib, "initial modified by 1")]
    assert result == "initial modified by 2"


def test_pipe_empty_setters():
    """Test pipe with no setters provided returns the initial value unchanged."""
    chained = pipe()
    
    dummy_instance = object()
    dummy_attrib = object()
    
    result = chained(dummy_instance, dummy_attrib, 42)
    assert result == 42


def test_pipe_single_setter():
    """Test pipe with a single setter acts correctly."""
    def double(instance, attrib, new_value):
        return new_value * 2

    chained = pipe(double)
    result = chained(object(), object(), 21)
    
    assert result == 42


def test_pipe_type_mutation():
    """Test that setters can transform the type of the value through the pipeline."""
    to_int = lambda inst, attr, val: int(val)
    add_ten = lambda inst, attr, val: val + 10
    to_string = lambda inst, attr, val: str(val)

    chained = pipe(to_int, add_ten, to_string)
    result = chained(object(), object(), "32")

    assert result == "42"
