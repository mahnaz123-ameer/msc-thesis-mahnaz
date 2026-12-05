import pytest
from courses import is_credit_minimum_met


def test_credit_minimum_met_default():
    assert is_credit_minimum_met(15) is True


def test_credit_minimum_not_met_default():
    assert is_credit_minimum_met(9) is False


def test_credit_minimum_exact_match_default():
    assert is_credit_minimum_met(12) is True


def test_credit_minimum_met_custom():
    assert is_credit_minimum_met(18, min_credits=15) is True


def test_credit_minimum_not_met_custom():
    assert is_credit_minimum_met(14, min_credits=15) is False


def test_credit_minimum_exact_match_custom():
    assert is_credit_minimum_met(15, min_credits=15) is True


def test_credit_minimum_zero_credits():
    assert is_credit_minimum_met(0) is False
    assert is_credit_minimum_met(0, min_credits=0) is True


def test_credit_minimum_float_credits():
    assert is_credit_minimum_met(11.99, min_credits=12) is False
    assert is_credit_minimum_met(12.0, min_credits=12) is True
    assert is_credit_minimum_met(12.5, min_credits=12.0) is True


def test_credit_minimum_negative_credits():
    assert is_credit_minimum_met(-1, min_credits=12) is False
    assert is_credit_minimum_met(-3, min_credits=-5) is True
    assert is_credit_minimum_met(-6, min_credits=-5) is False


def test_credit_minimum_large_credits():
    assert is_credit_minimum_met(10**6, min_credits=12) is True


def test_invalid_total_credits_type_str():
    with pytest.raises(TypeError):
        is_credit_minimum_met("twelve", min_credits=12)


def test_invalid_min_credits_type_str():
    with pytest.raises(TypeError):
        is_credit_minimum_met(15, min_credits="twelve")


def test_invalid_total_credits_type_none():
    with pytest.raises(TypeError):
        is_credit_minimum_met(None, min_credits=12)


def test_invalid_min_credits_type_none():
    with pytest.raises(TypeError):
        is_credit_minimum_met(15, min_credits=None)


def test_invalid_input_types_collection():
    with pytest.raises(TypeError):
        is_credit_minimum_met([12], min_credits=12)
