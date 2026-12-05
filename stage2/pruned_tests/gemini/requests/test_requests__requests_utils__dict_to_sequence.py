from collections.abc import Mapping, Sequence
from requests.utils import dict_to_sequence


def test_dict_to_sequence_with_dict():
    """Test that a standard dictionary (which supports .items()) returns its items."""
    d = {"a": 1, "b": 2}
    result = dict_to_sequence(d)
    
    # dict.items() returns a view object, let's verify it matches expected items
    assert list(result) == [("a", 1), ("b", 2)]


def test_dict_to_sequence_with_custom_supports_items():
    """Test with a custom object that implements items() (SupportsItems)."""
    class CustomMapping:
        def items(self):
            return [("x", 10), ("y", 20)]

    obj = CustomMapping()
    result = dict_to_sequence(obj)
    
    assert list(result) == [("x", 10), ("y", 20)]


def test_dict_to_sequence_with_iterable_of_tuples():
    """Test with an iterable of tuples that is not a SupportsItems object."""
    seq = [("key1", "val1"), ("key2", "val2")]
    result = dict_to_sequence(seq)
    
    # Should return the iterable as-is
    assert result is seq
    assert list(result) == [("key1", "val1"), ("key2", "val2")]


def test_dict_to_sequence_with_empty_dict():
    """Test with an empty dictionary."""
    d = {}
    result = dict_to_sequence(d)
    
    assert list(result) == []


def test_dict_to_sequence_with_empty_iterable():
    """Test with an empty iterable of tuples."""
    seq = []
    result = dict_to_sequence(seq)
    
    assert result is seq
    assert list(result) == []


def test_dict_to_sequence_with_generator():
    """Test with a generator yielding tuples (which is an iterable but not SupportsItems)."""
    def gen():
        yield ("g1", 1)
        yield ("g2", 2)

    g = gen()
    result = dict_to_sequence(g)
    
    assert result is g
    assert list(result) == [("g1", 1), ("g2", 2)]
