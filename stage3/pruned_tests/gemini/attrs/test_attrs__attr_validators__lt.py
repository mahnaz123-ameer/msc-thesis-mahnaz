import pytest
from attr.validators import lt


class DummyAttr:
    def __init__(self, name):
        self.name = name


def test_lt_success():
    """Test values strictly less than the bound."""
    validator = lt(10)
    # Should not raise any exception
    validator(None, DummyAttr("x"), 5)
    validator(None, DummyAttr("x"), -10)
    validator(None, DummyAttr("x"), 9.99)


def test_lt_failure():
    """Test values greater than or equal to the bound raise ValueError."""
    validator = lt(10)

    # Equal to bound
    with pytest.raises(ValueError) as exc_info:
        validator(None, DummyAttr("x"), 10)
    assert "must be < 10: 10" in str(exc_info.value)

    # Greater than bound
    with pytest.raises(ValueError) as exc_info:
        validator(None, DummyAttr("x"), 11)
    assert "must be < 10: 11" in str(exc_info.value)


def test_lt_different_types():
    """Test with different comparable types like strings or floats."""
    validator = lt("m")
    
    # "apple" < "m" -> success
    validator(None, DummyAttr("x"), "apple")

    # "z" >= "m" -> failure
    with pytest.raises(ValueError):
        validator(None, DummyAttr("x"), "z")


def test_lt_incomparable_types():
    """Test comparing incomparable types raises an exception (TypeError from operator)."""
    validator = lt(10)
    
    with pytest.raises(TypeError):
        validator(None, DummyAttr("x"), "not a number")
