import pytest

from rich._ratio import ratio_reduce


def test_ratio_reduce_equal_ratios_and_maximums():
    result = ratio_reduce(10, [1, 1], [10, 10], [20, 30])
    assert result == [15, 25]


def test_ratio_reduce_caps_reduction_at_maximums():
    result = ratio_reduce(50, [1, 1], [5, 10], [20, 20])
    assert result == [15, 10]


def test_ratio_reduce_zero_maximum_zeros_ratio_and_keeps_value():
    result = ratio_reduce(20, [5, 5], [0, 20], [100, 50])
    assert result == [100, 30]


def test_ratio_reduce_zero_total_ratio_returns_shallow_copy_of_values():
    values = [10, 20, 30]
    result = ratio_reduce(50, [0, 0, 0], [10, 10, 10], values)

    assert result == [10, 20, 30]
    assert result is not values


def test_ratio_reduce_empty_lists_and_zero_total_edge_cases():
    assert ratio_reduce(10, [], [], []) == []
    assert ratio_reduce(0, [1, 2], [5, 5], [10, 20]) == [10, 20]


def test_ratio_reduce_invalid_inputs_raise_expected_exceptions():
    with pytest.raises(TypeError):
        ratio_reduce(None, [1, 1], [5, 5], [10, 10])  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        ratio_reduce(10, [1, 1], [5, 5], None)  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        ratio_reduce(10, None, [5, 5], [10, 10])  # type: ignore[arg-type]
