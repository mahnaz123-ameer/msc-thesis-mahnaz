import pytest
from fastapi._compat.shared import value_is_sequence


@pytest.mark.parametrize(
    "value",
    [
        [1, 2, 3],  # List
        (1, 2, 3),  # Tuple
        {1, 2, 3},  # Set
        frozenset([1, 2, 3]),  # Frozenset
        range(5),  # Range
        iter([1, 2, 3]),  # Iterator
    ],
)
def test_value_is_sequence_true(value):
    assert value_is_sequence(value) is True


@pytest.mark.parametrize(
    "value",
    [
        "hello",  # String
        b"hello",  # Bytes
        bytearray(b"hello"),  # Bytearray
        memoryview(b"hello"),  # Memoryview
        {"a": 1, "b": 2},  # Dict (mapping, not sequence)
        123,  # Integer
        3.14,  # Float
        None,  # NoneType
        object(),  # Generic object
    ],
)
def test_value_is_sequence_false(value):
    assert value_is_sequence(value) is False
