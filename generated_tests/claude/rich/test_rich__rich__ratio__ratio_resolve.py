from dataclasses import dataclass
from typing import Optional

import pytest

from rich._ratio import ratio_resolve


@dataclass
class Edge:
    size: Optional[int] = None
    ratio: int = 1
    minimum_size: int = 1


def test_empty_edges_returns_empty_list():
    assert ratio_resolve(10, []) == []


def test_single_flexible_edge_receives_total():
    assert ratio_resolve(10, [Edge()]) == [10]


def test_equal_ratios_split_evenly():
    assert ratio_resolve(10, [Edge(), Edge()]) == [5, 5]


def test_proportional_split():
    assert ratio_resolve(100, [Edge(ratio=1), Edge(ratio=3)]) == [25, 75]


def test_rounding_remainder_is_carried_forward():
    assert ratio_resolve(10, [Edge(), Edge(), Edge()]) == [3, 3, 4]


def test_flexible_results_are_integers():
    result = ratio_resolve(11, [Edge(), Edge()])
    assert result == [5, 6]
    assert all(type(size) is int for size in result)


def test_fixed_and_flexible_edges():
    assert ratio_resolve(10, [Edge(size=3), Edge()]) == [3, 7]


def test_all_fixed_sizes_are_returned_unchanged():
    assert ratio_resolve(100, [Edge(size=3), Edge(size=4)]) == [3, 4]


def test_zero_size_is_treated_as_flexible():
    assert ratio_resolve(10, [Edge(size=0), Edge()]) == [5, 5]


def test_minimum_size_is_enforced():
    assert ratio_resolve(10, [Edge(minimum_size=8), Edge()]) == [8, 2]


def test_portion_equal_to_minimum_uses_minimum():
    assert ratio_resolve(10, [Edge(minimum_size=5), Edge()]) == [5, 5]


def test_impossible_minimums_exceed_total():
    edges = [Edge(minimum_size=20), Edge(minimum_size=20)]
    assert ratio_resolve(30, edges) == [20, 20]


def test_fixed_size_exceeding_total_gives_flexible_minimum():
    edges = [Edge(size=15), Edge(minimum_size=2)]
    assert ratio_resolve(10, edges) == [15, 2]


def test_zero_total_gives_minimum_sizes():
    edges = [Edge(minimum_size=2), Edge(minimum_size=3)]
    assert ratio_resolve(0, edges) == [2, 3]


def test_no_remaining_space_replaces_zero_minimum_with_one():
    assert ratio_resolve(0, [Edge(minimum_size=0)]) == [1]


def test_negative_total_gives_minimum_size():
    assert ratio_resolve(-5, [Edge()]) == [1]


def test_total_smaller_than_number_of_edges():
    assert ratio_resolve(1, [Edge(), Edge()]) == [1, 1]


def test_zero_ratio_edge_receives_minimum_size():
    assert ratio_resolve(10, [Edge(ratio=0), Edge()]) == [1, 9]


def test_zero_ratio_and_zero_minimum_receives_nothing():
    edges = [Edge(ratio=0, minimum_size=0), Edge()]
    assert ratio_resolve(10, edges) == [0, 10]


def test_large_total_sums_exactly():
    total = 10**12 + 1
    result = ratio_resolve(total, [Edge(ratio=3), Edge(ratio=5), Edge(ratio=7)])
    assert len(result) == 3
    assert sum(result) == total


def test_tuple_of_edges_is_accepted():
    assert ratio_resolve(8, (Edge(), Edge())) == [4, 4]


def test_edges_are_not_mutated():
    edges = [Edge(minimum_size=8), Edge()]
    ratio_resolve(10, edges)
    assert edges == [Edge(minimum_size=8), Edge()]


def test_none_edges_raises_type_error():
    with pytest.raises(TypeError):
        ratio_resolve(10, None)


def test_object_without_edge_attributes_raises_attribute_error():
    with pytest.raises(AttributeError):
        ratio_resolve(10, [object()])


def test_none_total_raises_type_error():
    with pytest.raises(TypeError):
        ratio_resolve(None, [Edge()])


def test_float_total_raises_type_error():
    with pytest.raises(TypeError):
        ratio_resolve(10.5, [Edge()])


def test_string_ratio_raises_type_error():
    with pytest.raises(TypeError):
        ratio_resolve(10, [Edge(ratio="1")])


def test_none_minimum_size_raises_type_error():
    with pytest.raises(TypeError):
        ratio_resolve(10, [Edge(minimum_size=None)])
