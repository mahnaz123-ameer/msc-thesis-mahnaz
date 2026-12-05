import pytest
from attr.validators import in_


class DummyAttr:
    name = "test_attr"


def test_in_list_valid():
    """Test that a value present in a list option passes validation."""
    validator = in_([1, 2, 3])
    # Should not raise
    validator(None, DummyAttr(), 2)


def test_in_list_invalid():
    """Test that a value not present in a list option raises ValueError."""
    validator = in_([1, 2, 3])
    with pytest.raises(ValueError) as exc_info:
        validator(None, DummyAttr(), 4)
    
    err_msg = str(exc_info.value)
    assert "test_attr" in err_msg
    assert "4" in err_msg


def test_in_tuple_valid():
    """Test validation with a tuple of options."""
    validator = in_(( "apple", "banana" ))
    validator(None, DummyAttr(), "apple")


def test_in_set_transformation():
    """Test that a set is accepted and properly transforms to be hashable."""
    validator = in_({10, 20, 30})
    # Check internal options transformed to tuple
    assert isinstance(validator.options, tuple)
    assert set(validator.options) == {10, 20, 30}

    validator(None, DummyAttr(), 10)
    with pytest.raises(ValueError):
        validator(None, DummyAttr(), 99)


def test_in_dict_transformation():
    """Test that a dict is accepted (checks keys) and transforms to a tuple."""
    validator = in_({1: "one", 2: "two"})
    # Dict options should store keys as tuple
    assert isinstance(validator.options, tuple)
    assert set(validator.options) == {1, 2}

    validator(None, DummyAttr(), 1)
    with pytest.raises(ValueError):
        validator(None, DummyAttr(), "one")  # values are not checked, only keys by 'in'


def test_in_string_options():
    """Test validation when options is a string (iterable of characters)."""
    validator = in_("abc")
    validator(None, DummyAttr(), "a")
    with pytest.raises(ValueError):
        validator(None, DummyAttr(), "z")


def test_in_custom_container():
    """Test with a custom container type supporting the `in` operator."""
    class CustomContainer:
        def __contains__(self, item):
            return item in [42, 100]

    validator = in_(CustomContainer())
    validator(None, DummyAttr(), 42)
    with pytest.raises(ValueError):
        validator(None, DummyAttr(), 0)


def test_validator_hashability():
    """Test that validators created with lists, dicts, and sets remain hashable."""
    v_list = in_([1, 2])
    v_set = in_({1, 2})
    v_dict = in_({1: "a", 2: "b"})

    # Should not raise TypeError: unhashable type
    assert hash(v_list) is not None
    assert hash(v_set) is not None
    assert hash(v_dict) is not None
