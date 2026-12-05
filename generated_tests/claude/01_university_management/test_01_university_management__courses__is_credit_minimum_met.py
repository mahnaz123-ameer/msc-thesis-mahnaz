import pytest
from courses import is_credit_minimum_met


def test_above_default_minimum():
    assert is_credit_minimum_met(15) is True


def test_at_default_minimum():
    assert is_credit_minimum_met(12) is True


def test_just_below_default_minimum():
    assert is_credit_minimum_met(11) is False


def test_zero_credits():
    assert is_credit_minimum_met(0) is False


def test_float_just_below_minimum():
    assert is_credit_minimum_met(11.9) is False


def test_custom_minimum_met():
    assert is_credit_minimum_met(9, min_credits=9) is True


def test_custom_minimum_not_met():
    assert is_credit_minimum_met(8, min_credits=9) is False


def test_custom_zero_minimum():
    assert is_credit_minimum_met(0, min_credits=0) is True


def test_negative_credits():
    assert is_credit_minimum_met(-3) is False


@pytest.mark.parametrize("credits, expected", [(11, False), (12, True), (13, True)])
def test_boundaries_parametrized(credits, expected):
    assert is_credit_minimum_met(credits) is expected


def test_string_credits_raises():
    with pytest.raises(TypeError):
        is_credit_minimum_met("12")


def test_none_credits_raises():
    with pytest.raises(TypeError):
        is_credit_minimum_met(None)
