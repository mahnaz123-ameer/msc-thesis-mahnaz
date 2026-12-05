import pytest

from rich._ratio import ratio_distribute


def test_distributes_total_equally():
    assert ratio_distribute(12, [1, 1, 1]) == [4, 4, 4]


def test_distributes_total_according_to_ratios():
    assert ratio_distribute(100, [1, 2, 3]) == [17, 33, 50]


def test_distributes_total_with_uneven_ratios():
    assert ratio_distribute(10, [1, 3]) == [3, 7]


def test_single_ratio_receives_entire_total():
    assert ratio_distribute(15, [5]) == [15]


def test_single_ratio_with_zero_total():
    assert ratio_distribute(0, [5]) == [0]


def test_zero_total_with_multiple_ratios():
    assert ratio_distribute(0, [1, 2, 3]) == [0, 0, 0]


def test_empty_ratios_raise_assertion_error():
    with pytest.raises(AssertionError, match="Sum of ratios must be > 0"):
        ratio_distribute(10, [])


def test_all_zero_ratios_raise_assertion_error():
    with pytest.raises(AssertionError, match="Sum of ratios must be > 0"):
        ratio_distribute(10, [0, 0, 0])


def test_negative_total_is_distributed():
    assert ratio_distribute(-10, [1, 1]) == [-5, -5]


def test_minimums_are_respected():
    result = ratio_distribute(20, [1, 1], [8, 2])
    assert result == [10, 10]
    assert all(value >= minimum for value, minimum in zip(result, [8, 2]))


def test_minimums_can_change_distribution():
    assert ratio_distribute(20, [1, 1], [15, 1]) == [15, 5]


def test_zero_minimum_disables_corresponding_ratio():
    assert ratio_distribute(20, [1, 1], [0, 1]) == [20]


def test_minimums_none_behaves_like_no_minimums():
    assert ratio_distribute(12, [1, 2], None) == ratio_distribute(12, [1, 2])


def test_empty_minimums_behave_like_no_minimums():
    assert ratio_distribute(12, [1, 2], []) == ratio_distribute(12, [1, 2])


def test_minimums_shorter_than_ratios():
    assert ratio_distribute(12, [1, 2, 3], [1]) == [12]


def test_ratios_shorter_than_minimums():
    assert ratio_distribute(12, [1, 2], [1, 2, 3]) == [4, 8]


def test_minimums_longer_than_ratios_do_not_add_results():
    result = ratio_distribute(12, [1, 2], [1, 2, 3])
    assert len(result) == 2


def test_result_length_matches_shorter_input_when_minimums_are_provided():
    result = ratio_distribute(12, [1, 2, 3], [1, 2])
    assert len(result) == 2


def test_minimums_larger_than_total_are_preserved():
    assert ratio_distribute(5, [1, 1], [8, 1]) == [8, -3]


def test_minimums_with_all_zero_values_raise_assertion_error():
    with pytest.raises(AssertionError, match="Sum of ratios must be > 0"):
        ratio_distribute(10, [1, 2], [0, 0])


def test_minimums_disable_all_ratios_raise_assertion_error():
    with pytest.raises(AssertionError, match="Sum of ratios must be > 0"):
        ratio_distribute(10, [1, 2], [0, 0, 0])


def test_result_values_sum_to_total_without_minimums():
    result = ratio_distribute(37, [2, 3, 5])
    assert sum(result) == 37


def test_result_values_sum_to_total_with_sufficient_minimums():
    result = ratio_distribute(30, [1, 2, 3], [2, 2, 2])
    assert sum(result) == 30


def test_large_total():
    result = ratio_distribute(10**9, [1, 2, 3, 4])
    assert sum(result) == 10**9
    assert result == [100000000, 200000000, 300000000, 400000000]


def test_large_ratios():
    result = ratio_distribute(100, [10**6, 2 * 10**6, 3 * 10**6])
    assert sum(result) == 100
    assert result == [17, 33, 50]


def test_invalid_nonpositive_ratio_sum_raises_assertion_error():
    with pytest.raises(AssertionError):
        ratio_distribute(10, [-1, 1])


def test_non_integer_total_raises_type_error():
    with pytest.raises(TypeError):
        ratio_distribute(10.5, [1, 1])


def test_non_iterable_ratios_raise_type_error():
    with pytest.raises(TypeError):
        ratio_distribute(10, None)


def test_non_numeric_ratio_raises_type_error():
    with pytest.raises(TypeError):
        ratio_distribute(10, [1, "2"])


def test_non_iterable_minimums_raise_type_error():
    with pytest.raises(TypeError):
        ratio_distribute(10, [1, 2], 5)
