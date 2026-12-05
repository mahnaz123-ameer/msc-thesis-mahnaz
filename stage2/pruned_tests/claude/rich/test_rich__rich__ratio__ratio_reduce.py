import pytest

from rich._ratio import ratio_reduce


def test_even_reduction_between_equal_ratios():
    assert ratio_reduce(10, [1, 1], [100, 100], [20, 30]) == [15, 25]


def test_proportional_reduction():
    assert ratio_reduce(12, [1, 2, 3], [100, 100, 100], [10, 10, 10]) == [8, 6, 4]


def test_single_slot_receives_whole_reduction():
    assert ratio_reduce(7, [3], [100], [20]) == [13]


def test_uneven_reduction_preserves_total():
    result = ratio_reduce(10, [1, 1, 1], [100, 100, 100], [20, 20, 20])
    assert result == [17, 16, 17]
    assert sum(result) == 50


def test_half_values_use_round_half_to_even():
    assert ratio_reduce(5, [1, 1], [100, 100], [10, 10]) == [8, 7]


def test_total_zero_leaves_values_unchanged():
    assert ratio_reduce(0, [1, 1], [10, 10], [5, 6]) == [5, 6]


def test_maximum_limits_slot_and_shifts_remainder():
    assert ratio_reduce(10, [1, 1], [2, 100], [20, 20]) == [18, 12]


def test_maximums_can_prevent_full_reduction():
    assert ratio_reduce(100, [1, 1], [3, 4], [10, 10]) == [7, 6]


def test_zero_maximum_excludes_slot():
    assert ratio_reduce(10, [1, 1], [0, 100], [20, 20]) == [20, 10]


def test_zero_ratio_excludes_slot():
    assert ratio_reduce(10, [0, 1], [100, 100], [20, 20]) == [20, 10]


def test_all_zero_ratios_returns_values():
    assert ratio_reduce(10, [0, 0], [100, 100], [20, 30]) == [20, 30]


def test_all_zero_maximums_returns_values():
    assert ratio_reduce(10, [1, 1], [0, 0], [20, 30]) == [20, 30]


def test_early_return_gives_copy_of_values():
    values = [20, 30]
    result = ratio_reduce(10, [0, 0], [100, 100], values)
    assert result == values
    assert result is not values


def test_empty_lists_return_empty_list():
    assert ratio_reduce(10, [], [], []) == []


def test_inputs_are_not_mutated():
    ratios = [1, 2]
    maximums = [100, 0]
    values = [20, 30]
    ratio_reduce(10, ratios, maximums, values)
    assert ratios == [1, 2]
    assert maximums == [100, 0]
    assert values == [20, 30]


def test_reduction_can_make_values_negative():
    assert ratio_reduce(10, [1], [100], [4]) == [-6]


def test_negative_total_increases_values():
    assert ratio_reduce(-10, [1, 1], [100, 100], [20, 20]) == [25, 25]


def test_negative_ratio_sum_leaves_values_unchanged():
    assert ratio_reduce(10, [-2, 1], [100, 100], [20, 20]) == [20, 20]


def test_ratios_cancelling_to_zero_leave_values_unchanged():
    assert ratio_reduce(10, [-1, 1], [100, 100], [20, 20]) == [20, 20]


def test_shorter_values_truncates_result():
    assert ratio_reduce(10, [1, 1], [100, 100], [20]) == [15]


def test_shorter_maximums_truncates_result():
    assert ratio_reduce(4, [1, 1], [100], [10, 10]) == [6]


def test_none_ratios_raises_type_error():
    with pytest.raises(TypeError):
        ratio_reduce(10, None, [100], [20])


def test_none_maximums_raises_type_error():
    with pytest.raises(TypeError):
        ratio_reduce(10, [1], None, [20])


def test_none_values_raises_type_error():
    with pytest.raises(TypeError):
        ratio_reduce(10, [1], [100], None)


def test_none_total_raises_type_error():
    with pytest.raises(TypeError):
        ratio_reduce(None, [1], [100], [20])


def test_string_ratios_raise_type_error():
    with pytest.raises(TypeError):
        ratio_reduce(10, ["1"], [100], [20])


def test_string_values_raise_type_error():
    with pytest.raises(TypeError):
        ratio_reduce(10, [1], [100], ["20"])
