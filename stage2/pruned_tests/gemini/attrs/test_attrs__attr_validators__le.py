import pytest
from attr.validators import le


class DummyAttribute:
    name = "test_attr"


def test_le_valid_less():
    """Test values strictly less than the bound."""
    validator = le(10)
    # Should not raise any exception
    validator(None, DummyAttribute(), 5)
    validator(None, DummyAttribute(), -5)


def test_le_valid_equal():
    """Test values equal to the bound (inclusive upper bound)."""
    validator = le(10)
    # Should not raise any exception
    validator(None, DummyAttribute(), 10)


def test_le_invalid_greater():
    """Test values greater than the bound raise ValueError."""
    validator = le(10)
    with pytest.raises(ValueError) as exc_info:
        validator(None, DummyAttribute(), 11)
    
    assert "'test_attr' must be <= 10: 11" in str(exc_info.value)


def test_le_with_floats():
    """Test with floating-point numbers."""
    validator = le(5.5)
    validator(None, DummyAttribute(), 5.49)
    validator(None, DummyAttribute(), 5.5)

    with pytest.raises(ValueError):
        validator(None, DummyAttribute(), 5.51)


def test_le_with_strings():
    """Test that the validator works with any type supporting operator.le."""
    validator = le("m")
    validator(None, DummyAttribute(), "a")
    validator(None, DummyAttribute(), "m")

    with pytest.raises(ValueError):
        validator(None, DummyAttribute(), "z")


def test_le_repr():
    """Test the string representation of the validator."""
    validator = le(42)
    assert repr(validator) == "_NumberValidator(val=42, comparison='<=')"
