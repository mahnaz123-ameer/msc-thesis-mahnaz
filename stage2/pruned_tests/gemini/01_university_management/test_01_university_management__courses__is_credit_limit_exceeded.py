import pytest
from courses import is_credit_limit_exceeded


def test_default_limit_below_limit():
    assert is_credit_limit_exceeded(12) is False
    assert is_credit_limit_exceeded(23) is False


def test_default_limit_at_boundary():
    assert is_credit_limit_exceeded(24) is False


def test_default_limit_exceeded():
    assert is_credit_limit_exceeded(25) is True
    assert is_credit_limit_exceeded(30) is True


def test_custom_limit_below_limit():
    assert is_credit_limit_exceeded(15, max_credits=18) is False


def test_custom_limit_at_boundary():
    assert is_credit_limit_exceeded(18, max_credits=18) is False


def test_custom_limit_exceeded():
    assert is_credit_limit_exceeded(19, max_credits=18) is True


def test_zero_credits():
    assert is_credit_limit_exceeded(0) is False
    assert is_credit_limit_exceeded(0, max_credits=0) is False
    assert is_credit_limit_exceeded(1, max_credits=0) is True


def test_floating_point_credits():
    assert is_credit_limit_exceeded(23.5) is False
    assert is_credit_limit_exceeded(24.0) is False
    assert is_credit_limit_exceeded(24.5) is True
    assert is_credit_limit_exceeded(18.5, max_credits=18.0) is True


def test_negative_credits():
    assert is_credit_limit_exceeded(-5) is False
    assert is_credit_limit_exceeded(-1, max_credits=-2) is True


def test_large_credit_values():
    assert is_credit_limit_exceeded(1_000_000, max_credits=500_000) is True
    assert is_credit_limit_exceeded(500_000, max_credits=1_000_000) is False


def test_string_total_credits_raises_type_error():
    with pytest.raises(TypeError):
        is_credit_limit_exceeded("25")


def test_string_max_credits_raises_type_error():
    with pytest.raises(TypeError):
        is_credit_limit_exceeded(20, max_credits="24")


def test_none_total_credits_raises_type_error():
    with pytest.raises(TypeError):
        is_credit_limit_exceeded(None)


def test_none_max_credits_raises_type_error():
    with pytest.raises(TypeError):
        is_credit_limit_exceeded(20, max_credits=None)


def test_missing_required_argument_raises_type_error():
    with pytest.raises(TypeError):
        is_credit_limit_exceeded()
