import pytest

from rich._ratio import ratio_resolve
from rich._ratio import Edge


def test_distributes_total_equally():
    assert ratio_resolve(20, [Edge(), Edge()]) == [10, 10]


def test_distributes_total_according_to_ratios():
    edges = [Edge(ratio=1), Edge(ratio=2)]
    assert ratio_resolve(30, edges) == [10, 20]


def test_distributes_total_among_unequal_ratios():
    edges = [Edge(ratio=1), Edge(ratio=2), Edge(ratio=3)]
    assert ratio_resolve(60, edges) == [10, 20, 30]


def test_single_flexible_edge_receives_entire_total():
    assert ratio_resolve(15, [Edge()]) == [15]


def test_empty_edges_return_empty_list():
    assert ratio_resolve(10, []) == []


def test_zero_total_with_flexible_edges():
    assert ratio_resolve(0, [Edge(), Edge()]) == [1, 1]


def test_fixed_sizes_are_preserved():
    edges = [Edge(size=5), Edge(size=10)]
    assert ratio_resolve(20, edges) == [5, 10]


def test_fixed_size_and_flexible_edge():
    edges = [Edge(size=5), Edge()]
    assert ratio_resolve(20, edges) == [5, 15]


def test_multiple_fixed_and_flexible_edges():
    edges = [
        Edge(size=5),
        Edge(ratio=1),
        Edge(size=10),
        Edge(ratio=2),
    ]
    assert ratio_resolve(45, edges) == [5, 10, 10, 20]


def test_minimum_size_is_respected():
    edges = [
        Edge(minimum_size=8),
        Edge(minimum_size=8),
    ]
    assert ratio_resolve(10, edges) == [8, 8]


def test_minimum_size_reduces_remaining_flexible_space():
    edges = [Edge(minimum_size=8), Edge()]
    assert ratio_resolve(20, edges) == [8, 12]


def test_minimum_size_with_ratios():
    edges = [
        Edge(ratio=1, minimum_size=10),
        Edge(ratio=1),
    ]
    assert ratio_resolve(20, edges) == [10, 10]


def test_minimum_size_is_applied_before_recalculating_other_edges():
    edges = [
        Edge(ratio=1, minimum_size=15),
        Edge(ratio=1),
        Edge(ratio=1),
    ]
    assert ratio_resolve(30, edges) == [15, 7, 8]


def test_minimum_size_with_unequal_ratios():
    edges = [
        Edge(ratio=1, minimum_size=12),
        Edge(ratio=2),
    ]
    assert ratio_resolve(30, edges) == [12, 18]


def test_fixed_size_larger_than_total_returns_minimum_for_flexible_edge():
    edges = [Edge(size=20), Edge(minimum_size=5)]
    assert ratio_resolve(10, edges) == [20, 5]


def test_no_remaining_space_uses_minimum_size_or_one():
    edges = [Edge(size=10), Edge()]
    assert ratio_resolve(10, edges) == [10, 1]


def test_negative_remaining_space_uses_minimum_size_or_one():
    edges = [Edge(size=15), Edge()]
    assert ratio_resolve(10, edges) == [15, 1]


def test_fixed_sizes_exceed_total_without_flexible_edges():
    edges = [Edge(size=10), Edge(size=15)]
    assert ratio_resolve(20, edges) == [10, 15]


def test_rounding_remainder_is_distributed():
    edges = [Edge(ratio=1), Edge(ratio=1), Edge(ratio=1)]
    result = ratio_resolve(10, edges)
    assert result == [3, 3, 4]
    assert sum(result) == 10


def test_rounding_with_unequal_ratios():
    edges = [Edge(ratio=1), Edge(ratio=2)]
    result = ratio_resolve(10, edges)
    assert result == [3, 7]
    assert sum(result) == 10


def test_zero_ratio_uses_minimum_size():
    edges = [
        Edge(ratio=0, minimum_size=1),
        Edge(ratio=1),
    ]
    assert ratio_resolve(20, edges) == [1, 19]


def test_none_ratio_uses_default_ratio():
    edges = [Edge(ratio=None), Edge(ratio=1)]
    assert ratio_resolve(20, edges) == [10, 10]


def test_zero_minimum_size_is_allowed():
    edges = [
        Edge(ratio=1, minimum_size=0),
        Edge(ratio=1, minimum_size=0),
    ]
    assert ratio_resolve(10, edges) == [5, 5]


def test_fixed_size_zero_is_treated_as_flexible():
    edges = [Edge(size=0), Edge()]
    assert ratio_resolve(10, edges) == [5, 5]


def test_negative_minimum_size_does_not_force_negative_allocation():
    edges = [
        Edge(minimum_size=-5),
        Edge(),
    ]
    assert ratio_resolve(10, edges) == [5, 5]


def test_large_total():
    edges = [
        Edge(ratio=1),
        Edge(ratio=2),
        Edge(ratio=3),
    ]
    result = ratio_resolve(10**9, edges)
    assert result == [166666666, 333333334, 500000000]
    assert sum(result) == 10**9


def test_large_number_of_edges():
    edges = [Edge() for _ in range(100)]
    result = ratio_resolve(1000, edges)
    assert len(result) == 100
    assert sum(result) == 1000


def test_invalid_edges_argument_raises_type_error():
    with pytest.raises(TypeError):
        ratio_resolve(10, None)


def test_non_edge_item_raises_attribute_error():
    with pytest.raises(AttributeError):
        ratio_resolve(10, [object()])


def test_invalid_total_type_raises_type_error():
    with pytest.raises(TypeError):
        ratio_resolve("10", [Edge()])


def test_invalid_ratio_type_raises_type_error():
    edges = [Edge(ratio="invalid")]
    with pytest.raises(TypeError):
        ratio_resolve(10, edges)


def test_invalid_minimum_size_type_raises_type_error():
    edges = [Edge(minimum_size="invalid")]
    with pytest.raises(TypeError):
        ratio_resolve(10, edges)


def test_invalid_size_is_returned_unchanged():
    edges = [Edge(size="invalid")]
    assert ratio_resolve(10, edges) == ["invalid"]


def test_non_integer_total_with_flexible_edge_raises_type_error():
    with pytest.raises(TypeError):
        ratio_resolve(10.5, [Edge()])
