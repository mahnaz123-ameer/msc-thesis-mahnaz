import pytest

from rich._ratio import ratio_reduce


def test_reduces_values_according_to_ratios():
    assert ratio_reduce(30, [1, 1], [100, 100], [20, 20]) == [5, 5]


def test_reduces_values_with_unequal_ratios():
    assert ratio_reduce(30, [1, 2], [100, 100], [20, 20]) == [10, 0]


def test_respects_maximum_values():
    assert ratio_reduce(20, [1, 1], [5, 100], [20, 20]) == [15, 5]


def test_maximum_zero_disables_reduction():
    assert ratio_reduce(10, [1, 1], [0, 100], [20, 20]) == [20, 10]


def test_all_zero_maximums_return_original_values():
    values = [10, 20, 30]
    result = ratio_reduce(15, [1, 2, 3], [0, 0, 0], values)
    assert result == values
    assert result is not values


def test_all_zero_ratios_return_original_values():
    values = [10, 20, 30]
    result = ratio_reduce(15, [0, 0, 0], [10, 20, 30], values)
    assert result == values
    assert result is not values


def test_empty_ratios_return_empty_values_copy():
    values = [10, 20]
    result = ratio_reduce(10, [], [], values)
    assert result == values
    assert result is not values


def test_empty_inputs_return_empty_list():
    assert ratio_reduce(10, [], [], []) == []


def test_zero_total_does_not_reduce_values():
    assert ratio_reduce(0, [1, 1], [100, 100], [10, 20]) == [10, 20]


def test_single_ratio_reduces_one_value():
    assert ratio_reduce(5, [1], [10], [20]) == [15]


def test_reduction_equal_to_maximum():
    assert ratio_reduce(10, [1], [10], [20]) == [10]


def test_reduction_is_limited_by_maximum():
    assert ratio_reduce(20, [1], [5], [30]) == [25]


def test_rounding_to_nearest_integer():
    assert ratio_reduce(5, [1, 1], [10, 10], [10, 10]) == [7, 8]


def test_rounding_uses_bankers_rounding():
    assert ratio_reduce(1, [1, 1], [10, 10], [10, 10]) == [10, 9]


def test_negative_total_increases_values():
    assert ratio_reduce(-10, [1, 1], [100, 100], [10, 10]) == [15, 15]


def test_negative_ratio_is_not_distributed():
    assert ratio_reduce(10, [-1, 2], [10, 10], [20, 20]) == [20, 10]


def test_zero_ratio_keeps_original_value():
    assert ratio_reduce(10, [0, 1], [10, 10], [20, 20]) == [20, 10]


def test_negative_maximum_disables_reduction():
    assert ratio_reduce(10, [1, 1], [-1, 10], [20, 20]) == [20, 10]


def test_total_ratio_ignores_entries_with_zero_maximum():
    assert ratio_reduce(10, [1, 3, 2], [0, 10, 10], [10, 20, 30]) == [10, 13, 27]


def test_result_length_is_limited_by_shortest_input():
    result = ratio_reduce(10, [1, 2, 3], [10, 10], [20, 20, 20])
    assert len(result) == 2


def test_short_values_list_limits_result_length():
    result = ratio_reduce(10, [1, 2, 3], [10, 10, 10], [20])
    assert len(result) == 1


def test_extra_maximums_are_ignored():
    assert ratio_reduce(10, [1, 1], [10, 10, 10], [20, 20]) == [15, 15]


def test_extra_values_are_ignored():
    assert ratio_reduce(10, [1, 1], [10, 10], [20, 20, 30]) == [15, 15]


def test_input_values_are_not_modified():
    ratios = [1, 2]
    maximums = [10, 10]
    values = [20, 30]

    ratio_reduce(10, ratios, maximums, values)

    assert ratios == [1, 2]
    assert maximums == [10, 10]
    assert values == [20, 30]


def test_large_total():
    result = ratio_reduce(10**9, [1, 2, 3], [10**9] * 3, [10**9] * 3)
    assert result == [666666667, 333333333, 0]


def test_large_ratios():
    result = ratio_reduce(
        100, [10**6, 2 * 10**6], [100, 100], [100, 100]
    )
    assert result == [67, 33]


def test_non_numeric_total_raises_type_error():
    with pytest.raises(TypeError):
        ratio_reduce("10", [1], [10], [20])


def test_non_iterable_ratios_raise_type_error():
    with pytest.raises(TypeError):
        ratio_reduce(10, None, [10], [20])


def test_non_iterable_maximums_raise_type_error():
    with pytest.raises(TypeError):
        ratio_reduce(10, [1], None, [20])


def test_non_iterable_values_raise_type_error():
    with pytest.raises(TypeError):
        ratio_reduce(10, [1], [10], None)


def test_non_numeric_ratio_raises_type_error():
    with pytest.raises(TypeError):
        ratio_reduce(10, ["1"], [10], [20])


def test_non_numeric_maximum_raises_type_error():
    with pytest.raises(TypeError):
        ratio_reduce(10, [1], ["10"], [20])


def test_non_numeric_value_is_preserved_when_ratio_is_disabled():
    assert ratio_reduce(10, [0], [10], ["value"]) == ["value"]


def test_non_numeric_value_raises_type_error_when_reduction_is_enabled():
    with pytest.raises(TypeError):
        ratio_reduce(10, [1], [10], ["value"])


def test_non_integer_inputs_with_numeric_values():
    result = ratio_reduce(5.5, [1], [10], [20])
    assert result == [14]


def test_none_total_raises_type_error():
    with pytest.raises(TypeError):
        ratio_reduce(None, [1], [10], [20])
