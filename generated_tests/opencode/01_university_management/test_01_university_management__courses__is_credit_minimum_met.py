import pytest

from courses import is_credit_minimum_met


def test_returns_true_when_credits_exceed_default_minimum():
    assert is_credit_minimum_met(15) is True


def test_returns_false_when_credits_below_default_minimum():
    assert is_credit_minimum_met(9) is False


def test_returns_true_when_credits_equal_default_minimum():
    assert is_credit_minimum_met(12) is True


def test_returns_false_one_credit_below_default_minimum():
    assert is_credit_minimum_met(11) is False


def test_returns_true_one_credit_above_default_minimum():
    assert is_credit_minimum_met(13) is True


def test_custom_minimum_is_met_exactly():
    assert is_credit_minimum_met(18, min_credits=18) is True


def test_custom_minimum_is_not_met():
    assert is_credit_minimum_met(17, min_credits=18) is False


def test_zero_minimum_is_met_with_zero_credits():
    assert is_credit_minimum_met(0, min_credits=0) is True


def test_zero_credits_do_not_meet_positive_minimum():
    assert is_credit_minimum_met(0) is False


def test_negative_credits_do_not_meet_default_minimum():
    assert is_credit_minimum_met(-1) is False


def test_float_credits_are_compared_numerically():
    assert is_credit_minimum_met(12.5) is True
    assert is_credit_minimum_met(11.9) is False


def test_none_total_credits_raises_type_error():
    with pytest.raises(TypeError):
        is_credit_minimum_met(None)


def test_none_minimum_credits_raises_type_error():
    with pytest.raises(TypeError):
        is_credit_minimum_met(12, min_credits=None)


def test_string_total_credits_raises_type_error():
    with pytest.raises(TypeError):
        is_credit_minimum_met("12")


def test_string_minimum_credits_raises_type_error():
    with pytest.raises(TypeError):
        is_credit_minimum_met(12, min_credits="12")
