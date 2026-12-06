import pytest
from attr.validators import ge


class DummyAttribute:
    name = "test_attr"


def test_ge_valid_values():
    """Test that values greater than or equal to the bound pass validation."""
    validator = ge(10)
    
    # Equal to bound
    validator(None, DummyAttribute(), 10)
    
    # Greater than bound
    validator(None, DummyAttribute(), 15)
    validator(None, DummyAttribute(), 10.1)


def test_ge_invalid_values():
    """Test that values smaller than the bound raise a ValueError."""
    validator = ge(10)
    
    with pytest.raises(ValueError) as exc_info:
        validator(None, DummyAttribute(), 9)
    
    assert "'test_attr' must be >= 10 (got 9)" in str(exc_info.value)

    with pytest.raises(ValueError):
        validator(None, DummyAttribute(), -1)


def test_ge_edge_cases():
    """Test edge cases such as different number types and zero boundaries."""
    # Zero boundary
    zero_validator = ge(0)
    zero_validator(None, DummyAttribute(), 0)
    
    with pytest.raises(ValueError):
        zero_validator(None, DummyAttribute(), -0.0001)

    # Float comparison
    float_validator = ge(5.5)
    float_validator(None, DummyAttribute(), 5.5)
    float_validator(None, DummyAttribute(), 6.0)
    
    with pytest.raises(ValueError):
        float_validator(None, DummyAttribute(), 5.499)


def test_ge_incompatible_types():
    """Test behavior when comparing with incompatible types (e.g., string vs int)."""
    validator = ge(10)
    
    # Python's operator.ge raises TypeError when comparing unsupported types (like str and int)
    with pytest.raises(TypeError):
        validator(None, DummyAttribute(), "not a number")
