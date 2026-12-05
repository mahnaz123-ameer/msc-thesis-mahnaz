import pytest
from attr.validators import max_len


class DummyAttr:
    def __init__(self, name="test_attr"):
        self.name = name


def test_max_len_valid():
    """Test that iterables/strings of valid length pass validation."""
    validator = max_len(5)
    
    # Exact length
    validator(None, DummyAttr(), [1, 2, 3, 4, 5])
    validator(None, DummyAttr(), "hello")
    validator(None, DummyAttr(), (1, 2, 3, 4, 5))

    # Shorter length
    validator(None, DummyAttr(), [1, 2])
    validator(None, DummyAttr(), "hi")
    validator(None, DummyAttr(), ())


def test_max_len_exceeded():
    """Test that iterables/strings longer than max_len raise ValueError."""
    validator = max_len(3)

    with pytest.raises(ValueError) as exc_info:
        validator(None, DummyAttr(), [1, 2, 3, 4])
    assert "Length of 'test_attr' must be <= 3: got 4" in str(exc_info.value)

    with pytest.raises(ValueError):
        validator(None, DummyAttr(), "abcd")

    with pytest.raises(ValueError):
        validator(None, DummyAttr(), (1, 2, 3, 4, 5))


def test_max_len_zero():
    """Test max_len with a limit of zero."""
    validator = max_len(0)
    
    # Empty iterables should pass
    validator(None, DummyAttr(), [])
    validator(None, DummyAttr(), "")
    validator(None, DummyAttr(), ())

    # Non-empty should fail
    with pytest.raises(ValueError):
        validator(None, DummyAttr(), [1])
    with pytest.raises(ValueError):
        validator(None, DummyAttr(), "a")


def test_max_len_invalid_length_argument():
    """Test that initializing max_len with a negative or non-integer length raises an error."""
    # Depending on implementation, negative lengths might be allowed by the validator factory 
    # but fail on check, or fail immediately. Let's test negative limit:
    validator = max_len(-1)
    with pytest.raises(ValueError):
        validator(None, DummyAttr(), [])


def test_max_len_non_iterable():
    """Test that passing a non-iterable/non-sized object raises a TypeError (like len() does)."""
    validator = max_len(5)
    with pytest.raises(TypeError):
        validator(None, DummyAttr(), 123)  # int has no len()
