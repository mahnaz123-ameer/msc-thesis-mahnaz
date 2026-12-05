import pytest

from courses import is_credit_limit_exceeded


def test_below_default_limit_returns_false():
    assert is_credit_limit_exceeded(23) is False


def test_exactly_at_default_limit_returns_false():
    assert is_credit_limit_exceeded(24) is False


def test_above_default_limit_returns_true():
    assert is_credit_limit_exceeded(25) is True


def test_zero_credits_returns_false():
    assert is_credit_limit_exceeded(0) is False


def test_negative_total_credits_returns_false():
    assert is_credit_limit_exceeded(-1) is False


def test_below_custom_limit_returns_false():
    assert is_credit_limit_exceeded(10, max_credits=18) is False


def test_exactly_at_custom_limit_returns_false():
    assert is_credit_limit_exceeded(18, max_credits=18) is False


def test_above_custom_limit_returns_true():
    assert is_credit_limit_exceeded(19, max_credits=18) is True


def test_zero_max_credits_with_zero_total_returns_false():
    assert is_credit_limit_exceeded(0, max_credits=0) is False


def test_zero_max_credits_with_positive_total_returns_true():
    assert is_credit_limit_exceeded(1, max_credits=0) is True


def test_negative_max_credits_can_be_exceeded():
    assert is_credit_limit_exceeded(0, max_credits=-1) is True


def test_negative_max_credits_not_exceeded():
    assert is_credit_limit_exceeded(-10, max_credits=-5) is False


def test_float_credits_below_limit_returns_false():
    assert is_credit_limit_exceeded(23.9, max_credits=24) is False


def test_float_credits_exactly_at_limit_returns_false():
    assert is_credit_limit_exceeded(24.0, max_credits=24) is False


def test_float_credits_above_limit_returns_true():
    assert is_credit_limit_exceeded(24.1, max_credits=24) is True


def test_keyword_arguments_are_supported():
    assert is_credit_limit_exceeded(total_credits=30, max_credits=30) is False


def test_returns_a_boolean():
    assert isinstance(is_credit_limit_exceeded(10), bool)


def test_string_total_credits_raises_type_error():
    with pytest.raises(TypeError):
        is_credit_limit_exceeded("24")


def test_none_total_credits_raises_type_error():
    with pytest.raises(TypeError):
        is_credit_limit_exceeded(None)


def test_list_total_credits_raises_type_error():
    with pytest.raises(TypeError):
        is_credit_limit_exceeded([24])


def test_complex_total_credits_raises_type_error():
    with pytest.raises(TypeError):
        is_credit_limit_exceeded(24 + 0j)


def test_string_max_credits_raises_type_error():
    with pytest.raises(TypeError):
        is_credit_limit_exceeded(24, max_credits="24")


def test_none_max_credits_raises_type_error():
    with pytest.raises(TypeError):
        is_credit_limit_exceeded(24, max_credits=None)


def test_list_max_credits_raises_type_error():
    with pytest.raises(TypeError):
        is_credit_limit_exceeded(24, max_credits=[24])
