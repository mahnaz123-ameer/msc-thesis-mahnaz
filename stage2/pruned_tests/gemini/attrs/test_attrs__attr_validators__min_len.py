import pytest
from attr.validators import min_len


class DummyAttribute:
    name = "test_attr"


def test_min_len_valid_string():
    """A string longer than or equal to the minimum length passes validation."""
    validator = min_len(3)
    # Should not raise any exception
    validator(None, DummyAttribute(), "abc")
    validator(None, DummyAttribute(), "abcd")


def test_min_len_valid_list():
    """An iterable (list) longer than or equal to the minimum length passes validation."""
    validator = min_len(2)
    # Should not raise any exception
    validator(None, DummyAttribute(), [1, 2])
    validator(None, DummyAttribute(), [1, 2, 3])


def test_min_len_valid_tuple():
    """An iterable (tuple) longer than or equal to the minimum length passes validation."""
    validator = min_len(1)
    validator(None, DummyAttribute(), (42,))


def test_min_len_exact_length():
    """An iterable with length exactly equal to the minimum length passes validation."""
    validator = min_len(5)
    validator(None, DummyAttribute(), "hello")


def test_min_len_invalid_string():
    """A string shorter than the minimum length raises ValueError."""
    validator = min_len(4)
    with pytest.raises(ValueError) as exc_info:
        validator(None, DummyAttribute(), "abc")
    
    assert "Length of 'test_attr' must be >= 4: got 3" in str(exc_info.value)


def test_min_len_invalid_list():
    """An iterable shorter than the minimum length raises ValueError."""
    validator = min_len(3)
    with pytest.raises(ValueError) as exc_info:
        validator(None, DummyAttribute(), [1, 2])
    
    assert "Length of 'test_attr' must be >= 3: got 2" in str(exc_info.value)


def test_min_len_zero_length():
    """Minimum length of 0 should allow empty iterables and raise for non-iterables if applicable."""
    validator = min_len(0)
    # Empty container should pass
    validator(None, DummyAttribute(), "")
    validator(None, DummyAttribute(), [])


def test_min_len_non_iterable():
    """Passing a non-iterable/non-sized object should raise a TypeError or ValueError depending on implementation."""
    validator = min_len(1)
    with pytest.raises((TypeError, ValueError)):
        validator(None, DummyAttribute(), 123)


def test_min_len_repr():
    """The validator should have a useful string representation."""
    validator = min_len(5)
    assert "min_len" in repr(validator)
    assert "5" in repr(validator)
