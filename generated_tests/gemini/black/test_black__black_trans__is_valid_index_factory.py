from collections.abc import Sequence
from typing import Any
from black.trans import is_valid_index_factory
import pytest


@pytest.mark.parametrize(
    "sequence, index, expected",
    [
        # Normal cases within bounds
        ([1, 2, 3], 0, True),
        ([1, 2, 3], 1, True),
        ([1, 2, 3], 2, True),
        # Edge cases: lower bound
        ([1, 2, 3], 0, True),
        ([1, 2, 3], -1, False),
        # Edge cases: upper bound
        ([1, 2, 3], 2, True),
        ([1, 2, 3], 3, False),
        # Out of bounds (well beyond length)
        ([1, 2, 3], 100, False),
        # Empty sequence
        ([], 0, False),
        ([], -1, False),
        ([], 1, False),
        # Different sequence types (tuples, strings)
        ((10, 20), 1, True),
        ((10, 20), 2, False),
        ("abc", 2, True),
        ("abc", 3, False),
    ],
)
def test_is_valid_index_factory(sequence: Sequence[Any], index: int, expected: bool):
    is_valid_index = is_valid_index_factory(sequence)
    assert is_valid_index(index) == expected
