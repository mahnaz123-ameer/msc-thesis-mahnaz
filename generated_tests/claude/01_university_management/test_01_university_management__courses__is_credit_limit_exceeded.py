import pytest
from courses import is_credit_limit_exceeded


def test_below_default_limit():
    assert is_credit_limit_exceeded(18) is False


def test_at_default_limit_not_exceeded():
    assert is_credit_limit_exceeded(24) is False


def test_just_above_default_limit():
    assert is_credit_limit_exceeded(25) is True


def test_far_above_default_limit():
    assert is_credit_limit_exceeded(40) is True


def test_zero_credits():
    assert is_credit_limit_exceeded(0) is False


def test_float_just_above_limit():
    assert is_credit_limit_exceeded(24.5) is True


def test_custom_limit_exceeded():
    assert is_credit_limit_exceeded(19, max_credits=18) is True


def test_custom_limit_equal_not_exceeded():
    assert is_credit_limit_exceeded(18, max_credits=18) is False


def test_custom_zero_limit():
    assert is_credit_limit_exceeded(1, max_credits=0) is True
    assert is_credit_limit_exceeded(0, max_credits=0) is False


def test_negative_credits_not_exceeded():
    assert is_credit_limit_exceeded(-5) is False


@pytest.mark.parametrize("credits, expected", [(23, False), (24, False), (25, True)])
def test_boundaries_parametrized(credits, expected):
    assert is_credit_limit_exceeded(credits) is expected


def test_string_credits_raises():
    with pytest.raises(TypeError):
        is_credit_limit_exceeded("30")


def test_none_credits_raises():
    with pytest.raises(TypeError):
        is_credit_limit_exceeded(None)
