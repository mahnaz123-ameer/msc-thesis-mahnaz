import pytest

from rich._ratio import ratio_distribute


def test_ratio_distribute_equal_and_weighted_ratios():
    assert ratio_distribute(100, [1, 1, 1, 1]) == [25, 25, 25, 25]
    assert ratio_distribute(100, [1, 3]) == [25, 75]


def test_ratio_distribute_with_minimums():
    result = ratio_distribute(100, [1, 1, 1], minimums=[10, 20, 30])
    assert sum(result) == 100
    assert len(result) == 3
    assert result[0] >= 10


def test_ratio_distribute_zero_minimum_zeros_corresponding_ratio():
    result = ratio_distribute(50, [1, 9, 1], minimums=[10, 0, 5])
    assert result[1] == 0
    assert sum(result) == 50


def test_ratio_distribute_single_slot_and_zero_total_edge_cases():
    assert ratio_distribute(42, [5]) == [42]
    assert ratio_distribute(0, [1, 2]) == [0, 0]
    assert ratio_distribute(10, [1, 1], minimums=[0, 0]) == [5, 5]


def test_ratio_distribute_non_positive_ratio_sum_raises_assertion_error():
    with pytest.raises(AssertionError, match="Sum of ratios must be > 0"):
        ratio_distribute(100, [0, 0])

    with pytest.raises(AssertionError, match="Sum of ratios must be > 0"):
        ratio_distribute(100, [-5, 5])

    with pytest.raises(AssertionError, match="Sum of ratios must be > 0"):
        ratio_distribute(100, [5, 5], minimums=[0, 0])


def test_ratio_distribute_invalid_inputs_raise_expected_exceptions():
    with pytest.raises(AssertionError):
        ratio_distribute(100, [])

    with pytest.raises(TypeError):
        ratio_distribute(None, [1, 2])  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        ratio_distribute(100, None)  # type: ignore[arg-type]
