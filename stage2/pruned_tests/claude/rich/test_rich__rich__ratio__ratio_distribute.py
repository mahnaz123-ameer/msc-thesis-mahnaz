import pytest

from rich._ratio import ratio_distribute


def test_even_split_between_two_equal_ratios():
    assert ratio_distribute(10, [1, 1]) == [5, 5]


def test_proportional_split():
    assert ratio_distribute(100, [1, 3]) == [25, 75]


def test_uneven_split_gives_extra_to_earlier_slot():
    assert ratio_distribute(10, [1, 1, 1]) == [4, 3, 3]


def test_rounding_uses_remaining_total_and_ratio():
    assert ratio_distribute(7, [1, 2, 1]) == [2, 4, 1]


def test_single_ratio_receives_whole_total():
    assert ratio_distribute(42, [5]) == [42]


def test_total_zero_returns_all_zeros():
    assert ratio_distribute(0, [1, 2, 3]) == [0, 0, 0]


def test_total_smaller_than_number_of_slots():
    assert ratio_distribute(2, [1, 1, 1, 1]) == [1, 1, 0, 0]


def test_leading_zero_ratio_receives_nothing():
    assert ratio_distribute(10, [0, 1]) == [0, 10]


def test_trailing_zero_ratio_receives_nothing():
    assert ratio_distribute(10, [1, 0]) == [10, 0]


def test_large_total_sums_exactly():
    total = 10**9 + 7
    result = ratio_distribute(total, [3, 5, 7])
    assert len(result) == 3
    assert sum(result) == total


@pytest.mark.parametrize("total", [0, 1, 2, 9, 10, 11, 99, 1000])
def test_result_sums_to_total_without_minimums(total):
    assert sum(ratio_distribute(total, [2, 3, 5])) == total


def test_explicit_none_minimums_matches_default():
    assert ratio_distribute(10, [1, 2], None) == ratio_distribute(10, [1, 2])


def test_minimums_below_shares_have_no_effect():
    assert ratio_distribute(10, [1, 1], [1, 1]) == [5, 5]


def test_minimum_raises_share_and_reduces_later_slots():
    assert ratio_distribute(10, [1, 1], [8, 1]) == [8, 2]


def test_zero_minimum_disables_first_slot_ratio():
    assert ratio_distribute(10, [1, 1], [0, 1]) == [0, 10]


def test_zero_minimum_disables_last_slot_ratio():
    assert ratio_distribute(10, [1, 1], [8, 0]) == [10, 0]


def test_minimums_exceeding_total_can_exceed_total():
    # Minimums take priority here, despite the docstring's sum guarantee.
    assert ratio_distribute(5, [1, 1], [4, 4]) == [4, 4]


def test_minimum_ignored_after_total_ratio_is_exhausted():
    assert ratio_distribute(10, [1, 0], [1, 3]) == [10, 0]


def test_empty_minimums_list_returns_empty_result():
    # An empty list is falsy for ratio filtering but is still used in zip.
    assert ratio_distribute(10, [1, 1], []) == []


def test_shorter_minimums_truncates_result():
    assert ratio_distribute(10, [1, 1, 1], [1, 1]) == [5, 5]


def test_longer_minimums_ignores_extra_values():
    assert ratio_distribute(10, [1, 1], [1, 1, 100]) == [5, 5]


def test_negative_total_is_clamped_by_default_minimums():
    assert ratio_distribute(-10, [1, 1]) == [0, 0]


def test_input_lists_are_not_mutated():
    ratios = [1, 2, 3]
    minimums = [1, 0, 1]
    ratio_distribute(12, ratios, minimums)
    assert ratios == [1, 2, 3]
    assert minimums == [1, 0, 1]


def test_empty_ratios_raises_assertion_error():
    with pytest.raises(AssertionError, match="Sum of ratios must be > 0"):
        ratio_distribute(10, [])


def test_all_zero_ratios_raises_assertion_error():
    with pytest.raises(AssertionError, match="Sum of ratios must be > 0"):
        ratio_distribute(10, [0, 0])


def test_negative_ratio_sum_raises_assertion_error():
    with pytest.raises(AssertionError, match="Sum of ratios must be > 0"):
        ratio_distribute(10, [-2, 1])


def test_all_zero_minimums_raises_assertion_error():
    with pytest.raises(AssertionError, match="Sum of ratios must be > 0"):
        ratio_distribute(10, [1, 1], [0, 0])


def test_none_ratios_raises_type_error():
    with pytest.raises(TypeError):
        ratio_distribute(10, None)


def test_string_ratios_raises_type_error():
    with pytest.raises(TypeError):
        ratio_distribute(10, ["1", "2"])


def test_none_total_raises_type_error():
    with pytest.raises(TypeError):
        ratio_distribute(None, [1, 1])


def test_non_iterable_minimums_raises_type_error():
    with pytest.raises(TypeError):
        ratio_distribute(10, [1, 1], 5)
