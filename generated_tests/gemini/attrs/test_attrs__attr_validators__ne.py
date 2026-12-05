import pytest
from attr.validators import ne


class DummyAttr:
    """Mock attribute class to simulate attrs validator signature."""
    def __init__(self, name="test_attr"):
        self.name = name


def test_ne_valid_value():
    """Test that a value not equal to the forbidden value passes validation."""
    validator = ne(10)
    # Should not raise any exception
    validator(None, DummyAttr(), 5)
    validator(None, DummyAttr(), 15)
    validator(None, DummyAttr(), 0.0)


def test_ne_invalid_value():
    """Test that a value equal to the forbidden value raises ValueError."""
    validator = ne(10)
    with pytest.raises(ValueError) as exc_info:
        validator(None, DummyAttr(), 10)
    
    assert "test_attr" in str(exc_info.value)
    assert "10" in str(exc_info.value)


def test_ne_different_types():
    """Test comparison with different types (e.g., int vs float or str)."""
    validator = ne(10)
    # 10 != 10.0 might be True or False depending on operator.ne equality (10 == 10.0 is True)
    with pytest.raises(ValueError):
        validator(None, DummyAttr(), 10.0)

    # Completely different types should pass
    validator(None, DummyAttr(), "10")


def test_ne_edge_cases():
    """Test edge cases such as None, boolean values, and NaN."""
    # None value
    validator_none = ne(None)
    validator_none(None, DummyAttr(), 0)
    with pytest.raises(ValueError):
        validator_none(None, DummyAttr(), None)

    # Boolean values
    validator_bool = ne(True)
    validator_bool(None, DummyAttr(), False)
    with pytest.raises(ValueError):
        validator_bool(None, DummyAttr(), True)
